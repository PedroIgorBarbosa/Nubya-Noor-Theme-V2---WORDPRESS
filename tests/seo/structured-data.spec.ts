import { test, expect } from '@playwright/test';

test("any JSON-LD emitted by installed integrations is valid JSON", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/nn-fixture-guide/');
  const scripts = await page.locator('script[type="application/ld+json"]').allTextContents();
  for (const value of scripts) expect(() => JSON.parse(value)).not.toThrow();
  await testInfo.attach('schema-ownership', {body: JSON.stringify({count:scripts.length, productionReviewRequired:true}), contentType:'application/json'});
  // The theme does not duplicate plugin-owned JSON-LD.
});
