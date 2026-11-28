import { test } from '../fixtures/testSetup.js';
import BasePage from './BasePage.js';
import { attachStepScreenshot } from '../utilities/screenshot.js';

class SelectHotelPage extends BasePage {
  constructor(page) {
    super(page);
    this.title = page.locator('.login_title');
    this.firstHotelRadio = page.locator('#radiobutton_1');
    this.continueButton = page.locator('#continue');
    this.selectError = page.locator('#radiobutton_span');
  }

  async selectFirstHotel() {
    await test.step('Select first hotel', async () => {
      await this.firstHotelRadio.check();
      await attachStepScreenshot(this.page, 'Hotel selected');
    });
  }

  async clickContinue() {
    await test.step('Click Continue', async () => {
      await this.continueButton.click();
      await attachStepScreenshot(this.page, 'After Continue click');
    });
  }
}
export default SelectHotelPage;
