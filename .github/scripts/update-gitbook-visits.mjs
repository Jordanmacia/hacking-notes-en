import { readFile, writeFile } from 'node:fs/promises';

const token = process.env.GITBOOK_TOKEN;
const organizationId = process.env.GITBOOK_ORG_ID || 'Lg1G4cDxiXSno2qwVbCx';
const siteId = process.env.GITBOOK_SITE_ID || 'site_VMULo';
const readmePath = process.env.GITBOOK_HOME_PATH || 'README.md';

const startMarker = '<!-- gitbook-visits:start -->';
const endMarker = '<!-- gitbook-visits:end -->';

if (!token) {
  throw new Error('Missing GITBOOK_TOKEN environment variable.');
}

const endpoint = `https://api.gitbook.com/v1/orgs/${organizationId}/sites/${siteId}/insights/events/aggregate`;
const siteEndpoint = `https://api.gitbook.com/v1/orgs/${organizationId}/sites/${siteId}`;
const sitesEndpoint = `https://api.gitbook.com/v1/orgs/${organizationId}/sites`;
const analyticsFrom = '2026-07-01T00:00:00Z';
const payload = {
  range: {
    from: analyticsFrom,
    to: new Date().toISOString(),
  },
  select: [{ column: 'visitorsCount' }, { column: 'eventsCount' }],
  where: [{ column: 'eventType', values: ['page_view'] }],
};

function collectNumbers(value, keyHint = '') {
  if (typeof value === 'number' && Number.isFinite(value)) {
    return [{ key: keyHint, value }];
  }

  if (Array.isArray(value)) {
    return value.flatMap((item, index) => collectNumbers(item, `${keyHint}.${index}`));
  }

  if (value && typeof value === 'object') {
    return Object.entries(value).flatMap(([key, item]) => collectNumbers(item, key));
  }

  return [];
}

function pickColumnMetric(data, preferredNames) {
  if (!Array.isArray(data?.columns)) {
    return null;
  }

  const column = data.columns.find((item) =>
    preferredNames.some((name) => item?.column?.toLowerCase() === name.toLowerCase()),
  );

  if (!column || !Array.isArray(column.values)) {
    return null;
  }

  const numbers = column.values.filter((value) => typeof value === 'number' && Number.isFinite(value));
  return numbers.length ? numbers.reduce((total, value) => total + value, 0) : null;
}

function pickMetric(data, preferredNames) {
  const columnValue = pickColumnMetric(data, preferredNames);
  if (columnValue !== null) {
    return columnValue;
  }

  const numbers = collectNumbers(data);
  for (const name of preferredNames) {
    const found = numbers.find((item) => item.key.toLowerCase().includes(name.toLowerCase()));
    if (found) {
      return found.value;
    }
  }

  return numbers.length ? Math.max(...numbers.map((item) => item.value)) : null;
}

async function requestJson(url, options = {}) {
  const response = await fetch(url, {
    ...options,
    headers: {
      Authorization: `Bearer ${token}`,
      ...(options.headers || {}),
    },
  });

  const body = await response.text();
  let data;
  try {
    data = body ? JSON.parse(body) : {};
  } catch {
    data = { raw: body };
  }

  return { response, body, data };
}

function summarizeSite(site) {
  const id = site?.id || site?.siteId || site?.objectID || 'unknown-id';
  const title = site?.title || site?.name || site?.hostname || site?.defaultDomain || 'untitled';
  return `${id} (${title})`;
}

async function assertSiteExists() {
  const { response, body } = await requestJson(siteEndpoint);
  if (response.ok) {
    return;
  }

  if (response.status !== 404) {
    throw new Error(
      `Unable to validate GitBook site ${siteId} in org ${organizationId}: ${response.status} ${response.statusText} ${body}`,
    );
  }

  const sitesResult = await requestJson(sitesEndpoint);
  let visibleSites = 'Unable to list visible sites.';
  if (sitesResult.response.ok) {
    const sites = Array.isArray(sitesResult.data?.items)
      ? sitesResult.data.items
      : Array.isArray(sitesResult.data)
        ? sitesResult.data
        : [];
    visibleSites = sites.length ? sites.map(summarizeSite).join(', ') : 'No sites visible to this token.';
  }

  throw new Error(
    `GitBook site not found: site=${siteId}, org=${organizationId}. Check GITBOOK_SITE_ID, GITBOOK_ORG_ID, and token access. Visible sites: ${visibleSites}`,
  );
}

async function fetchAnalytics() {
  await assertSiteExists();

  const { response, body, data } = await requestJson(endpoint, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    throw new Error(
      `Unable to fetch GitBook analytics for site=${siteId}, org=${organizationId}: ${response.status} ${response.statusText} ${body}`,
    );
  }

  const visitors = pickMetric(data, ['visitorsCount', 'visitors', 'users']);
  const views = pickMetric(data, ['eventsCount', 'views', 'pageviews', 'events']);

  if (visitors === null && views === null) {
    throw new Error(`Unable to find numeric GitBook analytics metrics: ${JSON.stringify(data)}`);
  }

  return { visitors, views };
}

function formatNumber(value) {
  if (value === null || value === undefined) {
    return 'N/A';
  }

  return new Intl.NumberFormat('en-US').format(Math.round(value));
}

function formatDate(date) {
  return new Intl.DateTimeFormat('en-US', {
    timeZone: 'Europe/Madrid',
    month: 'long',
    day: 'numeric',
    year: 'numeric',
  }).format(date);
}

function buildBlock({ visitors, views }) {
  const updatedAt = formatDate(new Date());

  return `${startMarker}
<p align="center"><i class="fa-chart-line" style="color:$primary;">:chart-line:</i> <sub>Statistics: <strong>${formatNumber(visitors)}</strong> visitors · <strong>${formatNumber(views)}</strong> views · Updated ${updatedAt}</sub></p>
${endMarker}`;
}

function removeStrayAnalytics(content) {
  const strayAnalyticsPattern =
    /\n*<p align="center">(?:(?!<\/p>).)*(?:Statistics|Last 30 days|30 derniers jours)(?:(?!<\/p>).)*(?:visitors|visiteurs)(?:(?!<\/p>).)*(?:views|vues)(?:(?!<\/p>).)*<\/p>\n*/gis;
  const start = content.indexOf(startMarker);
  const end = content.indexOf(endMarker);

  if (start === -1 || end === -1 || end < start) {
    return content.replace(strayAnalyticsPattern, '\n');
  }

  const before = content.slice(0, start).replace(strayAnalyticsPattern, '\n');
  const block = content.slice(start, end + endMarker.length);
  const after = content.slice(end + endMarker.length).replace(strayAnalyticsPattern, '\n');

  return `${before}${block}${after}`;
}

function replaceBlock(content, block) {
  const start = content.indexOf(startMarker);
  const end = content.indexOf(endMarker);

  if (start === -1 || end === -1 || end < start) {
    const strayAnalyticsPattern =
      /\n*<p align="center">(?:(?!<\/p>).)*(?:Statistics|Last 30 days|30 derniers jours)(?:(?!<\/p>).)*(?:visitors|visiteurs)(?:(?!<\/p>).)*(?:views|vues)(?:(?!<\/p>).)*<\/p>\n*/is;

    if (strayAnalyticsPattern.test(content)) {
      return content.replace(strayAnalyticsPattern, `\n${block}\n`);
    }

    return `${content.trimEnd()}\n\n${block}\n`;
  }

  content = removeStrayAnalytics(content);

  const nextStart = content.indexOf(startMarker);
  const nextEnd = content.indexOf(endMarker);

  return `${content.slice(0, nextStart)}${block}${content.slice(nextEnd + endMarker.length)}`;
}

const analytics = await fetchAnalytics();
const readme = await readFile(readmePath, 'utf8');
const nextReadme = replaceBlock(readme, buildBlock(analytics));

if (nextReadme !== readme) {
  await writeFile(readmePath, nextReadme, 'utf8');
  console.log(`Updated ${readmePath} with GitBook visits.`);
} else {
  console.log(`${readmePath} already up to date.`);
}
