import { test, expect } from '@playwright/test';

test("long headlines and legacy table survive mobile layout", async ({ page, request, browserName }, testInfo) => {
  await page.setViewportSize({ width: 320, height: 850 });
  await page.goto('/nn-fixture-long/');
  await expect(page.locator('main h1')).toContainText('without hiding any information');
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(321);
  await page.goto('/nn-fixture-legacy/');
  await expect(page.locator('main table')).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(321);
});
