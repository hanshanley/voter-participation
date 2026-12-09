"""Direct administrative and survey evidence, distinct from population forecasts."""

import argparse
from collections import Counter, defaultdict
import csv
from decimal import Decimal
import hashlib
import io
import json
from pathlib import Path
import re
import sqlite3
import tempfile
import zipfile

from scripts.demographic_pilot_sources import Rows, csv_bytes, encoded
from scripts.cps_state_groups import STATE_CODES
from scripts.religion_participation_scenarios import build as religion_scenarios


FIELDS = ('age', 'race_code', 'ethnic_code', 'sex_code')
HISTORY_FIELDS = ('county_desc', 'precinct_abbrv', 'vtd_abbrv', 'age', 'party_cd', 'race_code',
                  'ethnic_code', 'sex_code', 'total_voters', 'election_date', 'stats_type',
                  'update_date', 'voting_method', 'voting_method_desc', 'voted_party_cd')
VOTER_FIELDS = ('county_desc', 'election_date', 'stats_type', 'precinct_abbrv', 'vtd_abbrv',
                'party_cd', 'race_code', 'ethnic_code', 'sex_code', 'age', 'total_voters', 'update_date')


def rounded_percent_consistent(numerator, denominator, percentage):
    half_unit = Decimal('.0000005')
    if percentage is None:
        return denominator <= half_unit
    lower = max(Decimal(0), numerator - half_unit) * 100 / (denominator + half_unit)
    upper = ((numerator + half_unit) * 100 / (denominator - half_unit)
             if denominator > half_unit else Decimal(100))
    return lower <= percentage + half_unit and upper >= percentage - half_unit


def nc_records(archive, kind):
    expected = HISTORY_FIELDS if kind == 'history' else VOTER_FIELDS
    member = ('history' if kind == 'history' else 'voter') + '_stats_20261103.txt'
    with zipfile.ZipFile(archive) as source:
        if source.namelist() != [member]:
            raise ValueError('Changed native NC aggregate archive inventory')
        with io.TextIOWrapper(source.open(member), encoding='utf-8-sig', newline='') as stream:
            reader = csv.DictReader(stream, delimiter='\t')
            if tuple(reader.fieldnames) != expected:
                raise ValueError('Changed literal NC aggregate header')
            for row in reader:
                if None in row or None in row.values() or row['stats_type'] != kind or row['election_date'] != '11/03/2026':
                    raise ValueError('Wrong NC election, role or physical record width')
                if not re.fullmatch(r'\d+', row['total_voters']):
                    raise ValueError('Native NC counts must be nonnegative integers')
                if any('\x00' in value for key, value in row.items() if key != 'voted_party_cd'):
                    raise ValueError('Native NUL outside the retained ballot-style field')
                if not row['county_desc']:
                    raise ValueError('Missing NC county identity')
                yield row, int(row['total_voters'])


def nc_tallies(archive, kind):
    tallies, dates, methods = Counter(), set(), Counter()
    county, units, nul_rows, rows = set(), set(), 0, 0
    with tempfile.TemporaryDirectory(prefix='nc-public-aggregate-') as scratch:
        database = sqlite3.connect(str(Path(scratch) / 'identities.sqlite'))
        database.execute('CREATE TABLE seen(identity TEXT PRIMARY KEY) WITHOUT ROWID')
        try:
            for record, count in nc_records(archive, kind):
                identity = [record[key] for key in record if key not in ('total_voters', 'update_date')]
                try:
                    database.execute('INSERT INTO seen VALUES (?)', (json.dumps(identity, ensure_ascii=True),))
                except sqlite3.IntegrityError as error:
                    raise ValueError('Duplicate native NC aggregate identity') from error
                rows += 1
                nul_rows += int('\x00' in record.get('voted_party_cd', ''))
                dates.add(record['update_date'])
                county.add(record['county_desc'])
                units.add((record['county_desc'], record['precinct_abbrv']))
                if kind == 'history':
                    methods[record['voting_method'], record['voting_method_desc']] += count
                scopes = [('state', '', ''), ('county', record['county_desc'], ''),
                          ('precinct_label', record['county_desc'], record['precinct_abbrv'])]
                for level, name, precinct in scopes:
                    tallies[level, name, precinct, 'overall', 'All'] += count
                    for field in FIELDS:
                        tallies[level, name, precinct, field, record[field]] += count
        finally:
            database.close()
    if len(county) != 100:
        raise ValueError('NC statewide archive does not contain all 100 counties')
    scopes = {key[:3] for key in tallies}
    partitions = Counter()
    for key, value in tallies.items():
        partitions[key[:4]] += value
    for scope in scopes:
        total = tallies[(*scope, 'overall', 'All')]
        for field in FIELDS:
            if partitions[(*scope, field)] != total:
                raise ValueError('NC demographic margins fail exact source partition')
    return tallies, dict(rows=rows, counties=len(county), precinct_labels=len(units),
                         source_total=tallies['state', '', '', 'overall', 'All'],
                         update_dates=sorted(dates), retained_native_NUL_ballot_style_rows=nul_rows,
                         methods=[dict(code=key[0], label=key[1], count=value) for key, value in sorted(methods.items())])


def nc_evidence(inputs):
    history, h = nc_tallies(inputs / 'NC-history_stats_20261103.zip', 'history')
    registration, r = nc_tallies(inputs / 'NC-voter_stats_20261103.zip', 'voter')
    rows = []
    for key in sorted(history.keys() | registration.keys()):
        voters, registered = history.get(key, 0), registration.get(key, 0)
        held = ('positive_history_without_registration_stock' if voters > registered else
                'zero_registration_stock' if registered == 0 else None)
        rows.append(dict(state_code='NC', election_date='2026-11-03', level=key[0], county=key[1],
                         precinct_abbrv=key[2], dimension=key[3], group_code=key[4],
                         history_credits=voters, election_day_registration_stock=registered,
                         history_group_listed=key in history, registration_group_listed=key in registration,
                         omitted_group_interpretation='zero_records_in_complete_source_export_not_confirmed_abstention',
                         source_registered_fraction_pct=100 * voters / registered if held is None else None,
                         disposition=held or 'descriptive_history_credit_registration_stock_fraction',
                         history_update_date=';'.join(h['update_dates']), registration_update_date=';'.join(r['update_dates']),
                         exact_native_age_boundary_certified=False, geographic_polygon_join_qualified=False,
                         eligible_population_turnout_qualified=False, individual_nonvoting_identified=False))
    declared = json.loads((inputs / 'NC-published-demographic-controls.json').read_text())
    controls = declared['groups']
    checks = []
    for control in controls:
        key = ('state', '', '', control['dimension'], control['group_code'])
        numerator, denominator = history.get(key, 0), registration.get(key, 0)
        if numerator != control['history_credits'] or denominator <= 0:
            raise ValueError('NC native aggregate does not reproduce the published group count')
        actual = Decimal(numerator) * 100 / Decimal(denominator)
        if abs(actual - Decimal(control['published_pct'])) > Decimal('.005'):
            raise ValueError('NC native registration denominator conflicts with printed turnout')
        checks.append(dict(**control, registered=denominator, exact_ratio_decimal=str(actual), status='matched'))
    if history['state', '', '', 'overall', 'All'] != declared['overall_history_credits']:
        raise ValueError('NC aggregate differs from independently retained published source total')
    metadata = dict(history=h, registration=r, all_100_counties=True,
                    source_reference='Election-day registration stock; history credits updated November 24',
                    not_physical_ballot_or_legal_VEP_validation=True,
                    native_age_label_warning='Age Over 66 is retained; the agency page labels this 66+. No birthday recoding.',
                    native_header_has_additional_fields_beyond_2014_history_layout=True,
                    missing_history_not_confirmed_nonvoting=True)
    return rows, checks, metadata


def ces_state_cells(body, name, receipt, *, factor='religion', years=(2020, 2022, 2024)):
    params = receipt['parameters']
    year_match = re.fullmatch(r'year\((\d{4})\); citizen\(1\)', params['filters'])
    if (factor not in ('religion', 'faminc') or not year_match or int(year_match[1]) not in years
            or params['control'] != 'state' or params['column'] != factor or params['includemd'] != 'on'):
        raise ValueError('Unexpected CES state-religion estimand')
    text = body.decode('utf-8')
    native_filters = [row[1] for row in Rows(text).rows if len(row) > 1 and row[0] == 'Filter']
    if 'CES Cumulative Dataset 2024' not in text or native_filters != params['filters'].split('; '):
        raise ValueError('CES original does not bind the requested filter')
    variable = params['row']
    if variable not in ('voted_turnout_self', 'vv_turnout_gvm'):
        raise ValueError('Unsupported CES participation measurement')
    sections = re.findall(r'<table class="dflt">\s*<tr>\s*<th[^>]*>Statistics for state = (\d+)\(([^<]+)\)</th>(.*?)</table>', text, re.S)
    expected_codes = {int(code) for code in STATE_CODES}
    if {int(code) for code, _, _ in sections} != expected_codes or len(sections) != 51:
        raise ValueError('Incomplete CES state/DC control inventory')
    cells = []
    for raw_code, label, section in sections:
        code = STATE_CODES[str(int(raw_code)).zfill(2)]
        table = Rows('<table>' + section + '</table>').rows
        heading = next((row for row in table if row and row[-1].replace('\n', ' ') == 'ROW TOTAL'), None)
        if heading is None:
            raise ValueError('Missing CES complete religion header')
        groups = [cell.split('\n') for cell in heading[:-1]]
        if [parts[0] for parts in groups] != [*map(str, range(1, 13 if factor == 'religion' else 15)), '.']:
            raise ValueError('Changed CES religious affiliation labels/codes')
        outcomes, total = [], None
        for row in table:
            if row and row[0] == variable:
                row = row[1:]
            if not row or not (re.fullmatch(r'\d+: .+', ' '.join(row[0].split())) or row[0] in ('.', 'COL TOTAL')):
                continue
            outcome = ' '.join(row[0].split())
            if len(row) != len(groups) + 2:
                raise ValueError('Incomplete CES state outcome width')
            values = []
            for cell in row[1:]:
                parts = [part.strip().replace(',', '') for part in cell.split('\n') if part.strip()]
                if len(parts) != 3:
                    raise ValueError('CES percent/case/weight roles changed')
                pct = None if parts[0] == '---' else Decimal(parts[0])
                n, weight = int(parts[1]), Decimal(parts[2])
                if n < 0 or weight < 0 or not weight.is_finite() or pct is not None and (not pct.is_finite() or not 0 <= pct <= 100):
                    raise ValueError('Invalid CES state aggregate')
                values.append((pct, n, weight))
            if outcome == 'COL TOTAL':
                total = values
            else:
                outcomes.append((outcome, values))
        expected_outcomes = ({'1: Voted', '2: No Record of Voting', '3: No Voter File', '.'}
                             if variable == 'vv_turnout_gvm' else {'1: Yes', '2: No', '.'})
        if total is None or {outcome for outcome, _ in outcomes} != expected_outcomes:
            raise ValueError('Changed CES outcome meanings')
        for col, parts in enumerate(groups):
            if sum(values[col][1] for _, values in outcomes) != total[col][1]:
                raise ValueError('CES unweighted state outcome partition differs')
            if abs(sum(values[col][2] for _, values in outcomes) - total[col][2]) > Decimal('.00001'):
                raise ValueError('CES weighted state outcome partition differs')
            for outcome, values in outcomes:
                pct, n, weight = values[col]
                if not rounded_percent_consistent(weight, total[col][2], pct):
                    raise ValueError('CES state percent does not use the full source denominator')
                cells.append(dict(query=name, year=int(year_match[1]), state_code=code, native_state=label,
                                  group_code=parts[0], group=parts[1] if len(parts) > 1 and parts[1] else
                                  ('Religion not reported' if factor == 'religion' else 'Family income not reported'),
                                  outcome=outcome, weight=params['weightlist'], source_cases=n, weighted_cases=str(weight),
                                  group_source_cases=total[col][1], group_weighted_cases=str(total[col][2]),
                                  native_percent=str(pct) if pct is not None else None))
        if sum(item[1] for item in total[:-1]) != total[-1][1] or abs(sum(item[2] for item in total[:-1]) - total[-1][2]) > Decimal('.0001'):
            raise ValueError('CES exhaustive state religion partition differs')
    return cells


def ces_descriptions(cells):
    groups = defaultdict(list)
    for cell in cells:
        groups[cell['query'], cell['state_code'], cell['group_code']].append(cell)
    output = []
    for _, rows in sorted(groups.items()):
        first = rows[0]
        total = Decimal(first['group_weighted_cases'])
        yes = next(row for row in rows if row['outcome'].startswith('1: '))
        second = next(row for row in rows if row['outcome'].startswith('2: '))
        positive = Decimal(yes['weighted_cases'])
        record = yes['outcome'] == '1: Voted'
        support = first['group_code'] != '.' and yes['source_cases'] + second['source_cases'] >= 100 and min(yes['source_cases'], second['source_cases']) >= 30
        output.append(dict(query=first['query'], year=first['year'], state_code=first['state_code'],
                           group_code=first['group_code'], group=first['group'], weight=first['weight'],
                           source_cases=first['group_source_cases'], full_source_weight=str(total),
                           positive_cases=yes['source_cases'], second_outcome_cases=second['source_cases'],
                           second_outcome=second['outcome'], supported_source_description=support,
                           native_positive_pct=float(yes['native_percent']) if yes['native_percent'] is not None else None,
                           computed_positive_pct_from_rounded_weights=float(100 * positive / total) if total else None,
                           selected_description_pct=float(yes['native_percent']) if total and support else None,
                           measurement='voter_file_record_positive' if record else 'self_reported_voting',
                           confirmed_nonvote_from_record_matching=False,
                           calibrated_state_population_representativeness_qualified=False,
                           measured_2026_turnout=False, religious_identity_inferred=False))
    return output


def coverage(descriptions, poll_sources):
    rows = []
    for code in sorted(set(STATE_CODES.values()) | {'US50'}):
        selected = [row for row in descriptions if row['state_code'] == code]
        polls = [row for row in poll_sources if row['state_code'] == ('US' if code == 'US50' else code)]
        rows.append(dict(state_code=code, current_NC_administrative_fraction_added=code == 'NC',
                         new_administrative_scope='all_100_counties_and_native_precinct_labels' if code == 'NC'
                         else 'no_new_matched_administrative_source_selected_in_this_batch_not_global_absence',
                         historical_religion_source_descriptions=len(selected),
                         supported_historical_religion_source_descriptions=sum(row['supported_source_description'] for row in selected),
                         current_poll_religion_composition_tables=len(polls),
                         current_religion_scenario_added=code == 'US50',
                         qualified_2026_religious_population_turnout=False,
                         new_precinct_polygon_join=False,
                         next_evidence='matched_current_population_and_participation_frames_with_source_uncertainty'))
    return rows


def build(inputs, output):
    output.mkdir(parents=True)
    source_manifest = json.loads((inputs / 'source-manifest.json').read_text())
    if (source_manifest.get('contract') != 'participation.additional_demographic_public_aggregates.v1'
            or {path.name for path in inputs.iterdir() if path.is_file()} != set(source_manifest['files']) | {'source-manifest.json'}):
        raise ValueError('Additional evidence requires the complete declared public input inventory')
    for name, receipt in source_manifest['files'].items():
        path = Path(name)
        if path.is_absolute() or '..' in path.parts:
            raise ValueError('Unsafe source path')
        body = (inputs / path).read_bytes()
        if dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest()) != receipt:
            raise ValueError('Changed additional-evidence input')
    nc, checks, metadata = nc_evidence(inputs)
    receipts = json.loads((inputs / 'CES-source-receipts.json').read_text())
    cells = [cell for name, receipt in sorted(receipts.items()) for cell in ces_state_cells((inputs / name).read_bytes(), name, receipt)]
    descriptions = ces_descriptions(cells)
    poll_sources = json.loads((inputs / 'current-2026-religion-source-tables.json').read_text())
    with (inputs / 'CPS-full-reference-descriptions.csv').open(newline='') as stream:
        cps_rows = list(csv.DictReader(stream))
    religion, cases, religion_metadata = religion_scenarios(
        cells, poll_sources, cps_rows, json.loads((inputs / 'UF-current.json').read_text())['rows'])
    decisions = coverage(descriptions, poll_sources)
    composition = [dict(state_code=source['state_code'], contest=source['race_type'],
                        question_id=source['question_id'], group=answer['label'],
                        native_percent=answer['native_percent'], supplied=answer['supplied'],
                        source_sha256=source['source']['original_sha256'],
                        native_poll_timestamp=source['source']['native_timestamp'],
                        interpretation='share_of_current_source_voters_not_group_turnout')
                   for source in poll_sources for answer in source['answers']]
    outputs = {'complete-NC-2026-source-unit-demographic-fractions.csv': nc,
               'complete-NC-published-rate-reconciliation.csv': checks,
               'complete-CES-state-religion-native-cells.csv': cells,
               'complete-CES-state-religion-descriptions.csv': descriptions,
               'complete-2026-religion-voter-composition.csv': composition,
               'complete-US50-current-religion-scenarios.csv': cases,
               'complete-US50-current-religion-summary.csv': religion,
               'complete-52-scope-evidence-decisions.csv': decisions}
    for name, rows in outputs.items():
        (output / name).write_bytes(csv_bytes(rows))
    summary = dict(contract='participation.additional_demographic_evidence.v1', NC=metadata,
                   NC_native_group_rows=len(nc), NC_published_controls_matched=len(checks),
                   CES_native_cells=len(cells), CES_state_religion_source_descriptions=len(descriptions),
                   CES_supported_descriptions=sum(row['supported_source_description'] for row in descriptions),
                   CES_jurisdictions=51, private_respondent_records_used=False,
                   current_religion_scenarios=religion_metadata,
                   new_personal_religious_inference=False, new_2026_national_population_measurement=False,
                   new_precinct_polygon_join=False, live_consumer_changed=False)
    (output / 'summary.json').write_bytes(encoded(summary))
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.inputs, args.output)))
