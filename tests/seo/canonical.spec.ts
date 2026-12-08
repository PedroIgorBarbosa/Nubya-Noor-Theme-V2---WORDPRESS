import { test, expect } from '@playwright/test';

test("single article canonical is unique and matches its URL", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/nn-fixture-guide/');
  const canonical = page.locator('head link[rel="canonical"]');
  await expect(canonical).toHaveCount(1);
  expect(new URL((await canonical.getAttribute('href'))!).pathname).toBe('/nn-fixture-guide/');
});
