"""Direct native demographic participation, separate from population scenarios."""

import argparse
import csv
from decimal import Decimal, ROUND_HALF_UP
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile


LA_GROUPS = {'white': ('E', 'White'), 'black': ('F', 'Black'), 'other_race': ('G', 'Other race')}
LA_SOURCE = 'la-sos-post-election-statistics-2026-11-03'
SC_METRICS = dict(zip(('E', 'F', 'G', 'H', 'I', 'J', 'K', 'L'), (
    'applications_issued', 'applications_returned_before_deadline', 'applications_returned_after_deadline',
    'applications_total_returned', 'ballots_issued', 'ballots_returned_before_deadline',
    'ballots_returned_after_deadline', 'ballots_total_returned')))
SC_COLUMNS = {'total': tuple(SC_METRICS), 'non_uocava': tuple('MNOPQRST'),
              'uocava': ('U', 'V', 'W', 'X', 'Y', 'Z', 'AA', 'AC')}
NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}


def encoded(value):
    return (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n').encode()


def load(path):
    body = path.read_bytes()
    return json.loads(gzip.decompress(body) if path.suffix == '.gz' else body)


def ratio(voting, stock, literal):
    if (not isinstance(voting, int) or isinstance(voting, bool) or not isinstance(stock, int)
            or isinstance(stock, bool) or not 0 <= voting <= stock):
        raise ValueError('Native participant and stock counts are invalid or incompatible')
    expected = ((Decimal(voting) * 100 / Decimal(stock)).quantize(Decimal('.01'), rounding=ROUND_HALF_UP)
                if stock else Decimal('0.00'))
    if Decimal(literal) != expected:
        raise ValueError('Printed native group fraction differs from its same-report counts')
    return float(Decimal(voting) * 100 / Decimal(stock)) if stock else None


def louisiana_rows(shard):
    rows, seen = [], set()
    for record in shard['records']:
        if record['source']['id'] != LA_SOURCE:
            continue
        view = record['view']
        native = view.get('native_record') or {}
        vectors = native.get('native_vectors')
        if vectors is None:
            continue
        identity = native['native_id']
        source = native['source_original_pin']
        if (identity in seen or view['year'] != 2026 or view['state_code'] != 'LA'
                or record['election']['id'] != 'LA-2026-11-03-general'
                or record['election']['date'] != '2026-11-03'
                or record['measure']['id'] != 'native-voters-participating'
                or record['measure']['literal'] != '# VOTING'
                or record['measure']['mode'] != 'all_methods'
                or record['source']['input_sha256'] != source['sha256']
                or record['source']['url'] != source['url']
                or record['count']['value'] != vectors['voters_participating']['total']
                or record['denominator'] is not None):
            raise ValueError('Duplicate or wrong-election Louisiana demographic source')
        seen.add(identity)
        for role in ('registered_voters', 'voters_participating'):
            if sum(vectors[role][key] for key in LA_GROUPS) != vectors[role]['total']:
                raise ValueError('Native race partition does not reproduce its own parent')
        for group, (column, label) in LA_GROUPS.items():
            stock, voting = vectors['registered_voters'][group], vectors['voters_participating'][group]
            literal = vectors['percent_voting'][group]
            fraction = ratio(voting, stock, literal)
            rows.append(dict(state_code='LA', election_year=2026, election_date='2026-11-03',
                level=native['native_level'], native_id=identity, native_parent_id=native['native_parent_id'],
                source_area=view['county'], source_unit=native['native_name'], dimension='native_registration_race',
                group_code=group, group_label=label, participants=voting, registered_stock=stock,
                native_printed_fraction_pct=literal, source_registered_fraction_pct=fraction,
                disposition='same_report_descriptive_registered_stock_fraction' if stock else 'zero_stock_rate_unavailable',
                denominator_definition='Native same-report post-election active and inactive registration stock; not an independently qualified legal eligibility denominator.',
                native_status=native['native_report_status_literal'], native_count_clock=native['source_clock_literal'],
                source_url=native['source_original_pin']['url'], source_sha256=native['source_original_pin']['sha256'],
                sheet=native['physical_selector']['sheet'],
                identity_row=native['physical_selector']['identity_row'],
                participation_row=native['physical_selector']['voting_row'],
                percentage_row=native['physical_selector']['percentage_row'], native_column=column,
                actual_precinct_polygon_join_added=False, eligible_population_turnout_qualified=False,
                individual_nonvoting_identified=False, candidate_choice_inferred=False,
                native_group_crosswalk_to_CPS_or_Hispanic_ethnicity_qualified=False))
    if not rows:
        raise ValueError('No Louisiana native demographic vectors found')
    for group in LA_GROUPS:
        selected = [r for r in rows if r['group_code'] == group]
        state = [r for r in selected if r['level'] == 'state']
        parishes = [r for r in selected if r['level'] == 'parish']
        precincts = [r for r in selected if r['level'] == 'precinct']
        if len(state) != 1 or len(parishes) != 64 or len(precincts) != 3718:
            raise ValueError('Louisiana source inventory differs from the accepted complete source')
        for field in ('participants', 'registered_stock'):
            if sum(r[field] for r in parishes) != state[0][field] or sum(r[field] for r in precincts) != state[0][field]:
                raise ValueError('State, parish and precinct source totals disagree')
            for parish in parishes:
                if sum(r[field] for r in precincts if r['native_parent_id'] == parish['native_id']) != parish[field]:
                    raise ValueError('Precinct demographic children differ from their native parish parent')
    return rows


def xlsx_cells(path):
    with zipfile.ZipFile(path) as archive:
        shared = []
        if 'xl/sharedStrings.xml' in archive.namelist():
            shared = [''.join(element.itertext()) for element in ET.fromstring(archive.read('xl/sharedStrings.xml')).findall('m:si', NS)]
        workbook = ET.fromstring(archive.read('xl/workbook.xml'))
        rels = ET.fromstring(archive.read('xl/_rels/workbook.xml.rels'))
        targets = {r.attrib['Id']: r.attrib['Target'] for r in rels}
        result = {}
        for sheet in workbook.findall('m:sheets/m:sheet', NS):
            target = targets[sheet.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']]
            member = target.lstrip('/') if target.startswith('/') else 'xl/' + target
            data = {}
            for cell in ET.fromstring(archive.read(member)).findall('.//m:sheetData/m:row/m:c', NS):
                value = cell.find('m:v', NS)
                literal = value.text if value is not None else None
                if cell.attrib.get('t') == 's' and literal is not None:
                    literal = shared[int(literal)]
                if cell.attrib.get('t') == 'inlineStr':
                    literal = ''.join(cell.find('m:is', NS).itertext())
                data[cell.attrib['r']] = literal
            result[sheet.attrib['name']] = data
        return result


def verify_louisiana_originals(rows, original_paths):
    originals = {}
    for path in original_paths:
        body = path.read_bytes()
        originals[hashlib.sha256(body).hexdigest()] = xlsx_cells(path)
    checked = 0
    for row in rows:
        cells = originals[row['source_sha256']][row['sheet']]
        identity = 'STATE ' if row['level'] == 'state' else row['native_id']
        if (cells['A1'] != 'Louisiana Secretary of State'
                or not cells['A5'].startswith('Election Date 11/03/2026 AND <ALL>')
                or cells['B' + str(row['identity_row'])] != identity
                or tuple(cells[column + '9'] for column in 'EFG') != ('WHITE', 'BLACK', 'OTHER')):
            raise ValueError('Original source identity, event or race column roles differ')
        if cells['B' + str(row['participation_row'])] != '# VOTING' or cells['B' + str(row['percentage_row'])] != '% VOTING':
            raise ValueError('Original native participation/percentage row roles differ')
        for name, line in [('registered_stock', 'identity_row'), ('participants', 'participation_row')]:
            raw = cells[row['native_column'] + str(row[line])]
            if not re.fullmatch(r'\d+', raw or '') or int(raw) != row[name]:
                raise ValueError('Native XML group count does not match the selected source export')
            checked += 1
        raw = cells[row['native_column'] + str(row['percentage_row'])]
        if Decimal(raw) != Decimal(row['native_printed_fraction_pct']):
            raise ValueError('Original native group fraction differs')
        checked += 1
    return dict(status='passed', group_rows=len(rows), original_XML_count_percentage_checks=checked,
                original_workbooks=len(originals), shared_primary_workbook_parser_imported=False)


def south_carolina_absentee_rows(original):
    rows = []
    for sheet, cells in xlsx_cells(original).items():
        if (cells.get('B2') != 'Absentee Statistics for Election By Race'
                or '22596 Statewide General Election' not in cells.get('B4', '')
                or 'Election Date: 11/3/2026' not in cells.get('B4', '')):
            raise ValueError('SC report identity differs from the November general election')
        labels = [(address, value) for address, value in cells.items()
                  if address.startswith('B') and value and value.startswith('Race ')]
        if len(labels) != 1:
            raise ValueError('SC native race label is ambiguous')
        group = labels[0][1].removeprefix('Race ')
        county_headers = [int(a[1:]) for a, v in cells.items() if a.startswith('B') and v == 'County']
        if len(county_headers) != 1:
            raise ValueError('SC county header is absent or ambiguous')
        header = county_headers[0]
        if [cells.get(c + str(header - 2)) for c in ('E', 'M', 'U')] != ['Total', 'Non-UOCAVA', 'UOCAVA']:
            raise ValueError('SC absentee scope column roles differ')
        for line in range(header + 1, header + 50):
            area = cells.get('B' + str(line))
            if not area or not (re.fullmatch(r'\d{2}-.+', area) or area == 'Total'):
                continue
            for scope, columns in SC_COLUMNS.items():
                for column, metric in zip(columns, SC_METRICS.values()):
                    raw = cells.get(column + str(line))
                    if raw is not None and not re.fullmatch(r'\d+', raw):
                        raise ValueError('SC count is not a nonnegative integer or missing cell')
                    rows.append(dict(state_code='SC', election_date='2026-11-03', native_area=area,
                        native_race=group, native_scope=scope, metric=metric,
                        count=int(raw) if raw is not None else None, native_literal=raw,
                        workbook_sheet=sheet, workbook_cell=column + str(line),
                        all_methods_participation=False, accepted_or_counted_ballot_qualified=False,
                        matched_group_registration_denominator=None, group_turnout_pct=None))
    groups = {r['native_race'] for r in rows}
    if groups != {'ALL', 'Black/AA', 'White', 'Asian', 'Hispanic', 'Native American', 'Multiple', 'Other', 'Unknown'}:
        raise ValueError('SC complete race sheet inventory differs')
    values = {(r['native_race'], r['native_area'], r['native_scope'], r['metric']): r['count'] for r in rows}
    if len(values) != len(rows):
        raise ValueError('Duplicate SC source count query')
    areas = {r['native_area'] for r in rows}
    if len(areas) != 47 or len(rows) != 9 * 47 * 3 * 8:
        raise ValueError('SC complete county and state query inventory differs')
    for race in groups:
        for scope in SC_COLUMNS:
            for metric in SC_METRICS.values():
                state = values[race, 'Total', scope, metric]
                counties = [values[race, a, scope, metric] for a in areas if a != 'Total']
                if state is not None and all(n is not None for n in counties) and sum(counties) != state:
                    raise ValueError('SC county observations disagree with their native state control')
    for area in areas:
        for scope in SC_COLUMNS:
            for metric in SC_METRICS.values():
                children = [values[g, area, scope, metric] for g in groups - {'ALL'}]
                control = values['ALL', area, scope, metric]
                if control is not None and all(n is not None for n in children) and sum(children) != control:
                    raise ValueError('SC native race partition differs from its all-race control')
        for race in groups:
            for metric in SC_METRICS.values():
                parts = [values[race, area, scope, metric] for scope in SC_COLUMNS]
                if all(n is not None for n in parts) and parts[0] != sum(parts[1:]):
                    raise ValueError('SC UOCAVA/non-UOCAVA scope components differ')
            for scope in SC_COLUMNS:
                for kind in ('applications', 'ballots'):
                    parts = [values[race, area, scope, kind + suffix] for suffix in
                             ('_total_returned', '_returned_before_deadline', '_returned_after_deadline')]
                    if all(n is not None for n in parts) and parts[0] != sum(parts[1:]):
                        raise ValueError('SC before/after-deadline returned components differ')
    return rows


def arkansas_facts(original):
    raw = load(original)
    scopes = ['state', *(f'c:{i}' for i in range(len(raw['counties'])))]
    return dict(contract='participation.selected_public_AR_early_counts.v1',
        producer='TurnoutTracker.com; paid for by the Democratic Party of Arkansas',
        original_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),
        source_url='https://www.turnouttracker.com/ev.json',
        native_updated=raw['updated'], native_data_through=raw['asof'],
        counties=raw['counties'], days=raw['days'],
        dimensions=[d for d in raw['groups']['dims'] if d['k'] in ('age', 'sex')],
        cycles={year: {scope: {k: raw['groups'][year][scope][k] for k in ('all', 'age', 'sex')}
                       for scope in scopes} for year in ('2022', '2024', '2026')},
        current_2026_registration={scope: {k: raw['groups']['reg'][scope][k] for k in ('all', 'age', 'sex')}
                                   for scope in scopes},
        separate_whole_registration_controls=raw['regState'],
        definition='Early in-person plus source-accepted absentee; not Election Day or final all-method turnout.',
        registration_basis='October active and inactive file; demographic stock and whole-source stock differ.',
        historical_demographic_frame='Source historical group coverage is incomplete; no historical group registration stocks supplied.',
        excluded=['modeled likely ethnicity', 'voter-frequency or new-voter classifications',
                  'historically allocated legislative districts', 'publisher application code'])


def arkansas_rows(facts):
    if facts['contract'] != 'participation.selected_public_AR_early_counts.v1' or len(facts['counties']) != 75:
        raise ValueError('AR source or complete county inventory differs')
    dimensions = {d['k']: d for d in facts['dimensions']}
    if set(dimensions) != {'age', 'sex'}:
        raise ValueError('AR measured age/sex scope differs')
    rows, controls = [], []
    for year, scopes in facts['cycles'].items():
        if set(scopes) != {'state', *(f'c:{i}' for i in range(75))}:
            raise ValueError('AR complete state/county source scopes differ')
        for area, values in scopes.items():
            whole = sum(sum(pair) for pair in values['all'])
            for kind, dimension in dimensions.items():
                series = values[kind]
                if len(series) != len(facts['days'][year]) or any(len(day) != len(dimension['labels']) for day in series):
                    raise ValueError('AR native demographic/day inventory differs')
                if any(type(n) is not int or n < 0 for day in series for n in day):
                    raise ValueError('AR native group count is invalid, not missing or zero')
                covered = sum(map(sum, series))
                controls.append(dict(year=int(year), area=area, dimension=kind,
                    whole_early_count=whole, demographic_count=covered,
                    unassigned_count_difference=whole-covered,
                    demographic_registration_total=facts['current_2026_registration'][area]['all'] if year == '2026' else None,
                    demographic_registration_partition=sum(facts['current_2026_registration'][area][kind]) if year == '2026' else None,
                    distinct_statewide_whole_registration=facts['separate_whole_registration_controls'][year] if area == 'state' else None))
                for i, label in enumerate(dimension['labels']):
                    count = sum(day[i] for day in series)
                    stock = facts['current_2026_registration'][area][kind][i] if year == '2026' else None
                    if stock is not None and (type(stock) is not int or stock < 0):
                        raise ValueError('AR native registration count is invalid')
                    rows.append(dict(state_code='AR', election_year=int(year), native_area=area,
                        county_name=facts['counties'][int(area[2:])] if area != 'state' else None,
                        dimension=kind, native_group=label, reported_early_group_count=count,
                        reported_2026_october_group_stock=stock,
                        diagnostic_early_count_over_stock_pct=100*count/stock if stock else None,
                        matched_population_group_turnout_qualified=False, all_methods_turnout=False,
                        missing_group_mass_is_not_imputed=True, native_data_through=facts['days'][year][-1],
                        native_publication_clock=facts['native_updated'], source_sha256=facts['original_sha256']))
        for kind, dimension in dimensions.items():
            for day in range(len(facts['days'][year])):
                for i in range(len(dimension['labels'])):
                    if sum(scopes[f'c:{c}'][kind][day][i] for c in range(75)) != scopes['state'][kind][day][i]:
                        raise ValueError('AR county demographic counts differ from the state source control')
    return rows, controls


def write_csv(path, rows):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    body = bytearray(gzip.compress(stream.getvalue().encode(), mtime=0))
    body[9] = 3
    path.write_bytes(bytes(body))


def build_louisiana(shard, originals, output):
    rows = louisiana_rows(load(shard))
    proof = verify_louisiana_originals(rows, originals)
    output.mkdir()
    write_csv(output / 'complete-LA-2026-native-race-participation.csv.gz', rows)
    summary = dict(contract='participation.direct_native_demographic_counts.v1', state_code='LA', year=2026,
        statewide=[r for r in rows if r['level'] == 'state'], source_group_rows=len(rows),
        precinct_source_groups=sum(r['level'] == 'precinct' for r in rows),
        all_64_parishes=True, all_3718_native_precinct_records=True,
        administrative_registered_source_only=True, legal_VEP_or_individual_nonvoting_qualified=False,
        original_verification=proof, observed_candidate_choice_added=False, source_native_race_labels_retained=True)
    (output / 'summary.json').write_bytes(encoded(summary))
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--LA-shard', type=Path, required=True)
    parser.add_argument('--originals', nargs='+', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = build_louisiana(args.LA_shard, args.originals, args.output)
    print(json.dumps(result), flush=True)
