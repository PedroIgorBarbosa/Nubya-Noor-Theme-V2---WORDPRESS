import { test, expect } from '@playwright/test';

test("category archives include real filtered posts", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/category/nn-fixture-beauty/');
  await expect(page.locator('main h1')).toBeVisible();
  await expect(page.locator('main .wp-block-post-title a').first()).toBeVisible();
  await expect(page.locator('main')).not.toContainText('QA fixture: legacy HTML content');
});
