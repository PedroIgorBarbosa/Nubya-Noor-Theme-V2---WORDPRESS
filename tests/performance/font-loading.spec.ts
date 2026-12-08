import { test, expect } from '@playwright/test';

test("provisional system fonts trigger no external font downloads", async ({ page, request, browserName }, testInfo) => {
  await page.goto('/');
  await page.evaluate(() => document.fonts.ready);
  const fonts = await page.evaluate(() => performance.getEntriesByType('resource').filter(e => /\.(woff2?|ttf|otf)(\?|$)/i.test(e.name)).map(e => e.name));
  expect(fonts.filter(url => !url.startsWith('http://localhost:8888/') && !url.startsWith('http://127.0.0.1:8888/'))).toEqual([]);
});
