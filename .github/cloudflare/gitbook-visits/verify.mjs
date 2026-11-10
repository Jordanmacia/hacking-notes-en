import { readFile } from 'node:fs/promises';
import { runUpdate, UpdateError } from './worker.mjs';
import { createApiClient } from './local-fetch.mjs';

// This configuration is JSON without comments, so no additional parser is needed.
const { vars } = JSON.parse(await readFile(new URL('./wrangler.jsonc', import.meta.url), 'utf8'));
const client = createApiClient();
try {
  if (!/^github_pat_[A-Za-z0-9_]{20,}$/.test(process.env.GITHUB_TOKEN || '')) {
    throw new UpdateError('INVALID_GITHUB_TOKEN_FORMAT');
  }
  if (!/^[\x21-\x7e]+$/.test(process.env.GITBOOK_TOKEN || '')) {
    throw new UpdateError('INVALID_GITBOOK_TOKEN_FORMAT');
  }
  const result = await runUpdate({ ...vars, ...process.env }, {
    publish: process.argv.includes('--publish'),
    fetcher: client.fetcher,
  });
  console.log(JSON.stringify(result));
} catch (error) {
  console.error(JSON.stringify({
    status: 'failed',
    code: error instanceof UpdateError ? error.message : 'UNEXPECTED_UPDATE_ERROR',
    diagnostic: client.diagnostic(),
    node: process.versions.node,
  }));
  process.exitCode = 1;
} finally {
  await client.close();
}
