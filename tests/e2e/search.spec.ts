import { test, expect } from '@playwright/test';

test("native search and genuine empty state", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/');
  const search = page.locator('header input[type="search"]').first();
  await search.fill('moisturizer');
  await search.press('Enter');
  await expect(page.locator('main')).toContainText('how to choose a moisturizer');
  await page.goto('/?s=nn-no-result-963791');
  await expect(page.locator('main .wp-block-post-title a')).toHaveCount(0);
  await expect(page.locator('main')).toContainText(/no (results|articles|posts|matching)/i);
});
