"""Observed turnout by registered party and composition counterfactuals for states that publish it."""

import argparse
from collections import Counter
import csv
import gzip
import hashlib
import io
import itertools
import json
import math
from pathlib import Path
import re

from scripts.switching_data_nc_pilot import encoded, pin
from scripts.switching_nc_pilot_analysis import CES_2022, LOYALTY, OTHER_SHARE, r6

GROUPS = ('DEM', 'REP', 'OTHER')
FIPS = {'8':'CO', '21':'KY', '22':'LA', '24':'MD', '37':'NC'}
CES_REG = {'2':'DEM', '3':'REP', '1':'OTHER', '4':'OTHER'}
CES_OFFICE = {'CO':'senate', 'KY':'senate', 'LA':'senate', 'MD':'house', 'NC':'senate'}
CES_ITEMS = {'senate':('CC22_411', 'SenCand{}Party_post', 4, '5', set('678')),
             'house':('CC22_412', 'HouseCand{}Party_post', 8, '10', {'11', '12', '13'})}
MEASURES = {
    'LA':'voters credited with voting / active and inactive registrants (post-election statistics)',
    'MD':'recorded ballots including rejected / eligible voters incl. inactive and pending',
    'CO':'2022 ballots returned through Nov 13; 2026 accepted ballots / active registrants',
    'KY':'voters credited with voting / registrants on post-election rolls (unofficial)',
    'NC':'voters credited with voting / registered voters (aggregate statistics)',
}
CONTESTS = {'CO':'US Senate', 'KY':'US Senate', 'LA':'US Senate (2022 open primary-style ballot)',
            'MD':'US House statewide total (all 8 districts contested)', 'NC':'US Senate'}


def number(value):return int(float(str(value).replace(',', '')))


MIN_STATE_RESPONDENTS = 400
MAX_CALIBRATION_PP = 5.0


def shifted(margin, shift):
    """Move a net D margin on the logit scale of its implied D share, keeping it inside [-1, 1]."""
    share = min(max((margin + 1) / 2, 1e-6), 1 - 1e-6)
    return 2 / (1 + math.exp(-(math.log(share / (1 - share)) + shift))) - 1


def calibrate_logit(raw, voters, target):
    low, high = -20.0, 20.0
    for _ in range(200):
        middle = (low + high) / 2
        if sum(voters[g] * shifted(raw[g], middle) for g in raw) < target:low = middle
        else:high = middle
    return (low + high) / 2


def la(path):
    if path.suffix == '.xls':
        import xlrd
        sheet = xlrd.open_workbook(path, logfile=io.StringIO()).sheet_by_index(0)
        rows = [sheet.row_values(i) for i in range(sheet.nrows)]
    else:
        import openpyxl
        rows = list(openpyxl.load_workbook(path, read_only=True, data_only=True).worksheets[0].iter_rows(values_only=True))
    labels = [str(r[1] or '').strip() if len(r) > 1 else '' for r in rows]
    reg, vote = rows[labels.index('STATE') + 1], rows[labels.index('# VOTING')]
    if str(reg[1]).strip() != 'STATE':raise ValueError('Unexpected Louisiana statewide layout')
    out = {g:dict(registered=number(reg[c]), voted=number(vote[c])) for g, c in zip(GROUPS, (7, 11, 15))}
    if sum(v['registered'] for v in out.values()) != number(reg[3]) or sum(v['voted'] for v in out.values()) != number(vote[3]):
        raise ValueError('Louisiana parties do not sum to the statewide total')
    return out


def md(path):
    import pdfplumber
    header = 'LBE Election Day Early Voting Vote By Mail Provisional Eligible Voters TURNOUT'
    with pdfplumber.open(path) as document:lines = [l for page in document.pages for l in page.extract_text().splitlines()]
    sections, section = {}, None
    for index, line in enumerate(lines):
        if line.strip() == header:section = lines[index - 1].strip()
        elif line.startswith('TOTAL') and section:
            values = [number(x) for x in re.findall(r'[\d,]+(?=\s)', line[5:] + ' ')]
            sections[section] = dict(voted=sum(values[:4]), registered=values[4])
    total = sections.pop('Statewide')
    out = {g:dict(registered=0, voted=0) for g in GROUPS}
    for name, value in sections.items():
        group = {'Democrat':'DEM', 'Republican':'REP'}.get(name, 'OTHER')
        for key in value:out[group][key] += value[key]
    if any(sum(out[g][k] for g in GROUPS) != total[k] for k in total):raise ValueError('Maryland parties do not sum to statewide')
    return out


def co(path, sheet):
    import openpyxl
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    def table(name):
        rows = [r for r in book[name].iter_rows(values_only=True) if any(c is not None for c in r)]
        head = next(i for i, r in enumerate(rows) if r[0] in ('COUNTY', 'Voter Status'))
        return [str(c) for c in rows[head]], rows[head + 1:]
    columns, rows = table('Voter_Counts')
    active = next(r for r in rows if r[0] == 'Active')
    registered = dict(zip(columns, active))
    columns, rows = table(sheet)
    total = dict(zip(columns, next(r for r in rows if r[0] == 'Grand Total')))
    parties = [c for c in columns if c not in ('COUNTY', 'Grand Total', 'None') and not c.startswith('VOTER COUNT')]
    out = {g:dict(registered=0, voted=0) for g in GROUPS}
    for party in parties:
        group = party if party in ('DEM', 'REP') else 'OTHER'
        out[group]['voted'] += number(total[party]); out[group]['registered'] += number(registered.get(party) or 0)
    if sum(v['voted'] for v in out.values()) != number(total['Grand Total']):raise ValueError('Colorado parties do not sum')
    return out


def ky(path):
    import pdfplumber
    with pdfplumber.open(path) as document:text = document.pages[0].extract_text().splitlines()
    line = next(l for l in text if l.startswith('All Ages'))
    values = [number(x) for x in re.findall(r'\d[\d,]*(?=\s)', line + ' ')]
    out = {g:dict(registered=values[2 + 2 * i], voted=values[3 + 2 * i]) for i, g in enumerate(GROUPS)}
    if sum(v['registered'] for v in out.values()) != values[0] or sum(v['voted'] for v in out.values()) != values[1]:
        raise ValueError('Kentucky parties do not sum to the statewide total')
    return out


def margins(inputs):
    out = {}
    with open(inputs / 'medsl-1976-2024-senate-state.tab', encoding='utf-8', errors='replace', newline='') as stream:
        dialect = csv.Sniffer().sniff(stream.read(4096), delimiters=',\t'); stream.seek(0)
        for row in csv.DictReader(stream, dialect=dialect):
            if row['year'] == '2022' and row['state_po'] in ('CO', 'KY', 'LA', 'NC') and row['stage'] == 'GEN' and row['special'] == 'False':
                party = {'DEMOCRAT':1, 'REPUBLICAN':-1}.get(row['party_simplified'], 0)
                out.setdefault((row['state_po'], '2022'), 0); out[row['state_po'], '2022'] += party * number(row['candidatevotes'])
    with open(inputs / 'md-GG22_CongressionalBreakDown.csv', encoding='utf-8-sig', newline='') as stream:
        rows = list(csv.DictReader(stream)); columns = [c for c in rows[0] if c.startswith('Congressional District')]
        out['MD', '2022'] = sum({'DEM':1, 'REP':-1}.get(r['Party'], 0) * sum(number(r[c]) for c in columns if (r[c] or '').strip())
                               for r in rows if r['Office Name'] == 'U.S. Congress')
    races = json.loads(gzip.decompress((inputs / 'runtime-congressional-results.json.gz').read_bytes()))['races']
    races = list(races.values()) if isinstance(races, dict) else races
    for race in races:
        state, chamber = race.get('state_code'), race.get('chamber')
        if (chamber == 'senate' and state in ('CO', 'KY', 'LA', 'NC')) or (chamber == 'house' and state == 'MD'):
            if race.get('status') != 'reported':raise ValueError('Unreported 2026 race used')
            out.setdefault((state, '2026'), 0); out[state, '2026'] += race['D'] - race['R']
    return out


def extract_ces_cells(path):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != CES_2022['sha256']:raise ValueError('Changed CES 2022 file')
    weight, net, count = Counter(), Counter(), Counter()
    with open(path, encoding='utf-8-sig', newline='') as stream:
        for row in csv.DictReader(stream):
            state = FIPS.get(row['inputstate'])
            if (not state or row['TS_g2022'] not in set('123456') or row['CC22_360'] not in CES_REG
                    or row['vvweight_post'] in ('', 'NA')):continue
            item, slot, slots, other, skip = CES_ITEMS[CES_OFFICE[state]]
            vote = row[item]
            if vote in skip or vote in ('', 'NA'):continue
            if vote == other:party = 0
            elif vote.isdigit() and 1 <= int(vote) <= slots:
                party = {'Democratic':1, 'Republican':-1}.get(row[slot.format(vote)], 0)
            else:continue
            cell = (state, CES_REG[row['CC22_360']]); value = float(row['vvweight_post'])
            weight[cell] += value; net[cell] += value * party; count[cell] += 1
    return [dict(state=s, party=g, respondents=count[s, g], weight=r6(weight[s, g]), weighted_net_d=r6(net[s, g]))
            for s in sorted(set(FIPS.values())) for g in GROUPS]


def decompose(state, groups22, groups26, margin22, margin26, cells):
    v22 = {g:groups22[g]['voted'] for g in GROUPS}; v26 = {g:groups26[g]['voted'] for g in GROUPS}
    t22, t26 = sum(v22.values()), sum(v26.values())
    observed = 100 * (margin26 / t26 - margin22 / t22)
    scan = []
    for d_loyal, r_loyal in itertools.product(LOYALTY, LOYALTY):
        m = {'DEM':2 * d_loyal - 1 + OTHER_SHARE, 'REP':-(2 * r_loyal - 1 + OTHER_SHARE)}
        m['OTHER'] = (margin22 - v22['DEM'] * m['DEM'] - v22['REP'] * m['REP']) / v22['OTHER']
        if -1 <= m['OTHER'] <= 1:scan.append(100 * (sum(v26[g] * m[g] for g in GROUPS) / t26 - margin22 / t22))
    survey = {c['party']:c for c in cells if c['state'] == state}
    raw = {g:survey[g]['weighted_net_d'] / survey[g]['weight'] for g in GROUPS}
    shift = calibrate_logit(raw, v22, margin22)
    held = {g:shifted(raw[g], shift) for g in GROUPS}
    ces = 100 * (sum(v26[g] * held[g] for g in GROUPS) / t26 - margin22 / t22)
    additive = 100 * (margin22 - sum(v22[g] * raw[g] for g in GROUPS)) / t22
    respondents = sum(survey[g]['respondents'] for g in GROUPS)
    reliable = respondents >= MIN_STATE_RESPONDENTS and abs(additive) <= MAX_CALIBRATION_PP
    return dict(state=state, contest=CONTESTS[state], margin_2022_pp=r6(100 * margin22 / t22), margin_2026_pp=r6(100 * margin26 / t26),
                observed_change_pp=r6(observed), scan_cases=len(scan),
                scan_turnout_composition_min_pp=r6(min(scan)) if scan else None,
                scan_turnout_composition_max_pp=r6(max(scan)) if scan else None,
                scan_status='feasible' if scan else '90-97% party loyalty cannot reproduce the 2022 result; registration does not track vote choice',
                ces_respondents=respondents, ces_uncalibrated_gap_pp=r6(additive), ces_logit_calibration_shift=r6(shift),
                ces_calibrated_group_net_d={g:r6(held[g]) for g in GROUPS},
                ces_turnout_composition_pp=r6(ces), ces_within_group_vote_choice_pp=r6(observed - ces),
                ces_turnout_share_of_change_pct=r6(100 * ces / observed) if observed else None,
                ces_reliability='adequate' if reliable else
                f'low: fewer than {MIN_STATE_RESPONDENTS} respondents or survey misses 2022 result by over {MAX_CALIBRATION_PP} points')


def build(inputs, output):
    inputs = Path(inputs)
    for name, expected in json.loads((inputs / 'input-pins.json').read_text()).items():
        if pin((inputs / name).read_bytes()) != expected:raise ValueError('Changed pinned input: ' + name)
    groups = {('LA', '2022'):la(inputs / 'la-2022_1108_sta.xls'), ('LA', '2026'):la(inputs / 'la-2026_1103_sta.xlsx'),
              ('MD', '2022'):md(inputs / 'md-2022-official-by-party-and-county.pdf'),
              ('MD', '2026'):md(inputs / 'md-2026-official-by-party-and-county.pdf'),
              ('CO', '2022'):co(inputs / 'co-2022-election-activity-20221113.xlsx', 'All_Returned_Ballots_By_County'),
              ('CO', '2026'):co(inputs / 'co-2026-general-election-activity-final.xlsx', 'All_Accepted_Ballots_By_County'),
              ('KY', '2022'):ky(inputs / 'ky-2022-turnout-age-sex-party.pdf'),
              ('KY', '2026'):ky(inputs / 'ky-2026-turnout-age-gender-party.pdf')}
    with open(inputs / 'nc-turnout-by-registered-party.csv', newline='') as stream:
        for row in csv.DictReader(stream):
            if row['election'] in ('2022', '2026'):
                g = groups.setdefault(('NC', row['election']), {k:dict(registered=0, voted=0) for k in GROUPS})
                part = g[row['registered_party'] if row['registered_party'] in ('DEM', 'REP') else 'OTHER']
                part['registered'] += int(row['registered']); part['voted'] += int(row['credited_voters'])
    contest = margins(inputs)
    with open(inputs / 'nc-senate-2022-2026-margins.json') as stream:
        nc = json.load(stream); contest['NC', '2022'], contest['NC', '2026'] = nc['2022'], nc['2026']
    with open(inputs / 'ces2022-validated-state-party-cells.csv', newline='') as stream:
        cells = [dict(r, respondents=int(r['respondents']), weight=float(r['weight']), weighted_net_d=float(r['weighted_net_d']))
                 for r in csv.DictReader(stream)]
    turnout = [dict(state=s, election=y, registered_party=g, registered=v[g]['registered'], voted=v[g]['voted'],
                    turnout_pct=r6(100 * v[g]['voted'] / v[g]['registered']), measure=MEASURES[s])
               for (s, y), v in sorted(groups.items()) for g in GROUPS]
    states = sorted({s for s, _ in groups})
    swings = [decompose(s, groups[s, '2022'], groups[s, '2026'], contest[s, '2022'], contest[s, '2026'], cells) for s in states]
    output = Path(output); output.mkdir(parents=True)
    for name, rows in (('party-turnout-by-state.csv', turnout), ('swing-decomposition-by-state.csv', swings)):
        stream = io.StringIO(newline=''); writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader(); writer.writerows(rows); (output / name).write_bytes(stream.getvalue().encode())
    def gap(s, y):
        g = groups[s, y]; return 100 * (g['DEM']['voted'] / g['DEM']['registered'] - g['REP']['voted'] / g['REP']['registered'])
    summary = dict(states=states, dem_minus_rep_turnout_gap_pp={s:{y:r6(gap(s, y)) for y in ('2022', '2026')} for s in states},
                   ces_turnout_composition_pp={r['state']:r['ces_turnout_composition_pp'] for r in swings},
                   observed_change_pp={r['state']:r['observed_change_pp'] for r in swings},
                   registered_party_is_not_vote_choice=True, within_group_includes_switching_and_candidate_effects=True,
                   individual_records_used=False, unofficial_or_preliminary=['KY turnout reports', 'CO 2022 returned ballots',
                                                                           '2026 contest counts from source-verified feeds'])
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
from scripts.switching_party_turnout_states import build
with tempfile.TemporaryDirectory() as temporary:
 out=Path(temporary)/'results';build(root/'inputs',out)
 expected={p.name for p in (root/'results').iterdir()}
 if {p.name for p in out.iterdir()}!=expected:raise ValueError('Output inventory differs')
 for name in sorted(expected):
  if (out/name).read_bytes()!=(root/'results'/name).read_bytes():raise ValueError('Replay differs:'+name)
if attempts:raise RuntimeError('Unexpected external operations')
print(json.dumps(dict(status='pass',outputs=len(expected),external_operations=0)))
'''
CODE = ('scripts/switching_party_turnout_states.py', 'scripts/switching_nc_pilot_analysis.py',
        'scripts/switching_data_nc_pilot.py', 'tests/test_switching_party_turnout_states.py')


def package(repository, inputs, readme, output):
    import tempfile
    import zipfile
    output = Path(output); output.mkdir(parents=True)
    with tempfile.TemporaryDirectory() as temporary:
        results_dir = Path(temporary) / 'results'; build(inputs, results_dir)
        members = {'reproduce.py':REPRODUCE.encode(), 'README.txt':Path(readme).read_bytes()}
        members.update({'inputs/' + p.name:p.read_bytes() for p in sorted(Path(inputs).iterdir())})
        members.update({'code/' + name:(Path(repository) / name).read_bytes() for name in CODE})
        members.update({'results/' + p.name:p.read_bytes() for p in sorted(results_dir.iterdir())})
        members['checksums.json'] = encoded({name:pin(body) for name, body in sorted(members.items())})
        with zipfile.ZipFile(output / 'complete-analysis.zip', 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for name, body in sorted(members.items()):
                entry = zipfile.ZipInfo(name, date_time=(2026, 12, 17, 0, 0, 0)); entry.compress_type = zipfile.ZIP_DEFLATED
                entry.external_attr = 0o644 << 16; archive.writestr(entry, body, compresslevel=9)
        for path in sorted(results_dir.iterdir()):(output / path.name).write_bytes(path.read_bytes())
    (output / 'README.txt').write_bytes(Path(readme).read_bytes())
    (output / 'input-pins.json').write_bytes((Path(inputs) / 'input-pins.json').read_bytes())
    return pin((output / 'complete-analysis.zip').read_bytes())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    run = sub.add_parser('build'); run.add_argument('--inputs', type=Path, required=True); run.add_argument('--output', type=Path, required=True)
    ex = sub.add_parser('extract-ces'); ex.add_argument('--ces', type=Path, required=True); ex.add_argument('--output', type=Path, required=True)
    pack = sub.add_parser('package')
    for name in ('repository', 'inputs', 'readme', 'output'):pack.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    if args.command == 'package':print(json.dumps(package(args.repository, args.inputs, args.readme, args.output)))
    elif args.command == 'extract-ces':
        rows = extract_ces_cells(args.ces); stream = io.StringIO(newline='')
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
        args.output.write_bytes(stream.getvalue().encode()); print(json.dumps(rows))
    else:print(json.dumps(build(args.inputs, args.output), sort_keys=True))
