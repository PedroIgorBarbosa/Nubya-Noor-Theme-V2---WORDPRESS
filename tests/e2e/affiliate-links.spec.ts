import { test, expect } from '@playwright/test';

test("explicit commercial link keeps existing relation tokens", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/nn-fixture-comparison/');
  const link = page.locator('a[href="https://example.test/qa-a"]');
  await expect(link).toBeVisible();
  const rel = (await link.getAttribute('rel') || '').split(/\s+/);
  expect(rel).toEqual(expect.arrayContaining(['sponsored', 'nofollow', 'noopener']));
});
