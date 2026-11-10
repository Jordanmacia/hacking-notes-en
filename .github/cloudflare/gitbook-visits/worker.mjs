// No HTTP handler: only Cloudflare's scheduled event can publish an update.
const REPO = 'Jordanmacia/hacking-notes-en';
const CONTENT_URL = `https://api.github.com/repos/${REPO}/contents/README.md`;
const START = '<!-- gitbook-visits:start -->';
const END = '<!-- gitbook-visits:end -->';
const MAX_README_BYTES = 128 * 1024;
// Build formatters once at isolate startup, outside the invocation's CPU budget.
const DATE_FORMAT = new Intl.DateTimeFormat('en-US', {
  timeZone: 'Europe/Madrid', month: 'long', day: 'numeric', year: 'numeric',
});
const NUMBER_FORMAT = new Intl.NumberFormat('en-US');
const CLOCK_FORMAT = new Intl.DateTimeFormat('en-GB', {
  timeZone: 'Europe/Madrid', hourCycle: 'h23', hour: '2-digit', minute: '2-digit',
});

export function isSpanishMidnight(scheduledTime) {
  return typeof scheduledTime === 'number' && Number.isFinite(scheduledTime)
    && CLOCK_FORMAT.format(new Date(scheduledTime)) === '00:00';
}

export class UpdateError extends Error {
  constructor(code) {
    super(code);
    this.name = 'UpdateError';
  }
}

function fail(code) { throw new UpdateError(code); }

async function requestJson(fetcher, url, options, service) {
  let response;
  // GET and GitBook's analytics POST are read-only. Never retry a write whose
  // response may have been lost after GitHub accepted the commit.
  const attempts = options.method === 'PUT' ? 1 : 3;
  for (let attempt = 0; attempt < attempts; attempt++) {
    try {
      response = await fetcher(url, {
        ...options,
        // Workers supports only follow/manual. Refuse redirects through the
        // non-2xx check below without forwarding credentials to another URL.
        redirect: 'manual',
        signal: AbortSignal.timeout(20_000),
      });
      break;
    } catch {
      if (attempt === attempts - 1) fail(`${service}_NETWORK_ERROR`);
    }
  }
  // Never log remote response bodies, headers, URLs or arbitrary exceptions.
  if (!response.ok) fail(`${service}_HTTP_${response.status}`);
  try { return await response.json(); }
  catch { fail(`${service}_INVALID_JSON`); }
}

export function parseAnalytics(data) {
  function metric(name) {
    if (Array.isArray(data?.columns)) {
      const columns = data.columns.filter((item) => item?.column === name);
      if (columns.length !== 1 || !Array.isArray(columns[0].values) || !columns[0].values.length) {
        fail('GITBOOK_INVALID_METRICS');
      }
      const values = columns[0].values;
      if (!values.every((value) => Number.isSafeInteger(value) && value >= 0)) {
        fail('GITBOOK_INVALID_METRICS');
      }
      return values.reduce((total, value) => total + value, 0);
    }
    return data?.[name];
  }
  const visitors = metric('visitorsCount');
  const views = metric('eventsCount');
  if (![visitors, views].every((value) => Number.isSafeInteger(value) && value >= 0)) {
    fail('GITBOOK_INVALID_METRICS');
  }
  return { visitors, views };
}

function locateStatistics(original) {
  const startCount = original.split(START).length - 1;
  const endCount = original.split(END).length - 1;
  let from;
  let to;
  let marked = false;
  if (startCount === 1 && endCount === 1) {
    from = original.indexOf(START);
    to = original.indexOf(END) + END.length;
    if (to - END.length < from) fail('README_INVALID_MARKERS');
    marked = true;
  } else if (startCount === 0 && endCount === 0) {
    // GitBook sometimes strips HTML comments during synchronization.
    const legacy = [...original.matchAll(/<p align="center">(?:(?!<\/p>)[\s\S])*?Statistics:(?:(?!<\/p>)[\s\S])*?visitors(?:(?!<\/p>)[\s\S])*?views(?:(?!<\/p>)[\s\S])*?<\/p>/g)];
    if (legacy.length !== 1) fail('README_AMBIGUOUS_STATISTICS');
    from = legacy[0].index;
    to = from + legacy[0][0].length;
  } else {
    fail('README_INVALID_MARKERS');
  }
  return { from, to, marked };
}

export function replaceStatistics(original, { visitors, views }, now) {
  const { from, to, marked } = locateStatistics(original);
  const newline = original.includes('\r\n') ? '\r\n' : '\n';
  const date = DATE_FORMAT.format(now);
  const number = (value) => NUMBER_FORMAT.format(value);
  const paragraph = `<p align="center"><i class="fa-chart-line" style="color:$primary;">:chart-line:</i> <sub>Statistics: <strong>${number(visitors)}</strong> visitors · <strong>${number(views)}</strong> views · Updated ${date}</sub></p>`;
  // Preserve GitBook's comment-free format when markers have been stripped.
  const block = marked ? [START, paragraph, END].join(newline) : paragraph;
  return original.slice(0, from) + block + original.slice(to);
}

export function decodeContent(content) {
  try {
    if (typeof content !== 'string' || content.length > MAX_README_BYTES * 1.5) {
      fail('README_TOO_LARGE');
    }
    const binary = atob(content.replace(/\s/g, ''));
    if (binary.length > MAX_README_BYTES) fail('README_TOO_LARGE');
    return new TextDecoder('utf-8', { fatal: true }).decode(
      Uint8Array.from(binary, (character) => character.charCodeAt(0)),
    );
  } catch (error) {
    if (error instanceof UpdateError) throw error;
    fail('README_INVALID_ENCODING');
  }
}

export function encodeContent(content) {
  const bytes = new TextEncoder().encode(content);
  let binary = '';
  // Avoid spreading the entire README onto the stack.
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary);
}

export async function runUpdate(env, { fetcher = fetch, now = new Date(), publish = true } = {}) {
  for (const key of ['GITHUB_TOKEN', 'GITBOOK_TOKEN', 'GITBOOK_ORG_ID', 'GITBOOK_SITE_ID', 'ANALYTICS_FROM']) {
    if (typeof env[key] !== 'string' || !env[key].trim()) fail(`MISSING_${key}`);
  }
  const from = new Date(env.ANALYTICS_FROM);
  if (!Number.isFinite(from.getTime()) || from > now) fail('INVALID_ANALYTICS_RANGE');
  if (!/^[a-zA-Z0-9_-]+$/.test(env.GITBOOK_ORG_ID) || !/^[a-zA-Z0-9_-]+$/.test(env.GITBOOK_SITE_ID)) {
    fail('INVALID_GITBOOK_CONFIGURATION');
  }
  const githubHeaders = {
    Authorization: `Bearer ${env.GITHUB_TOKEN}`,
    Accept: 'application/vnd.github+json',
    'X-GitHub-Api-Version': '2022-11-28',
    'User-Agent': 'hacking-notes-gitbook-visits',
  };
  const readme = await requestJson(fetcher, `${CONTENT_URL}?ref=main`, { headers: githubHeaders }, 'GITHUB');
  if (readme.type !== 'file' || readme.encoding !== 'base64' || typeof readme.sha !== 'string') {
    fail('README_INVALID_RESPONSE');
  }
  const original = decodeContent(readme.content);
  // Validate the target before asking GitBook for analytics.
  locateStatistics(original);
  const analytics = await requestJson(fetcher,
    `https://api.gitbook.com/v1/orgs/${env.GITBOOK_ORG_ID}/sites/${env.GITBOOK_SITE_ID}/insights/events/aggregate`, {
      method: 'POST',
      headers: { Authorization: `Bearer ${env.GITBOOK_TOKEN}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({
        range: { from: from.toISOString(), to: now.toISOString() },
        select: [{ column: 'visitorsCount' }, { column: 'eventsCount' }],
        where: [{ column: 'eventType', values: ['page_view'] }],
      }),
    }, 'GITBOOK');
  const metrics = parseAnalytics(analytics);
  const updated = replaceStatistics(original, metrics, now);
  if (updated === original) return { status: 'unchanged', ...metrics };
  if (!publish) return { status: 'dry-run', ...metrics };
  const commit = await requestJson(fetcher, CONTENT_URL, {
    method: 'PUT',
    headers: { ...githubHeaders, 'Content-Type': 'application/json' },
    body: JSON.stringify({
      message: 'Update GitBook visit stats [skip ci]',
      branch: 'main',
      sha: readme.sha,
      content: encodeContent(updated),
    }),
  }, 'GITHUB');
  if (typeof commit?.commit?.sha !== 'string') fail('GITHUB_INVALID_COMMIT_RESPONSE');
  return { status: 'updated', commit: commit.commit.sha, ...metrics };
}

export default {
  async scheduled(controller, env) {
    if (env.UPDATES_ENABLED !== 'true') {
      console.log(JSON.stringify({ status: 'disabled' }));
      return;
    }
    try {
      // Cloudflare cron uses UTC. Only the trigger that corresponds to local
      // midnight may call the APIs; the other is a cheap no-op, including on DST days.
      if (!isSpanishMidnight(controller.scheduledTime)) {
        console.log(JSON.stringify({ status: 'skipped', reason: 'OUTSIDE_MADRID_MIDNIGHT' }));
        return;
      }
      const result = await runUpdate(env);
      console.log(JSON.stringify(result));
    } catch (error) {
      const code = error instanceof UpdateError ? error.message : 'UNEXPECTED_UPDATE_ERROR';
      console.error(JSON.stringify({ status: 'failed', code }));
      // A thrown error marks the invocation as failed in Cloudflare observability.
      throw new Error(code);
    }
  },
};
