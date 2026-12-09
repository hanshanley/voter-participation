"""Read public aggregate survey inputs without inventing demographic joints."""

from collections import Counter, defaultdict
import csv
from decimal import Decimal
from html.parser import HTMLParser
import io
import hashlib
import json
from pathlib import Path
import re

from scripts.cps_state_groups import GROUPS, OUTCOMES, STATE_CODES, weight_units


YEARS = tuple(range(2008, 2025, 2))
DIMENSIONS = ('age_group', 'race_ethnicity')


def encoded(value):
    return (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n').encode()


def verify_inputs(path):
    manifest = json.loads((path / 'source-manifest.json').read_text())
    if manifest.get('private_individual_records_included') is not False:
        raise ValueError('This pilot admits only reviewed public aggregates')
    for name, receipt in manifest['files'].items():
        relative = Path(name)
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError('Unsafe source inventory path')
        body = (path / relative).read_bytes()
        if dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest()) != receipt:
            raise ValueError('Changed pilot input: ' + name)
    return manifest


def csv_bytes(rows):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=sorted({key for row in rows for key in row}), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode()


def cps_tallies(path):
    result = defaultdict(Counter)
    seen = set()
    with Path(path).open(newline='') as source:
        for row in csv.DictReader(source):
            year, code = int(row['year']), STATE_CODES[row['state_fips']]
            identity = (year, code, *(row[field] for field in GROUPS))
            if year not in (2022, 2024) or identity in seen:
                raise ValueError('Wrong year or duplicate public CPS joint cell')
            seen.add(identity)
            if any(row[field] not in groups for field, groups in GROUPS.items()):
                raise ValueError('Unknown CPS demographic definition')
            n = int(row['sample_n'])
            raw = {outcome: int(row[outcome + '_n']) for outcome in OUTCOMES}
            units = {outcome: weight_units(row[outcome + '_weighted']) for outcome in OUTCOMES}
            total = weight_units(row['citizens_weighted'])
            if (n <= 0 or min(raw.values()) < 0 or sum(raw.values()) != n or total <= 0
                    or sum(units.values()) != total
                    or units['yes'] != weight_units(row['reported_voters_weighted'])
                    or units['no'] != weight_units(row['reported_nonvoters_weighted'])):
                raise ValueError('CPS outcome accounting differs')
            for scope in (code, 'US'):
                for dimension, group in [('overall', 'All'), *[(key, row[key]) for key in DIMENSIONS]]:
                    tally = result[year, scope, dimension, group]
                    tally['n'] += n
                    for outcome in OUTCOMES:
                        tally[outcome + '_n'] += raw[outcome]
                        tally[outcome + '_units'] += units[outcome]
    if {(year, code) for year, code, *_ in seen} != {(year, code) for year in (2022, 2024) for code in STATE_CODES.values()}:
        raise ValueError('CPS input must include every state and DC in both years')
    for year in (2022, 2024):
        for scope in (*STATE_CODES.values(), 'US'):
            overall = result[year, scope, 'overall', 'All']
            for dimension in DIMENSIONS:
                for field in ('n', *(outcome + '_units' for outcome in OUTCOMES)):
                    if sum(result[year, scope, dimension, group][field] for group in GROUPS[dimension]) != overall[field]:
                        raise ValueError('CPS exclusive demographic partition does not reconcile')
    return result


def source_rows(tallies):
    rows = []
    for (year, code, dimension, group), values in sorted(tallies.items()):
        total = sum(values[outcome + '_units'] for outcome in OUTCOMES)
        yes, no = values['yes_units'], values['no_units']
        rows.append(dict(source='CPS', year=year, state_code=code, dimension=dimension, group=group,
                         source_cases=values['n'], denominator_weight_units=total,
                         denominator='civilian_noninstitutionalized_adult_citizens', weight_scale=10000,
                         reported_vote_weight_units=yes, reported_nonvote_weight_units=no,
                         unknown_weight_units=total - yes - no,
                         reported_voting_pct=100 * yes / total if total else None,
                         known_response_voting_pct=100 * yes / (yes + no) if yes + no else None,
                         unknown_pct=100 * (total - yes - no) / total if total else None,
                         supported=values['n'] >= 100 and min(values['yes_n'], values['no_n']) >= 30,
                         design_confidence_interval=None, individual_history_identified=False,
                         **{outcome + '_cases': values[outcome + '_n'] for outcome in OUTCOMES}))
    return rows


class Rows(HTMLParser):
    def __init__(self, body):
        super().__init__(convert_charrefs=True)
        self.rows, self.row, self.cell = [], None, None
        self.feed(body)

    def handle_starttag(self, tag, attrs):
        if tag == 'tr':
            self.row = []
        elif tag in ('td', 'th') and self.row is not None:
            self.cell = []
        elif tag == 'br' and self.cell is not None:
            self.cell.append('\n')

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag in ('td', 'th') and self.cell is not None:
            self.row.append(''.join(self.cell).strip())
            self.cell = None
        elif tag == 'tr' and self.row is not None:
            self.rows.append(self.row)
            self.row = None


def ces_cells(body, name, receipt):
    text = body.decode('utf-8')
    variable = receipt['parameters']['row']
    if (len(body) > 10_000_000 or 'CES Cumulative Dataset 2024' not in text
            or 'citizen(1)' not in text or variable not in text
            or receipt['parameters']['column'] != 'religion'
            or receipt['parameters']['includemd'] != 'on'):
        raise ValueError('Unexpected public CES aggregate query')
    sections = re.findall(r'<table class="dflt">\s*<tr>\s*<th[^>]*>Statistics for year = (\d{4})</th>(.*?)</table>', text, re.S)
    if len(sections) != 19 or len({year for year, _ in sections}) != 19:
        raise ValueError('Changed CES year-control table inventory')
    output = []
    for raw_year, section in sections:
        year = int(raw_year)
        rows = Rows('<table><tr><th>Title</th></tr>' + section + '</table>').rows
        heading = next((row for row in rows if row and row[-1].replace('\n', ' ') == 'ROW TOTAL'), None)
        if heading is None:
            raise ValueError('CES religion table has no complete group header')
        groups = []
        for cell in heading[:-1]:
            parts = [part.strip() for part in cell.split('\n')]
            groups.append((parts[0], parts[1] if len(parts) > 1 and parts[1] else 'Religion not reported'))
        if [code for code, _ in groups] != [*map(str, range(1, 13)), '.']:
            raise ValueError('CES religious categories changed')
        outcomes, total = [], None
        for row in rows:
            if row and row[0] == variable:
                row = row[1:]
            if not row:
                continue
            label = ' '.join(row[0].split())
            if not (re.fullmatch(r'\d+: .+', label) or label == '.' or label == 'COL TOTAL'):
                continue
            if len(row) != len(groups) + 2:
                raise ValueError('CES aggregate outcome width changed')
            values = []
            for cell in row[1:]:
                parts = [part.strip().replace(',', '') for part in cell.split('\n') if part.strip()]
                if len(parts) != 3:
                    raise ValueError('CES percentages, unweighted cases and weighted cases must remain distinct')
                pct = None if parts[0] == '---' else Decimal(parts[0])
                n, weight = int(parts[1]), Decimal(parts[2])
                if n < 0 or weight < 0 or pct is not None and not pct.is_finite() or not weight.is_finite():
                    raise ValueError('Invalid CES aggregate value')
                values.append((pct, n, weight))
            if label == 'COL TOTAL':
                total = values
            else:
                outcomes.append((label, values))
        if total is None or not outcomes:
            raise ValueError('Incomplete CES outcome table')
        expected = ({'1: Voted', '2: No Record of Voting', '3: No Voter File', '.'}
                    if variable == 'vv_turnout_gvm' else {'1: Yes', '2: No', '.'})
        if {label for label, _ in outcomes} != expected:
            raise ValueError('CES outcome meanings changed')
        for column, (code, label) in enumerate(groups):
            if sum(values[column][1] for _, values in outcomes) != total[column][1]:
                raise ValueError('CES unweighted outcome cases do not sum to the group denominator')
            if abs(sum(values[column][2] for _, values in outcomes) - total[column][2]) > Decimal('.00001'):
                raise ValueError('CES weighted outcomes do not reconcile at source output precision')
            for outcome, values in outcomes:
                pct, n, weight = values[column]
                if total[column][2] and (pct is None or abs(100 * weight / total[column][2] - pct) > Decimal('.0001')):
                    raise ValueError('CES percent denominator changed')
                output.append(dict(query=name, year=year, group_code=code, group=label,
                                   outcome=outcome, source_cases=n, weighted_cases=str(weight),
                                   group_source_cases=total[column][1], group_weighted_cases=str(total[column][2]),
                                   native_percent=str(pct) if pct is not None else None, weight=receipt['parameters']['weightlist'],
                                   source_url=receipt['url'], requested_year=year in YEARS))
        if sum(item[1] for item in total[:-1]) != total[-1][1]:
            raise ValueError('CES group partition does not reconcile')
        if abs(sum(item[2] for item in total[:-1]) - total[-1][2]) > Decimal('.00005'):
            raise ValueError('CES weighted religion partition does not reconcile')
    return output


def ces_groups(cells):
    grouped = defaultdict(list)
    for row in cells:
        if row['requested_year']:
            grouped[row['query'], row['year'], row['group_code']].append(row)
    result = {}
    for key, rows in grouped.items():
        first = rows[0]
        total = float(first['group_weighted_cases'])
        yes = next((float(row['weighted_cases']) for row in rows if row['outcome'].startswith('1: ')), 0.0)
        no = next((float(row['weighted_cases']) for row in rows if row['outcome'].startswith('2: ')), 0.0)
        n_yes = next((row['source_cases'] for row in rows if row['outcome'].startswith('1: ')), 0)
        n_no = next((row['source_cases'] for row in rows if row['outcome'].startswith('2: ')), 0)
        unknown = sum(float(row['weighted_cases']) for row in rows if not row['outcome'].startswith(('1: ', '2: ')))
        result[key] = dict(group=first['group'], n=first['group_source_cases'], total=total,
                           yes=yes, no=no, unknown=unknown,
                           printed_rounding_residual=total - yes - no - unknown,
                           yes_n=n_yes, no_n=n_no, weight=first['weight'],
                           available=total > 0 and n_yes + n_no > 0,
                           supported=key[2] != '.' and n_yes + n_no >= 100 and min(n_yes, n_no) >= 30)
    return result
