import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { Miniflare, Response } from 'miniflare';

const source = await readFile(new URL('./worker.mjs', import.meta.url), 'utf8');
const env = {
  GITHUB_TOKEN: 'github-test-secret', GITBOOK_TOKEN: 'gitbook-test-secret',
  GITBOOK_ORG_ID: 'org', GITBOOK_SITE_ID: 'site',
  ANALYTICS_FROM: '2026-07-01T00:00:00Z',
};
const original = '# Notes\n<p align="center">Statistics: 1 visitors · 2 views · Updated old</p>\n';

// Run the unmodified updater with workerd's native fetch, not Node's fetch or
// an injected fetcher. Stub only the network behind the runtime boundary.
test('Workers native fetch supports updates and refuses redirects without forwarding tokens', async () => {
  let redirect = false;
  const calls = [];
  const mf = new Miniflare({
    cf: false,
    workers: [{
      config: {
        name: 'runtime-regression', compatibilityDate: '2026-11-09',
        manifest: {
          mainModule: 'entry.mjs',
          modules: {
            'worker.mjs': { type: 'esm', contents: source },
            'entry.mjs': { type: 'esm', contents: `
              import { runUpdate } from './worker.mjs';
              export default { async fetch() {
                try { return Response.json(await runUpdate(${JSON.stringify(env)})); }
                catch (error) { return Response.json({ error: error.message }, { status: 500 }); }
              }};` },
          },
        },
      },
      dev: { outboundService: { type: 'fetcher', handler: async (request) => {
        calls.push(request.url);
        const host = new URL(request.url).hostname;
        if (redirect) return new Response(null, {
          status: 302, headers: { Location: 'https://unexpected.invalid/steal' },
        });
        if (host === 'api.gitbook.com') return Response.json({ visitorsCount: 123, eventsCount: 234 });
        assert.equal(host, 'api.github.com');
        if (request.method === 'PUT') {
          const payload = await request.json();
          assert.equal(payload.sha, 'read-sha');
          assert.match(Buffer.from(payload.content, 'base64').toString(), /123<\/strong> visitors/);
          return Response.json({ commit: { sha: 'runtime-commit' } });
        }
        return Response.json({ type: 'file', encoding: 'base64', sha: 'read-sha',
          content: Buffer.from(original).toString('base64') });
      } } },
    }],
  });
  try {
    const result = await (await mf.dispatchFetch('http://localhost/')).json();
    assert.equal(result.status, 'updated');
    assert.equal(result.commit, 'runtime-commit');
    assert.equal(calls.length, 3);
    redirect = true;
    calls.length = 0;
    const blocked = await (await mf.dispatchFetch('http://localhost/')).json();
    assert.deepEqual(blocked, { error: 'GITHUB_HTTP_302' });
    assert.equal(calls.length, 1);
    assert.equal(new URL(calls[0]).hostname, 'api.github.com');
  } finally {
    await mf.dispose();
  }
});
