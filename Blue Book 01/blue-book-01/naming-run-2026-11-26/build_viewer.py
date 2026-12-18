"""Build an offline, searchable view of the actual 1,200-name results."""
import csv
import html
import json
from pathlib import Path
import sys

run = Path(sys.argv[1]).resolve()
with (run/'all-results.csv').open(encoding='utf-8-sig', newline='') as handle:
    rows = list(csv.DictReader(handle))
summary = json.loads((run/'verified-summary.json').read_text())
preferred = ['sutvi','kagvi','udahi','sutvo','lekvo','lipvo']
rows.sort(key=lambda r:(preferred.index(r['name']) if r['name'] in preferred else 99, -int(r['triage_score']), r['name']))
data = json.dumps(rows, ensure_ascii=False).replace('</','<\/')
page = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Blue Book — 1,200 name checks</title><style>
:root{font-family:system-ui,sans-serif;color:#16213d;background:#f5f6fb}body{max-width:1220px;margin:0 auto;padding:36px 22px}h1{font-size:clamp(28px,4vw,46px);letter-spacing:-.04em;margin-bottom:10px}p{max-width:960px;line-height:1.6}.badge{display:inline-block;padding:8px 12px;background:#e5ebff;color:#1941b3;border-radius:8px;margin:4px}.caution{padding:16px;background:#fff5d8;border-left:4px solid #bc8500}a{color:#1941b3}.controls{display:flex;gap:12px;flex-wrap:wrap;margin:24px 0}input,select{font:inherit;padding:12px;border:1px solid #b7bed1;border-radius:8px}input{flex:1;min-width:220px}.tablewrap{overflow:auto;background:#fff;border:1px solid #d8ddec;border-radius:12px}table{border-collapse:collapse;width:100%;text-align:left}th,td{padding:12px 14px;border-bottom:1px solid #e5e8f0;white-space:nowrap}th{background:#eaf0ff;position:sticky;top:0}td:first-child{font-size:18px;font-weight:700}.good{color:#116238}.muted{color:#626e88}.top{background:#f0f4ff}small{display:block;white-space:normal;max-width:250px;font-weight:400;font-size:12px;color:#59657d}button{font:inherit;padding:10px 14px;border-radius:8px;border:1px solid #b7bed1;background:white;cursor:pointer}
</style><body><p>BLUE BOOK 01 / INTERNAL NAMING RESEARCH / 26 NOVEMBER 2026</p><h1>1,200 names. Actual registry checks.</h1>
<p><span class="badge">242 four-letter · 958 five-letter</span><span class="badge">68 .com no-record results</span><span class="badge">1,132 .com registered</span><span class="badge">0 trademark clearances</span></p>
<p class="caution"><strong>“No record” means the official registry returned no registration record at the saved time.</strong> It does not guarantee purchase availability, price, social handles, unique use or trademark clearance. All names remain unapproved. The .in pass is partial; rate limits and missing checks remain visible.</p>
<p><strong>First names to review:</strong> SUTVI, KAGVI and UDAHI. These are adapted/coined candidates, with no dictionary meaning claimed. <a href="../10-NAMING-SCREENING-1200.md">Read the recommendation, evidence and limits</a> · <a href="all-results.csv">Download all results</a> · <a href="com-no-record.csv">Download 68 .com no-record results</a> · <a href="verified-summary.json">Audit summary</a></p>
<div class="controls"><label>Find a name or root <input id="search" type="search" placeholder="Name, root family, theme…"></label><label>Show <select id="filter"><option value="all">All 1,200</option><option value="com">.com no record</option><option value="both">.com + .in no record</option><option value="in">.in no record</option><option value="top">Six editorial review candidates</option></select></label><button id="reset">Reset</button></div><p id="count" aria-live="polite"></p>
<div class="tablewrap"><table><thead><tr><th scope="col">Candidate</th><th scope="col">Letters</th><th scope="col">Inspiration family</th><th scope="col">.com registry</th><th scope="col">.in registry</th><th scope="col">Trademark</th></tr></thead><tbody id="results"></tbody></table></div>
<p class="muted">The existing agency finder was preserved and its actual check function used for .com. Generated names were checked before editorial filtering. Displayed root families are generation provenance, not verified translations. No registration or filing occurred.</p>
<script>const data=DATA;const topNames=['sutvi','kagvi','udahi','sutvo','lekvo','lipvo'];const tbody=document.querySelector('#results');
function label(status){return status==='NO_REGISTRATION_RECORD'?'No record':status==='REGISTERED'?'Registered':status==='NOT_CHECKED'?'Not checked':'Unknown / limited'}
function render(){const q=document.querySelector('#search').value.trim().toLowerCase(),filter=document.querySelector('#filter').value;const visible=data.filter(r=>(!q||(r.name+' '+r.family+' '+r.theme).toLowerCase().includes(q))&&(filter==='all'||filter==='com'&&r.com_status==='NO_REGISTRATION_RECORD'||filter==='both'&&r.com_status==='NO_REGISTRATION_RECORD'&&r.in_status==='NO_REGISTRATION_RECORD'||filter==='in'&&r.in_status==='NO_REGISTRATION_RECORD'||filter==='top'&&topNames.includes(r.name)));tbody.replaceChildren();for(const r of visible){const tr=document.createElement('tr');if(topNames.includes(r.name))tr.className='top';for(const value of [r.name.toUpperCase(),r.letters,r.family,label(r.com_status),label(r.in_status),'Not cleared']){const td=document.createElement('td');td.textContent=value;if(value==='No record')td.className='good';tr.append(td)}tbody.append(tr)}document.querySelector('#count').textContent=visible.length+' names shown · '+data.length+' distinct names checked for .com';}
document.querySelector('#search').addEventListener('input',render);document.querySelector('#filter').addEventListener('change',render);document.querySelector('#reset').addEventListener('click',()=>{document.querySelector('#search').value='';document.querySelector('#filter').value='all';render()});render();</script></body></html>'''.replace('DATA',data)
(run/'index.html').write_text(page,encoding='utf-8')
print('Built offline viewer for',len(rows),'actual candidate rows')
