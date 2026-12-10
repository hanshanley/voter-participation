"""Reduce permitted survey originals to nonpartisan state/group sufficient statistics."""

import csv
import io
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
import zipfile


INCOME = ('Under $30,000', '$30,000-$49,999', '$50,000-$99,999',
          '$100,000-$149,999', '$150,000 or more', 'Income not supplied')
CPS_INCOME = {**dict.fromkeys(range(1, 9), INCOME[0]),
              **dict.fromkeys(range(9, 12), INCOME[1]),
              **dict.fromkeys(range(12, 15), INCOME[2]), 15: INCOME[3], 16: INCOME[4]}
CPS_FIELDS = {'month': (16, 17), 'year': (18, 21), 'income': (39, 40),
              'state': (93, 94), 'age': (122, 123), 'sex': (129, 130),
              'education': (137, 138), 'race': (139, 140), 'hispanic': (157, 158),
              'person_type': (161, 162), 'citizenship': (172, 173),
              'weight': (613, 622), 'income_allocation': (932, 933)}
EDUCATION = {**dict.fromkeys(range(31, 35), 'Less than 9th grade'),
             **dict.fromkeys(range(35, 39), '9th-12th grade, no diploma'),
             39: 'High school / GED',
             **dict.fromkeys(range(40, 43), "Some college / associate's degree"),
             **dict.fromkeys(range(43, 47), "Bachelor's degree or more")}
STATE_CODES = dict(zip(
    '01 02 04 05 06 08 09 10 11 12 13 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 44 45 46 47 48 49 50 51 53 54 55 56'.split(),
    'AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY'.split()))
MISSING = ('', 'NA')


def cps_groups(row):
    income = row['income']
    if income not in CPS_INCOME and income not in (-1, -2, -3, -9, 0):
        raise ValueError('Unrecognized native HEFAMINC code')
    age = row['age']
    race = {1: 'White', 2: 'Black', 4: 'Asian'}.get(row['race'], 'Other')
    if (not 18 <= age <= 85 or row['sex'] not in (1, 2)
            or row['education'] not in EDUCATION or not 1 <= row['race'] <= 26
            or row['hispanic'] not in (1, 2)):
        raise ValueError('Unexpected CPS adult-citizen demographic code')
    return {'age': ('18-24' if age < 25 else '25-44' if age < 45 else '45-64' if age < 65 else '65+'),
            'sex': {1: 'Male', 2: 'Female'}[row['sex']], 'education': EDUCATION[row['education']],
            'race': ('Hispanic, any race' if row['hispanic'] == 1 else race + ', non-Hispanic'),
            'income': CPS_INCOME.get(income, INCOME[-1])}


def add(tally, outcome, weight, *, raw=1, reference=True):
    if not math.isfinite(weight) or weight <= 0:
        raise ValueError('Nonpositive source weight')
    if reference:
        tally['reference_n'] += raw
        tally['reference_weight'] += weight
    tally['n'] += raw
    tally['weight'] += weight
    tally['weight_squared'] += weight * weight
    tally[outcome + '_n'] += raw
    tally[outcome + '_weight'] += weight


def cps_reduce(archive_body, year):
    if year not in (2018, 2020, 2022, 2024):
        raise ValueError('Unqualified CPS year')
    fields = dict(CPS_FIELDS, voted=(1001, 1002) if year < 2022 else (1003, 1004))
    expected_width = 1018 if year < 2022 else 1020
    cells, audit, allocations = defaultdict(Counter), Counter(), defaultdict(Counter)
    with zipfile.ZipFile(io.BytesIO(archive_body)) as archive:
        if archive.namelist() != [f'nov{year % 100}pub.dat']:
            raise ValueError('Unexpected CPS original members')
        with archive.open(archive.namelist()[0]) as stream:
            for line in stream:
                audit['source_records'] += 1
                line = line.rstrip(b'\r\n')
                if len(line) != expected_width:
                    raise ValueError('Unexpected CPS record width')
                row = {k: int(line[a - 1:b]) for k, (a, b) in fields.items()}
                if row['month'] != 11 or row['year'] != year:
                    raise ValueError('Wrong CPS election')
                if row['age'] < 18 or row['person_type'] != 2 or row['citizenship'] not in (1, 2, 3, 4):
                    audit['outside_civilian_adult_citizen_universe'] += 1
                    continue
                if row['weight'] < 0:
                    raise ValueError('Negative final person weight')
                if row['weight'] == 0:
                    audit['zero_weight'] += 1
                    continue
                if row['voted'] not in (1, 2, -1, -2, -3, -9):
                    raise ValueError('Unrecognized CPS voting response')
                outcome = {1: 'positive', 2: 'nonvote'}.get(row['voted'], 'unknown')
                state, groups = STATE_CODES[f"{row['state']:02d}"], cps_groups(row)
                audit['included_records'] += 1
                for scope in (state, 'US'):
                    add(cells[(scope, 'overall', 'All')], outcome, row['weight'])
                    for dimension, group in groups.items():
                        add(cells[(scope, dimension, group)], outcome, row['weight'])
                    allocations[(scope, groups['income'])][str(row['income_allocation'])] += 1
    rows = materialize(cells, year, 'CPS', scale=10000)
    return rows, {'year': year, 'audit': dict(audit),
                  'native_income_allocation_code_counts': [dict(state=s, group=g, codes=dict(v))
                                                         for (s, g), v in sorted(allocations.items())]}


def conservative_ces_outcome(row, year):
    status, vote = row['TS_voterstatus'], row[f'TS_g{year}']
    registration, report = row['votereg_post'], row[f'CC{year % 100}_401']
    if status not in (*MISSING, '1') or vote not in (*MISSING, *map(str, range(1, 8))):
        raise ValueError('Unrecognized validated CES participation code')
    if registration not in (*MISSING, '1', '2', '3') or report not in (*MISSING, '1', '2', '3', '4', '5'):
        raise ValueError('Unrecognized CES post-wave response')
    if status == '1':
        return 'unknown' if vote in MISSING else 'record_nonvote' if vote == '7' else 'positive'
    if vote not in MISSING:
        raise ValueError('Unmatched respondent has a voting-history code')
    if registration == '2' and report == '5':
        return 'unknown'
    if registration == '2' or report in ('1', '2', '3', '4'):
        return 'assumed_nonvote'
    return 'unknown'


def ces_reduce(path, year, religion_labels):
    cells, audit = defaultdict(Counter), Counter()
    with Path(path).open(newline='') as stream:
        for row in csv.DictReader(stream):
            audit['source_records'] += 1
            if row['cit1'] not in (*MISSING, '1', '2'):
                raise ValueError('Unexpected direct citizenship response')
            if row['cit1'] != '1':
                audit['citizenship_missing' if row['cit1'] in MISSING else 'reported_noncitizen'] += 1
                continue
            code = row['religpew']
            if code not in MISSING and code not in religion_labels:
                raise ValueError('Unqualified native religious response')
            group = 'Religion not supplied' if code in MISSING else religion_labels[code]
            state = STATE_CODES[row['inputstate'].zfill(2)]
            weight = float(row['commonweight'])
            if not math.isfinite(weight) or weight <= 0:
                raise ValueError('Invalid adult reference weight')
            keys = [(s, d, g) for s in (state, 'US') for d, g in [('overall', 'All'), ('religion', group)]]
            for key in keys:
                cells[key]['reference_n'] += 1
                cells[key]['reference_weight'] += weight
            if row['commonpostweight'] in MISSING:
                audit['citizens_without_postwave_weight'] += 1
                continue
            outcome = conservative_ces_outcome(row, year)
            post = float(row['commonpostweight'])
            audit['included_postwave_citizens'] += 1
            audit[outcome] += 1
            for key in keys:
                add(cells[key], outcome, post, reference=False)
    if audit['source_records'] != 60000:
        raise ValueError('Frozen common-content source size changed')
    return materialize(cells, year, 'CES-common'), {'year': year, 'audit': dict(audit)}


def materialize(cells, year, source, scale=1):
    rows = []
    for (state, dimension, group), cell in sorted(cells.items()):
        nonvote = cell['nonvote_weight'] + cell['record_nonvote_weight'] + cell['assumed_nonvote_weight']
        nonvote_n = cell['nonvote_n'] + cell['record_nonvote_n'] + cell['assumed_nonvote_n']
        if abs(cell['weight'] - cell['positive_weight'] - nonvote - cell['unknown_weight']) > 1e-5 * scale:
            raise ValueError('Source voting outcomes do not partition their denominator')
        rows.append(dict(source=source, year=year, state=state, dimension=dimension, group=group,
                         n=cell['n'], weight=cell['weight'] / scale,
                         weight_squared=cell['weight_squared'] / scale ** 2,
                         positive_n=cell['positive_n'], nonvote_n=nonvote_n, unknown_n=cell['unknown_n'],
                         positive_weight=cell['positive_weight'] / scale,
                         nonvote_weight=nonvote / scale, unknown_weight=cell['unknown_weight'] / scale,
                         reference_n=cell['reference_n'], reference_weight=cell['reference_weight'] / scale,
                         assumed_nonvote_weight=cell['assumed_nonvote_weight'] / scale))
    return rows


def write_csv(path, rows):
    with Path(path).open('x', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


if __name__ == '__main__':
    import argparse
    import hashlib

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', choices=('CPS', 'CES-common'), required=True)
    parser.add_argument('--year', type=int, required=True)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--input-sha256', required=True)
    parser.add_argument('--labels', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if hashlib.sha256(args.input.read_bytes()).hexdigest() != args.input_sha256:
        raise ValueError('Native original checksum differs')
    if args.source == 'CPS':
        rows, audit = cps_reduce(args.input.read_bytes(), args.year)
    else:
        if args.year not in (2022, 2024) or args.labels is None:
            raise ValueError('CES common input requires its qualified native label metadata')
        definitions = json.loads(args.labels.read_text())[str(args.year)]['religpew']['codes']
        rows, audit = ces_reduce(args.input, args.year, {str(i): definitions[str(i)] for i in range(1, 13)})
    write_csv(args.output, rows)
    print(json.dumps(audit, sort_keys=True))
