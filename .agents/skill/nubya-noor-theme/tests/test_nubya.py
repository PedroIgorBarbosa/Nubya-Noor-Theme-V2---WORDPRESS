import sys, unittest, shutil, tempfile, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from nubya_audit import theme, release, profile, load, dependency
class ThemeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name)/'theme';shutil.copytree(ROOT/'examples/theme-profile-fixture',self.p)
    def modify(self,fn):
        p=self.p/'theme.json';j=load(p);fn(j);p.write_text(json.dumps(j))
    def test_static_contract(self):self.assertEqual(theme(self.p,'6.6')['status'],'PASS')
    def test_wrong_ruby(self):
        self.modify(lambda j:j['settings']['color']['palette'][2].update(color='#B82535'));self.assertEqual(theme(self.p,'6.6')['status'],'FAIL')
    def test_extra_color(self):
        self.modify(lambda j:j['settings']['color']['palette'].append({'slug':'extra','name':'Extra','color':'#EEEEEE'}));self.assertEqual(theme(self.p,'6.6')['status'],'FAIL')
    def test_approved_extension(self):
        p=profile();p['approved_extensions']={'muted':'#EEEEEE'};self.modify(lambda j:j['settings']['color']['palette'].append({'slug':'muted','name':'Muted','color':'#EEEEEE'}));self.assertEqual(theme(self.p,'6.6',p)['status'],'PASS')
    def test_missing_footer(self):
        (self.p/'parts/footer.html').unlink();self.assertEqual(theme(self.p,'6.6')['status'],'FAIL')
    def test_wrong_layout_review(self):
        self.modify(lambda j:j['settings']['layout'].update(contentSize='800px'));self.assertEqual(theme(self.p,'6.6')['status'],'REVIEW')
    def test_wrong_button(self):
        self.modify(lambda j:j['styles']['elements']['button']['color'].update(background='#B82535'));self.assertEqual(theme(self.p,'6.6')['status'],'FAIL')
    def test_default_gradients(self):
        self.modify(lambda j:j['settings']['color'].update(defaultGradients=True));self.assertEqual(theme(self.p,'6.6')['status'],'FAIL')
    def test_wrong_version(self):self.assertEqual(theme(self.p,'6.5')['status'],'FAIL')
    def test_fonts_pending(self):self.assertEqual(profile()['font_status'],'pending_approval')
class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.p=profile();e='synthetic fixture only';wp=dependency('wordpress-blog-engineering','wp_audit.py');anti=dependency('anti-slop-design','design_policy.py');wg=wp.load(wp.ROOT/'policies/release-gates.json');
        self.w={'environment':e,'target_version':'6.6','reviewer':'fixture','field_status':'UNKNOWN','gates':{k:{'status':'PASS','evidence':e} for k in wg['required']+wg['optional']}};self.w['gates']['ads']['status']='NA'
        self.d={'gates':{k:{'status':'PASS','evidence':e} for k in anti.GATES},'ratings':{k:{'score':5,'evidence':e} for k in anti.DIMENSIONS}}
        self.n={'environment':e,'reviewer':'fixture','ads_state':'disabled','gates':{k:{'status':'PASS','evidence':e} for k in self.p['project_gates']},'ratings':{k:{'score':5,'evidence':e} for k in self.p['dimensions']}}
    def run_report(self):return release(self.n,self.w,self.d)
    def test_good(self):self.assertEqual(self.run_report()['status'],'PASS')
    def test_empty_blocked(self):self.assertEqual(release(load(ROOT/'assets/nubya-release-report.json'),self.w,self.d)['status'],'FAIL')
    def test_wp_failure_blocks(self):self.w['gates']['wordpress_integration']['status']='FAIL';self.assertEqual(self.run_report()['status'],'FAIL')
    def test_design_failure_blocks(self):self.d['gates']['accessibility']['status']='NOT_RUN';self.assertEqual(self.run_report()['status'],'FAIL')
    def test_typography_pending_blocks(self):self.n['gates']['brand_and_typography_approved']['status']='NOT_RUN';self.assertEqual(self.run_report()['status'],'FAIL')
    def test_affiliate_required(self):self.w['gates']['affiliate']['status']='NA';self.assertEqual(self.run_report()['status'],'FAIL')
    def test_ads_on_requires_pass(self):self.n['ads_state']='enabled';self.assertEqual(self.run_report()['status'],'FAIL')
    def test_ads_on_valid(self):self.n['ads_state']='enabled';self.w['gates']['ads']['status']='PASS';self.assertEqual(self.run_report()['status'],'PASS')
    def test_ads_off_requires_na(self):self.w['gates']['ads']['status']='PASS';self.assertEqual(self.run_report()['status'],'FAIL')
    def test_low_rating_blocks_high_score(self):self.n['ratings']['security']['score']=3;r=self.run_report();self.assertEqual(r['score'],98);self.assertEqual(r['status'],'FAIL')
    def test_score_below_90(self):
        for v in self.n['ratings'].values():v['score']=4
        r=self.run_report();self.assertEqual(r['score'],80);self.assertEqual(r['status'],'FAIL')
    def test_environment_mismatch(self):self.n['environment']='different fixture';self.assertEqual(self.run_report()['status'],'FAIL')
    def test_missing_evidence(self):self.n['ratings']['seo']['evidence']='';self.assertEqual(self.run_report()['status'],'FAIL')
if __name__=='__main__':unittest.main()
