import { test, expect } from '@playwright/test';

test("reading content reflows at 320 CSS pixels", async ({ page, request, browserName }, testInfo) => {
  await page.setViewportSize({ width: 320, height: 800 });
  await page.goto('/nn-fixture-long/');
  await expect(page.locator('main h1')).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(321);
});
