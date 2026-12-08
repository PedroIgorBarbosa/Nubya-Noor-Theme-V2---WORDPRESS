import { test, expect } from '@playwright/test';

test("unconfigured subscription provider creates no fake submission", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/');
  await expect(page.locator('form input[type="email"], form[action*="newsletter"]')).toHaveCount(0);
  await expect(page.locator('script[src*="adsbygoogle"]')).toHaveCount(0);
});
