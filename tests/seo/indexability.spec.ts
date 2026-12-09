import { test, expect } from '@playwright/test';

test("isolated QA content is explicitly non-indexable", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/nn-fixture-guide/');
  await expect(page.locator('head meta[name="robots"]')).toHaveAttribute('content', /noindex/);
  // Production indexability and robots/canonical policy require staging review.
});
