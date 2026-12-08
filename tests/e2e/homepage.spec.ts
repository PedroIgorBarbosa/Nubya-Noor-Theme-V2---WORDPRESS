import { test, expect } from '@playwright/test';

test("homepage displays unique real articles and one main heading", async ({ page, request, browserName }, testInfo) => {
  const response = await page.goto('/');
  expect(response?.status()).toBe(200);
  await expect(page.locator('main')).toHaveCount(1);
  await expect(page.locator('main h1')).toHaveCount(1);
  const links = await page.locator('.nn-editorial-grid .wp-block-post-title a').evaluateAll(nodes => nodes.map(n => (n as HTMLAnchorElement).href));
  expect(links.length).toBeGreaterThan(1);
  expect(new Set(links).size).toBe(links.length);
  await page.locator('.nn-editorial-grid .wp-block-post-title a').first().click();
  await expect(page.locator('main h1')).toHaveCount(1);
});
