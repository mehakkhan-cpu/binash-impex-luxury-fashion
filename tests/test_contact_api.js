const assert = require('node:assert/strict');
const test = require('node:test');
const handler = require('../api/contact.js');

function createResponse() {
  return {
    headers: {},
    statusCode: null,
    body: null,
    setHeader(name, value) {
      this.headers[name] = value;
    },
    status(code) {
      this.statusCode = code;
      return this;
    },
    json(body) {
      this.body = body;
      return this;
    }
  };
}

test('forwards contact data to Web3Forms with the server-side access key', async () => {
  const previousKey = process.env.WEB3FORMS_ACCESS_KEY;
  const previousFetch = global.fetch;
  process.env.WEB3FORMS_ACCESS_KEY = 'configured-key';
  let request;
  global.fetch = async (url, options) => {
    request = { url, options };
    return {
      status: 200,
      text: async () => JSON.stringify({ success: true })
    };
  };

  try {
    const response = createResponse();
    await handler({
      method: 'POST',
      body: { name: 'A Client', access_key: 'untrusted-client-key' }
    }, response);

    assert.equal(response.statusCode, 200);
    assert.deepEqual(response.body, { success: true });
    assert.equal(request.url, 'https://api.web3forms.com/submit');
    assert.deepEqual(JSON.parse(request.options.body), {
      name: 'A Client',
      access_key: 'configured-key'
    });
  } finally {
    if (previousKey === undefined) delete process.env.WEB3FORMS_ACCESS_KEY;
    else process.env.WEB3FORMS_ACCESS_KEY = previousKey;
    global.fetch = previousFetch;
  }
});

test('reports missing server configuration without calling Web3Forms', async () => {
  const previousKey = process.env.WEB3FORMS_ACCESS_KEY;
  const previousFetch = global.fetch;
  delete process.env.WEB3FORMS_ACCESS_KEY;
  global.fetch = async () => {
    throw new Error('fetch should not be called');
  };

  try {
    const response = createResponse();
    await handler({ method: 'POST', body: {} }, response);

    assert.equal(response.statusCode, 500);
    assert.match(response.body.message, /not configured/i);
  } finally {
    if (previousKey !== undefined) process.env.WEB3FORMS_ACCESS_KEY = previousKey;
    global.fetch = previousFetch;
  }
});

test('rejects methods other than POST', async () => {
  const response = createResponse();
  await handler({ method: 'GET' }, response);

  assert.equal(response.statusCode, 405);
  assert.equal(response.headers.Allow, 'POST');
});
