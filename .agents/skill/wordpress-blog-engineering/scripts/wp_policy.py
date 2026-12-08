"""Contextual decision evaluator; no external dependencies. Facts are declarations, not measurements."""
import argparse, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(path):
    path = Path(path)
    data = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(data, dict) or 'parts' not in data:
        return data
    items = []
    for part in data['parts']:
        items.extend(json.loads((path.parent / part).read_text(encoding='utf-8')))
    if 'collection' not in data:
        return items
    return {**{k: v for k, v in data.items() if k not in ('parts', 'collection')},
            data['collection']: items}
def rules(): return {r['id']:r for r in load(ROOT/'policies/techniques.json')['rules']}
def decide(rule,facts):
    if not isinstance(facts,dict): raise ValueError('facts must be an object')
    keys=set(rule['required'])|set(rule['blockers'])|set(rule['weights'])
    if set(facts)-keys: raise ValueError('Unknown facts: '+str(sorted(set(facts)-keys)))
    if any(v is not None and type(v) is not bool for v in facts.values()): raise ValueError('Facts must be true, false or null')
    blockers=[k for k in rule['blockers'] if facts.get(k) is True]
    missing=[k for k in rule['required']+rule['blockers'] if facts.get(k) is None]
    false_req=[k for k in rule['required'] if facts.get(k) is False]
    lo=hi=0
    for k,w in rule['weights'].items():
        v=facts.get(k)
        if v is True: lo+=w; hi+=w
        elif v is None: lo+=min(0,w); hi+=max(0,w)
    if blockers: decision='BLOCK'
    elif false_req: decision='AVOID'
    elif missing: decision='REVIEW'
    elif lo>=rule['threshold']: decision='USE'
    elif hi<rule['threshold']: decision='AVOID'
    else: decision='REVIEW'
    return {'id':rule['id'],'decision':decision,'interval':[lo,hi],'blockers':blockers,'missing':missing,'failed_requirements':false_req,'alternative':rule['alternative'],'verification':rule['verification']}
def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
    d=sub.add_parser('decide'); d.add_argument('id'); d.add_argument('facts'); c=sub.add_parser('cases'); c.add_argument('path'); a=p.parse_args()
    try:
        rs=rules()
        if a.cmd=='decide':
            out=decide(rs[a.id],load(a.facts)); code=0 if out['decision']=='USE' else 1
        else:
            results=[]
            for case in load(a.path):
                actual=decide(rs[case['id']],case['facts'])['decision']; results.append({'id':case['id'],'expected':case['expected'],'actual':actual,'pass':actual==case['expected']})
            out={'total':len(results),'passed':sum(x['pass'] for x in results),'results':results}; code=0 if results and all(x['pass'] for x in results) else 1
        print(json.dumps(out,ensure_ascii=False,indent=2)); return code
    except (ValueError,KeyError,OSError,TypeError) as e: print(str(e),file=sys.stderr); return 2
if __name__=='__main__': sys.exit(main())
