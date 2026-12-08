import { test, expect } from '@playwright/test';

test("real archive pagination links do not repeat post URLs", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/category/nn-fixture-beauty/');
  const extract = () => page.locator('main .wp-block-post-title a').evaluateAll(nodes => nodes.map(n => (n as HTMLAnchorElement).href));
  const first = await extract();
  expect(first.length).toBeGreaterThan(0);
  const next = page.locator('main .wp-block-query-pagination-next').first();
  await expect(next).toBeVisible();
  await next.click();
  const second = await extract();
  expect(second.length).toBeGreaterThan(0);
  expect(second.filter(url => first.includes(url))).toEqual([]);
});
