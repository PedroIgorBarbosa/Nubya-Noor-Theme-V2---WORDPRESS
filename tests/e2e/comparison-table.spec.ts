import { test, expect } from '@playwright/test';

test("comparison table exposes keyboard-scrollable region and column headers", async ({ page, request, browserName }, testInfo) => {
  await page.setViewportSize({ width: 375, height: 812 });
  await page.goto('/nn-fixture-comparison/');
  const region = page.locator('figure.nn-comparison-table');
  await expect(region).toHaveAttribute('tabindex', '0');
  await expect(region).toHaveAttribute('role', 'region');
  await expect(region.locator('th[scope="col"]')).toHaveCount(3);
  await region.focus();
  await expect(region).toBeFocused();
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(376);
});
