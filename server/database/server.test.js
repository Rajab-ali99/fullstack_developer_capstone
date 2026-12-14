const { test } = require('node:test');
const assert = require('node:assert/strict');
const { app } = require('./server');
const http = require('node:http');

async function withServer(run) {
  const server = http.createServer(app);
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const address = server.address();
  try { await run(`http://127.0.0.1:${address.port}`); }
  finally { await new Promise((resolve, reject) => server.close(error => error ? reject(error) : resolve())); }
}

test('health endpoint responds', async () => {
  await withServer(async base => {
    const response = await fetch(`${base}/health`);
    assert.equal(response.status, 200);
    assert.equal((await response.json()).status, 'ok');
  });
});

test('dealer list and Kansas filter respond', async () => {
  await withServer(async base => {
    const all = await (await fetch(`${base}/fetchDealers`)).json();
    const kansas = await (await fetch(`${base}/fetchDealers/Kansas`)).json();
    assert.equal(all.length, 4);
    assert.equal(kansas.length, 2);
    assert.ok(kansas.every(dealer => dealer.state === 'Kansas'));
  });
});

test('review endpoint returns seeded reviews', async () => {
  await withServer(async base => {
    const reviews = await (await fetch(`${base}/fetchReviews/dealer/1`)).json();
    assert.equal(reviews.length, 2);
  });
});
