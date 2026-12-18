import json,datetime,sys,re,importlib.util,shutil
from pathlib import Path
OUT=Path(r'C:\Users\harsh\Downloads\Blue Book 01\blue-book-01\instagram-review-2026-12-06')
HERE=Path(__file__).parent
sys.path.insert(0,str(OUT))
from update_pustak_followers import publish
template=(OUT/'gallery-template.html').read_text(encoding='utf-8')
if 'function source(' not in template:
    template=template.replace('function render()', '''function source(label,url){const u=safeURL(url);return u?`<a href="${esc(u)}" target="_blank" rel="noopener noreferrer">${esc(label)} ↗</a>`:''}
function render()''')
    (OUT/'gallery-template.html').write_text(template,encoding='utf-8')

LIVE={
 'financewizardcl':('1.2M',1200000,'https://www.instagram.com/financewizardcl/reel/Dgkf7EjJlT8/','Recent original finance explainers on EPFO, gold and business inspected in the signed-in public grid on December 6. Named founder claim requires separate venture corroboration; primary creator queue.'),
 'anarchytect':('8,751',8751,'https://www.instagram.com/anarchytect/p/Dgl7dfmD32f/','Inspected December 5 original monument photographs and architectural/heritage commentary at Mehrauli Archaeological Park. Header names architect and filmmaker Rohan Shivkumar.'),
 'housesofbengaluru':('1,391',1391,'https://www.instagram.com/housesofbengaluru/p/DeRmUJ2lPgU/','Person-led visual diary by Shiron Antony and Prarthana Banikya. October 9 architecture photographs and November literary/visual collaboration inspected. Counted as one profile.'),
 'housesofbandra':('41.4K',41400,'https://www.instagram.com/housesofbandra/p/DgjYbTkCM7C/','Person-led neighbourhood photography linked to @agentgreenglass. Original December 4 street/building photograph and November visual documentation inspected.')
}
LIVE_DATES={h:'2026-12-06' for h in LIVE}
LIVE_PATCHES={}
for extra_live in sorted(HERE.glob('live-creators-confirmed*.json')):
    for h,x in json.loads(extra_live.read_text(encoding='utf-8')).items():
        LIVE[h]=(x['followers_display'],x['followers_count'],x['post'],x['note']);LIVE_DATES[h]=x['date']
        LIVE_PATCHES[h]=x.get('overrides',{})
HOLD={'priyanka.ml','surbhibagla','monalishamanna'}
data=json.loads((OUT/'prospects.json').read_text(encoding='utf-8'));by={p['handle']:p for p in data['profiles']}
(HERE/'research-existing-livechecks.json').write_text(json.dumps({'profiles':[p for p in data['profiles'] if p['handle'] in LIVE]},ensure_ascii=False,indent=2),encoding='utf-8')
corrections=json.loads((HERE/'research-film-audit.json').read_text(encoding='utf-8')).get('handle_corrections',{})
redirects=data['meta'].setdefault('review_id_redirects',{})
for oldh,newh in corrections.items():
    redirects['ig:'+oldh]='ig:'+newh
    by.pop(oldh,None)
now=datetime.datetime.now(datetime.timezone.utc).isoformat();audit=[]
for name in ['research-existing-livechecks.json','research-founders-south-west.json','research-founders-north-east.json','research-creators-india.json','research-film-story-india.json','research-film-professionals.json','research-film-root.json','research-root-overrides.json']:
    if name=='research-film-professionals.json' and '--hold-film-worker' in sys.argv:continue
    f=HERE/name
    if not f.exists():continue
    source=json.loads(f.read_text(encoding='utf-8'));rows=source if isinstance(source,list) else source.get('profiles',[])
    archive=OUT/'research';archive.mkdir(exist_ok=True)
    (archive/name).write_text(json.dumps(source,ensure_ascii=False,indent=2),encoding='utf-8')
    for x in rows:
        p=dict(x);h=p['handle'].strip().lower().lstrip('@');h=corrections.get(h,h);p.update(handle=h,id='ig:'+h,identity_key=h,instagram_url='https://www.instagram.com/'+h+'/')
        assert re.fullmatch(r'[a-z0-9._]{1,30}',h)
        if h in LIVE:
            fdisplay,fcount,post,note=LIVE[h]
            p.update(profile_checked=True,recent_content_checked=True,representative_post_url=post,content_qualification=note,date_checked=LIVE_DATES[h],qualification='qualified',followers_display=fdisplay,followers_count=fcount,followers_precision='rounded' if fdisplay.endswith(('K','M')) else 'displayed integer',followers_checked_on=LIVE_DATES[h],followers_source_url=p['instagram_url'],source_type=('Live public Instagram header plus cited public India and founder-role sources' if p['queue']=='Founders' else 'Live public Instagram header and representative visible content plus cited public India source'),profile_check_method='Signed-in public Instagram profile inspected through supported browser controls')
            p.update(LIVE_PATCHES.get(h,{}))
            p['missing_evidence']=[m for m in p.get('missing_evidence',[]) if not any(w in m.lower() for w in ['live','recent','post recency','instagram profile','public profile','followers within','dated follower','representative original','instagram identity','public-status','personal instagram','current follower','follower count','1k threshold'])]
        gaps=[]
        if p.get('qualification_hold'):gaps.append(p['qualification_hold'])
        if not p.get('profile_checked'):gaps.append('public profile confirmation')
        if not p.get('india_evidence_urls') or p.get('country')!='India':gaps.append('public India evidence')
        if not p.get('qualification_evidence_urls'):gaps.append('qualification evidence')
        if p['queue']=='Founders':
            if not all(p.get(k) for k in ['venture_name','venture_role','venture_evidence_url']):gaps.append('named venture and founder role evidence')
        else:
            if not p.get('recent_content_checked') or not (p.get('representative_post_url') or p.get('content_qualification')):gaps.append('recent original niche content')
            if p['queue']=='Cinematographers & Storytellers' and not p.get('professional_evidence_url'):gaps.append('professional portfolio or film credit')
            if p['queue']=='Cinematographers & Storytellers' and (p.get('followers_count') or 0)<1000:gaps.append('confirmed follower count of at least 1K for film queue')
        if h in HOLD and not p.get('public_visibility_reconfirmed'):gaps.append('public visibility recheck pending')
        if gaps:p['qualification']='proposed';p['missing_evidence']=list(dict.fromkeys(p.get('missing_evidence',[])+gaps))
        if p['queue']=='Cinematographers & Storytellers' and p['qualification']=='qualified':p['fit_note']=LIVE[h][3] if h in LIVE else 'Professional work is documented by the cited portfolio, credits or performances. Review the work for Pustak.'
        p.setdefault('photo','');p.setdefault('photo_rights','No portrait reuse permission established; labelled initials placeholder.')
        p['tags']=list(dict.fromkeys(t.lower() for t in p.get('tags',[])))
        if h in LIVE and p['queue']=='Founders' and p.get('youth_evidence'):
            p['tags']=list(dict.fromkeys(p['tags']+['emerging founder']+(['student founder'] if any(w in p['youth_evidence'].lower() for w in ['student','class11','btech','b.tech','college']) else [])))
        if h in {'ritturaj_life','utkarshthakurrrrr','ashu.versee','aryan.solder','khumannganba__','parthsarthi541','pratyush_swain01'} and h in LIVE:
            p['tags']=list(dict.fromkeys(p['tags']+['gen z founder']))
        old=by.get(h)
        if old and old['qualification']=='qualified' and p['qualification']!='qualified':continue
        if old and old['queue']!=p['queue']:
            if p['queue']=='Founders' and p['qualification']=='qualified':p['secondary_tags']=list(dict.fromkeys(p.get('secondary_tags',[])+['creator']))
            else:p['queue']=old['queue'];p['secondary_tags']=list(dict.fromkeys(p.get('secondary_tags',[])+[x['queue'].lower()]))
        if old and old.get('photo') and not p.get('photo'):
            for k in ['photo','photo_status','photo_source_url','photo_source_asset_url','photo_rights']:
                if k in old:p[k]=old[k]
        comparable=lambda z:{k:v for k,v in z.items() if k not in ['record_revision','research_batch']}
        if not old or comparable(old)!=comparable({**old,**p}):
            p.update(record_revision=now,research_batch=name);by[h]={**(old or {}),**p};audit.append({'handle':h,'qualification':p['qualification'],'source_file':name,'gaps':gaps})

for p in by.values():p['tags']=list(dict.fromkeys(t.lower() for t in p.get('tags',[])))
data['profiles']=sorted(by.values(),key=lambda p:(p['qualification']!='qualified',p['queue'],p['display_name'].casefold()))
data['meta']['checked_on']='2026-12-07';data['meta']['targets']={q:1000 for q in ['Founders','Creators','Cinematographers & Storytellers']}
publish(data,template)
(OUT/'last-merge-audit.json').write_text(json.dumps({'merged_at':now,'changes':audit},indent=2),encoding='utf-8')
for f in HERE.glob('live-creators-confirmed*.json'):
    shutil.copy2(f,OUT/'research'/f.name)
shutil.copy2(HERE/'research-film-audit.json',OUT/'research'/'research-film-audit.json')
shutil.copy2(__file__,OUT/'research'/'merge_pustak_research.py')
coverage=json.loads((OUT/'coverage.json').read_text(encoding='utf-8'))
lines=['# Pustak Instagram directory: continuing research','', 'Updated 7 December 2026 IST. The target is 1,000 qualified people in each of three queues. Research is incomplete.','', '| Queue | Discovered handles | Qualified | Target | Still required |','|---|---:|---:|---:|---:|']
for q,c in coverage['counts'].items():
    lines.append(f"| {q} | {c['found']} | {c['qualified']} | 1,000 | {1000-c['qualified']} |")
lines+=['',f"{coverage['distinct_instagram_profiles']} distinct discovered handles; {coverage['qualified_people']} qualified. Proposed leads are not qualified people. Figures update when research is published; see coverage.json for machine-readable coverage.",'', '## Qualification', '', 'Founders have no follower floor and need a public person-led Instagram profile, explicit public India evidence and a real named venture with founder/cofounder role evidence. Historical founder roles are flagged. Student/emerging/Gen Z evidence is recorded only when explicitly public. Creators have no follower floor and need original eligible-niche content. Professional cinematographers/storytellers currently use a 1K floor and require professional portfolio, credits or performances plus representative public work. Each identity has one primary queue; secondary roles are tags.', '', 'Followers are dated public-header observations where live verification occurred. Rounded counts are labelled. Proposed records can include secondary source estimates; those are not live verification. Header/grid inspection does not mean every video was watched or that commercial, wealth, financial or technical claims were verified.', '', 'India evidence establishes a documented Indian identity or India base; names/language do not establish nationality. Geography is recorded only where publicly stated. Coverage is still uneven and does not represent India as a whole.', '', f"Qualified portrait coverage: {coverage['photo_coverage']} packaged real portraits and {coverage['missing_portraits']} labelled initials placeholders. No invented portraits or marketing rights. Missing portrait permissions do not count as missing identity/role evidence.", '', '## Review and live additions', '', 'Keep Pustak-Instagram-Review.html at its existing location. The localhost panel checks prospects.json every10 seconds, preserving choices and the current card as new records arrive. File-open use is an offline embedded snapshot; use Load updated prospects JSON for later additions. Decisions remain browser-local under the existing storage namespace. Back up review choices before changing browser/origin or clearing storage.', '', 'Source handle corrections remove duplicate/error entries and retain earlier choices through review ID redirects. A retained choice from a corrected handle is labelled for profile recheck; export includes original_handle and needs_profile_recheck. It is not silently treated as proof that the earlier handle belonged to that person.', '', 'Both swipe directions, buttons, keyboard, undo, persistence, queue switching, export preview and mobile CSS/fallback were exercised in isolated test sessions. Actual OS download completion and physical mobile hardware were not independently confirmed. No production choices were created by testing.', '', '## Boundaries', '', 'No DMs, follows, likes, outreach, posting, account-data export, paid provider connection or spending. Private/unavailable profiles stay unqualified. Sources that block requests are stopped; no bypass. Legacy X-only leads are excluded. Research inputs and dated checks are archived in research/.']
(OUT/'RESEARCH-STATUS.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('Updated '+str(len(audit))+' records; choices untouched.')
