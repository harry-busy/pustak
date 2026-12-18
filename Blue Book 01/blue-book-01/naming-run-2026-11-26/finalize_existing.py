"""Reconcile saved naming evidence without making network requests.

Preserves the exact checked candidate list, repairs generation-label metadata,
and joins authoritative RDAP evidence. Does not regenerate or invent checks.
"""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

parser = argparse.ArgumentParser()
parser.add_argument('run_dir')
args = parser.parse_args()
run = Path(args.run_dir).resolve()
sys.path.insert(0, str(run))
import screen_names as s

def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))

pool = read_csv(run / 'candidates.csv')
assert len(pool) == len({r['name'] for r in pool}) == 1200
assert all(4 <= len(r['name']) <= 5 and r['name'].isalpha() for r in pool)
mapping = defaultdict(list)
for family, theme, stems in s.FAMILIES:
    for stem in stems:
        variants = {stem}
        for old, new in s.legacy.SUBS:
            if old in stem:
                variants.update((stem.replace(old, new, 1), stem.replace(old, new)))
        for base in sorted(variants):
            for old, new in s.legacy.SUBS[:8]:
                if old in base:
                    variants.add(base.replace(old, new, 1))
        for variant in variants:
            for suffix in s.SUFFIXES:
                name = variant + suffix
                if 4 <= len(name) <= 5 and (family, theme) not in mapping[name]:
                    mapping[name].append((family, theme))

latest = {}
for line in (run / 'rdap-results.jsonl').read_text().splitlines():
    row = json.loads(line)
    latest[row['name']] = row
assert set(latest) == {r['name'] for r in pool}
in_latest = {}
for file in ('in-editorial.jsonl', 'in-finalists.jsonl'):
    path = run / file
    if path.exists():
        for line in path.read_text().splitlines():
            row = json.loads(line)
            old = in_latest.get(row['name'])
            if old is None or row['checked_utc'] > old['checked_utc']:
                in_latest[row['name']] = row

merged = []
for candidate in pool:
    name = candidate['name']
    families = mapping[name]
    candidate['family'] = '; '.join(f[0] for f in families) or 'unassigned seed/adaptation'
    candidate['theme'] = '; '.join(dict.fromkeys(f[1] for f in families)) or 'unassigned'
    candidate['triage_score'] = max((s.quality(name, f[1]) for f in families), default=60)
    row = latest[name]
    in_row = in_latest.get(name, {})
    merged.append(dict(**candidate, com_status=row['status'], com_checked_utc=row['checked_utc'],
                       com_http_status=row.get('http_status'), com_evidence_url=row['url'],
                       in_status=in_row.get('status', 'NOT_CHECKED'),
                       in_checked_utc=in_row.get('checked_utc', ''), in_evidence_url=in_row.get('url', '')))
s.write_csv(run / 'all-results.csv', merged)
s.write_csv(run / 'com-no-record.csv', sorted([r for r in merged if r['com_status']=='NO_REGISTRATION_RECORD'], key=lambda r:(-r['triage_score'],r['name'])))
s.write_csv(run / 'in-evidence.csv', [dict(name=r['name'], domain=r['domain'], status=r['status'], checked_utc=r['checked_utc'], http_status=r.get('http_status'), evidence_url=r['url']) for r in sorted(in_latest.values(), key=lambda r:r['name'])])
summary = dict(candidates=len(pool), lengths=dict(Counter(len(r['name']) for r in pool)),
               distinct_com_results=len(latest), com_counts=dict(Counter(r['status'] for r in latest.values())),
               distinct_in_captured_results=len(in_latest), in_counts=dict(Counter(r['status'] for r in in_latest.values())),
               trademark_clearances=0, official_india_registry='OTP/login required; not searched',
               original_source='C:/harry/agency/domain_finder.py',
               original_sha256=hashlib.sha256((run/'original-domain-finder.py').read_bytes()).hexdigest(),
               audit_note='Root/theme metadata repaired offline after a loop-variable label issue. Exact checked names and all domain responses preserved. Candidate generation is exploratory; shortlist judgments are separate.',
               scope='Four/five LETTERS, one word. No registration record is not guaranteed registrability or trademark clearance.')
(run / 'verified-summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
print(json.dumps(summary, indent=2))
