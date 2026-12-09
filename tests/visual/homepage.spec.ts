import { test, expect } from '@playwright/test';

test("homepage visual evidence at desktop and mobile", async ({ page, request, browserName }, testInfo) => {
  for (const width of [375,1440]) {
    await page.setViewportSize({width,height:900});
    await page.goto("/");
    await page.evaluate(() => document.fonts.ready);
    await expect(page.locator('main')).toBeVisible();
    await testInfo.attach('homepage-'+width, {body:await page.screenshot({fullPage:true,animations:'disabled'}),contentType:'image/png'});
  }
  // Screenshots are review evidence, not approved visual-regression baselines.
});
