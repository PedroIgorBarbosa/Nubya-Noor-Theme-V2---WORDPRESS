import { test, expect } from '@playwright/test';

test("homepage post links resolve through HTTP", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/');
  const links = await page.locator('.nn-editorial-grid .wp-block-post-title a').evaluateAll(nodes => nodes.map(n => (n as HTMLAnchorElement).href));
  expect(links.length).toBeGreaterThan(0);
  for (const link of links) expect((await request.get(link)).status()).toBe(200);
  expect((await request.get('/nn-qa-not-found-9123/')).status()).toBe(404);
});
