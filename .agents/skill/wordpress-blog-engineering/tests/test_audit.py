import sys, unittest, copy, shutil, tempfile, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from wp_audit import theme, html, budget, release, load
GOOD=(ROOT/'examples/good.html').read_text();BAD=(ROOT/'examples/bad.html').read_text();CANON='https://example.test/guide/'
class ThemeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name)/'theme';shutil.copytree(ROOT/'examples/theme-fixture',self.p)
    def modify(self,fn):
        p=self.p/'theme.json';j=load(p);fn(j);p.write_text(json.dumps(j))
    def test_good(self):self.assertEqual(theme(self.p,'6.6')['status'],'PASS')
    def test_old_wp(self):self.assertEqual(theme(self.p,'6.5')['status'],'FAIL')
    def test_missing_index(self):
        (self.p/'templates/index.html').unlink();self.assertIn('missing templates/index.html',theme(self.p,'6.6')['errors'])
    def test_schema_mismatch(self):self.assertEqual(theme(self.p,'6.7')['status'],'FAIL')
    def test_trunk_review(self):
        self.modify(lambda j:j.update({'$schema':'https://schemas.wp.org/trunk/theme.json'}));self.assertEqual(theme(self.p,'6.6')['status'],'REVIEW')
    def test_php_in_template(self):
        (self.p/'templates/index.html').write_text('<?php echo 1; ?>');self.assertEqual(theme(self.p,'6.6')['status'],'FAIL')
    def test_duplicate_palette(self):
        self.modify(lambda j:j['settings']['color']['palette'].append(j['settings']['color']['palette'][0]));self.assertEqual(theme(self.p,'6.6')['status'],'FAIL')
    def test_invalid_version_type(self):
        self.modify(lambda j:j.update({'version':True}));self.assertEqual(theme(self.p,'6.6')['status'],'FAIL')
class HtmlTests(unittest.TestCase):
    def audit(self,h=GOOD,**kwargs):return html(h,**({'canonical':CANON,'indexable':True,'status':200,'lcp_id':'hero'}|kwargs))
    def test_good(self):self.assertEqual(self.audit()['status'],'PASS')
    def test_bad(self):
        out=self.audit(BAD);self.assertEqual(out['status'],'FAIL')
        for term in ['canonical','noindex','H1','alt','LCP','sponsored','JSON-LD','anchor']:
            with self.subTest(term=term):self.assertTrue(any(term in e for e in out['errors']),out)
    def test_http_missing(self):self.assertEqual(self.audit(status=None)['status'],'REVIEW')
    def test_http_404_expected(self):self.assertEqual(self.audit(status=404,expected_status=404)['status'],'PASS')
    def test_http_404_unexpected(self):self.assertEqual(self.audit(status=404)['status'],'FAIL')
    def test_optional_noindex_header_review(self):self.assertEqual(self.audit(indexable=False)['status'],'REVIEW')
    def test_search_noindex(self):self.assertEqual(self.audit(GOOD.replace('</head>','<meta name="robots" content="noindex"></head>'),indexable=False)['status'],'PASS')
    def test_host_matching(self):
        h=GOOD.replace('data-affiliate="true" rel="sponsored"','');self.assertEqual(self.audit(h,affiliate_hosts=['merchant.example'])['status'],'FAIL');self.assertEqual(self.audit(h,affiliate_hosts=['other.example'])['status'],'PASS')
    def test_missing_dimensions_review(self):self.assertEqual(self.audit(GOOD.replace('width="960"',''))['status'],'REVIEW')
    def test_lcp_missing(self):self.assertEqual(self.audit(lcp_id='not-present')['status'],'FAIL')
    def test_lazy_high(self):self.assertEqual(self.audit(GOOD.replace('id="hero"','id="hero" loading="lazy"'))['status'],'FAIL')
    def test_lang_missing(self):self.assertEqual(self.audit(GOOD.replace('lang="en"',''))['status'],'FAIL')
class BudgetTests(unittest.TestCase):
    def setUp(self):self.good=load(ROOT/'examples/measurement-good.json');self.limits=load(ROOT/'policies/budgets.json')
    def test_good(self):self.assertEqual(budget(self.good,self.limits)['status'],'PASS')
    def test_bad(self):self.assertEqual(budget(load(ROOT/'examples/measurement-bad.json'),self.limits)['status'],'FAIL')
    def test_unknown(self):self.good['metrics']['lcp_ms']=None;self.assertEqual(budget(self.good,self.limits)['status'],'REVIEW')
    def test_boolean_not_number(self):self.good['metrics']['lcp_ms']=True;self.assertEqual(budget(self.good,self.limits)['status'],'FAIL')
    def test_negative_invalid(self):self.good['metrics']['initial_transfer_bytes']=-1;self.assertEqual(budget(self.good,self.limits)['status'],'FAIL')
    def test_nan_invalid(self):self.good['metrics']['cls']=float('nan');self.assertEqual(budget(self.good,self.limits)['status'],'FAIL')
    def test_profile_mismatch(self):self.good['profile']='ads-on';self.assertEqual(budget(self.good,self.limits)['status'],'FAIL')
    def test_run_count(self):self.good['runs']=1;self.assertEqual(budget(self.good,self.limits)['status'],'REVIEW')
    def test_boundary(self):self.good['metrics']['lcp_ms']=self.limits['limits']['lcp_ms'];self.assertEqual(budget(self.good,self.limits)['status'],'PASS')
    def test_missing_evidence_source(self):self.good['source']='';self.assertEqual(budget(self.good,self.limits)['status'],'FAIL')
class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.p=load(ROOT/'policies/release-gates.json');self.d={'environment':'synthetic fixture','target_version':'6.6','reviewer':'fixture','field_status':'UNKNOWN','gates':{k:{'status':'PASS','evidence':'synthetic test only'} for k in self.p['required']+self.p['optional']}}
    def test_empty_blocked(self):self.assertEqual(release(load(ROOT/'assets/release-report.json'))['status'],'FAIL')
    def test_staging_pass_field_pending(self):
        r=release(self.d);self.assertEqual(r['status'],'PASS');self.assertEqual(r['field_status'],'UNKNOWN');self.assertTrue(r['warnings'])
    def test_critical_not_run(self):self.d['gates']['wordpress_integration']['status']='NOT_RUN';self.assertEqual(release(self.d)['status'],'FAIL')
    def test_critical_na(self):self.d['gates']['seo_http']['status']='NA';self.assertEqual(release(self.d)['status'],'FAIL')
    def test_optional_na_with_evidence(self):self.d['gates']['ads']['status']='NA';self.assertEqual(release(self.d)['status'],'PASS')
    def test_optional_na_no_evidence(self):self.d['gates']['ads']={'status':'NA','evidence':''};self.assertEqual(release(self.d)['status'],'FAIL')
    def test_gate_pass_no_evidence(self):self.d['gates']['security_privacy']['evidence']='';self.assertEqual(release(self.d)['status'],'FAIL')
    def test_field_fail_review(self):self.d.update(field_status='FAIL',field_correction_plan='synthetic plan');self.assertEqual(release(self.d)['status'],'REVIEW')
    def test_field_pass_no_evidence(self):self.d['field_status']='PASS';self.assertEqual(release(self.d)['status'],'FAIL')
if __name__=='__main__':unittest.main()
