import { test, expect } from '../../fixtures/testSetup.js';
import loginData from '../../testdata/loginData.json';
import LoginPage from '../../pages/LoginPage.js';
import { attachStepScreenshot } from '../../utilities/screenshot.js';

test.describe('Login', () => {

  // TC01: valid login (data-driven: runs once for every user in validUsers)
  loginData.validUsers.forEach((data) => {
    test(`TC01 - Login with valid user ${data.username}`, async ({ page }) => {
      const loginPage = new LoginPage(page);
      await loginPage.login(data.username, data.password);
      await test.step('Verify Welcome Message', async () => {
        await expect(loginPage.message.first()).toHaveText(data.ExpectedMsg);
        await attachStepScreenshot(page, 'Welcome message shown');
      });
    });
  });

  // TC02, TC03: invalid logins (data-driven: wrong password, wrong username)
  loginData.invalidUsers.forEach((data, i) => {
    test(`TC0${i + 2} - Login fails with ${data.case}`, async ({ page }) => {
      const loginPage = new LoginPage(page);
      await loginPage.login(data.username, data.password);
      await test.step('Verify error message', async () => {
        await expect(loginPage.errorMessage).toContainText(data.ExpectedError);
      });
    });
  });

  // TC04: empty username
  test('TC04 - Login with empty username shows validation', async ({ page }) => {
    const loginPage = new LoginPage(page);
    const data = loginData.emptyUsername;
    await loginPage.login(data.username, data.password);
    await test.step('Verify "Enter Username" message', async () => {
      await expect(loginPage.usernameError).toHaveText(data.ExpectedError);
    });
  });
});
