#!/usr/bin/env python3
"""Partial, read-only browser triage. Does not certify WCAG, usability, or appearance."""
import argparse
import json
import os
import shutil
import sys
from pathlib import Path
from urllib.parse import urlsplit

DOM_CHECK = r'''() => {
  const visible = e => !!(e.getClientRects().length) && getComputedStyle(e).visibility !== 'hidden' && getComputedStyle(e).display !== 'none';
  const name = e => {
    const aria=e.getAttribute('aria-label'); if(aria && aria.trim()) return aria.trim();
    const ids=(e.getAttribute('aria-labelledby')||'').trim().split(/\s+/).filter(Boolean);
    const ref=ids.map(id=>document.getElementById(id)?.textContent||'').join(' ').trim(); if(ref) return ref;
    const labels=Array.from(e.labels||[]).map(l=>l.textContent).join(' ').trim(); if(labels) return labels;
    if(e.matches('input[type=submit], input[type=button], input[type=reset]')) return e.value||e.type;
    if(e.matches('input[type=image]')) return e.alt||'';
    if(e.matches('button,a,[role=button],[role=link],summary')) return (e.innerText||'').trim()||Array.from(e.querySelectorAll('img[alt]')).map(i=>i.alt).join(' ').trim()||e.title||'';
    return e.title||'';
  };
  const identify=e=>e.id?`${e.tagName.toLowerCase()}#${e.id}`:e.tagName.toLowerCase()+': '+(e.outerHTML||'').slice(0,120);
  const findings=[];
  const add=(code,details,severity='review')=>findings.push({code,details,severity});
  const w=document.documentElement.clientWidth, sw=Math.max(document.documentElement.scrollWidth,document.body?.scrollWidth||0);
  if(sw>w+1) add('PAGE_OVERFLOW',`${sw}px > ${w}px`,'error');
  if(!document.documentElement.lang.trim()) add('LANG_MISSING','html lang ausente','error');
  const h1=Array.from(document.querySelectorAll('h1')).filter(visible).length;
  if(h1!==1) add('H1_COUNT',`H1 visíveis: ${h1}; verificar política editorial`);
  if(!document.querySelector('main,[role=main]')) add('MAIN_MISSING','Landmark main ausente');
  for(const e of document.querySelectorAll('button,a[href],[role=button],[role=link],input:not([type=hidden]),textarea,select,summary')) {
    if(!visible(e)) continue;
    if(!name(e)) add('NAME_HEURISTIC',identify(e));
    if(e.matches('a[href]')) {
      const href=e.getAttribute('href').trim();
      if(!href||href==='#'||href.toLowerCase().startsWith('javascript:')) add('PLACEHOLDER_LINK',identify(e));
      else if(href.startsWith('#')) {let id=href.slice(1);try{id=decodeURIComponent(id)}catch{}if(id&&!document.getElementById(id)&&!document.getElementsByName(id).length) add('BROKEN_FRAGMENT',href,'error')}
    }
  }
  for(const img of document.querySelectorAll('img')) if(visible(img)&&!img.hasAttribute('alt')) add('ALT_MISSING',identify(img),'error');
  const ids=new Set();for(const e of document.querySelectorAll('[id]')){if(ids.has(e.id))add('DUPLICATE_ID',e.id);ids.add(e.id)}
  return {viewport:w,scroll_width:sw,findings};
}'''


def browser_launch(playwright):
    exe=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium') or shutil.which('chromium-browser')
    options={'headless':True}
    if exe: options['executable_path']=exe
    return playwright.chromium.launch(**options)


def navigate(page, target):
    """Local inputs must be self-contained HTML; for relative assets use a served HTTP(S) URL."""
    p=Path(target)
    if p.is_file():
        # Browser policies may disallow file://; load the local fixture directly, with networking blocked.
        page.route('**/*',lambda route: route.abort())
        page.set_content(p.read_text(encoding='utf-8'),wait_until='load',timeout=30000)
        return None
    if urlsplit(str(target)).scheme in ('http','https'):
        return page.goto(str(target),wait_until='domcontentloaded',timeout=30000)
    raise ValueError('Forneça HTML autocontido existente ou URL HTTP(S) explícita')


def audit_page(page):
    return page.evaluate(DOM_CHECK)


def run(target,widths,screenshot_dir=None):
    from playwright.sync_api import sync_playwright
    output=[]
    if screenshot_dir: Path(screenshot_dir).mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        b=browser_launch(pw)
        try:
            for width in widths:
                page=b.new_page(viewport={'width':width,'height':900},reduced_motion='reduce')
                errors=[];failed_requests=[];page.on('pageerror',lambda error:errors.append(str(error)));page.on('requestfailed',lambda req:failed_requests.append(req.url))
                response=navigate(page,target)
                page.locator('body').wait_for();page.evaluate('document.fonts.ready')
                r=audit_page(page);r['requested_width']=width;r['page_errors']=errors
                if response and response.status>=400:r['findings'].append({'code':'HTTP_ERROR','details':str(response.status),'severity':'error'})
                if errors:r['findings'].append({'code':'PAGE_ERROR','details':errors,'severity':'error'})
                if failed_requests:r['findings'].append({'code':'REQUEST_FAILED','details':failed_requests,'severity':'review'})
                if screenshot_dir:page.screenshot(path=str(Path(screenshot_dir)/f'{width}.png'),full_page=True,animations='disabled')
                output.append(r);page.close()
        finally:b.close()
    return output


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('target');p.add_argument('--widths',nargs='+',type=int,default=[320,375,768,1024,1440,1920]);p.add_argument('--screenshots');p.add_argument('--output');a=p.parse_args()
    if any(not 200<=w<=3840 for w in a.widths):p.error('Larguras devem estar entre 200 e 3840')
    try:
        result=run(a.target,a.widths,a.screenshots)
    except Exception as e:
        print(f'Auditoria não executada/concluída: {e}',file=sys.stderr);return 2
    report={'target':a.target,'scope':'Triagem parcial DOM/viewport; revisar achados e executar testes manuais/E2E. Não certifica acessibilidade ou estética.','results':result}
    out=json.dumps(report,ensure_ascii=False,indent=2)
    if a.output:Path(a.output).write_text(out+'\n',encoding='utf-8')
    print(out)
    return 1 if any(r['findings'] for r in result) else 0

if __name__=='__main__':raise SystemExit(main())
