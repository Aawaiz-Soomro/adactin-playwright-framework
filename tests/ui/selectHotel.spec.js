import { test, expect } from '../../fixtures/testSetup.js';
import loginData from '../../testdata/loginData.json';
import searchData from '../../testdata/searchData.json';
import bookingData from '../../testdata/bookingData.json';
import LoginPage from '../../pages/LoginPage.js';
import SearchHotelPage from '../../pages/SearchHotelPage.js';
import SelectHotelPage from '../../pages/SelectHotelPage.js';

test.describe('Select Hotel', () => {

  // Hook: login + search before every test, so each test starts on the Select Hotel page
  test.beforeEach(async ({ page }) => {
    const user = loginData.validUsers[0];
    await new LoginPage(page).login(user.username, user.password);
    await new SearchHotelPage(page).searchHotel(searchData.validSearch);
  });

  test('TC08 - Continue without selecting a hotel shows error', async ({ page }) => {
    const selectPage = new SelectHotelPage(page);
    await selectPage.clickContinue();
    await expect(selectPage.selectError).toHaveText(bookingData.selectHotelError);
  });

  test('TC09 - Select a hotel and continue to Book Hotel page', async ({ page }) => {
    const selectPage = new SelectHotelPage(page);
    await selectPage.selectFirstHotel();
    await selectPage.clickContinue();
    await expect(page).toHaveURL(/BookHotel/);
    await expect(page.locator('.login_title', { hasText: bookingData.bookTitle })).toBeVisible();
  });
});
