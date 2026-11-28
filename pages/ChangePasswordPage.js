import BasePage from './BasePage.js';

class ChangePasswordPage extends BasePage {
  constructor(page) {
    super(page);
    this.title = page.locator('.login_title');
    this.currentPassword = page.locator('#current_pass');
  }
}
export default ChangePasswordPage;
