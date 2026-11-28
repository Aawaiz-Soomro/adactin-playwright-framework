import { test } from '../fixtures/testSetup.js';
import BasePage from './BasePage.js';
import { attachStepScreenshot } from '../utilities/screenshot.js';

class LoginPage extends BasePage {
  constructor(page) {
    super(page);
    this.username = page.locator('#username');
    this.password = page.locator('#password');
    this.loginButton = page.locator('#login');
    this.message = page.locator('.welcome_menu');
    this.errorMessage = page.locator('.auth_error');
    this.usernameError = page.locator('#username_span');
  }

  async login(username, password) {
    await test.step('Enter username', async () => {
      await this.username.fill(username);
      await attachStepScreenshot(this.page, 'After username');
    });
    await test.step('Enter password', async () => {
      await this.password.fill(password);
      await attachStepScreenshot(this.page, 'After password');
    });
    await test.step('Click Login', async () => {
      await this.loginButton.click();
      await attachStepScreenshot(this.page, 'After login click');
    });
  }
}
export default LoginPage;
