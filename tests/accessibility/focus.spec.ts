import { test, expect } from '@playwright/test';

test("keyboard navigation reaches visible focus", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/');
  await page.keyboard.press('Tab');
  const focus = page.locator(':focus');
  await expect(focus).toBeVisible();
  const style = await focus.evaluate(el => ({ outline: getComputedStyle(el).outlineStyle, shadow: getComputedStyle(el).boxShadow }));
  expect(style.outline !== 'none' || style.shadow !== 'none').toBeTruthy();
});
