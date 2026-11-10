// Local installer only. The deployed Worker uses Cloudflare's native fetch.
import { lookup as systemLookup, Resolver } from 'node:dns';
import { Agent, fetch } from 'undici';

const resolver = new Resolver({ timeout: 2000, tries: 2 });
resolver.setServers(['1.1.1.1', '1.0.0.1']);
const API_HOSTS = new Set(['api.github.com', 'api.gitbook.com']);

export function createApiLookup(resolve4 = resolver.resolve4.bind(resolver), fallback = systemLookup) {
  return (hostname, options, callback) => {
    if (!API_HOSTS.has(hostname)) return fallback(hostname, options, callback);
    resolve4(hostname, (error, addresses) => {
      if (error) return callback(error);
      if (!addresses?.length) {
        const error = new Error('No API address available');
        error.code = 'ENOTFOUND';
        return callback(error);
      }
      if (options?.all) return callback(null, addresses.map((address) => ({ address, family: 4 })));
      callback(null, addresses[0], 4);
    });
  };
}

export function createApiClient() {
  const dispatcher = new Agent({ connect: { lookup: createApiLookup() } });
  let diagnostic = 'UNAVAILABLE';
  const codes = new Set(['ENOTFOUND', 'EAI_AGAIN', 'ECONNRESET', 'ECONNREFUSED',
    'ETIMEDOUT', 'UND_ERR_CONNECT_TIMEOUT', 'UND_ERR_SOCKET', 'UND_ERR_HEADERS_TIMEOUT',
    'CERT_HAS_EXPIRED', 'UNABLE_TO_VERIFY_LEAF_SIGNATURE', 'ERR_TLS_CERT_ALTNAME_INVALID',
    'SELF_SIGNED_CERT_IN_CHAIN', 'ERR_INVALID_CHAR']);
  return {
    fetcher: async (url, options) => {
      try { return await fetch(url, { ...options, dispatcher }); }
      catch (error) {
        // Classify locally; never print a message that may include a header value.
        const code = error.cause?.code || error.code;
        if (codes.has(code)) diagnostic = code;
        else if (/toWellFormed|isWellFormed/.test(error.message)) diagnostic = 'NODE_VERSION_UNSUPPORTED';
        else if (/ByteString|invalid character|invalid header/i.test(error.message)) diagnostic = 'INVALID_HEADER_CHARACTERS';
        else if (error.name === 'TimeoutError') diagnostic = 'TIMEOUT';
        else diagnostic = 'FETCH_ERROR';
        throw error;
      }
    },
    diagnostic: () => diagnostic,
    close: () => dispatcher.close(),
  };
}
