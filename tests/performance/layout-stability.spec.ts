import { test, expect } from '@playwright/test';

test("report lab layout shifts if supported", async ({ page, request, browserName }, testInfo) => {
  await page.addInitScript(() => {
    (window as any).__nnCLS = null;
    if (PerformanceObserver.supportedEntryTypes.includes('layout-shift')) {
      (window as any).__nnCLS = 0;
      new PerformanceObserver(list => {
        for (const entry of list.getEntries() as any[]) if (!entry.hadRecentInput) (window as any).__nnCLS += entry.value;
      }).observe({ type: 'layout-shift', buffered: true });
    }
  });
  await page.goto('/');
  await page.evaluate(() => document.fonts.ready);
  const cls = await page.evaluate(() => (window as any).__nnCLS);
  await testInfo.attach('lab-cls', {body: JSON.stringify({cls, browserName, field:false}),contentType:'application/json'});
  if (cls !== null) expect(cls).toBeLessThanOrEqual(0.1);
  else testInfo.annotations.push({type:'measurement-unavailable',description:'Layout Shift API unavailable; no CLS evidence.'});
});
