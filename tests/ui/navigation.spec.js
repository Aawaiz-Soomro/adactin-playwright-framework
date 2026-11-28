import { test, expect } from '../../fixtures/testSetup.js';
import loginData from '../../testdata/loginData.json';
import bookingData from '../../testdata/bookingData.json';
import LoginPage from '../../pages/LoginPage.js';
import ChangePasswordPage from '../../pages/ChangePasswordPage.js';
import { attachStepScreenshot } from '../../utilities/screenshot.js';

test.describe('Navigation and Logout', () => {

  test.beforeEach(async ({ page }) => {
    const user = loginData.validUsers[0];
    await new LoginPage(page).login(user.username, user.password);
  });

  test('TC11 - Open Change Password page from menu', async ({ page }) => {
    const changePasswordPage = new ChangePasswordPage(page);
    await changePasswordPage.goToChangePassword();
    await expect(page).toHaveURL(/ChangePassword/);
    await expect(changePasswordPage.title.first()).toContainText(bookingData.changePasswordTitle);
    await attachStepScreenshot(page, 'Change Password page');
  });

  test('TC12 - Logout from the application', async ({ page }) => {
    const changePasswordPage = new ChangePasswordPage(page);
    await changePasswordPage.logout();
    await expect(page).toHaveURL(/Logout/);
    await expect(page.locator('body')).toContainText(bookingData.logoutMessage);
    await attachStepScreenshot(page, 'Logged out');
  });
});
