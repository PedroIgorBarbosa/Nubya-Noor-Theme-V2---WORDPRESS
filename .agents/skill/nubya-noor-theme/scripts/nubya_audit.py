"""Nubya Noor profile and composite staging checklist. Does not deploy or render WordPress."""
import argparse, importlib.util, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SUITE=ROOT.parent
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def dependency(name,file):
    p=SUITE/name/'scripts'/file
    if not p.is_file():raise ValueError('Missing sibling skill: '+name)
    spec=importlib.util.spec_from_file_location(name.replace('-','_')+'_'+p.stem,p)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
def profile():return load(ROOT/'policies/profile.json')
def norm(x):return str(x).upper()
def theme(path,wp_version,policy=None):
    p=Path(path);policy=policy or profile();wp=dependency('wordpress-blog-engineering','wp_audit.py');base=wp.theme(p,wp_version);err=list(base['errors']);warn=list(base['warnings'])
    for f in policy['required_files']:
        if not (p/f).is_file() and 'missing '+f not in err:err.append('missing '+f)
    if (p/'theme.json').is_file():
        try:
            j=load(p/'theme.json');c=j.get('settings',{}).get('color',{});pal={i['slug']:norm(i['color']) for i in c.get('palette',[])}
            allowed={**policy['base_palette'],**policy['approved_extensions']}
            for k,v in policy['base_palette'].items():
                if pal.get(k)!=norm(v):err.append('approved token missing or changed: '+k)
            for k,v in pal.items():
                if k not in allowed or v!=norm(allowed[k]):err.append('unapproved palette token: '+k)
            if c.get('defaultPalette') is not False or c.get('defaultGradients') is not False:err.append('disable default palette and gradients')
            if c.get('gradients'):err.append('custom gradients require approved profile decision')
            if j.get('settings',{}).get('layout')!=policy['layout']:warn.append('layout differs from profile; review explicitly')
            expected={'background':'paper','text':'ink'};actual=j.get('styles',{}).get('color',{})
            for role,slug in expected.items():
                if actual.get(role)!=f'var(--wp--preset--color--{slug})':err.append('global '+role+' must reference '+slug+' preset')
            elems=j.get('styles',{}).get('elements',{})
            for element,role,slug in [('link','text','ruby-red'),('button','background','ruby-red'),('button','text','paper')]:
                if elems.get(element,{}).get('color',{}).get(role)!=f'var(--wp--preset--color--{slug})':err.append(f'{element} {role} must reference {slug}')
        except (ValueError,TypeError,AttributeError,KeyError) as e:err.append('invalid theme.json: '+str(e))
    out=wp.report(err,warn);out['scope']='static profile check only; does not validate WP rendering or editor';return out
def nonblank(s):return isinstance(s,str) and bool(s.strip())
def release(doc,wp_report,design_report,policy=None):
    policy=policy or profile();wp=dependency('wordpress-blog-engineering','wp_audit.py');design=dependency('anti-slop-design','design_policy.py');errors=[]
    w=wp.release(wp_report);d=design.audit_report(design_report)
    if w['status']!='PASS':errors.append('wordpress-blog-engineering gate not approved')
    if not d['approved']:errors.append('anti-slop-design gate not approved')
    for k in ('environment','reviewer'):
        if not nonblank(doc.get(k)):errors.append('missing '+k)
    if doc.get('environment')!=wp_report.get('environment'):errors.append('Nubya and WordPress reports must refer to same environment')
    gs=doc.get('gates',{})
    for key in policy['project_gates']:
        v=gs.get(key,{})
        if v.get('status')!='PASS' or not nonblank(v.get('evidence')):errors.append('project gate '+key+' not passed/evidenced')
    ads=doc.get('ads_state');g=wp_report.get('gates',{})
    if ads not in ('disabled','enabled'):errors.append('invalid ads_state')
    elif ads=='enabled' and g.get('ads',{}).get('status')!='PASS':errors.append('ads enabled but WP ads gate not passed')
    elif ads=='disabled' and g.get('ads',{}).get('status')!='NA':errors.append('ads disabled requires NA with evidence of absence')
    if g.get('affiliate',{}).get('status')!='PASS':errors.append('affiliate gate required for Nubya Noor')
    score=0;complete=True
    for key,weight in policy['dimensions'].items():
        item=doc.get('ratings',{}).get(key,{});v=item.get('score')
        if type(v) is not int or not 0<=v<=5 or not nonblank(item.get('evidence')):errors.append('missing rating/evidence '+key);complete=False;continue
        score+=v*weight/5
        if v<policy['dimension_min']:errors.append('rating below minimum: '+key)
    if complete and score<policy['threshold']:errors.append('project rubric below threshold')
    return {'status':'FAIL' if errors else 'PASS','score':round(score,2) if complete else None,'errors':errors,'wordpress':w,'design':d,'scope':'staging checklist only; production deployment requires explicit authorization'}
def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
    t=s.add_parser('theme');t.add_argument('path');t.add_argument('--wp-version',required=True)
    r=s.add_parser('release');r.add_argument('path');r.add_argument('--wp-report',required=True);r.add_argument('--design-report',required=True);a=p.parse_args()
    try:
        out=theme(a.path,a.wp_version) if a.cmd=='theme' else release(load(a.path),load(a.wp_report),load(a.design_report))
        print(json.dumps(out,ensure_ascii=False,indent=2));return 0 if out['status']=='PASS' else 1
    except (ValueError,KeyError,OSError,TypeError,AttributeError) as e:print(str(e),file=sys.stderr);return 2
if __name__=='__main__':sys.exit(main())
