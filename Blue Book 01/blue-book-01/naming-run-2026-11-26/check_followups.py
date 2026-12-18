"""Read-only follow-up RDAP checks for an explicit shortlist or editorial pool."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import re
import screen_names as screening

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--tld', choices=['com', 'in'], default='in')
    parser.add_argument('--names', nargs='*')
    parser.add_argument('--limit', type=int, default=150)
    parser.add_argument('--output', default='in-editorial')
    parser.add_argument('--rate', type=float, default=0.5)
    args = parser.parse_args()
    if not 0.1 <= args.rate <= 1.0:
        raise ValueError('Follow-up rate must be between 0.1 and 1 request per second')
    screening.transport.interval = 1 / args.rate
    if not re.fullmatch('[a-z0-9-]+', args.output):
        raise ValueError('Output must be a simple file stem')
    names = args.names or screening.SEEDS
    names = list(dict.fromkeys(n.lower() for n in names if re.fullmatch('[a-z]{4,5}', n.lower())))[:args.limit]
    positive = 'google' if args.tld == 'in' else 'example'
    controls = [screening.check_name(positive, args.tld), screening.check_name('bb01netcontrolnov26xqv', args.tld)]
    (screening.HERE / f'{args.output}-controls.json').write_text(json.dumps(controls, indent=2), encoding='utf-8')
    if [r['status'] for r in controls] != ['REGISTERED', 'NO_REGISTRATION_RECORD']:
        raise RuntimeError('Control failure; do not infer availability')
    print(f'Checking {len(names)} explicit names for .{args.tld}', flush=True)
    rows = []
    with (screening.HERE / f'{args.output}.jsonl').open('w', encoding='utf-8') as logfile, ThreadPoolExecutor(max_workers=4) as executor:
        for future in as_completed([executor.submit(screening.check_name, n, args.tld) for n in names]):
            row = future.result()
            rows.append(row)
            logfile.write(json.dumps(row) + '\n')
            logfile.flush()
            if row.get('http_status') == 429:
                raise RuntimeError('Rate limited; do not retry to bypass the limit')
    screening.write_csv(screening.HERE / f'{args.output}.csv', [dict(name=r['name'], domain=r['domain'], status=r['status'], checked_utc=r['checked_utc'], http_status=r.get('http_status'), evidence_url=r['url']) for r in sorted(rows, key=lambda r:r['name'])])
    print(json.dumps(dict(count=len(rows), counts=dict(Counter(r['status'] for r in rows)), no_record=[r['name'] for r in rows if r['status']=='NO_REGISTRATION_RECORD']), indent=2), flush=True)

if __name__ == '__main__':
    main()
