import { test, expect } from '@playwright/test';

test("article metadata and native content", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/nn-fixture-guide/');
  await expect(page.locator('main h1')).toContainText('how to choose a moisturizer');
  await expect(page.getByText('Selection criteria', { exact: true })).toBeVisible();
  await expect(page.locator('main .wp-block-post-date').first()).toBeVisible();
  const related = await page.locator('.nn-related-query .wp-block-post-title a').evaluateAll(nodes => nodes.map(n => (n as HTMLAnchorElement).pathname));
  expect(related).not.toContain('/nn-fixture-guide/');
  expect(related.length).toBeLessThanOrEqual(3);
});
