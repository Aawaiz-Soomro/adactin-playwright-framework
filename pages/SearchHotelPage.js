import { test } from '../fixtures/testSetup.js';
import BasePage from './BasePage.js';
import { attachStepScreenshot } from '../utilities/screenshot.js';

class SearchHotelPage extends BasePage {
  constructor(page) {
    super(page);
    this.location = page.locator('#location');
    this.roomNos = page.locator('#room_nos');
    this.checkIn = page.locator('#datepick_in');
    this.checkOut = page.locator('#datepick_out');
    this.adults = page.locator('#adult_room');
    this.searchButton = page.locator('#Submit');
    this.locationError = page.locator('#location_span');
    this.checkOutError = page.locator('#checkout_span');
  }

  // data = one object from searchData.json
  async searchHotel(data) {
    await test.step('Fill search form', async () => {
      if (data.location) await this.location.selectOption(data.location);
      await this.roomNos.selectOption(data.rooms);
      await this.checkIn.fill(data.checkIn);
      await this.checkOut.fill(data.checkOut);
      await this.adults.selectOption(data.adults);
      await attachStepScreenshot(this.page, 'Search form filled');
    });
    await test.step('Click Search', async () => {
      await this.searchButton.click();
      await attachStepScreenshot(this.page, 'After Search click');
    });
  }
}
export default SearchHotelPage;
