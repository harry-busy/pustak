import json, re, os, shutil, importlib.util, csv, io, collections, datetime, base64
from pathlib import Path

OUT=Path(r'C:\Users\harsh\Downloads\Blue Book 01\blue-book-01\instagram-review-2026-12-06')
COUNTS='''saptarshiux 418K
shikha.s_art 1.8M
at.my.own.krish 10.1K
subhikshavenkat 165K
manishaa47 218K
vivek.thiruvengadam 75.1K
the_oblivious_mind 1.5M
artofchai 558K
mk_goyal_art 348K
abhaycalligraphy 854K
iamnarendraraj 128K
anushkarathod98 1.4M
financewithsharan 2.9M
anuragpandey.in 4,804
sandeshyaar 95.5K
handlettering.is.fun 688K
artistishujain 372K
biswaal 210K
namrata.kumar.art 48.6K
rajshamani 13.1M
nikhilkamathcio 1.7M
mittutigi 238
nishikantpalande 133K
truartbytruptika 110K
achintya_hazra 107K
gunjandaga_arts 42.1K
maharaja_of_india 21.8K
ishitamangal 450K
mayursanap_ 435K
thatsikhinvestor 1.3M
shreyaakapoor_ 567K'''

def publish(data, template):
    assert shutil.disk_usage(OUT).free>100_000_000, 'Insufficient free space for safe staging'
    ids=set(); identities=set()
    for p in data['profiles']:
        assert p['id']=='ig:'+p['handle'] and p['id'] not in ids
        ids.add(p['id'])
        if p['qualification']=='qualified':
            assert p['identity_key'] not in identities
            identities.add(p['identity_key'])
            assert p['profile_checked'] and p['india_evidence_urls'] and p['qualification_evidence_urls']
            if p['queue']=='Founders':assert p['venture_name'] and p['venture_role'] and p['venture_evidence_url']
            else:assert p['recent_content_checked'] and (p['representative_post_url'] or p['content_qualification'])
            if p['queue']=='Cinematographers & Storytellers':assert p.get('professional_evidence_url') and (p.get('followers_count') or 0)>=1000
    data['meta']['generated_at']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    data['meta']['research_complete']=all(sum(p['queue']==q and p['qualification']=='qualified' for p in data['profiles'])>=1000 for q in ['Founders','Creators','Cinematographers & Storytellers'])
    inline=json.loads(json.dumps(data))
    for p in inline['profiles']:
        if p.get('photo') and (OUT/p['photo']).exists():p['photo_embedded']='data:image/jpeg;base64,'+base64.b64encode((OUT/p['photo']).read_bytes()).decode()
    text=template.replace('__DATE__',data['meta'].get('checked_on','2026-12-07')).replace('__DATA__',json.dumps(inline,ensure_ascii=False).replace('<','\\u003c'))
    qual=[p for p in data['profiles'] if p['qualification']=='qualified']
    report={'date':data['meta'].get('checked_on','2026-12-07'),'counts':{q:{'found':sum(p['queue']==q for p in data['profiles']),'qualified':sum(p['queue']==q for p in qual)} for q in ['Founders','Creators','Cinematographers & Storytellers']},'distinct_instagram_profiles':len(data['profiles']),'qualified_people':len(qual),'photo_coverage':sum(bool(p.get('photo')) for p in qual),'missing_portraits':sum(not p.get('photo') for p in qual),'followers_coverage':sum(bool(p.get('followers_display')) for p in qual),'qualified_niches':dict(collections.Counter(t for p in qual for t in p['tags'])),'qualified_geographies':dict(collections.Counter(p.get('state') or p.get('city') or 'India unspecified' for p in qual)),'missing_evidence_proposed':sum(p['qualification']=='proposed' for p in data['profiles'])}
    f=io.StringIO(newline='');fields=list(dict.fromkeys(k for p in data['profiles'] for k in p));w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in p.items()} for p in data['profiles'])
    payloads={'prospects.json':json.dumps(data,ensure_ascii=False,indent=2),'prospects.csv':'\ufeff'+f.getvalue(),'Pustak-Instagram-Review.html':text,'coverage.json':json.dumps(report,indent=2)}
    stage=OUT/'staging';stage.mkdir(exist_ok=True)
    for name,content in payloads.items():(stage/name).write_text(content,encoding='utf-8')
    json.loads((stage/'prospects.json').read_text(encoding='utf-8'))
    backup=OUT/'before-followers';backup.mkdir(exist_ok=True)
    for name in payloads:
        if (OUT/name).exists() and not (backup/name).exists():shutil.copy2(OUT/name,backup/name)
    for name in payloads:os.replace(stage/name,OUT/name)
    print(json.dumps(report))

if __name__=='__main__':
    data=json.loads((OUT/'prospects.json').read_text(encoding='utf-8'))
    publish(data,(OUT/'gallery-template.html').read_text(encoding='utf-8'))
