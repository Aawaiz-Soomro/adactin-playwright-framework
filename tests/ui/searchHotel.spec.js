import { test, expect } from '../../fixtures/testSetup.js';
import loginData from '../../testdata/loginData.json';
import searchData from '../../testdata/searchData.json';
import LoginPage from '../../pages/LoginPage.js';
import SearchHotelPage from '../../pages/SearchHotelPage.js';

test.describe('Search Hotel', () => {

  // Hook: login before every test in this file
  test.beforeEach(async ({ page }) => {
    const user = loginData.validUsers[0];
    await new LoginPage(page).login(user.username, user.password);
  });

  test('TC05 - Search hotel with valid data', async ({ page }) => {
    const searchPage = new SearchHotelPage(page);
    await searchPage.searchHotel(searchData.validSearch);
    await expect(page).toHaveURL(/SelectHotel/);
    await expect(page.locator('.login_title')).toContainText(searchData.validSearch.ExpectedTitle);
  });

  test('TC06 - Search without location shows error', async ({ page }) => {
    const searchPage = new SearchHotelPage(page);
    await searchPage.searchHotel(searchData.noLocation);
    await expect(searchPage.locationError).toHaveText(searchData.noLocation.ExpectedError);
  });

  test('TC07 - Check-out date before check-in shows error', async ({ page }) => {
    const searchPage = new SearchHotelPage(page);
    await searchPage.searchHotel(searchData.wrongDates);
    await expect(searchPage.checkOutError).toHaveText(searchData.wrongDates.ExpectedError);
  });
});
