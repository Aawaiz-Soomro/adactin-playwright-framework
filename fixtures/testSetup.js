import { test as base } from '@playwright/test';
import BasePage from '../pages/BasePage.js';
import { attachScreenshotAfterEach } from '../utilities/screenshot.js';
import { log } from '../utilities/logger.js';

const APP_URL = 'https://adactinhotelapp.com/';

// Hooks for every UI test (auto fixture = runs for every test without being asked for)
export const test = base.extend({
  pageSetup: [
    async ({ page }, use, testInfo) => {
      // BEFORE each test: open the application URL
      log(`START: ${testInfo.title}`);
      const basePage = new BasePage(page);
      await basePage.navigate(APP_URL);

      await use();   // <-- the test itself runs here

      // AFTER each test: final screenshot, plus a failure screenshot if the test failed
      await attachScreenshotAfterEach(page, testInfo);
      log(`END: ${testInfo.title} -> ${testInfo.status}`);
    },
    { auto: true },
  ],
});

export { expect } from '@playwright/test';
