"""Build the first switching-data batch: North Carolina pilot tables and validated benchmarks."""

import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import struct
import zipfile

ELECTIONS = {'2022': '20221108', '2024': '20241105', '2026': '20261103'}
FEDERAL = re.compile(r'^(US HOUSE|US SENATE|US PRESIDENT|PRESIDENT AND VICE)', re.I)
EARLY = ('One Stop', 'Early Voting')
SHAPEFILES = {'2022': 'SBE_PRECINCTS_20220831', '2024': 'SBE_PRECINCTS_20240723'}
CLEAN_SHARE = 0.01
PEW_PAGES = {
    4: ['Overall, 68% of those who voted in the 2020 presidential election turned out to vote in the 2022 midterms.',
        'voters turned out at a higher rate in 2022 (71%) than did President Joe Biden',
        'Based on 7,041 adult citizens'],
    5: ['just 6% crossed party lines between elections or voted for third-party candidates in either election.',
        '95% of those who voted for a Republican candidate in 2018, and 92% of those who voted for a Democrat, '
        'voted for a House candidate of the same party four years later.',
        'flipping 1 or 2 percentage points to the GOP.'],
}
PEW_BENCHMARKS = [
    dict(measure='turnout_2022_among_2020_presidential_voters_pct', value=68, page=4),
    dict(measure='turnout_2022_among_2020_Trump_voters_pct', value=71, page=4),
    dict(measure='turnout_2022_among_2020_Biden_voters_pct', value=67, page=4),
    dict(measure='crossed_party_or_third_party_2020_president_to_2022_House_pct', value=6, page=5),
    dict(measure='same_party_House_2018_to_2022_among_2018_Republican_voters_pct', value=95, page=5),
    dict(measure='same_party_House_2018_to_2022_among_2018_Democratic_voters_pct', value=92, page=5),
    dict(measure='net_switching_effect_on_party_balance_pp_low', value=1, page=5),
    dict(measure='net_switching_effect_on_party_balance_pp_high', value=2, page=5),
    dict(measure='panel_adult_citizens_with_2018_2020_2022_turnout_and_choice', value=7041, page=4),
]


def pin(body):return dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest())


def encoded(value):return (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n').encode()


def csv_body(rows):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader(); writer.writerows(rows)
    return stream.getvalue().encode()


def member(path):
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if len(names) != 1:raise ValueError('Expected one native table in ' + Path(path).name)
        return archive.read(names[0])


def results(path):
    rows = list(csv.DictReader(io.StringIO(member(path).decode('utf-8')), delimiter='\t'))
    if not rows or 'Real Precinct' not in rows[0]:raise ValueError('Unexpected NC results layout')
    return rows


NUL_BLANKABLE = ('vtd_abbrv', 'voted_party_cd')


def stats(path):
    """Read an NC aggregate stats file, blanking a NUL only when it fills a known non-key blank field."""
    lines = member(path).decode('latin-1').split('\n')
    header = lines[0].rstrip('\r').split('\t')
    rows, repaired = [], Counter()
    for line in lines[1:]:
        line = line.rstrip('\r')
        if not line:continue
        fields = line.split('\t')
        if len(fields) != len(header):raise ValueError('Unexpected NC stats field count')
        if '\x00' in line:
            for index, value in enumerate(fields):
                if '\x00' not in value:continue
                if value != '\x00' or header[index] not in NUL_BLANKABLE:raise ValueError('NUL inside a data field')
                fields[index] = ''; repaired[header[index]] += 1
        rows.append(dict(zip(header, fields)))
    return rows, dict(sorted(repaired.items()))


def shapefile_keys(path, name):
    with zipfile.ZipFile(path) as archive:data = archive.read(name + '.dbf')
    count, header, width = struct.unpack('<xxxxIHH', data[:12])
    fields = [(data[i:i + 11].split(b'\x00')[0].decode(), data[i + 16]) for i in range(32, header - 1, 32)]
    keys = set()
    for index in range(count):
        record, position, values = data[header + index * width:header + (index + 1) * width], 1, {}
        for field, size in fields:
            values[field] = record[position:position + size].decode('latin-1').strip(); position += size
        keys.add((values['county_nam'].upper(), values['prec_id'].upper()))
    return keys


def pew_text(path):
    from pypdf import PdfReader
    reader = PdfReader(path)
    return {page:re.sub(r'\s+', ' ', reader.pages[page - 1].extract_text() or '').replace('\u2019', "'")
            for page in PEW_PAGES}


def build(inputs, output):
    inputs = Path(inputs)
    pins = json.loads((inputs / 'input-pins.json').read_text())
    for name, expected in pins.items():
        if pin((inputs / name).read_bytes()) != expected:raise ValueError('Changed pinned input: ' + name)
    federal, linkage, county_rows, credited, registered, defects = [], defaultdict(dict), [], [], [], {}
    real_keys, house_total, house_outside = {}, defaultdict(Counter), defaultdict(Counter)
    for year, date in ELECTIONS.items():
        rows = results(inputs / f'nc-results_pct_{date}.zip')
        real_keys[year] = {(r['County'].upper(), r['Precinct'].strip().upper()) for r in rows if r['Real Precinct'] == 'Y'}
        for row in rows:
            key = (row['County'].upper(), row['Precinct'].strip().upper())
            linkage[key]['results_' + year] = row['Real Precinct']
            if not FEDERAL.match(row['Contest Name']):continue
            early = next(row[c] for c in EARLY if c in row)
            federal.append(dict(election=year, county=key[0], precinct=key[1], real_precinct=row['Real Precinct'] == 'Y',
                                contest=row['Contest Name'], choice=row['Choice'], party=row['Choice Party'],
                                election_day=int(row['Election Day']), early_voting=int(early),
                                absentee_by_mail=int(row['Absentee by Mail']), provisional=int(row['Provisional']),
                                total_votes=int(row['Total Votes'])))
            if row['Contest Name'].upper().startswith('US HOUSE'):
                house_total[year][key[0]] += int(row['Total Votes'])
                if row['Real Precinct'] != 'Y':house_outside[year][key[0]] += int(row['Total Votes'])
        history, repaired = stats(inputs / f'nc-history_stats_{date}.zip')
        defects[f'history_stats_{date}_NUL_blanked_by_field'] = repaired
        totals = Counter()
        for row in history:
            key = (row['county_desc'].upper(), row['precinct_abbrv'].strip().upper())
            totals[key + (row['voting_method_desc'] if 'voting_method_desc' in row else row['voting_method'], row['party_cd'])] += int(row['total_voters'])
            linkage[key]['history_' + year] = True
        credited += [dict(election=year, county=c, precinct=p, voting_method=m, registered_party=party, credited_voters=v)
                     for (c, p, m, party), v in sorted(totals.items())]
        voters, repaired = stats(inputs / f'nc-voter_stats_{date}.zip')
        defects[f'voter_stats_{date}_NUL_blanked_by_field'] = repaired
        totals = Counter()
        for row in voters:
            totals[(row['county_desc'].upper(), row['precinct_abbrv'].strip().upper(), row['party_cd'])] += int(row['total_voters'])
        registered += [dict(election=year, county=c, precinct=p, registered_party=party, registered_voters=v)
                       for (c, p, party), v in sorted(totals.items())]
    shapes = {year:shapefile_keys(inputs / (name + '.zip'), name) for year, name in SHAPEFILES.items()}
    shares = {}
    for year in ELECTIONS:
        for county in sorted(house_total[year]):
            share = house_outside[year][county] / house_total[year][county]
            shares.setdefault(county, {})[year] = share
            county_rows.append(dict(election=year, county=county, us_house_votes=house_total[year][county],
                                    us_house_votes_outside_real_precincts=house_outside[year][county],
                                    outside_share=share))
    clean = {c for c, s in shares.items() if len(s) == len(ELECTIONS) and all(v < CLEAN_SHARE for v in s.values())}
    link_rows = []
    for (county, precinct), seen in sorted(linkage.items()):
        row = dict(county=county, precinct=precinct)
        for year in ELECTIONS:
            row['results_' + year] = seen.get('results_' + year, '')
            row['history_' + year] = bool(seen.get('history_' + year))
        for year in SHAPEFILES:row['boundary_file_' + year] = (county, precinct) in shapes[year]
        row['boundary_file_2026'] = 'not_acquired_source_stop'
        row['clean_county_all_votes_in_real_precincts'] = county in clean
        link_rows.append(row)
    text = pew_text(inputs / 'pew-2022-validated-REPORT.pdf')
    for page, quotes in PEW_PAGES.items():
        for quote in quotes:
            if quote not in text[page]:raise ValueError(f'Pew benchmark text not found on page {page}: {quote[:50]}')
    pew = dict(source='Pew Research Center, Republican Gains in 2022 Midterms Driven Mostly by Turnout Advantage (2023-07-12)',
               report_pdf='pew-2022-validated-REPORT.pdf', verified_quotes=PEW_PAGES, benchmarks=PEW_BENCHMARKS,
               population='adult citizens in the American Trends Panel; turnout verified in commercial voter files',
               scope='national_only', not_2026=True, chart_values_in_images_not_extracted=True)
    years = list(ELECTIONS)
    summary = dict(
        state='NC', elections=years,
        real_precincts={y:len(real_keys[y]) for y in years},
        real_precincts_in_history_stats={y:len(real_keys[y] & {(r['county'], r['precinct']) for r in link_rows if r['history_' + y]}) for y in years},
        real_precincts_in_same_year_boundary_file={y:len(real_keys[y] & shapes[y]) for y in SHAPEFILES},
        precincts_2026_with_2024_boundary_code=len(real_keys['2026'] & shapes['2024']),
        us_house_share_outside_real_precincts={y:sum(house_outside[y].values()) / sum(house_total[y].values()) for y in years},
        clean_counties=sorted(clean), clean_county_threshold=CLEAN_SHARE,
        credited_voters={y:sum(r['credited_voters'] for r in credited if r['election'] == y) for y in years},
        source_defects=defects,
        not_acquired={'2026 precinct boundaries and precinct-to-block files':
                      'listed by NC SBE but behind a recorded source stop; needs owner approval',
                      'precinct turnout-history retention counts': 'requires decision D1',
                      'CES 2026 and Pew 2026 validated studies': 'not yet published'},
        individual_records_acquired=False)
    output = Path(output); output.mkdir(parents=True)
    for name, rows in [('nc-federal-precinct-results.csv', federal), ('nc-precinct-credited-voters.csv', credited),
                       ('nc-precinct-registration.csv', registered), ('nc-precinct-linkage.csv', link_rows),
                       ('nc-county-outside-precinct-shares.csv', county_rows)]:
        (output / name).write_bytes(csv_body(rows))
    (output / 'pew-2022-validated-benchmarks.json').write_bytes(encoded(pew))
    (output / 'summary.json').write_bytes(encoded(summary))
    return summary


REPRODUCE = '''import hashlib,json,os,socket,subprocess,sys,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
pins=json.loads((root/'checksums.json').read_text())
for name,pin in pins.items():
 body=(root/name).read_bytes()
 if pin!=dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest()):raise ValueError('Changed packet member:'+name)
attempts=[]
def deny(*a,**k):
 attempts.append('external operation');raise RuntimeError('Offline replay forbids external operations')
socket.socket=socket.create_connection=socket.getaddrinfo=deny
subprocess.Popen=subprocess.run=subprocess.call=deny
os.system=os.popen=deny
sys.path.insert(0,str(root/'code'))
from scripts.switching_data_nc_pilot import build
with tempfile.TemporaryDirectory() as temporary:
 out=Path(temporary)/'results';build(root/'inputs',out)
 expected={p.name for p in (root/'results').iterdir()}
 if {p.name for p in out.iterdir()}!=expected:raise ValueError('Output inventory differs')
 for name in sorted(expected):
  if (out/name).read_bytes()!=(root/'results'/name).read_bytes():raise ValueError('Replay differs:'+name)
if attempts:raise RuntimeError('Unexpected external operations')
print(json.dumps(dict(status='pass',outputs=len(expected),external_operations=0)))
'''


def package(repository, inputs, receipts, readme, output):
    import gzip
    import tempfile
    output = Path(output); output.mkdir(parents=True)
    with tempfile.TemporaryDirectory() as temporary:
        results_dir = Path(temporary) / 'results'; build(inputs, results_dir)
        members = {'reproduce.py':REPRODUCE.encode(), 'README.txt':Path(readme).read_bytes(),
                   'fetch-receipts.jsonl':Path(receipts).read_bytes()}
        members.update({'inputs/' + p.name:p.read_bytes() for p in sorted(Path(inputs).iterdir())})
        for name in ('scripts/switching_data_nc_pilot.py', 'tests/test_switching_data_nc_pilot.py'):
            members['code/' + name] = (Path(repository) / name).read_bytes()
        members.update({'results/' + p.name:p.read_bytes() for p in sorted(results_dir.iterdir())})
        members['checksums.json'] = encoded({name:pin(body) for name, body in sorted(members.items())})
        with zipfile.ZipFile(output / 'complete-analysis.zip', 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for name, body in sorted(members.items()):
                entry = zipfile.ZipInfo(name, date_time=(2026, 12, 17, 0, 0, 0)); entry.compress_type = zipfile.ZIP_DEFLATED
                entry.external_attr = 0o644 << 16; archive.writestr(entry, body, compresslevel=9)
        for path in sorted(results_dir.glob('*.csv')):
            (output / (path.name + '.gz')).write_bytes(gzip.compress(path.read_bytes(), mtime=0))
        for name in ('summary.json', 'pew-2022-validated-benchmarks.json'):
            (output / name).write_bytes((results_dir / name).read_bytes())
    (output / 'README.txt').write_bytes(Path(readme).read_bytes())
    (output / 'fetch-receipts.jsonl').write_bytes(Path(receipts).read_bytes())
    (output / 'input-pins.json').write_bytes((Path(inputs) / 'input-pins.json').read_bytes())
    receipt = {p.name:pin(p.read_bytes()) for p in sorted(output.iterdir())}
    return receipt['complete-analysis.zip']


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    run = sub.add_parser('build')
    run.add_argument('--inputs', type=Path, required=True); run.add_argument('--output', type=Path, required=True)
    pack = sub.add_parser('package')
    for name in ('repository', 'inputs', 'receipts', 'readme', 'output'):pack.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    if args.command == 'build':print(json.dumps(build(args.inputs, args.output), sort_keys=True)[:3000])
    else:print(json.dumps(package(args.repository, args.inputs, args.receipts, args.readme, args.output)))
