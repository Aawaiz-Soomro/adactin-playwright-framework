import { waitForPageLoad } from '../utilities/waits.js';
import { log } from '../utilities/logger.js';

// BasePage = common methods that every page can use (navigation, logout, alerts, waits)
class BasePage {
  constructor(page) {
    this.page = page;
    this.logoutLink = page.locator('a[href="Logout.php"]');
    this.changePasswordLink = page.locator('a[href="ChangePassword.php"]');
  }

  async navigate(url) {
    log(`Navigate to ${url}`);
    await this.page.goto(url, { waitUntil: 'domcontentloaded' });
  }

  async logout() {
    log('Logout');
    await this.logoutLink.first().click();
    await waitForPageLoad(this.page);
  }

  async goToChangePassword() {
    log('Open Change Password page');
    await this.changePasswordLink.first().click();
    await waitForPageLoad(this.page);
  }

  // Handle JavaScript alert / confirm popups: accept the next one that appears
  acceptNextAlert() {
    this.page.once('dialog', async (dialog) => {
      log(`Alert says: ${dialog.message()}`);
      await dialog.accept();
    });
  }
}
export default BasePage;
