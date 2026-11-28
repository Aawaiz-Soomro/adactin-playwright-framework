import { test, expect } from '../../fixtures/testSetup.js';
import loginData from '../../testdata/loginData.json';
import searchData from '../../testdata/searchData.json';
import bookingData from '../../testdata/bookingData.json';
import LoginPage from '../../pages/LoginPage.js';
import SearchHotelPage from '../../pages/SearchHotelPage.js';
import SelectHotelPage from '../../pages/SelectHotelPage.js';
import BookHotelPage from '../../pages/BookHotelPage.js';

test.describe('Book Hotel', () => {

  test('TC10 - Book Now with empty form shows validation errors', async ({ page }) => {
    const user = loginData.validUsers[0];
    await new LoginPage(page).login(user.username, user.password);
    await new SearchHotelPage(page).searchHotel(searchData.validSearch);
    const selectPage = new SelectHotelPage(page);
    await selectPage.selectFirstHotel();
    await selectPage.clickContinue();

    const bookPage = new BookHotelPage(page);
    await bookPage.clickBookNow();
    const errors = bookingData.emptyFormErrors;
    await expect(bookPage.firstNameError).toHaveText(errors.firstName);
    await expect(bookPage.lastNameError).toHaveText(errors.lastName);
    await expect(bookPage.addressError).toHaveText(errors.address);
  });
});
