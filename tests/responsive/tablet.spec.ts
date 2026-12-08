import { test, expect } from '@playwright/test';

test("tablet layouts do not overflow", async ({ page, request, browserName }, testInfo) => {
  for (const width of [768,1024]) {
    await page.setViewportSize({ width, height: 900 });
    for (const path of ['/', '/nn-fixture-guide/', '/nn-fixture-comparison/']) {
      await page.goto(path);
      await expect(page.locator('main')).toBeVisible();
      expect(await page.evaluate(() => document.documentElement.scrollWidth), path + ' at ' + width).toBeLessThanOrEqual(width + 1);
    }
  }
});
