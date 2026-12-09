import { test, expect } from '@playwright/test';

test("WordPress document titles and viewport are present", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/nn-fixture-guide/');
  await expect(page).toHaveTitle(/how to choose a moisturizer/i);
  await expect(page.locator('head meta[name="viewport"]')).toHaveCount(1);
  await expect(page.locator('html')).toHaveAttribute('lang', /en/);
});
