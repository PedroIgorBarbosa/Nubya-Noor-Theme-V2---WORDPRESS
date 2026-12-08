import sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from wp_policy import rules, decide, load
class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.rs=rules();self.rule=self.rs['PERF-LCP'];self.good=load(ROOT/'examples/lcp-facts.json')
    def test_catalog(self):
        self.assertEqual(len(self.rs),18)
        for r in self.rs.values():
            with self.subTest(r=r['id']):
                names=r['required']+r['blockers']+list(r['weights'])
                self.assertEqual(len(names),len(set(names)))
                self.assertTrue(r['positive'] and r['negative'] and r['verification'] and r['alternative'])
                self.assertTrue(all(type(v) is int and v!=0 for v in r['weights'].values()))
    def test_all_cases(self):
        cs=load(ROOT/'examples/decision-cases.json');self.assertEqual(len(cs),36)
        for c in cs:
            with self.subTest(id=c['id'],expected=c['expected']):self.assertEqual(decide(self.rs[c['id']],c['facts'])['decision'],c['expected'])
    def test_blocker_overrides_unknown(self):self.assertEqual(decide(self.rule,{'lazy_on_lcp':True})['decision'],'BLOCK')
    def test_unknown_required(self):self.assertEqual(decide(self.rule,{**self.good,'lcp_image_identified':None})['decision'],'REVIEW')
    def test_false_required(self):self.assertEqual(decide(self.rule,{**self.good,'discoverable_html':False})['decision'],'AVOID')
    def test_unknown_blocker(self):self.assertEqual(decide(self.rule,{**self.good,'lazy_on_lcp':None})['decision'],'REVIEW')
    def test_unknown_weight_crosses_threshold(self):
        f={**self.good,'priority_delay_measured':None,'single_candidate':False};r=decide(self.rule,f)
        self.assertEqual(r['interval'],[0,3]);self.assertEqual(r['decision'],'REVIEW')
    def test_avoid_when_no_benefit(self):self.assertEqual(decide(self.rule,{**self.good,'priority_delay_measured':False,'single_candidate':False})['decision'],'AVOID')
    def test_use_even_uncertain_noncritical(self):self.assertEqual(decide(self.rule,{**self.good,'single_candidate':None})['decision'],'USE')
    def test_unknown_fact_rejected(self):
        with self.assertRaises(ValueError):decide(self.rule,{'unknown':True})
    def test_numeric_fact_rejected(self):
        with self.assertRaises(ValueError):decide(self.rule,{'lazy_on_lcp':0})
    def test_nonobject_rejected(self):
        with self.assertRaises(ValueError):decide(self.rule,[])
if __name__=='__main__':unittest.main()
