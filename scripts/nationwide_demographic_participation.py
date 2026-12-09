"""Complete public-source histories and explicitly conditional state turnout models."""

import argparse
from collections import defaultdict
from decimal import Decimal
import hashlib
from itertools import product
import json
import math
from pathlib import Path

from scripts.additional_demographic_evidence import ces_state_cells
from scripts.cps_state_groups import STATE_CODES
from scripts.demographic_pilot_sources import csv_bytes, encoded
from scripts.national_demographic_pilot import bounds, calibrate


DIMENSIONS = {'overall': 'overall', 'age_group': 'age', 'race_ethnicity': 'race', 'sex': 'sex', 'education': 'education'}
LABELS = {'age': 'Age', 'race': 'Race / Hispanic ethnicity', 'sex': 'Sex',
          'education': 'Education', 'religion': 'Religious affiliation', 'income': 'Family income'}
CENTRAL = (2024, 2022, 25, 0.0, 1.0, 1.0)
GRID = tuple(product((2022, 2024), (2022, 2024), (25, 100, 500), (0.0, .5, 1.0),
                     (.5, 1.0, 2.0), (.97, 1.0, 1.03)))
YEARS = tuple(range(2008, 2025, 2))


def verified_inputs(root):
    manifest = json.loads((root / 'source-manifest.json').read_text())
    if manifest['contract'] != 'participation.nationwide_demographic_inputs.v1':
        raise ValueError('Wrong nationwide public-input contract')
    if {p.name for p in root.iterdir()} != set(manifest['files']) | {'source-manifest.json'}:
        raise ValueError('Incomplete nationwide public input inventory')
    for name, pin in manifest['files'].items():
        if Path(name).name != name or name in ('.', '..'):
            raise ValueError('Unsafe nationwide input path')
        body = (root / name).read_bytes()
        if pin != dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest()):
            raise ValueError('Changed public input: ' + name)
    return manifest


def cps_history(rows):
    output = []
    for row in rows:
        if row['dimension'] not in DIMENSIONS:
            continue
        total, yes, no, unknown = (int(row[key]) for key in ('citizen_weight_units',
            'citizen_voted_weight_units', 'citizen_nonvoted_weight_units', 'citizen_unknown_voting_weight_units'))
        if total != yes + no + unknown or min(yes, no, unknown) < 0:
            raise ValueError('CPS citizen outcome partition differs')
        output.append(dict(source='CPS', year=int(row['year']), state_code=row['state_code'],
            dimension=DIMENSIONS[row['dimension']], group_code=row['group'], group=row['group'],
            measurement='self_reported_voting', weight='PWSSWGT', source_cases=int(row['citizen_sample_n']),
            yes=yes / 10000, no=no / 10000, unknown=unknown / 10000,
            total=total / 10000, native_positive_pct=None,
            source_support_screen=int(row['citizen_sample_n']) >= 100,
            support_screen_not_precision=True, population_frame='civilian_adult_citizens',
            source_query='CPS-complete-four-year-citizen-query.csv'))
    return output


def ces_history(cells, factor):
    grouped = defaultdict(list)
    for cell in cells:
        grouped[cell['query'], cell['state_code'], cell['group_code']].append(cell)
    output = []
    for _, rows in sorted(grouped.items()):
        first = rows[0]
        record = rows[0]['query'].endswith(('record.html', 'reference.html'))
        yes = next(row for row in rows if row['outcome'].startswith('1: '))
        no = next(row for row in rows if row['outcome'].startswith('2: '))
        weights = [Decimal(row['weighted_cases']) for row in rows]
        total = sum(weights)
        positive, negative = Decimal(yes['weighted_cases']), Decimal(no['weighted_cases'])
        support = (first['group_code'] != '.' and yes['source_cases'] + no['source_cases'] >= 100
                   and min(yes['source_cases'], no['source_cases']) >= 30)
        output.append(dict(source='CES', year=first['year'], state_code=first['state_code'],
            dimension='religion' if factor == 'religion' else 'income',
            group_code=first['group_code'], group=first['group'],
            measurement='record_positive_not_confirmed_nonvote' if record else 'self_reported_voting',
            weight=first['weight'], source_cases=first['group_source_cases'],
            yes=float(positive), no=float(negative), unknown=float(total - positive - negative),
            total=float(total), native_positive_pct=float(yes['native_percent'])
            if yes['native_percent'] is not None else None,
            source_support_screen=support, support_screen_not_precision=True,
            population_frame='citizen_filtered_national_adult_survey_not_independent_state_population',
            source_query=first['query']))
    return output


def add_national(rows):
    grouped = defaultdict(list)
    for row in rows:
        grouped[row['source'], row['year'], row['dimension'], row['group_code'], row['measurement'], row['weight']].append(row)
    output = list(rows)
    for _, parts in sorted(grouped.items()):
        if {row['state_code'] for row in parts} != set(STATE_CODES.values()) or len(parts) != 51:
            raise ValueError('Historical national aggregation requires every state/DC')
        row = dict(parts[0], state_code='US', native_positive_pct=None,
                   source_query='sum_of_51_state_controls_not_average_of_percentages')
        for key in ('source_cases', 'yes', 'no', 'unknown', 'total'):
            row[key] = sum(part[key] for part in parts)
        row['source_support_screen'] = row['source_cases'] >= 100
        output.append(row)
    for row in output:
        row['source_positive_pct'] = 100 * row['yes'] / row['total'] if row['total'] else None
        row['unknown_pct'] = 100 * row['unknown'] / row['total'] if row['total'] else None
        row['selected_description_pct'] = (row['native_positive_pct'] if row['native_positive_pct'] is not None
            else row['source_positive_pct']) if row['source_support_screen'] and row['total'] else None
        row['administratively_observed_group_turnout'] = False
        row['confirmed_nonvote_from_no_record'] = False
    return output


def source_index(rows):
    selected = [row for row in rows if row['measurement'] == 'self_reported_voting']
    index = {(row['year'], row['state_code'], row['dimension'], row['group_code']): row for row in selected}
    if len(index) != len(selected):
        raise ValueError('Ambiguous historical prior or reference')
    return index


def rate(row, unknown):
    return (row['yes'] + unknown * row['unknown']) / row['total'] if row['total'] else None


def reference_shares(local, national, strength):
    if not local or len(local) != len(national) or strength <= 0:
        raise ValueError('Missing reference partition or invalid pooling strength')
    local_n = sum(row['source_cases'] for row in local)
    total, national_total = sum(row['total'] for row in local), sum(row['total'] for row in national)
    if national_total <= 0 or total <= 0 or local_n <= 0:
        raise ValueError('No source reference for this state')
    return [(local_n * row['total'] / total + strength * pooled['total'] / national_total)
            / (local_n + strength) for row, pooled in zip(local, national)]


def pooled_priors(local, national, strength, unknown):
    probabilities = []
    for row, pooled in zip(local, national):
        national_rate = rate(pooled, unknown)
        if national_rate is None:
            probabilities.append(.5)
            continue
        local_rate = rate(row, unknown)
        n = row['source_cases']
        probabilities.append(national_rate if local_rate is None else
            (n * local_rate + strength * national_rate) / (n + strength))
    return probabilities


def scenarios(rows, uf, settings=GRID):
    index = source_index(rows)
    codes = sorted(STATE_CODES.values())
    populations = {code: sum(row['total'] for row in rows if row['source'] == 'CPS'
        and row['year'] == 2024 and row['state_code'] == code and row['dimension'] == 'age') for code in codes}
    if set(uf) != set(codes) or CENTRAL not in settings:
        raise ValueError('Every state/DC benchmark and the declared central scenario are required')
    groups = {dim: [(r['group_code'], r['group']) for r in rows if r['year'] == 2024
        and r['state_code'] == 'US' and r['dimension'] == dim and r['measurement'] == 'self_reported_voting'] for dim in LABELS}
    cases, decisions, central, ranges = [], [], {}, defaultdict(list)
    for dimension, labels in groups.items():
        names = [name for name, _ in labels]
        if not names or len(set(names)) != len(names):
            raise ValueError('Empty or duplicated model group definition')
        for setting in settings:
            reference, prior, strength, unknown, contrast, factor = setting
            national = [[0.0] * 4 for _ in names]
            accepted = 0
            for code in codes:
                reference_rows = [index[reference, code, dimension, name] for name in names]
                country_reference = [index[reference, 'US', dimension, name] for name in names]
                prior_rows = [index[prior, code, dimension, name] for name in names]
                country_prior = [index[prior, 'US', dimension, name] for name in names]
                shares = reference_shares(reference_rows, country_reference, strength)
                group_pop = [populations[code] * share for share in shares]
                probabilities = pooled_priors(prior_rows, country_prior, strength, unknown)
                ballots = uf[code] * factor
                identity = dict(state_code=code, dimension=dimension, reference_year=reference,
                    prior_year=prior, pooling_strength=strength, unknown_assignment=unknown,
                    log_odds_contrast=contrast, ballot_factor=factor)
                try:
                    values = calibrate(group_pop, probabilities, ballots, contrast)
                    feasible = bounds(group_pop, ballots)
                except ValueError as error:
                    decisions.append(dict(identity, status='rejected', reason=str(error),
                                          aggregate_ballots=ballots, modeled_sum=None))
                    continue
                accepted += 1
                decisions.append(dict(identity, status='feasible', reason='', aggregate_ballots=ballots,
                                      modeled_sum=sum(values)))
                for i, ((key, label), population, value, limits, ref, prev) in enumerate(zip(
                        labels, group_pop, values, feasible, reference_rows, prior_rows)):
                    percent = 100 * value / population if population else None
                    row = dict(identity, group_code=key, group=label, reference_citizens=population,
                        modeled_ballots=value, conditional_voting_pct=percent,
                        exact_feasible_min_pct=100 * limits[0] / population if population else None,
                        exact_feasible_max_pct=100 * limits[1] / population if population else None)
                    cases.append(row)
                    if percent is not None:
                        ranges[code, dimension, key].append(percent)
                    for j, number in enumerate((population, value, *limits)):
                        national[i][j] += number
                    if setting == CENTRAL:
                        central[code, dimension, key] = dict(row,
                            reference_source_cases=ref['source_cases'], prior_source_cases=prev['source_cases'],
                            source_reference_sample_zero=ref['source_cases'] == 0,
                            source_prior_sample_zero=prev['source_cases'] == 0,
                            source_description_supported=ref['source_support_screen'],
                            source=ref['source'], source_query=ref['source_query'])
            if accepted != 51:
                if setting == CENTRAL:
                    raise ValueError('Central all-state scenario is incomplete')
                continue
            for (key, label), (population, value, lower, upper) in zip(labels, national):
                percent = 100 * value / population if population else None
                identity = dict(state_code='US', dimension=dimension, reference_year=reference,
                    prior_year=prior, pooling_strength=strength, unknown_assignment=unknown,
                    log_odds_contrast=contrast, ballot_factor=factor)
                row = dict(identity, group_code=key, group=label, reference_citizens=population,
                    modeled_ballots=value, conditional_voting_pct=percent,
                    exact_feasible_min_pct=100 * lower / population if population else None,
                    exact_feasible_max_pct=100 * upper / population if population else None)
                cases.append(row)
                if percent is not None:
                    ranges['US', dimension, key].append(percent)
                if setting == CENTRAL:
                    ref, prev = index[reference, 'US', dimension, key], index[prior, 'US', dimension, key]
                    central['US', dimension, key] = dict(row,
                        reference_source_cases=ref['source_cases'], prior_source_cases=prev['source_cases'],
                        source_reference_sample_zero=ref['source_cases'] == 0,
                        source_prior_sample_zero=prev['source_cases'] == 0,
                        source_description_supported=ref['source_support_screen'], source=ref['source'],
                        source_query='coherent_sum_of_51_state_models_including_DC')
    points = []
    for identity, row in sorted(central.items()):
        sensitivity = ranges[identity]
        if not sensitivity:
            row = dict(row, reference_citizens=None, modeled_ballots=None)
        points.append(dict(row, year=2026,
            sensitivity_min_pct=min(sensitivity) if sensitivity else None,
            sensitivity_max_pct=max(sensitivity) if sensitivity else None,
            disposition='conditional_model_not_measured' if sensitivity else 'empty_source_reference_not_zero_population',
            frame_correspondence_assumed_not_verified=True, reference_composition_partially_pooled=True,
            group_population_independently_qualified=False, administratively_observed_group_turnout=False,
            individual_history_identified=False, confidence_interval=None, local_allocation=False))
    return points, cases, decisions


def backtest(rows):
    index = source_index(rows)
    output = []
    for dimension in LABELS:
        names = [row['group_code'] for row in rows if row['year'] == 2024 and row['state_code'] == 'US'
                 and row['dimension'] == dimension and row['measurement'] == 'self_reported_voting']
        for code in sorted(STATE_CODES.values()) + ['US']:
            target = [index[2024, code, dimension, name] for name in names]
            priors = [index[2022, code, dimension, name] for name in names]
            national = [index[2022, 'US', dimension, name] for name in names]
            population = [row['total'] for row in target]
            total, ballots = sum(population), sum(row['yes'] for row in target)
            if not total:
                continue
            predicted = calibrate(population, pooled_priors(priors, national, 25, 0), ballots)
            for observed, estimate in zip(target, predicted):
                actual = rate(observed, 0)
                point = estimate / observed['total'] if observed['total'] else None
                output.append(dict(state_code=code, dimension=dimension, group_code=observed['group_code'],
                    group=observed['group'], target_year=2024, prior_year=2022,
                    source_cases=observed['source_cases'], full_source_weight=observed['total'],
                    observed_source_pct=100 * actual if actual is not None else None,
                    predicted_pct=100 * point if point is not None else None,
                    error_pp=100 * (point - actual) if point is not None else None,
                    equal_group_error_pp=100 * (ballots / total - actual) if actual is not None else None,
                    source_support_screen=observed['source_support_screen'],
                    known_target_state_total_supplied=True, independent_population_validation=False,
                    qualification='2024_source_frame_given_total_not_2026_prediction_or_admin_validation'))
    return output


def current_religion_checks(points, sources, uf):
    national = [row for row in sources if row['state_code'] == 'US' and row['race_type'] == 'HG'
                and row['question_id'] == 100326]
    if len(national) != 1:
        raise ValueError('Ambiguous current national House religion composition')
    source = national[0]
    mapping = {'Catholic': ('2',), 'Mormon': ('3',), 'Jewish': ('5',), 'Muslim': ('6',),
               'No religious affiliation': ('9', '10', '11')}
    ballots = sum(value for code, value in uf.items() if code != 'DC')
    output = []
    for answer in source['answers']:
        if answer['label'] not in mapping:
            continue
        selected = [r for r in points if r['state_code'] not in ('US', 'DC') and r['dimension'] == 'religion'
                    and r['group_code'] in mapping[answer['label']]]
        if len(selected) != 50 * len(mapping[answer['label']]) or not answer['supplied']:
            raise ValueError('Incomplete current-source comparison')
        population = sum(r['reference_citizens'] for r in selected)
        modeled = sum(r['modeled_ballots'] for r in selected)
        implied = ballots * answer['native_percent'] / population if population else None
        output.append(dict(state_code='US50', group=answer['label'], group_codes=mapping[answer['label']],
            native_current_voter_share_pct=answer['native_percent'], modeled_current_voter_share_pct=100*modeled/ballots,
            prior_model_conditional_voting_pct=100*modeled/population if population else None,
            current_composition_implied_voting_pct=implied if implied is not None and 0 <= implied <= 100 else None,
            raw_implied_voting_pct=implied, reference_citizens=population, aggregate_ballots=ballots,
            source_timestamp=source['source']['native_timestamp'], source_sha256=source['source']['original_sha256'],
            source_url=source['source']['source_url'],
            qualification='different_assumptions_not_independent_population_validation_no_DC_in_either_term',
            category_and_frame_correspondence_assumed=True, confidence_interval=None))
    return output


def build(inputs, output):
    manifest = verified_inputs(inputs)
    protocol = json.loads((inputs / 'model-protocol.json').read_text())
    if protocol['central'] != list(CENTRAL) or protocol['pooling_strengths'] != [25, 100, 500]:
        raise ValueError('Model protocol differs from the declared estimator')
    import csv
    with (inputs / 'CPS-complete-four-year-citizen-query.csv').open(newline='') as stream:
        rows = cps_history(list(csv.DictReader(stream)))
    receipts = json.loads((inputs / 'CES-all-source-receipts.json').read_text())
    cells = []
    for name, receipt in sorted(receipts.items()):
        body = (inputs / name).read_bytes()
        if len(body) != receipt['bytes'] or hashlib.sha256(body).hexdigest() != receipt['sha256']:
            raise ValueError('CES original and acquisition receipt differ')
        factor = receipt['parameters']['column']
        parsed = ces_state_cells(body, name, receipt, factor=factor, years=YEARS)
        cells.extend(dict(cell, dimension='religion' if factor == 'religion' else 'income') for cell in parsed)
        rows.extend(ces_history(parsed, factor))
    labels = defaultdict(set)
    for row in rows:
        labels[row['dimension'], row['group_code']].add(row['group'])
    if any(len(values) != 1 for values in labels.values()):
        raise ValueError('Historical native category labels changed; no silent crosswalk is allowed')
    history = add_national(rows)
    uf_rows = json.loads((inputs / 'UF-current.json').read_text())['rows']
    uf = {row['state_code']: row['ballots'] for row in uf_rows if row['state_code'] in STATE_CODES.values()}
    points, cases, decisions = scenarios(history, uf)
    validation = backtest(history)
    current_checks = current_religion_checks(points,
        json.loads((inputs / 'current-2026-religion-source-tables.json').read_text()), uf)
    coverage = []
    for code in sorted(STATE_CODES.values()) + ['US']:
        for dimension in LABELS:
            selected = [r for r in history if r['state_code'] == code and r['dimension'] == dimension]
            for year in (*YEARS, 2026):
                actual = [r for r in selected if r['year'] == year and r['measurement'] == 'self_reported_voting']
                modeled = [r for r in points if r['state_code'] == code and r['dimension'] == dimension] if year == 2026 else []
                coverage.append(dict(state_code=code, dimension=dimension, year=year,
                    historical_source_rows=len(actual), supported_historical_descriptions=sum(r['source_support_screen'] for r in actual),
                    provisional_model_rows=len(modeled),
                    disposition='conditional_model_not_observed' if modeled else 'historical_survey_source' if actual else
                    'no_source_selected_for_this_query_not_global_absence',
                    current_measured_population_rate=False, new_county_or_precinct_estimate=False))
    output.mkdir(parents=True)
    outputs = {'complete-historical-group-query.csv': history, 'complete-CES-native-cell-query.csv': cells,
        'complete-2026-conditional-group-estimates.csv': points, 'complete-2026-sensitivity-query.csv': cases,
        'complete-2026-aggregate-decisions.csv': decisions, 'complete-historical-source-backtest.csv': validation,
        'complete-nationwide-coverage-query.csv': coverage,
        'complete-current-religion-model-check.csv': current_checks}
    for name, data in outputs.items():
        (output / name).write_bytes(csv_bytes(data))
    summary = dict(contract='participation.nationwide_demographic_participation.v1',
        jurisdictions=52, includes_DC=True, dimensions=LABELS, historical_rows=len(history),
        conditional_rows=len(points), sensitivity_rows=len(cases), aggregate_decisions=len(decisions),
        coverage_rows=len(coverage), central_setting=CENTRAL, settings=GRID,
        state_names=dict(manifest['state_names'], US='United States (50 states and D.C.)'),
        source_population_frame_qualification=False, private_individual_data_used=False,
        ballot_benchmarks=dict(uf, US=sum(uf.values())),
        does_not_recover_Civic_withheld_cells=True,
        zero_source_cases_not_zero_population=True, source_record_absence_not_confirmed_nonvoting=True,
        point_estimates_not_observed_turnout=True, new_precinct_population_allocation=False)
    (output / 'summary.json').write_bytes(encoded(summary))
    display = dict(summary=summary, history=history, estimates=points, backtest=validation, coverage=coverage,
                   current_religion_checks=current_checks)
    (output / 'viewer-data.json').write_bytes(encoded(display))
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.inputs, args.output)))
