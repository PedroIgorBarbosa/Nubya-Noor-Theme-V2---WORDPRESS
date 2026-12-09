import { test, expect } from '@playwright/test';

test("each public template has semantic main and H1", async ({ page, request, browserName }, testInfo) => {
  for (const path of ['/', '/nn-fixture-guide/', '/nn-qa-about/', '/?s=moisturizer', '/nn-qa-404/']) {
    await page.goto(path);
    await expect(page.locator('main')).toHaveCount(1);
    await expect(page.locator('main h1')).toHaveCount(1);
    await expect(page.locator('header')).not.toHaveCount(0);
  }
});
