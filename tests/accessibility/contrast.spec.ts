import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
test("axe audit of homepage and representative article", async ({ page, request, browserName }, testInfo) => {
  for (const path of ['/', '/nn-fixture-comparison/']) {
    await page.goto(path);
    const results = await new AxeBuilder({ page }).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze();
    await testInfo.attach('axe-' + path.replace(/\W/g, '_'), { body: JSON.stringify(results.violations, null, 2), contentType: 'application/json' });
    expect(results.violations).toEqual([]);
  }
});
