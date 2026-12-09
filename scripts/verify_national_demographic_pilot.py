"""Independent arithmetic checks of complete demographic pilot outputs."""

import argparse
from collections import defaultdict
import csv
import hashlib
import json
from pathlib import Path


def rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))


def close(left, right, tolerance=1e-5):
    if abs(left - right) > tolerance:
        raise ValueError(f'Pilot numerical mismatch: {left} versus {right}')


def verify(inputs, product):
    source = json.loads((inputs / 'source-manifest.json').read_text())
    if source['private_individual_records_included'] is not False:
        raise ValueError('Private source records are not allowed')
    for name, receipt in source['files'].items():
        path = Path(name)
        if path.is_absolute() or '..' in path.parts:
            raise ValueError('Unsafe input path')
        body = (inputs / name).read_bytes()
        if dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest()) != receipt:
            raise ValueError('Changed source body')
    national, ecology = product / 'national', product / 'ecology'
    summary = json.loads((national / 'summary.json').read_text())
    uf = {row['state_code']: row for row in json.loads((inputs / 'UF-current.json').read_text())['rows']}
    if summary['measured_group_turnout_in_2026'] is not False or summary['confidence_intervals'] is not None:
        raise ValueError('An assumption scenario was promoted to measured turnout or a confidence interval')
    scenarios = rows(national / 'complete-2026-national-state-conditional-scenarios.csv')
    central = [row for row in scenarios if row['conditional_voting_pct']]
    if {row['state_code'] for row in central if row['dimension'] == 'age_group'} != set(uf) - {'US'} | {'US'}:
        raise ValueError('Incomplete national/state scenario inventory')
    sums = defaultdict(lambda: [0.0, 0.0])
    for row in central:
        population, voters = float(row['reference_citizens']), float(row['modeled_ballots'])
        close(100 * voters / population, float(row['conditional_voting_pct']))
        if not 0 <= voters <= population + .001:
            raise ValueError('Impossible conditional group count')
        if float(row['exact_feasible_min_pct']) > float(row['conditional_voting_pct']) + 1e-7 or float(row['exact_feasible_max_pct']) < float(row['conditional_voting_pct']) - 1e-7:
            raise ValueError('Point lies outside its own aggregate feasible set')
        sums[row['state_code'], row['dimension']][0] += population
        sums[row['state_code'], row['dimension']][1] += voters
    target = sum(value['ballots'] for code, value in uf.items() if code != 'US')
    for (code, dimension), (population, voters) in sums.items():
        close(voters, target if code == 'US' else uf[code]['ballots'], .05)
    cases = rows(national / 'complete-CPS-scenario-cases.csv')
    case_sums = defaultdict(lambda: [0.0, 0.0])
    for row in cases:
        key = tuple(row[name] for name in ['state_code', 'dimension', 'reference_year', 'prior_year', 'unknown_assignment', 'log_odds_contrast', 'ballot_factor'])
        case_sums[key][0] += float(row['reference_citizens'])
        case_sums[key][1] += float(row['modeled_ballots'])
    for key, (population, voters) in case_sums.items():
        close(voters, uf[key[0]]['ballots'] * float(key[-1]), .05)
    for row in cases:
        key = tuple(row[name] for name in ['state_code', 'dimension', 'reference_year', 'prior_year', 'unknown_assignment', 'log_odds_contrast', 'ballot_factor'])
        total, voters = case_sums[key]
        n, value = float(row['reference_citizens']), float(row['modeled_ballots'])
        lower, upper = max(0, voters - (total - n)), min(n, voters)
        if value < lower - .05 or value > upper + .05:
            raise ValueError('Sensitivity case violates an aggregate constraint')
    descriptions = rows(national / 'complete-CPS-national-state-survey-estimates.csv')
    for row in descriptions:
        if not row['denominator_weight_units'] or row['denominator_weight_units'] == '0':
            if row['reported_voting_pct']:
                raise ValueError('Missing source denominator was replaced by zero turnout')
            continue
        denominator = int(row['denominator_weight_units'])
        yes, no, unknown = (int(row[key]) for key in ['reported_vote_weight_units', 'reported_nonvote_weight_units', 'unknown_weight_units'])
        if yes + no + unknown != denominator:
            raise ValueError('CPS outcome accounting does not reconcile')
        close(100 * yes / denominator, float(row['reported_voting_pct']))
    ces = rows(national / 'complete-CES-native-aggregate-query.csv')
    ces_groups = defaultdict(list)
    for row in ces:
        ces_groups[row['query'], row['year'], row['group_code']].append(row)
    for values in ces_groups.values():
        expected = float(values[0]['group_weighted_cases'])
        close(sum(float(row['weighted_cases']) for row in values), expected, 1e-5)
        if sum(int(row['source_cases']) for row in values) != int(values[0]['group_source_cases']):
            raise ValueError('CES native cases do not reconcile')
    religion = rows(national / 'complete-CES-national-religion-descriptions.csv')
    if any(row['source_weighted_positive_pct'] for row in religion if row['year'] == '2024' and row['query'].startswith('validated')):
        raise ValueError('CES 2024 unvalidated data were labeled validated')
    religion_cases = rows(national / 'complete-religion-scenario-cases.csv')
    religion_totals = defaultdict(lambda: [0.0, 0.0])
    for row in religion_cases:
        key = tuple(row[name] for name in ['reference_year', 'prior_source', 'unknown_assignment', 'log_odds_contrast', 'ballot_factor'])
        religion_totals[key][0] += float(row['reference_citizens'])
        religion_totals[key][1] += float(row['modeled_ballots'])
    for key, (population, voters) in religion_totals.items():
        close(voters, target * float(key[-1]), .05)
    for row in religion_cases:
        key = tuple(row[name] for name in ['reference_year', 'prior_source', 'unknown_assignment', 'log_odds_contrast', 'ballot_factor'])
        total, voters = religion_totals[key]
        population, value = float(row['reference_citizens']), float(row['modeled_ballots'])
        if not max(0, voters - (total - population)) - .05 <= value <= min(population, voters) + .05:
            raise ValueError('Religion sensitivity case exceeds its conditional feasible set')
    ecological = {name: verify_ecology(inputs, product / name) for name in ['ecology', 'ecology-midterm']
                  if (product / name).is_dir()}
    return dict(status='passed', CPS_cases_checked=len(cases), CES_native_cells_checked=len(ces),
                religion_cases_checked=len(religion_cases), ecological=ecological,
                ecological_predictions_checked=sum(value['predictions_checked'] for value in ecological.values()),
                all_source_outcomes_and_aggregate_constraints_reconcile=True,
                scenarios_not_promoted_to_measured_2026_turnout=True)


def verify_ecology(inputs, ecology):
    metadata = json.loads((ecology / 'summary.json').read_text())
    raw = json.loads((inputs / f"NC-{metadata['year']}-published-aggregates.json").read_text())['records']
    source = {(row['county'], row['precinct'], row['dimension'], row['group']): row for row in raw}
    overall = {(row['county'], row['precinct']): row for row in raw if row['dimension'] == 'overall'}
    predictions = rows(ecology / 'complete-county-heldout-precinct-predictions.csv')
    unit_groups = defaultdict(list)
    metrics = defaultdict(lambda: [0.0, 0.0, 0.0])
    for row in predictions:
        key = tuple(row[name] for name in ['method', 'dimension', 'county', 'precinct'])
        unit_groups[key].append(row)
        n = float(row['registered'])
        native = source.get((row['county'], row['precinct'], row['dimension'], row['group']))
        if native is None:
            if n or float(row['actual_source_participants']):
                raise ValueError('An absent source group was assigned invented counts')
        else:
            if native['registered'] is None or native['participants'] is None or native['quality']:
                raise ValueError('An unqualified source group entered the backtest')
            close(n, native['registered'])
            close(float(row['actual_source_participants']), native['participants'])
        if n:
            actual, estimate = float(row['actual_source_participants']), float(row['conditional_inferred_participants'])
            error = 100 * (estimate - actual) / n
            close(error, float(row['error_pp']))
            metric = metrics[row['method'], row['dimension'], row['group']]
            metric[0] += n
            metric[1] += n * abs(error)
            metric[2] += n * abs(float(row['proportional_error_pp']))
    for key, values in unit_groups.items():
        total = sum(float(row['registered']) for row in values)
        ballots = sum(float(row['actual_source_participants']) for row in values)
        native = overall[key[2], key[3]]
        close(total, native['registered'])
        close(ballots, native['participants'])
        close(sum(float(row['conditional_inferred_participants']) for row in values), ballots, .001)
        for row in values:
            n, value = float(row['registered']), float(row['conditional_inferred_participants'])
            if not max(0, ballots - (total - n)) - .001 <= value <= min(n, ballots) + .001:
                raise ValueError('Ecological inference exceeds observed source constraints')
    for row in rows(ecology / 'complete-ecological-validation-by-group.csv'):
        total, absolute, baseline = metrics[row['method'], row['dimension'], row['group']]
        close(total, float(row['registered_in_selected_units']))
        close(absolute / total, float(row['group_rate_MAE_pp']))
        close(baseline / total, float(row['proportional_MAE_pp']))
    fits = json.loads((ecology / 'complete-ecological-fit-checks.json').read_text())
    for fit in fits:
        if set(fit['training_counties']) & set(fit['heldout_counties']):
            raise ValueError('County holdout leakage')
    return dict(year=metadata['year'], prior_year=metadata['prior_year'], predictions_checked=len(predictions),
                source_group_truths_verified=True, county_holdouts_disjoint=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--product', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    proof = verify(args.inputs, args.product)
    args.output.write_text(json.dumps(proof, indent=2) + '\n')
    print(json.dumps(proof))
