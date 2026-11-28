import { test, expect } from '@playwright/test';
import apiData from '../../testdata/apiData.json';
import userSchema from '../../testdata/userSchema.json';
import { validateSchema, timedRequest } from '../../utilities/apiHelper.js';

const ep = apiData.endpoints;

test.describe('API - Read users (GET)', () => {
  // Every request in this block uses the API base URL
  test.use({ baseURL: apiData.baseURL });

  test('TC13 - GET all users: status, headers, time, schema', async ({ request }) => {
    const { response, time } = await timedRequest(() => request.get(ep.allUsers));
    const body = await response.json();
    console.log(`GET ${ep.allUsers} -> ${response.status()} in ${time} ms`);

    expect(response.status()).toBe(apiData.expected.ok);                    // status code
    expect(response.headers()['content-type']).toContain('application/json'); // header
    expect(time).toBeLessThan(apiData.maxResponseTimeMs);                    // response time
    expect(validateSchema(userSchema, body)).toEqual([]);                    // JSON schema
    expect(body.data.length).toBeGreaterThan(0);                             // body
  });

  test('TC14 - GET user by username', async ({ request }) => {
    const response = await request.get(ep.userByName + apiData.existingUsername);
    const body = await response.json();
    expect(response.status()).toBe(apiData.expected.ok);
    expect(body.data.username).toBe(apiData.existingUsername);
  });

  test('TC15 - GET unknown user returns no data', async ({ request }) => {
    const response = await request.get(ep.userByName + apiData.invalidUsername);
    const body = await response.json();
    expect(response.status()).toBe(apiData.expected.ok);
    expect(body.data).toBeNull();
  });
});

// Serial = these tests run in order and share one logged-in API session (cookies)
test.describe.serial('API - User lifecycle (POST, PATCH, PUT, DELETE)', () => {
  let api;                                   // shared API request context
  const unique = Date.now();
  const user = {
    ...apiData.newUser,
    username: `stuser${unique}`,
    email: `stuser${unique}@example.com`,
  };

  // Hook: create the API context once before all tests
  test.beforeAll(async ({ playwright }) => {
    api = await playwright.request.newContext({ baseURL: apiData.baseURL });
  });

  // Hook: close it after all tests
  test.afterAll(async () => {
    await api.dispose();
  });

  test('TC16 - POST register a new user', async () => {
    const response = await api.post(ep.register, { data: user });
    const body = await response.json();
    expect(response.status()).toBe(apiData.expected.created);
    expect(body.data.username).toBe(user.username);
  });

  test('TC17 - POST login with the new user', async () => {
    const response = await api.post(ep.login, {
      data: { email: user.email, username: user.username, password: user.password },
    });
    expect(response.status()).toBe(apiData.expected.ok);
  });

  test('TC18 - PATCH update account (partial update)', async () => {
    const response = await api.patch(ep.updateAccount, {
      data: { ...apiData.patchData, email: user.email },
    });
    const body = await response.json();
    expect(response.status()).toBe(apiData.expected.ok);
    expect(body.data.fullname).toBe(apiData.patchData.fullname);
  });

  test('TC19 - PUT replace account (full update)', async () => {
    const response = await api.put(ep.replaceAccount, {
      data: { ...apiData.putData, email: user.email, username: user.username },
    });
    const body = await response.json();
    expect(response.status()).toBe(apiData.expected.ok);
    expect(body.data.fullname).toBe(apiData.putData.fullname);
  });

  test('TC20 - DELETE the account', async () => {
    const response = await api.delete(ep.deleteAccount);
    expect(response.status()).toBe(apiData.expected.ok);
  });
});
