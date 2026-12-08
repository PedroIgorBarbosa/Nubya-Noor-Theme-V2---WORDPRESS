import { test, expect } from '@playwright/test';

test("search usable without pointer", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/');
  const input = page.locator('header input[type="search"]').first();
  await input.focus();
  await expect(input).toBeFocused();
  await page.keyboard.type('moisturizer');
  await page.keyboard.press('Enter');
  await expect(page.locator('main')).toContainText('how to choose a moisturizer');
});
