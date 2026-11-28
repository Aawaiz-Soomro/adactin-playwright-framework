import { test } from '../fixtures/testSetup.js';
import BasePage from './BasePage.js';
import { attachStepScreenshot } from '../utilities/screenshot.js';

class BookHotelPage extends BasePage {
  constructor(page) {
    super(page);
    this.title = page.locator('.login_title');
    this.bookNowButton = page.locator('#book_now');
    this.firstNameError = page.locator('#first_name_span');
    this.lastNameError = page.locator('#last_name_span');
    this.addressError = page.locator('#address_span');
  }

  async clickBookNow() {
    await test.step('Click Book Now', async () => {
      await this.bookNowButton.click();
      await attachStepScreenshot(this.page, 'After Book Now click');
    });
  }
}
export default BookHotelPage;
