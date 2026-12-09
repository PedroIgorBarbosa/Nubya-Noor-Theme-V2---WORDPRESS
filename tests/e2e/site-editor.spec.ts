import { test, expect } from '@playwright/test';

test("native Site Editor route authenticates in local fixture", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/wp-login.php');
  await page.locator('#user_login').fill('admin');
  await page.locator('#user_pass').fill('password');
  await page.locator('#wp-submit').click();
  await page.waitForURL(/\/wp-admin\//);
  const response = await page.goto('/wp-admin/site-editor.php');
  expect(response?.status()).toBe(200);
  await expect(page.locator('body')).toHaveClass(/wp-admin/);
  expect(page.url()).toContain('site-editor.php');
  // Full edit/save/reload and visual parity remain a manual release gate.
});
