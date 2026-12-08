import { test, expect } from '@playwright/test';

test("measure cold mobile request and transfer budget", async ({ page, request, browserName }, testInfo) => {
  await page.setViewportSize({ width: 375, height: 812 });
  await page.goto('/');
  await page.waitForLoadState('load');
  const metrics = await page.evaluate(() => {
    const all = performance.getEntriesByType('resource') as PerformanceResourceTiming[];
    const nav = performance.getEntriesByType('navigation')[0] as PerformanceNavigationTiming;
    const sum = (entries: PerformanceResourceTiming[]) => entries.reduce((n,e) => n + e.encodedBodySize,0);
    const theme = all.filter(e => e.name.includes('/themes/nubya-noor/'));
    return { html: nav.encodedBodySize, themeCSS: sum(theme.filter(e => /\.css(\?|$)/.test(e.name))), themeJS: sum(theme.filter(e => /\.js(\?|$)/.test(e.name))), initialFonts: sum(all.filter(e => /\.(woff2?|ttf|otf)(\?|$)/.test(e.name))), initialMobileTransfer: nav.transferSize + all.reduce((n,e)=>n+e.transferSize,0), requests: all.length+1, resources: all.map(e=>({url:e.name,bytes:e.transferSize})) };
  });
  await testInfo.attach('resource-budget', {body:JSON.stringify(metrics,null,2),contentType:'application/json'});
  expect(metrics.html).toBeLessThanOrEqual(50000);
  expect(metrics.themeCSS).toBeLessThanOrEqual(25000);
  expect(metrics.themeJS).toBeLessThanOrEqual(20000);
  expect(metrics.initialFonts).toBeLessThanOrEqual(150000);
  expect(metrics.initialMobileTransfer).toBeLessThanOrEqual(500000);
  expect(metrics.requests).toBeLessThanOrEqual(30);
});
