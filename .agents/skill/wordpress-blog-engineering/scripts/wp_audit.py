"""Local triage: structure, captured HTML, declared budgets and release evidence. No network or WP mutations."""
import argparse, json, math, re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1]
def load(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def version(v):
    if not re.fullmatch(r'\d+(?:\.\d+){1,2}',str(v)): raise ValueError('Use numeric WP version e.g. 6.6.2')
    return tuple((list(map(int,str(v).split('.')))+[0,0])[:3])
def report(errors, warnings=None): return {'status':'FAIL' if errors else 'REVIEW' if warnings else 'PASS','errors':errors,'warnings':warnings or []}
def theme(path,wp_version):
    p=Path(path); err=[]; warn=[]
    for f in ['style.css','theme.json','templates/index.html']:
        if not (p/f).is_file(): err.append('missing '+f)
    if (p/'style.css').is_file() and not re.search(r'^\s*\*?\s*Theme Name\s*:\s*\S+', (p/'style.css').read_text(encoding='utf-8'),re.M|re.I): err.append('missing Theme Name header')
    if (p/'theme.json').is_file():
        try:
            j=load(p/'theme.json'); v=j.get('version')
            if type(v) is not int or v not in (1,2,3): err.append('unsupported theme.json version')
            if v==3 and version(wp_version)<(6,6,0): err.append('theme.json v3 requires WP >=6.6')
            if v==2 and version(wp_version)<(5,9,0): err.append('theme.json v2 requires WP >=5.9')
            if v==1 and version(wp_version)<(5,8,0): err.append('theme.json v1 requires WP >=5.8')
            schema=j.get('$schema','')
            if 'trunk' in schema: warn.append('pin schema to actual target version before stable CI')
            if schema.startswith('https://schemas.wp.org/wp/'):
                sv=schema.split('/')[4]
                if version(sv)[:2]!=version(wp_version)[:2]: err.append('schema major/minor does not match target WP')
            palette=j.get('settings',{}).get('color',{}).get('palette',[])
            slugs=[x.get('slug') for x in palette]
            if any(not x for x in slugs) or len(slugs)!=len(set(slugs)): err.append('palette slugs empty/duplicated')
        except (ValueError,AttributeError,TypeError,KeyError) as e: err.append('theme.json invalid: '+str(e))
    for f in list((p/'templates').glob('*.html'))+list((p/'parts').glob('*.html')):
        text=f.read_text(encoding='utf-8')
        if '<?php' in text: err.append('PHP in block template: '+str(f.relative_to(p)))
        if '<!-- wp:' not in text: warn.append('no block marker: '+str(f.relative_to(p)))
    return report(err,warn)
class Scan(HTMLParser):
    def __init__(self): super().__init__(convert_charrefs=True); self.items=[]; self.jsonld=[]; self._script=None
    def handle_starttag(self,t,a):
        a={k: v if v is not None else "" for k,v in a}; self.items.append((t,a));
        if t=='script' and a.get('type','').lower()=='application/ld+json': self._script=[]
    def handle_data(self,d):
        if self._script is not None:self._script.append(d)
    def handle_endtag(self,t):
        if t=='script' and self._script is not None:self.jsonld.append(''.join(self._script));self._script=None
    def find(self,t): return [a for tag,a in self.items if tag==t]
def html(source,canonical=None,indexable=None,status=None,lcp_id=None,affiliate_hosts=(),expected_status=200):
    s=Scan();s.feed(source);err=[];warn=[]
    if status is None: warn.append('HTTP status not supplied')
    elif status!=expected_status: err.append(f'HTTP {status}, expected {expected_status}')
    if len(s.find('h1'))!=1: err.append('editorial H1 convention: expected one')
    if len(s.find('main'))!=1: err.append('expected one main landmark')
    if len(s.find('title'))!=1: err.append('expected one title element')
    if not any(a.get('lang') for a in s.find('html')): err.append('missing html lang')
    cs=[a.get('href','') for a in s.find('link') if 'canonical' in (a.get('rel') or '').lower().split()]
    if canonical is not None and cs!=[canonical]: err.append('canonical missing, duplicated or mismatched')
    elif len(cs)>1: err.append('duplicate canonical')
    robots=[(a.get('content') or '').lower() for a in s.find('meta') if (a.get('name') or '').lower() in ('robots','googlebot')]
    noindex=any(re.search(r'\b(?:noindex|none)\b',x) for x in robots)
    if indexable is True and noindex: err.append('unexpected noindex')
    if indexable is False and not noindex: warn.append('no HTML noindex; verify X-Robots-Tag')
    imgs=s.find('img'); high=0
    for a in imgs:
        if 'alt' not in a: err.append('image missing alt')
        if not (a.get('width') and a.get('height')): warn.append('image dimensions missing; verify CSS reservation')
        if a.get('fetchpriority','').lower()=='high': high+=1
        if a.get('loading','').lower()=='lazy' and a.get('fetchpriority','').lower()=='high': err.append('lazy image also has high priority')
    if high>2: warn.append('more than two high-priority images; verify contention')
    if lcp_id is not None:
        matches=[a for a in imgs if a.get('id')==lcp_id]
        if len(matches)!=1: err.append('declared LCP image not found uniquely')
        elif matches[0].get('loading','').lower()=='lazy': err.append('declared LCP image lazy loaded')
        elif not(matches[0].get('src') or matches[0].get('srcset')): err.append('declared LCP image not discoverable')
    hosts={h.lower().strip('.') for h in affiliate_hosts}
    for a in s.find('a'):
        href=(a.get('href') or '').strip(); rel=set((a.get('rel') or '').lower().split()); host=urlparse(href).hostname or ''
        if not href or href=='#' or href.lower().startswith('javascript:'): err.append('inert/unsafe anchor: '+href)
        affiliate=a.get('data-affiliate')=='true' or any(host==h or host.endswith('.'+h) for h in hosts)
        if affiliate and 'sponsored' not in rel: err.append('affiliate link missing sponsored (kit policy): '+href)
    for value in s.jsonld:
        try: json.loads(value)
        except ValueError: err.append('invalid JSON-LD syntax')
    return report(err,warn)
def validnum(x):return type(x) in (int,float) and math.isfinite(x) and x>=0
def budget(measurement,limits):
    err=[];warn=[]
    if measurement.get('profile')!=limits.get('profile'): err.append('measurement profile mismatch')
    for k in ('environment','source'):
        if not str(measurement.get(k) or '').strip(): err.append('missing '+k)
    if type(measurement.get('runs')) is not int or measurement['runs']<3 or measurement.get('aggregation')!='median': warn.append('need >=3 comparable runs and declared median')
    m=measurement.get('metrics',{})
    for k,limit in limits['limits'].items():
        if not validnum(limit): raise ValueError('invalid limit '+k)
        v=m.get(k)
        if v is None: warn.append('not measured: '+k)
        elif not validnum(v): err.append('invalid measurement: '+k)
        elif k.endswith(('_bytes','_requests')) and type(v) is not int: err.append('expected integer count: '+k)
        elif v>limit: err.append(f'{k} {v} exceeds {limit}')
    return report(err,warn)
def release(doc,policy=None):
    policy=policy or load(ROOT/'policies/release-gates.json');err=[];warn=[]
    for k in ('environment','target_version','reviewer'):
        if not isinstance(doc.get(k),str) or not doc[k].strip(): err.append('missing '+k)
    g=doc.get('gates',{})
    for name in policy['required']+policy['optional']:
        entry=g.get(name,{})
        status=entry.get('status'); evidence=entry.get('evidence')
        if status=='NA' and name in policy['optional'] and isinstance(evidence,str) and evidence.strip(): continue
        if status!='PASS': err.append(name+': '+str(status or 'NOT_RUN'))
        elif not isinstance(evidence,str) or not evidence.strip(): err.append(name+': missing evidence')
    fs=doc.get('field_status')
    if fs=='UNKNOWN': warn.append('field CWV pending; staging only')
    elif fs=='FAIL':
        if not str(doc.get('field_correction_plan') or '').strip():err.append('field regression requires correction plan')
        warn.append('field CWV fail; release requires explicit review')
    elif fs=='PASS':
        if not str(doc.get('field_evidence') or '').strip():err.append('field pass requires evidence')
    else:err.append('invalid field_status')
    # UNKNOWN field data does not block staging; FAIL or missing gates do.
    result=report(err,[]);result['warnings']=warn;result['field_status']=fs
    if not err and fs=='FAIL':result['status']='REVIEW'
    result['scope']='staging evidence checklist, never authorization to deploy'
    return result
def main():
    p=argparse.ArgumentParser(description=__doc__); s=p.add_subparsers(dest='cmd',required=True)
    t=s.add_parser('theme');t.add_argument('path');t.add_argument('--wp-version',required=True)
    h=s.add_parser('html');h.add_argument('path');h.add_argument('--canonical');g=h.add_mutually_exclusive_group();g.add_argument('--indexable',action='store_true');g.add_argument('--noindex',action='store_true');h.add_argument('--status',type=int);h.add_argument('--expected-status',type=int,default=200);h.add_argument('--lcp-id');h.add_argument('--affiliate-host',action='append',default=[])
    b=s.add_parser('budget');b.add_argument('path');b.add_argument('--limits',default=str(ROOT/'policies/budgets.json'))
    r=s.add_parser('release');r.add_argument('path');a=p.parse_args()
    try:
        if a.cmd=='theme':out=theme(a.path,a.wp_version)
        elif a.cmd=='html':out=html(Path(a.path).read_text(encoding='utf-8'),a.canonical,True if a.indexable else False if a.noindex else None,a.status,a.lcp_id,a.affiliate_host,a.expected_status)
        elif a.cmd=='budget':out=budget(load(a.path),load(a.limits))
        else:out=release(load(a.path))
        print(json.dumps(out,indent=2,ensure_ascii=False));return 0 if out['status']=='PASS' else 1
    except (ValueError,KeyError,OSError,TypeError,AttributeError) as e:print(str(e),file=sys.stderr);return 2
if __name__=='__main__':sys.exit(main())
