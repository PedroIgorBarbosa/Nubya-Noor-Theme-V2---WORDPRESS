import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from browser_audit import audit_page,browser_launch,navigate

class BrowserFixtures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Do not silently skip absent browser: explicit separate suite should fail with actionable error.
        from playwright.sync_api import sync_playwright
        cls.pw=sync_playwright().start()
        try: cls.browser=browser_launch(cls.pw)
        except Exception:cls.pw.stop();raise
    @classmethod
    def tearDownClass(cls):cls.browser.close();cls.pw.stop()
    def page(self,name='good.html',width=375):
        p=self.browser.new_page(viewport={'width':width,'height':900},reduced_motion='reduce')
        self.addCleanup(p.close);navigate(p,ROOT/'examples'/name);return p
    def test_good_layout_all_widths(self):
        for w in [320,375,768,1024,1440,1920]:
            with self.subTest(width=w):
                p=self.page(width=w);self.assertEqual(audit_page(p)['findings'],[])
    def test_bad_detectable_failures(self):
        p=self.page('bad.html');codes={f['code'] for f in audit_page(p)['findings']}
        self.assertTrue({'PAGE_OVERFLOW','PLACEHOLDER_LINK','BROKEN_FRAGMENT','ALT_MISSING','NAME_HEURISTIC'}<=codes,codes)
    def test_search_real(self):
        p=self.page();p.get_by_label('Search sample guides').fill('moisturizer');p.get_by_role('button',name='Search',exact=True).click()
        self.assertEqual(p.locator('#results .item:visible').count(),1);self.assertEqual(p.locator('#count').inner_text(),'1 sample guide')
    def test_search_empty(self):
        p=self.page();p.locator('#query').fill('not-found-xyz');p.locator('#query').press('Enter');self.assertTrue(p.locator('#empty').is_visible());self.assertEqual(p.locator('#results .item:visible').count(),0)
    def test_filter_and_state(self):
        p=self.page();button=p.get_by_role('button',name='Lifestyle',exact=True);button.click();self.assertEqual(button.get_attribute('aria-pressed'),'true');self.assertEqual(p.locator('#results .item:visible').count(),1);self.assertEqual(p.get_by_role('button',name='All',exact=True).get_attribute('aria-pressed'),'false')
    def test_clear_resets(self):
        p=self.page();p.locator('#query').fill('unknown');p.locator('#query').press('Enter');p.get_by_role('button',name='Lifestyle',exact=True).click();p.locator('#clear').click();self.assertEqual(p.locator('#results .item:visible').count(),3);self.assertEqual(p.locator('#query').input_value(),'');self.assertEqual(p.evaluate('document.activeElement.id'),'query')
    def test_links_real(self):
        p=self.page();p.get_by_role('link',name='Read the winter guide').click();self.assertTrue(p.url.endswith('#winter-guide'));self.assertTrue(p.locator('#winter-guide').is_visible())
    def test_keyboard_details(self):
        p=self.page();s=p.locator('summary');s.focus();s.press('Enter');self.assertTrue(p.locator('details').evaluate('(e)=>e.open'));s.press('Enter');self.assertFalse(p.locator('details').evaluate('(e)=>e.open'))
    def test_keyboard_focus_visible(self):
        p=self.page();p.keyboard.press('Tab');self.assertEqual(p.evaluate('document.activeElement.textContent.trim()'),'Skip to content');self.assertNotEqual(p.evaluate('getComputedStyle(document.activeElement).outlineStyle'),'none')
    def test_content_stress(self):
        p=self.page(width=320);p.locator('h1').evaluate('(el)=>el.textContent="An unusually long sample editorial headline with several ordinary words to exercise line wrapping and intrinsic dimensions"');self.assertFalse(any(f['code']=='PAGE_OVERFLOW' for f in audit_page(p)['findings']))
    def test_bad_search_behavior(self):
        p=self.page('bad.html');p.locator('#query').fill('nonexistent');p.get_by_role('button',name='Search',exact=True).click();self.assertEqual(p.locator('#results .card:visible').count(),3,'Negative fixture intentionally fails the product behavior; test confirms detection scenario')

if __name__=='__main__':unittest.main()
