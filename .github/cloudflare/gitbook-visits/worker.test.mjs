import test from 'node:test';
import assert from 'node:assert/strict';
import worker, { decodeContent, encodeContent, isSpanishMidnight, parseAnalytics, replaceStatistics, runUpdate } from './worker.mjs';

const now = new Date('2026-11-09T00:15:00Z');
const env = {
  GITHUB_TOKEN: 'github-test-secret', GITBOOK_TOKEN: 'gitbook-test-secret',
  GITBOOK_ORG_ID: 'org', GITBOOK_SITE_ID: 'site',
  ANALYTICS_FROM: '2026-07-01T00:00:00Z', UPDATES_ENABLED: 'true',
};
const paragraph = '<p align="center">Statistics: 1 visitors · 2 views · Updated old</p>';
const marked = `<!-- gitbook-visits:start -->\n${paragraph}\n<!-- gitbook-visits:end -->`;
const document = `# Español 🔒\n\n${marked}\n\nFooter: untouched\n`;
const analytics = { columns: [
  { column: 'visitorsCount', values: [100, 23] },
  { column: 'eventsCount', values: [200, 34] },
] };
const json = (body, status = 200) => Response.json(body, { status });

function mockApi(original = document, options = {}) {
  const calls = [];
  const fetcher = async (url, request) => {
    calls.push({ url, request });
    assert.equal(request.redirect, 'manual');
    if (url.startsWith('https://api.gitbook.com/')) {
      assert.equal(request.headers.Authorization, `Bearer ${env.GITBOOK_TOKEN}`);
      assert.equal(request.method, 'POST');
      return options.analyticsResponse || json(analytics);
    }
    assert.equal(request.headers.Authorization, `Bearer ${env.GITHUB_TOKEN}`);
    if (request.method === 'PUT') {
      return options.putResponse || json({ commit: { sha: 'new-commit' } });
    }
    return json({ type: 'file', encoding: 'base64', sha: 'read-sha', content: encodeContent(original) });
  };
  return { calls, fetcher };
}

test('publishes only the statistics block, preserving UTF-8, CRLF and the read SHA', async () => {
  const original = document.replaceAll('\n', '\r\n');
  const { calls, fetcher } = mockApi(original);
  const result = await runUpdate(env, { fetcher, now });
  assert.equal(result.status, 'updated');
  assert.equal(calls.length, 3);
  const payload = JSON.parse(calls[2].request.body);
  assert.equal(payload.sha, 'read-sha');
  assert.equal(payload.branch, 'main');
  const updated = decodeContent(payload.content);
  const outside = (text) => text.replace(/<!-- gitbook-visits:start -->[\s\S]*?<!-- gitbook-visits:end -->/, 'BLOCK');
  assert.equal(outside(updated), outside(original));
  assert.match(updated, /123<\/strong> visitors/);
  assert.match(updated, /234<\/strong> views/);
  assert.match(updated, /November 9, 2026/);
  assert.equal(updated.replaceAll('\r\n', '').includes('\n'), false);
});

test('dry-run reads both APIs without writing', async () => {
  const { calls, fetcher } = mockApi();
  assert.equal((await runUpdate(env, { fetcher, now, publish: false })).status, 'dry-run');
  assert.equal(calls.length, 2);
});

test('unchanged statistics do not create another commit', async () => {
  const original = replaceStatistics(document, { visitors: 123, views: 234 }, now);
  const { calls, fetcher } = mockApi(original);
  assert.equal((await runUpdate(env, { fetcher, now })).status, 'unchanged');
  assert.equal(calls.length, 2);
});

test('GitBook comment removal is supported without changing surrounding content', () => {
  const original = `Before\n${paragraph}\nAfter`;
  const updated = replaceStatistics(original, { visitors: 3, views: 4 }, now);
  assert.equal(updated.startsWith('Before\n<p'), true);
  assert.equal(updated.endsWith('</p>\nAfter'), true);
  assert.equal(updated.includes('<!--'), false);
});

test('missing, partial, duplicate or reversed markers stop before analytics or writes', async () => {
  for (const original of ['No statistics', `${document}\n${marked}`, '<!-- gitbook-visits:start -->',
    '<!-- gitbook-visits:end --><!-- gitbook-visits:start -->', `${paragraph}\n${paragraph}`]) {
    const { calls, fetcher } = mockApi(original);
    await assert.rejects(runUpdate(env, { fetcher, now }), /README_/);
    assert.equal(calls.length, 1);
  }
});

test('invalid metrics are never guessed from other numeric fields', () => {
  for (const invalid of [{ total: 999 }, { visitorsCount: -1, eventsCount: 1 },
    { visitorsCount: 1, eventsCount: '2' }, { columns: [{ column: 'visitorsCount', values: [null] }] },
    { visitorsCount: Number.MAX_SAFE_INTEGER + 1, eventsCount: 2 }]) {
    assert.throws(() => parseAnalytics(invalid), /GITBOOK_INVALID_METRICS/);
  }
  assert.deepEqual(parseAnalytics({ visitorsCount: 0, eventsCount: 0 }), { visitors: 0, views: 0 });
});

test('GitBook HTTP errors cannot leak response bodies and prevent writes', async () => {
  const { calls, fetcher } = mockApi(document, { analyticsResponse: json({ secret: env.GITBOOK_TOKEN }, 401) });
  await assert.rejects(runUpdate(env, { fetcher, now }), { message: 'GITBOOK_HTTP_401' });
  assert.equal(calls.length, 2);
});

test('concurrent README changes are not overwritten or blindly retried', async () => {
  const { calls, fetcher } = mockApi(document, { putResponse: json({}, 409) });
  await assert.rejects(runUpdate(env, { fetcher, now }), { message: 'GITHUB_HTTP_409' });
  assert.equal(calls.length, 3);
});

test('missing secrets fail before any network access', async () => {
  await assert.rejects(runUpdate({ ...env, GITBOOK_TOKEN: '' }, {
    fetcher: () => assert.fail('network must not be called'), now,
  }), /MISSING_GITBOOK_TOKEN/);
});

test('malformed UTF-8 and oversized README are rejected', () => {
  assert.throws(() => decodeContent('/w=='), /README_INVALID_ENCODING/);
  assert.throws(() => decodeContent('a'.repeat(200_000)), /README_TOO_LARGE/);
});

test('worker has no public HTTP handler; disabled schedules make no requests', async () => {
  assert.equal(worker.fetch, undefined);
  await worker.scheduled({}, {});
});

test('temporary connection failures during reads are retried before publishing', async () => {
  const api = mockApi();
  let failures = 0;
  const fetcher = (url, options) => {
    if (failures++ < 2) throw new Error('TLS connection failed with sensitive diagnostic');
    return api.fetcher(url, options);
  };
  assert.equal((await runUpdate(env, { fetcher, now })).status, 'updated');
  assert.equal(failures, 5);
  assert.equal(api.calls.length, 3);
});

test('persistent read failures stop after three attempts without leaking diagnostics', async () => {
  let attempts = 0;
  const fetcher = () => { attempts++; throw new Error(env.GITHUB_TOKEN); };
  await assert.rejects(runUpdate(env, { fetcher, now }), { message: 'GITHUB_NETWORK_ERROR' });
  assert.equal(attempts, 3);
});

test('a lost commit response is never retried', async () => {
  const api = mockApi();
  let writes = 0;
  const fetcher = (url, options) => {
    if (options.method === 'PUT') { writes++; throw new Error('Connection lost'); }
    return api.fetcher(url, options);
  };
  await assert.rejects(runUpdate(env, { fetcher, now }), { message: 'GITHUB_NETWORK_ERROR' });
  assert.equal(writes, 1);
});

test('midnight in mainland Spain selects the correct UTC trigger all year', () => {
  for (const [date, expected] of [
    ['2026-11-09T23:00:00Z', true], ['2026-11-09T22:00:00Z', false],
    ['2026-07-01T22:00:00Z', true], ['2026-07-01T23:00:00Z', false],
    ['2026-03-28T23:00:00Z', true], ['2026-03-28T22:00:00Z', false],
    ['2026-03-29T22:00:00Z', true], ['2026-03-29T23:00:00Z', false],
    ['2026-10-24T22:00:00Z', true], ['2026-10-24T23:00:00Z', false],
    ['2026-10-25T23:00:00Z', true], ['2026-10-25T22:00:00Z', false],
  ]) assert.equal(isSpanishMidnight(Date.parse(date)), expected, date);
  for (const invalid of [undefined, null, NaN, '2026-11-09T23:00:00Z']) {
    assert.equal(isSpanishMidnight(invalid), false);
  }
});

test('the unused UTC trigger never accesses credentials or external APIs', async () => {
  await worker.scheduled({ scheduledTime: Date.parse('2026-11-09T22:00:00Z') }, { UPDATES_ENABLED: 'true' });
  await worker.scheduled({ scheduledTime: Date.parse('2026-07-01T23:00:00Z') }, { UPDATES_ENABLED: 'true' });
});

test('the matching UTC trigger reaches the updater', async () => {
  await assert.rejects(worker.scheduled({ scheduledTime: Date.parse('2026-11-09T23:00:00Z') },
    { UPDATES_ENABLED: 'true' }), /MISSING_GITHUB_TOKEN/);
});
