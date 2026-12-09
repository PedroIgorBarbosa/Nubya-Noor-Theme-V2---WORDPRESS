import { test, expect } from '@playwright/test';

test("no long decorative animation in reduced-motion mode", async ({ page, request, browserName }, testInfo) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.goto('/');
  expect(await page.evaluate(() => matchMedia('(prefers-reduced-motion: reduce)').matches)).toBe(true);
  const excessive = await page.locator('main *').evaluateAll(nodes => nodes.filter(n => getComputedStyle(n).animationName !== 'none' && getComputedStyle(n).animationDuration.split(',').some(v => parseFloat(v) > (v.includes('ms') ? 100 : 0.1))).length);
  expect(excessive).toBe(0);
});
