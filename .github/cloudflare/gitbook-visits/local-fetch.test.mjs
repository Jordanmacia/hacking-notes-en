import test from 'node:test';
import assert from 'node:assert/strict';
import { createApiLookup } from './local-fetch.mjs';

test('local API resolution bypasses failing system DNS', async () => {
  const lookup = createApiLookup(
    (hostname, callback) => {
      assert.equal(hostname, 'api.github.com');
      callback(null, ['192.0.2.1', '192.0.2.2']);
    },
    () => assert.fail('API should not use system DNS'),
  );
  const result = await new Promise((resolve, reject) => lookup('api.github.com', { all: true },
    (error, addresses) => error ? reject(error) : resolve(addresses)));
  assert.deepEqual(result, [{ address: '192.0.2.1', family: 4 }, { address: '192.0.2.2', family: 4 }]);
});

test('other domains keep system DNS', () => {
  const lookup = createApiLookup(
    () => assert.fail('Other hosts must not use the API resolver'),
    (host, options, callback) => {
      assert.equal(host, 'api.cloudflare.com');
      callback(null, '192.0.2.3', 4);
    },
  );
  lookup('api.cloudflare.com', {}, (error, address, family) => {
    assert.equal(error, null);
    assert.equal(address, '192.0.2.3');
    assert.equal(family, 4);
  });
});

test('resolver errors and empty answers fail closed', () => {
  const failure = new Error('DNS failure');
  const lookup = createApiLookup((_host, callback) => callback(failure));
  lookup('api.gitbook.com', {}, (error) => assert.equal(error, failure));
  const empty = createApiLookup((_host, callback) => callback(null, []));
  empty('api.github.com', {}, (error) => assert.equal(error.code, 'ENOTFOUND'));
});
