"""Check traceability and financial context, not source truth or full coverage."""
import json
import sys
from datetime import date
from urllib.parse import urlparse

STATES={'verified','seller_claim','reported','customer_report','derived','proposed','unknown'}
CORE_TOPICS={'identity','financials','products','manufacturing','logistics','website','marketing','reviews','funding','valuation','growth','social'}

def check(data):
    errors=[]
    def require(ok,message):
        if not ok: errors.append(message)
    def isdate(value):
        try: date.fromisoformat(value); return True
        except (TypeError,ValueError): return False
    require(isdate(data.get('as_of')),'as_of must be an ISO date')
    require(data.get('mode') in {'business','editorial','combined'},'mode must be business, editorial or combined')
    brands=set(data.get('brands',[]))
    require(bool(brands),'brands must be nonempty')
    sources={}
    for s in data.get('sources',[]):
        key=s.get('id')
        require(bool(key) and key not in sources,f'duplicate/missing source id: {key}')
        sources[key]=s
        require(urlparse(s.get('url','')).scheme in {'http','https'},f'{key}: needs http(s) URL')
        require(isdate(s.get('accessed')),f'{key}: needs accessed date')
        require(bool(s.get('title')) and bool(s.get('evidence_type')),f'{key}: needs title and evidence_type')
    claims={}
    for c in data.get('claims',[]):
        key=c.get('id')
        require(bool(key) and key not in claims,f'duplicate/missing claim id: {key}')
        claims[key]=c
        require(c.get('brand') in brands,f'{key}: unknown brand')
        require(bool(c.get('topic')) and bool(c.get('statement')),f'{key}: missing topic or statement')
        state=c.get('status')
        require(state in STATES,f'{key}: invalid evidence state')
        require(isdate(c.get('observed_at')),f'{key}: missing observation date')
        refs=c.get('source_ids',[])
        require(isinstance(refs,list),f'{key}: source_ids must be list')
        if not isinstance(refs,list): refs=[]
        for ref in refs: require(ref in sources,f'{key}: missing source {ref}')
        if state not in {'unknown','proposed'}: require(bool(refs),f'{key}: factual/derived claim needs sources')
        if state=='unknown': require(bool(c.get('limitation')),f'{key}: unknown needs limitation')
        if state=='derived': require(bool(c.get('method')),f'{key}: derived needs method')
        if state=='proposed': require(bool(c.get('assumptions')),f'{key}: proposed needs assumptions')
        if c.get('topic')=='financials' and c.get('value') is not None:
            for field in ['unit','period','entity','scope']:
                require(bool(c.get(field)),f'{key}: numeric financial claim needs {field}')
    coverage=data.get('coverage',[])
    require(bool(coverage),'coverage must be nonempty')
    for row in coverage:
        label=f"{row.get('brand')}/{row.get('topic')}"
        require(row.get('brand') in brands,f'{label}: coverage brand missing')
        require(row.get('status') in {'covered','limited','not_applicable'},f'{label}: invalid coverage status')
        for key in row.get('claim_ids',[]): require(key in claims,f'{label}: missing claim {key}')
        if row.get('status')!='covered': require(bool(row.get('limitation')),f'{label}: needs limitation')
    for brand in brands:
        found={row.get('topic') for row in coverage if row.get('brand')==brand}
        for topic in CORE_TOPICS-found:
            errors.append(f'{brand}/{topic}: missing coverage row; record an explicit gap if unavailable')
    return errors

if __name__=='__main__':
    if len(sys.argv)!=2: raise SystemExit('Usage: python check_research.py evidence-ledger.json')
    with open(sys.argv[1],encoding='utf-8-sig') as stream: data=json.load(stream)
    issues=check(data)
    if issues:
        print('\n'.join(issues));raise SystemExit(1)
    print(f"PASS: {len(data.get('claims',[]))} claims, {len(data.get('sources',[]))} sources, {len(data.get('coverage',[]))} coverage rows; traceability only.")
