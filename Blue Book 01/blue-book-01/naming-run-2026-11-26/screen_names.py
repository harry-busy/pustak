"""Pan-Indian notebook naming run, adapted around the user's existing finder.

Loads an unchanged copy of C:/harry/agency/domain_finder.py and actually calls
its check(name) for every .com candidate. Adds a relevant candidate pool,
thread-local evidence, rate control, response validation and resumable logs.
404 = no registration record returned, NOT trademark/registrar clearance.
No purchase, registration, login, filing or messages are performed.
"""
from __future__ import annotations
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import contextlib
import csv
from datetime import datetime, timezone
import hashlib
import importlib.util
import io
import itertools
import json
from pathlib import Path
import re
import threading
import time
import requests

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original-domain-finder.py'
spec = importlib.util.spec_from_file_location('original_finder', ORIGINAL)
legacy = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(legacy)

# Motifs are creative prompts. A generated name is not a translated word.
# Only source words explicitly documented in sources.md carry verified glosses.
FAMILIES = [
    ('lipi', 'writing', ['lip', 'lipa', 'lipo']),
    ('lekh', 'writing', ['lek', 'lekh', 'leki']),
    ('likh', 'writing', ['lik', 'likh', 'liki']),
    ('akshar', 'writing', ['aks', 'aksh', 'aksa']),
    ('rekha', 'mark', ['rek', 'rekh', 'reka']),
    ('varaq', 'page', ['var', 'varq', 'vara']),
    ('qalam', 'writing', ['qal', 'qalm', 'qala']),
    ('panna', 'page', ['pan', 'pann', 'pana']),
    ('patra', 'page', ['pat', 'patr', 'pata']),
    ('kagaz', 'page', ['kag', 'kagh', 'kaga']),
    ('syahi', 'ink', ['sya', 'syah', 'siya']),
    ('manan', 'reflection', ['man', 'mana', 'mna']),
    ('bodh', 'reflection', ['bod', 'bodh', 'bodi']),
    ('soch', 'reflection', ['soc', 'soch', 'socha']),
    ('smaran', 'memory', ['smar', 'sma', 'sami']),
    ('smriti', 'memory', ['smi', 'smir', 'smri']),
    ('yaad', 'memory', ['yad', 'yaad', 'yada']),
    ('katha', 'story', ['kat', 'kath', 'kata']),
    ('kavya', 'expression', ['kav', 'kavy', 'kava']),
    ('rachna', 'expression', ['rac', 'rach', 'raca']),
    ('srijan', 'expression', ['sri', 'srij', 'sira']),
    ('rasa', 'expression', ['ras', 'rasa', 'rasi']),
    ('dhun', 'rhythm', ['dhun', 'dhu', 'dhuna']),
    ('raag', 'rhythm', ['rag', 'raag', 'raga']),
    ('swar', 'expression', ['swar', 'sva', 'svar']),
    ('arth', 'meaning', ['art', 'arth', 'arta']),
    ('saar', 'meaning', ['sar', 'saar', 'sara']),
    ('mool', 'foundation', ['mul', 'mool', 'mula']),
    ('neev', 'foundation', ['niv', 'neev', 'niva']),
    ('sutra', 'thread', ['sut', 'sutr', 'suta']),
    ('bindu', 'mark', ['bin', 'bind', 'bina']),
    ('dhara', 'flow', ['dhar', 'dha', 'dara']),
    ('pravah', 'flow', ['prav', 'pra', 'prava']),
    ('leher', 'flow', ['leh', 'lehr', 'leha']),
    ('yatra', 'journey', ['yat', 'yatr', 'yata']),
    ('safar', 'journey', ['saf', 'safa', 'safr']),
    ('pal', 'time', ['pal', 'pala', 'pali']),
    ('kshan', 'time', ['ksha', 'ksh', 'ksan']),
    ('uday', 'light', ['uda', 'uday', 'udi']),
    ('aabha', 'light', ['abh', 'aab', 'abha']),
    ('noor', 'light', ['nur', 'noor', 'nura']),
    ('roshni', 'light', ['ros', 'rosh', 'rosha']),
    ('neel', 'colour', ['nil', 'neel', 'nila']),
    ('chhap', 'impression', ['chap', 'chha', 'chhap']),
    ('nazar', 'observation', ['naz', 'naza', 'nzar']),
    ('drish', 'observation', ['dri', 'dris', 'drish']),
    ('khayal', 'reflection', ['kha', 'khay', 'khaya']),
    ('sada', 'simplicity', ['sad', 'sada', 'sadi']),
    ('naya', 'possibility', ['nay', 'naya', 'nayi']),
    ('tala', 'rhythm', ['tal', 'tala', 'tali']),
]
SEEDS = '''lipi lekh likh aksh aksha rekha varaq waraq qalam kalam panna patra
kagaz syahi manan bodhi soch smara smira yaad katha kavya rachna srija rasa dhun
raag swar artha saar mool neev sutra bindu dhara leher yatra safar uday aabha
noor neel nazar khaya lipra lipva lipvo lipna lipri lipro lipvi lekva lekvo
lekri lekna lekro likva likvo likri likra likna akri akvi aksra aksya rekva
rekvo rekri rekna rekvi varqi varqo varqa varvi varvo qalvi qalva qalvo kalvi
kagvi kagva kagvo panvi panva panvo patvi patvo manva manvo manri manro
bodva bodvi bodro smivo smiva smavi smaro yadvi yadva yadvo kavri kavro kavva
kavvi katvi katvo kathv rasvi rasva rasvo rasya arthv arvi arvo nivra nivro
nivri sutvi sutva sutvo binva binvo bindi dharv dhavo dhavi pravvi pravu
lehva lehvi lehvo yatvi yatva yatvo safvi safva safvo palvi palvo palva
udavi udava abhra abhvi nurva nurvi nurvo roshv nilva nilvi nilvo chapv
nazvi nazva driva drivi khavi khavo sadvi sadva nayvi nayva talvi talva'''.split()
SUFFIXES = ['', 'a', 'i', 'o', 'u', 'e', 'ra', 'ri', 'ro', 'va', 'vi', 'vo',
            'na', 'ni', 'no', 'la', 'li', 'lo', 'ma', 'mi', 'mo', 'ya', 'yi',
            'yo', 'ta', 'ti', 'to', 'ka', 'ki', 'ko', 'sa', 'si', 'so']

def utcnow():
    return datetime.now(timezone.utc).isoformat()

def quality(name, theme):
    # An explicit mechanical triage score, not consumer research or legal risk.
    score = 65 + (10 if theme in {'writing', 'page', 'memory', 'reflection', 'story', 'mark'} else 3)
    score += 5 if len(name) == 5 else 2
    score += 5 if re.fullmatch(r'[bcdfghjklmnpqrstvwxyz][aeiou][bcdfghjklmnpqrstvwxyz][aeiou][a-z]?', name) else 0
    score -= 10 if re.search(r'[bcdfghjklmnpqrstvwxyz]{3}', name) else 0
    score -= 5 * sum(name.count(c) for c in 'qxz')
    score -= 4 if name.endswith(('q', 'v', 'h')) else 0
    score -= 5 if re.search(r'[aeiou]{3}', name) else 0
    return max(0, min(score, 100))

def candidates(count):
    out, seen = [], set()
    def add(name, family, theme, method):
        if not re.fullmatch(r'[a-z]{4,5}', name) or name in seen:
            return
        if not re.search('[aeiou]', name) or re.search(r'(.)\1\1', name):
            return
        seen.add(name)
        out.append(dict(name=name, letters=len(name), family=family, theme=theme,
                        method=method, triage_score=quality(name, theme),
                        meaning_status='Coined/adapted: no dictionary meaning claimed',
                        trademark_status='NOT_CLEARED', web_status='NOT_SEARCHED'))
    for name in SEEDS:
        family = next((f for f in FAMILIES if any(name.startswith(s[:3]) for s in f[2])), FAMILIES[0])
        add(name, family[0], family[1], 'editorial seed or real-word saturation baseline')
    pools = []
    for family, theme, stems in FAMILIES:
        generated = set()
        for stem in stems:
            # Reuse the existing finder's variants, sorted for reproducibility.
            for variant in sorted(set(legacy.variants(stem))):
                for suffix in SUFFIXES:
                    name = variant + suffix
                    if re.fullmatch('[a-z]{4,5}', name):
                        generated.add(name)
        ranked = sorted(generated, key=lambda n: (-quality(n, theme), n))
        # Materialize the tuples here so later iterations retain this family's
        # labels instead of closing over the final loop variables.
        pools.append(iter([(n, family, theme) for n in ranked]))
    # Round robin ensures volume does not come from one root and suffix family.
    active = list(pools)
    while len(out) < count and active:
        next_active = []
        for pool in active:
            try:
                name, family, theme = next(pool)
                add(name, family, theme, 'original finder variants + short suffix; round-robin family')
                next_active.append(pool)
            except StopIteration:
                pass
            if len(out) >= count:
                break
        active = next_active
    if len(out) < count:
        raise ValueError(f'Only generated {len(out)} candidates, requested {count}')
    return out[:count]

def write_csv(path, rows):
    rows = list(rows)
    if not rows:
        path.write_text('', encoding='utf-8')
        return
    with path.open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

class EvidenceSession:
    def __init__(self, per_second=6):
        self.local = threading.local()
        self.lock = threading.Lock()
        self.next_slot = 0.0
        self.interval = 1 / per_second
        self.rate_limited = threading.Event()
    def get(self, url, timeout=10):
        if self.rate_limited.is_set():
            self.local.record = {'url': url, 'checked_utc': utcnow(), 'http_status': None, 'exception_type': 'StoppedAfterRateLimit'}
            raise requests.ConnectionError('Stopped after registry rate limit')
        with self.lock:
            delay = max(0, self.next_slot - time.monotonic())
            self.next_slot = max(self.next_slot, time.monotonic()) + self.interval
        if delay:
            time.sleep(delay)
        if self.rate_limited.is_set():
            self.local.record = {'url': url, 'checked_utc': utcnow(), 'http_status': None, 'exception_type': 'StoppedAfterRateLimit'}
            raise requests.ConnectionError('Stopped after registry rate limit')
        if not hasattr(self.local, 'session'):
            self.local.session = requests.Session()
            self.local.session.headers.update({'User-Agent': 'BlueBookNameResearch/1.0 (read-only RDAP)'})
        self.local.record = {'url': url, 'checked_utc': utcnow()}
        try:
            response = self.local.session.get(url, timeout=timeout, allow_redirects=True)
            try:
                obj = response.json()
            except ValueError:
                obj = {}
            # Deliberately retain no registrant/contact personal information.
            self.local.record.update(http_status=response.status_code, final_url=response.url,
                                     object_class=obj.get('objectClassName'), ldh_name=obj.get('ldhName'),
                                     error_code=obj.get('errorCode'), retry_after=response.headers.get('Retry-After'))
            if response.status_code == 429:
                self.rate_limited.set()
            return response
        except requests.RequestException as exc:
            self.local.record.update(http_status=None, exception_type=type(exc).__name__)
            raise

transport = EvidenceSession()
legacy.session = transport

def check_name(name, tld='com'):
    if tld == 'com':
        # The original script's actual check function is used here.
        _, original_status = legacy.check(name)
    else:
        try:
            r = transport.get(f'https://rdap.nixiregistry.in/rdap/domain/{name}.in', timeout=10)
            original_status = 'AVAILABLE' if r.status_code == 404 else 'TAKEN' if r.status_code == 200 else f'ERROR({r.status_code})'
        except requests.RequestException as exc:
            original_status = f'ERROR({type(exc).__name__})'
    record = dict(transport.local.record)
    if original_status == 'TAKEN' and (record.get('object_class') != 'domain' or (record.get('ldh_name') or '').lower() != f'{name}.{tld}'):
        status = 'UNKNOWN_INVALID_RESPONSE'
    elif original_status == 'AVAILABLE' and record['final_url'].split('/')[2] in {'rdap.verisign.com', 'rdap.nixiregistry.in'}:
        status = 'NO_REGISTRATION_RECORD'
    elif original_status == 'TAKEN':
        status = 'REGISTERED'
    else:
        status = 'UNKNOWN_' + original_status
    return dict(name=name, domain=f'{name}.{tld}', status=status, original_status=original_status, **record)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--count', type=int, default=1200)
    parser.add_argument('--workers', type=int, default=8)
    parser.add_argument('--in-count', type=int, default=50)
    parser.add_argument('--prepare-only', action='store_true')
    args = parser.parse_args()
    pool = candidates(args.count)
    assert len({r['name'] for r in pool}) == args.count
    write_csv(HERE / 'candidates.csv', pool)
    manifest = dict(created_utc=utcnow(), original_source='C:/harry/agency/domain_finder.py',
                    original_sha256=hashlib.sha256(ORIGINAL.read_bytes()).hexdigest(),
                    wrapper_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                    candidate_count=len(pool), lengths=dict(Counter(r['letters'] for r in pool)),
                    families=dict(Counter(r['family'] for r in pool)),
                    primary_check='Original check(name) against authoritative Verisign .com RDAP',
                    interpretation='4 or 5 letters, one word; .com primary, .in follow-up',
                    trademark_scope='Official registry clearance NOT performed; separate shortlist web screen',
                    request_limit='6 requests per second overall; 8 workers by default')
    (HERE / 'manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    print(f'Prepared {len(pool)} distinct candidates; lengths {manifest["lengths"]}', flush=True)
    if args.prepare_only:
        return
    controls = [check_name('example'), check_name('bb01netcontrolnov26xqv')]
    (HERE / 'controls.json').write_text(json.dumps(controls, indent=2), encoding='utf-8')
    if [r['status'] for r in controls] != ['REGISTERED', 'NO_REGISTRATION_RECORD']:
        raise RuntimeError('Positive/negative .com controls failed; no availability inference allowed')
    results_path = HERE / 'rdap-results.jsonl'
    previous = []
    if results_path.exists():
        previous = [json.loads(line) for line in results_path.read_text(encoding='utf-8').splitlines() if line]
    completed = {r['domain'] for r in previous if not r['status'].startswith('UNKNOWN')}
    work = [r['name'] for r in pool if r['name'] + '.com' not in completed]
    print(f'Checking {len(work)} .com names ({len(completed)} previously complete)', flush=True)
    results = list(previous)
    with results_path.open('a', encoding='utf-8') as logfile, ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {executor.submit(check_name, name): name for name in work}
        rate_limited = False
        for index, future in enumerate(as_completed(futures), 1):
            result = future.result()
            results.append(result)
            logfile.write(json.dumps(result) + '\n')
            logfile.flush()
            if result.get('http_status') == 429:
                rate_limited = True
                for pending in futures:
                    pending.cancel()
                print('Registry rate limit: pending work cancelled; no circumvention', flush=True)
                break
            if index % 100 == 0 or index == len(work):
                print(f'.com progress {index}/{len(work)}: {dict(Counter(r["status"] for r in results))}', flush=True)
        if rate_limited:
            raise RuntimeError('Rate limited: resume later with a lower request rate')
    latest = {r['domain']: r for r in results}
    # One controlled retry for unknown transport/server errors, never a 429.
    for name in [r['name'] for r in pool if latest[r['name'] + '.com']['status'].startswith('UNKNOWN')]:
        result = check_name(name)
        latest[result['domain']] = result
        with results_path.open('a', encoding='utf-8') as logfile:
            logfile.write(json.dumps(result) + '\n')
    merged = []
    for candidate in pool:
        r = latest[candidate['name'] + '.com']
        merged.append(dict(**candidate, com_status=r['status'], com_checked_utc=r['checked_utc'],
                           com_http_status=r.get('http_status'), com_evidence_url=r['url']))
    write_csv(HERE / 'all-results.csv', merged)
    unregistered = sorted([r for r in merged if r['com_status'] == 'NO_REGISTRATION_RECORD'], key=lambda r: (-r['triage_score'], r['name']))
    write_csv(HERE / 'com-no-record.csv', unregistered)
    in_results = []
    if args.in_count and unregistered:
        in_controls = [check_name('google', 'in'), check_name('bb01netcontrolnov26xqv', 'in')]
        (HERE / 'in-controls.json').write_text(json.dumps(in_controls, indent=2), encoding='utf-8')
        if [r['status'] for r in in_controls] == ['REGISTERED', 'NO_REGISTRATION_RECORD']:
            with (HERE / 'in-rdap-results.jsonl').open('a', encoding='utf-8') as logfile:
                for row in unregistered[:args.in_count]:
                    result = check_name(row['name'], 'in')
                    in_results.append(result)
                    logfile.write(json.dumps(result) + '\n')
                    logfile.flush()
                    if result.get('http_status') == 429:
                        break
            write_csv(HERE / 'in-results.csv', [dict(name=r['name'], domain=r['domain'], status=r['status'], checked_utc=r['checked_utc'], url=r['url'], http_status=r.get('http_status')) for r in in_results])
        else:
            print('.in controls failed: no bulk .in checks or availability inference', flush=True)
    summary = dict(finished_utc=utcnow(), candidates=len(pool), unique_com_checks=len(merged),
                   com_counts=dict(Counter(r['com_status'] for r in merged)),
                   in_checks=len(in_results), in_counts=dict(Counter(r['status'] for r in in_results)),
                   trademark_clearances=0, note='No record is an RDAP finding, not guaranteed registrability, uniqueness or legal clearance')
    (HERE / 'summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print(json.dumps(summary, indent=2), flush=True)

if __name__ == '__main__':
    main()
