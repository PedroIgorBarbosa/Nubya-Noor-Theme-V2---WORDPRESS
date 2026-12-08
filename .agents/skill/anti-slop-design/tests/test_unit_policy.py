import copy
import json
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from design_policy import evaluate, load_policy, validate_contract, audit_report, GATES, DIMENSIONS, read_json
from check_contrast import contrast, luminance

BASE={'accessible':True,'functional':True,'truthful':True,'brand_compatible':True,'responsive':True}
HERO={**BASE,'single_message':True,'short_copy':True,'presentation_context':True,'competing_items':False,'pushes_content':False}

class Decisions(unittest.TestCase):
    def test_catalog_complete(self):
        p=load_policy(); self.assertEqual(len(p['rules']),37)
        for r in p['rules']:
            self.assertTrue(all(r[k] for k in ['requires','benefits','risks','do','dont','alternative','verify','evidence']))
    def test_all_context_examples(self):
        cases=read_json(ROOT/'examples/decision-cases.json')
        self.assertEqual(len(cases),74)
        for c in cases:
            with self.subTest(case=c['id']): self.assertEqual(evaluate(c['rule_id'],c['facts'])['status'],c['expected'])
    def test_positive_hero(self): self.assertEqual(evaluate('LY-01',HERO)['status'],'USE')
    def test_missing_purpose(self): self.assertEqual(evaluate('LY-01',{**HERO,'single_message':False})['status'],'REPLACE')
    def test_competing_risks(self):
        r=evaluate('LY-01',{**HERO,'competing_items':True,'pushes_content':True}); self.assertEqual(r['status'],'AVOID');self.assertEqual(r['known_score'],-1)
    def test_threshold_inclusive(self):
        r=evaluate('LY-01',{**HERO,'pushes_content':True});self.assertEqual(r['known_score'],2);self.assertEqual(r['status'],'USE')
    def test_accessibility_overrides(self): self.assertEqual(evaluate('LY-01',{**HERO,'accessible':False})['status'],'BLOCK')
    def test_block_beats_replace(self): self.assertEqual(evaluate('LY-01',{**HERO,'truthful':False,'single_message':False})['status'],'BLOCK')
    def test_function_overrides(self): self.assertEqual(evaluate('LY-01',{**HERO,'functional':False})['status'],'BLOCK')
    def test_brand_overrides(self): self.assertEqual(evaluate('LY-01',{**HERO,'brand_compatible':False})['status'],'BLOCK')
    def test_unknown_global(self): self.assertEqual(evaluate('LY-01',{**HERO,'responsive':None})['status'],'REVIEW')
    def test_unknown_required(self): self.assertEqual(evaluate('LY-01',{**HERO,'single_message':None})['status'],'REVIEW')
    def test_unknown_not_false(self):
        r=evaluate('LY-01',{**HERO,'pushes_content':True,'competing_items':None});self.assertEqual(r['possible_score'],[-1,2]);self.assertEqual(r['status'],'REVIEW')
    def test_unknown_safe_interval(self):
        r=evaluate('LY-01',{**HERO,'competing_items':None});self.assertEqual(r['possible_score'],[2,5]);self.assertEqual(r['status'],'USE')
    def test_unknown_avoid_interval(self):
        r=evaluate('LY-01',{**HERO,'presentation_context':None,'competing_items':True,'pushes_content':True});self.assertEqual(r['status'],'AVOID')
    def test_missing_facts(self): self.assertEqual(evaluate('LY-01',{})['status'],'REVIEW')
    def test_unknown_rule(self):
        with self.assertRaises(ValueError): evaluate('UNKNOWN',HERO)
    def test_typo_fact(self):
        with self.assertRaises(ValueError): evaluate('LY-01',{**HERO,'accessable':True})
    def test_non_bool_fact(self):
        for value in ['true',1,[],{}]:
            with self.subTest(value=value), self.assertRaises(ValueError): evaluate('LY-01',{**HERO,'accessible':value})
    def test_non_object_facts(self):
        with self.assertRaises(ValueError): evaluate('LY-01',[])
    def test_context_changes_cards(self):
        f={**BASE,'comparable_items':True,'scanning':True,'reusable_data':True,'hierarchy_lost':False,'chrome_redundant':False}
        self.assertEqual(evaluate('LY-02',f)['status'],'USE')
        self.assertEqual(evaluate('LY-02',{**f,'comparable_items':False})['status'],'REPLACE')
    def test_context_changes_mono(self):
        f={**BASE,'fixed_width_benefit':True,'code_or_ids':True,'alignment_needed':True,'decorative_mono':False,'reading_density':False}
        self.assertEqual(evaluate('TY-03',f)['status'],'USE')
        self.assertEqual(evaluate('TY-03',{**f,'fixed_width_benefit':False})['status'],'REPLACE')

class Contract(unittest.TestCase):
    def setUp(self): self.c=json.loads((ROOT/'examples/contract-example.json').read_text())
    def test_valid_example(self): self.assertTrue(validate_contract(self.c)['valid'])
    def test_empty_contract(self): self.assertFalse(validate_contract({})['valid'])
    def test_invalid_contract_type(self): self.assertFalse(validate_contract([])['valid'])
    def test_missing_evidence(self):
        del self.c['decisions'][0]['evidence']['accessible']; self.assertFalse(validate_contract(self.c)['valid'])
    def test_duplicate_id(self):
        self.c['decisions'].append(copy.deepcopy(self.c['decisions'][0])); self.assertFalse(validate_contract(self.c)['valid'])
    def test_bad_decision_type(self):
        self.c['decisions']=[None]; self.assertFalse(validate_contract(self.c)['valid'])
    def test_malformed_facts(self):
        self.c['decisions'][0]['facts']=None; self.assertFalse(validate_contract(self.c)['valid'])
    def test_no_choice(self):
        self.c['decisions'][0]['choice']='yes'; self.assertFalse(validate_contract(self.c)['valid'])
    def test_pending_review(self):
        self.c['decisions'][0]['choice']='review'; self.assertFalse(validate_contract(self.c)['valid'])
    def test_replace_is_valid_resolution(self):
        d=self.c['decisions'][0];d['facts']['comparable_items']=False;d['choice']='replace';self.assertTrue(validate_contract(self.c)['valid'])
    def test_aesthetic_exception_only(self):
        d=self.c['decisions'][0];d['facts'].update(scanning=False,reusable_data=False,hierarchy_lost=True,chrome_redundant=True)
        self.assertFalse(validate_contract(self.c)['valid'])
        d['exception']={'reason':'fixture','authority':'art direction','mitigation':'simplify','test':'visual review'}
        self.assertTrue(validate_contract(self.c)['valid'])
        d['facts']['accessible']=False
        self.assertFalse(validate_contract(self.c)['valid'])
    def test_unknown_exception_rejected(self):
        d=self.c['decisions'][0];d['facts']['functional']=None;d['exception']={'reason':'fixture','authority':'art direction','mitigation':'simplify','test':'review'}
        self.assertFalse(validate_contract(self.c)['valid'])

class Release(unittest.TestCase):
    def setUp(self): self.r={'gates':{k:{'status':'PASS','evidence':'simulated unit test only'} for k in GATES},'ratings':{k:{'score':5,'evidence':'simulated unit test only'} for k in DIMENSIONS}}
    def test_perfect(self): self.assertEqual(audit_report(self.r)['score'],100);self.assertTrue(audit_report(self.r)['approved'])
    def test_critical_gate_cannot_compensate(self):
        self.r['gates']['accessibility']['status']='FAIL';self.assertFalse(audit_report(self.r)['approved'])
    def test_unexecuted_cannot_pass(self):
        self.r['gates']['reflow']['status']='NOT_RUN';self.assertFalse(audit_report(self.r)['approved'])
    def test_missing_evidence_cannot_pass(self):
        self.r['gates']['truthfulness']['evidence']='';self.assertFalse(audit_report(self.r)['approved'])
    def test_low_dimension(self):
        self.r['ratings']['maintainability']['score']=3;self.assertEqual(audit_report(self.r)['score'],98);self.assertFalse(audit_report(self.r)['approved'])
    def test_all_four_insufficient(self):
        for v in self.r['ratings'].values():v['score']=4
        self.assertEqual(audit_report(self.r)['score'],80);self.assertFalse(audit_report(self.r)['approved'])
    def test_exact_85(self):
        for v in self.r['ratings'].values():v['score']=4
        self.r['ratings']['composition']['score']=5;self.r['ratings']['maintainability']['score']=5
        self.assertEqual(audit_report(self.r)['score'],85);self.assertTrue(audit_report(self.r)['approved'])
    def test_missing_score(self):
        self.r['ratings']['identity']['score']=None;self.assertIsNone(audit_report(self.r)['score']);self.assertFalse(audit_report(self.r)['approved'])
    def test_boolean_not_score(self):
        self.r['ratings']['identity']['score']=True;self.assertFalse(audit_report(self.r)['approved'])
    def test_empty_report(self):self.assertFalse(audit_report({})['approved'])
    def test_unfilled_template_rejected(self): self.assertFalse(audit_report(json.loads((ROOT/'assets/audit-report.json').read_text()))['approved'])

class Contrast(unittest.TestCase):
    def test_black_white(self): self.assertAlmostEqual(contrast('#000000','#FFFFFF'),21)
    def test_same(self): self.assertAlmostEqual(contrast('#9B111E','#9B111E'),1)
    def test_symmetry(self): self.assertEqual(contrast('#9B111E','#FFFFFF'),contrast('#FFFFFF','#9B111E'))
    def test_brand_pairs(self):
        self.assertGreater(contrast('#9B111E','#FFFFFF'),7);self.assertGreater(contrast('#181615','#FFFFFF'),7);self.assertLess(contrast('#9B111E','#181615'),3)
    def test_invalid_hex(self):
        for v in ['transparent','#fff','rgba(0,0,0,.5)','garbage']:
            with self.subTest(v=v), self.assertRaises(ValueError): luminance(v)

if __name__=='__main__': unittest.main()
