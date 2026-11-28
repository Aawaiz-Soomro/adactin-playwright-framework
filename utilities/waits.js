// Common wait utilities (explicit waits).
// Playwright also auto-waits (implicit wait) before every click/fill.

export async function waitForPageLoad(page) {
  await page.waitForLoadState('domcontentloaded');
}

export async function waitForVisible(locator, timeout = 15000) {
  await locator.waitFor({ state: 'visible', timeout });
}

export async function waitForUrl(page, urlPart, timeout = 30000) {
  await page.waitForURL(`**/${urlPart}`, { timeout });
}
