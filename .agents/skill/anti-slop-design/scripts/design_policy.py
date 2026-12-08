#!/usr/bin/env python3
"""Deterministic advisory policy. Facts are supplied by an agent/reviewer, not inferred from screenshots."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY_PATH = ROOT / 'policies/element-rules.json'
DIMENSIONS = {'composition':20,'usability':20,'identity':15,'visual_finish':10,'accessibility':10,'responsive':10,'performance':10,'maintainability':5}
GATES = ['identity','truthfulness','critical_interactions','accessibility','reflow','build_runtime','security_scope']


def read_json(path):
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


def load_policy():
    policy = read_json(POLICY_PATH)
    ids = [r['id'] for r in policy['rules']]
    if len(ids) != len(set(ids)) or not ids:
        raise ValueError('IDs duplicados ou catálogo vazio')
    for rule in policy['rules']:
        terms = rule['requires'] + rule['benefits'] + rule['risks']
        names = [x['fact'] for x in terms] + list(policy['global_checks'])
        if len(names) != len(set(names)):
            raise ValueError('Fato duplicado em '+rule['id'])
        if any(type(x['weight']) is not int or not 1 <= x['weight'] <= 3 for x in rule['benefits']+rule['risks']):
            raise ValueError('Peso inválido em '+rule['id'])
    return policy


def evaluate(rule_id, facts, policy=None):
    policy = policy or load_policy()
    rule = next((r for r in policy['rules'] if r['id']==rule_id),None)
    if rule is None:
        raise ValueError(f'Regra desconhecida: {rule_id}')
    if not isinstance(facts,dict):
        raise ValueError('facts deve ser objeto')
    allowed = set(policy['global_checks']) | {x['fact'] for x in rule['requires']+rule['benefits']+rule['risks']}
    invalid = set(facts)-allowed
    if invalid:
        raise ValueError(f'Fatos não reconhecidos: {sorted(invalid)}')
    if any(v is not None and type(v) is not bool for v in facts.values()):
        raise ValueError('Fatos devem ser true, false ou null (desconhecido)')
    failed = [k for k in policy['global_checks'] if facts.get(k) is False]
    unknown_global = [k for k in policy['global_checks'] if facts.get(k) is None]
    missing_need = [x['fact'] for x in rule['requires'] if facts.get(x['fact']) is False]
    unknown_need = [x['fact'] for x in rule['requires'] if facts.get(x['fact']) is None]
    terms = [(x,1) for x in rule['benefits']]+[(x,-1) for x in rule['risks']]
    score = low = high = 0
    unknown = []
    reasons = []
    for term,sign in terms:
        k,w = term['fact'],term['weight']*sign
        v=facts.get(k)
        if v is True:
            score+=w; low+=w; high+=w
            reasons.append({'fact':k,'weight':w,'reason':term['description']})
        elif v is None:
            low+=min(0,w); high+=max(0,w); unknown.append(k)
    if failed:
        status='BLOCK'
    elif missing_need:
        status='REPLACE'
    elif unknown_global or unknown_need:
        status='REVIEW'
    elif low >= policy['threshold']:
        status='USE'
    elif high < policy['threshold']:
        status='AVOID'
    else:
        status='REVIEW'
    return {'rule_id':rule_id,'status':status,'known_score':score,'possible_score':[low,high],
            'failed_global':failed,'unknown_global':unknown_global,'missing_requires':missing_need,'unknown_requires':unknown_need,
            'unknown_weights':unknown,'reasons':reasons,'alternative':rule['alternative'],'verification':rule['verify'],
            'note':'Recomendação baseada nas premissas fornecidas; não certifica estética nem conformidade.'}


def nonblank(value):
    return isinstance(value,str) and bool(value.strip())


def validate_contract(contract):
    """Check completeness and internal consistency. Not a substitute for observation."""
    errors=[]; results=[]
    if not isinstance(contract,dict):
        return {'valid':False,'errors':['Contrato deve ser objeto'],'decisions':[]}
    for k in ('project','route','audience','primary_task','content_source','direction','layout','identity','test_plan'):
        if not nonblank(contract.get(k)):
            errors.append(f'{k}: texto obrigatório')
    decisions=contract.get('decisions')
    if not isinstance(decisions,list) or not decisions:
        errors.append('decisions: inventário não vazio obrigatório')
        return {'valid':False,'errors':errors,'decisions':results}
    seen=set()
    for i,d in enumerate(decisions):
        prefix=f'decisions[{i}]'
        if not isinstance(d,dict):
            errors.append(prefix+': objeto obrigatório'); continue
        for k in ('id','rule_id','scope','purpose','alternative','justification','verification'):
            if not nonblank(d.get(k)): errors.append(f'{prefix}.{k}: texto obrigatório')
        if nonblank(d.get('id')):
            if d['id'] in seen: errors.append(prefix+': ID duplicado')
            seen.add(d['id'])
        facts=d.get('facts')
        try:
            r=evaluate(d.get('rule_id'),facts)
        except (ValueError,TypeError) as e:
            errors.append(f'{prefix}: {e}'); continue
        results.append({'id':d.get('id'),**r})
        evidence=d.get('evidence')
        if not isinstance(evidence,dict): errors.append(prefix+': evidence deve ser objeto'); evidence={}
        for k,v in facts.items():
            if v is not None and not nonblank(evidence.get(k)):
                errors.append(f'{prefix}.evidence.{k}: justificar fato true/false')
        choice=d.get('choice')
        if choice not in ('use','replace','omit','review'):
            errors.append(prefix+': choice inválida'); continue
        if choice=='use' and r['status']!='USE':
            # Aesthetic overrides only after all global checks and minimum functional condition pass.
            exception=d.get('exception')
            allowed=(r['status']=='AVOID' and not r['unknown_global'] and not r['unknown_requires'] and not r['unknown_weights'] and
                     isinstance(exception,dict) and all(nonblank(exception.get(k)) for k in ('reason','authority','mitigation','test')))
            if not allowed: errors.append(f'{prefix}: uso incompatível com {r["status"]}; resolver premissas/bloqueios ou trocar elemento')
        if choice=='review' or (choice=='use' and r['status']=='REVIEW'):
            errors.append(f'{prefix}: revisão pendente')
    return {'valid':not errors,'errors':errors,'decisions':results}


def audit_report(report):
    """Release rubric: missing/untested gates never pass. Score is human/agent review, not an automatic aesthetic measurement."""
    errors=[]
    if not isinstance(report,dict):
        return {'approved':False,'score':None,'errors':['Relatório deve ser objeto']}
    gates=report.get('gates') if isinstance(report.get('gates'),dict) else {}
    for key in GATES:
        g=gates.get(key)
        if not isinstance(g,dict) or g.get('status')!='PASS' or not nonblank(g.get('evidence')):
            errors.append(f'Gate {key}: falhou, não executado ou sem evidência')
    ratings=report.get('ratings') if isinstance(report.get('ratings'),dict) else {}
    total=0; complete=True
    for key,w in DIMENSIONS.items():
        item=ratings.get(key)
        if not isinstance(item,dict) or type(item.get('score')) is not int or not 0<=item['score']<=5 or not nonblank(item.get('evidence')):
            errors.append(f'Dimensão {key}: nota/evidência ausente ou inválida'); complete=False; continue
        total+=item['score']*w/5
        if item['score']<4: errors.append(f'Dimensão {key}: abaixo de 4/5')
    if complete and total<85: errors.append('Pontuação abaixo de 85/100')
    return {'approved':not errors,'score':round(total,2) if complete else None,'errors':errors,'note':'Rubrica interna. A evidência deve ser verificada; aprovação não implica certificação WCAG.'}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='command',required=True)
    d=sub.add_parser('decide'); d.add_argument('rule_id'); d.add_argument('facts_json',help='Arquivo JSON com fatos booleanos/nulos')
    for name in ('contract','audit','cases'):
        x=sub.add_parser(name); x.add_argument('file')
    args=p.parse_args()
    try:
        if args.command=='decide':
            result=evaluate(args.rule_id,read_json(args.facts_json)); ok=result['status']=='USE'
        elif args.command=='contract':
            result=validate_contract(read_json(args.file)); ok=result['valid']
        elif args.command=='audit':
            result=audit_report(read_json(args.file)); ok=result['approved']
        else:
            cases=read_json(args.file)
            result=[{'id':c['id'],'expected':c['expected'],'actual':evaluate(c['rule_id'],c['facts'])['status']} for c in cases]
            ok=all(c['expected']==c['actual'] for c in result)
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 0 if ok else 1
    except (OSError,ValueError,KeyError,TypeError) as e:
        print(f'Erro: {e}',file=sys.stderr); return 2

if __name__=='__main__':
    raise SystemExit(main())
