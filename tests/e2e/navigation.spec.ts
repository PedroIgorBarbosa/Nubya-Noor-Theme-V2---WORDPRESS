import { test, expect } from '@playwright/test';

test("mobile navigation opens and closes with Escape", async ({ page, request, browserName }, testInfo) => {
  await page.setViewportSize({ width: 375, height: 812 });
  await page.goto('/');
  const open = page.locator('header .wp-block-navigation__responsive-container-open').first();
  await expect(open).toBeVisible();
  await open.click();
  const overlay = page.locator('header .wp-block-navigation__responsive-container.is-menu-open');
  await expect(overlay).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(overlay).toHaveCount(0);
});
