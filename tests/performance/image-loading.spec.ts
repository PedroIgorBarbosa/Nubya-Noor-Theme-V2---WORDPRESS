import { test, expect } from '@playwright/test';

test("featured image contains dimensions and responsive sources", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/nn-fixture-guide/');
  const image = page.locator('main .wp-block-post-featured-image img').first();
  await expect(image).toBeVisible();
  await expect(image).toHaveAttribute('width', /\d+/);
  await expect(image).toHaveAttribute('height', /\d+/);
  await expect(image).toHaveAttribute('srcset', /\d+w/);
  expect(await image.getAttribute('loading')).not.toBe('lazy');
});
