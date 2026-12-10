"""Historically selected conditional allocations with source-matched income inputs."""

import argparse
from collections import defaultdict
import csv
import json
import math
from pathlib import Path
import statistics


METHODS = ('national', 'pooled-25', 'pooled-100', 'pooled-500', 'local')
RULES = ('lower-classification', 'classifiable-MAR', 'upper-classification')
DIMENSIONS = ('age', 'race', 'sex', 'education', 'income', 'religion')
NUMBERS = ('n', 'weight', 'weight_squared', 'positive_n', 'nonvote_n', 'unknown_n',
           'positive_weight', 'nonvote_weight', 'unknown_weight', 'reference_n',
           'reference_weight', 'assumed_nonvote_weight')


def load_cells(path):
    with Path(path).open(newline='') as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        row['year'] = int(row['year'])
        for key in NUMBERS:
            row[key] = int(row[key]) if key.endswith('_n') or key == 'n' else float(row[key])
        if (any(not math.isfinite(row[key]) or row[key] < 0 for key in NUMBERS)
                or not math.isclose(row['weight'], row['positive_weight'] + row['nonvote_weight']
                                    + row['unknown_weight'], rel_tol=1e-10, abs_tol=1e-7)
                or row['n'] != row['positive_n'] + row['nonvote_n'] + row['unknown_n']):
            raise ValueError('Invalid source denominator or outcome partition')
    keys = [(r['source'], r['year'], r['state'], r['dimension'], r['group']) for r in rows]
    if len(keys) != len(set(keys)):
        raise ValueError('Duplicate source group')
    return rows


def rate(row, rule='lower-classification'):
    if rule not in RULES:
        raise ValueError('Unknown missingness rule')
    if not row or not row['weight']:
        return None
    y, n, u = (row[k + '_weight'] for k in ('positive', 'nonvote', 'unknown'))
    return (y / (y + n) if y + n else None) if rule == 'classifiable-MAR' else (
        (y + (u if rule == 'upper-classification' else 0)) / (y + n + u))


def pooled_rate(local, national, method, rule):
    if method not in METHODS:
        raise ValueError('Unknown prior method')
    national_p = rate(national, rule)
    local_p = rate(local, rule)
    if national_p is None:
        raise ValueError('National prior unavailable, not zero')
    if method == 'national' or local_p is None:
        return national_p
    if method == 'local':
        return local_p
    effective = local['weight'] ** 2 / local['weight_squared']
    strength = int(method.split('-')[1])
    return (effective * local_p + strength * national_p) / (effective + strength)


def calibrate(populations, priors, target):
    if (len(populations) != len(priors) or not populations
            or any(not math.isfinite(v) or v <= 0 for v in populations)
            or any(not math.isfinite(v) or not 0 <= v <= 1 for v in priors)
            or not math.isfinite(target) or not 0 <= target <= sum(populations)):
        raise ValueError('Infeasible or invalid conditional allocation')
    if target in (0, sum(populations)):
        return [float(target > 0)] * len(populations)
    logits = [math.log(max(1e-9, min(1 - 1e-9, p)) / (1 - max(1e-9, min(1 - 1e-9, p))))
              for p in priors]
    low, high = -80., 80.
    for _ in range(90):
        offset = (low + high) / 2
        values = [1 / (1 + math.exp(-v - offset)) for v in logits]
        if sum(n * p for n, p in zip(populations, values)) < target:
            low = offset
        else:
            high = offset
    result = [1 / (1 + math.exp(-v - (low + high) / 2)) for v in logits]
    if not math.isclose(sum(n * p for n, p in zip(populations, result)), target,
                        rel_tol=1e-11, abs_tol=1e-7):
        raise ValueError('Conditional ballots do not reconcile')
    return result


def index_cells(rows):
    return {(r['source'], r['year'], r['state'], r['dimension'], r['group']): r for r in rows}


def backtest(rows, prior_year, target_year, source='CPS'):
    index = index_cells(rows)
    output = []
    targets = defaultdict(list)
    for row in rows:
        if (row['source'] == source and row['year'] == target_year and row['dimension'] in DIMENSIONS
                and row['state'] != 'US' and row['weight'] > 0):
            targets[row['state'], row['dimension']].append(row)
    for (state, dimension), target_rows in sorted(targets.items()):
        populations = [r['weight'] for r in target_rows]
        target_total = sum(r['positive_weight'] for r in target_rows)
        for method in METHODS:
            priors = []
            for row in target_rows:
                local = index.get((source, prior_year, state, dimension, row['group']))
                national = index.get((source, prior_year, 'US', dimension, row['group']))
                priors.append(pooled_rate(local, national, method, 'lower-classification'))
            predictions = calibrate(populations, priors, target_total)
            for row, prediction in zip(target_rows, predictions):
                observed = rate(row)
                output.append(dict(source=source, prior_year=prior_year, target_year=target_year,
                                   state=state, dimension=dimension, group=row['group'], method=method,
                                   target_n=row['n'], target_unknown_pct=100 * row['unknown_weight'] / row['weight'],
                                   common_support_screen=row['n'] >= 100,
                                   observed_source_pct=100 * observed, predicted_pct=100 * prediction,
                                   absolute_error_pp=100 * abs(prediction - observed)))
    return output


def scores(predictions):
    grouped = defaultdict(list)
    for row in predictions:
        if row['common_support_screen']:
            grouped[row['source'], row['prior_year'], row['target_year'], row['dimension'], row['method']].append(row)
    output = []
    for key, rows in sorted(grouped.items()):
        states = defaultdict(list)
        for row in rows:
            states[row['state']].append(row['absolute_error_pp'])
        output.append(dict(zip(('source', 'prior_year', 'target_year', 'dimension', 'method'), key),
                           state_macro_MAE_pp=statistics.mean(statistics.mean(v) for v in states.values()),
                           cell_MAE_pp=statistics.mean(r['absolute_error_pp'] for r in rows),
                           states=len(states), cells=len(rows)))
    return output


def select_models(rows):
    training = [r for r in rows if r['source'] == 'CPS' and r['year'] in (2018, 2022)]
    if {r['year'] for r in training} != {2018, 2022}:
        raise ValueError('Required historical training episode absent')
    candidates = scores(backtest(training, 2018, 2022))
    selected = {}
    for dimension in DIMENSIONS[:-1]:
        choices = [r for r in candidates if r['dimension'] == dimension]
        if len(choices) != len(METHODS):
            raise ValueError('Incomplete training-method comparison')
        best = min(choices, key=lambda r: (r['state_macro_MAE_pp'], METHODS.index(r['method'])))
        selected[dimension] = best['method']
    return dict(training_pair=[2018, 2022], selected=selected, complete_training_scores=candidates,
                religion_method='national', selection_uses_2024=False)


def country_allocations(rows, required_states):
    grouped, complete, partial = defaultdict(list), [], []
    for row in rows:
        grouped[row['dimension'], row['group'], row['method'], row['unknown_rule']].append(row)
    for _, parts in sorted(grouped.items()):
        present = {part['state'] for part in parts}
        if len(present) != len(parts) or not present <= set(required_states):
            raise ValueError('Duplicate or unexpected state in national allocation')
        is_complete = present == set(required_states)
        row = dict(parts[0], state='US' if is_complete else 'PARTIAL-US')
        for key in ('reference_n', 'historical_post_or_CPS_n', 'assumed_group_population', 'conditional_ballots'):
            row[key] = sum(part[key] for part in parts)
        total = row['assumed_group_population']
        row['conditional_pct'] = 100 * row['conditional_ballots'] / total
        for key in ('aggregate_feasible_low_pct', 'aggregate_feasible_high_pct'):
            row[key] = sum(p[key] * p['assumed_group_population'] for p in parts) / total
        if is_complete:
            complete.append(row)
        else:
            partial.append(dict(row, contributing_jurisdictions=len(present),
                                required_jurisdictions=len(required_states),
                                missing_states=';'.join(sorted(set(required_states) - present)),
                                scope_status='partial_state_sum_not_a_national_group_estimate'))
    return complete, partial


def scenarios(rows, selection, benchmarks):
    index, output, decisions = index_cells(rows), [], []
    states = sorted(benchmarks)
    for dimension in DIMENSIONS:
        source = 'CES-common' if dimension == 'religion' else 'CPS'
        groups = sorted(r['group'] for r in rows if r['source'] == source and r['year'] == 2024
                        and r['state'] == 'US' and r['dimension'] == dimension)
        selected = 'national' if dimension == 'religion' else selection['selected'][dimension]
        for state in states:
            reference = [index.get((source, 2024, state, dimension, g)) for g in groups]
            complete = [r for r in reference if r and r['reference_weight'] > 0]
            ref_total = sum(r['reference_weight'] for r in complete)
            citizen_total = index['CPS', 2024, state, 'overall', 'All']['weight']
            target = benchmarks[state]
            populations = [citizen_total * r['reference_weight'] / ref_total for r in complete]
            for g, ref in zip(groups, reference):
                decisions.append(dict(state=state, dimension=dimension, group=g,
                                      status='conditional_source_frame' if ref else 'sample_zero_reference_not_zero_population',
                                      population_2026_qualified=False, selected_method=selected))
            for method in METHODS:
                for rule in RULES:
                    priors = []
                    for ref in complete:
                        local = index.get((source, 2022, state, dimension, ref['group']))
                        national = index.get((source, 2022, 'US', dimension, ref['group']))
                        priors.append(pooled_rate(local, national, method, rule))
                    predictions = calibrate(populations, priors, target)
                    for ref, population, prediction in zip(complete, populations, predictions):
                        lower = max(0., target - (citizen_total - population)) / population
                        upper = min(target, population) / population
                        output.append(dict(state=state, dimension=dimension, group=ref['group'],
                                           method=method, unknown_rule=rule,
                                           selected_reference=(method == selected and rule == 'lower-classification'),
                                           reference_source=source, reference_n=ref['reference_n'],
                                           historical_post_or_CPS_n=ref['n'],
                                           assumed_group_population=population, conditional_pct=100 * prediction,
                                           conditional_ballots=population * prediction,
                                           aggregate_feasible_low_pct=100 * lower,
                                           aggregate_feasible_high_pct=100 * upper,
                                           population_2026_qualified=False))
    country, partial = country_allocations(output, states)
    output.extend(country)
    incomplete = {(r['dimension'], r['group']) for r in partial}
    for dimension in DIMENSIONS:
        for group in sorted({r['group'] for r in output if r['dimension'] == dimension}):
            decisions.append(dict(state='US', dimension=dimension, group=group,
                                  status=('incomplete_state_reference_not_a_national_group_estimate'
                                          if (dimension, group) in incomplete else
                                          'sum_of_state_conditional_models_not_average_of_rates'),
                                  population_2026_qualified=False,
                                  selected_method='national' if dimension == 'religion' else selection['selected'][dimension]))
    return output, decisions, partial


def write_csv(path, rows):
    with Path(path).open('x', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def build(inputs, output):
    rows = load_cells(inputs / 'historical-source-cells.csv')
    selection = json.loads((inputs / 'training-selection.json').read_text())
    if selection != select_models(rows):
        raise ValueError('Historical-only training selection changed')
    benchmarks = json.loads((inputs / '2026-ballot-benchmarks.json').read_text())
    predictions = []
    for pair in ((2018, 2022), (2022, 2024), (2020, 2024)):
        predictions.extend(backtest(rows, *pair))
    predictions.extend(backtest(rows, 2022, 2024, source='CES-common'))
    score_rows = scores(predictions)
    modeled, decisions, partial = scenarios(rows, selection, benchmarks)
    historical = []
    for row in rows:
        historical.append(dict(row, lower_classification_pct=100 * rate(row) if row['weight'] else None,
                               unknown_weight_pct=100 * row['unknown_weight'] / row['weight'] if row['weight'] else None,
                               classifiable_MAR_pct=100 * rate(row, 'classifiable-MAR')
                               if rate(row, 'classifiable-MAR') is not None else None,
                               upper_classification_pct=100 * rate(row, 'upper-classification') if row['weight'] else None,
                               support_n100_not_design_precision=row['n'] >= 100,
                               design_confidence_interval=None))
    envelopes = []
    grouped = defaultdict(list)
    for row in modeled:
        grouped[row['state'], row['dimension'], row['group']].append(row)
    for _, parts in sorted(grouped.items()):
        selected = next(row for row in parts if row['selected_reference'])
        envelopes.append(dict(selected, selected_assumption_min_pct=min(p['conditional_pct'] for p in parts),
                              selected_assumption_max_pct=max(p['conditional_pct'] for p in parts),
                              range_is_confidence_interval=False))
    output.mkdir(parents=True)
    for name, result in [('complete-historical-source-classifications.csv', historical),
                         ('complete-historical-predictions.csv', predictions),
                         ('complete-historical-scores.csv', score_rows),
                         ('complete-2026-conditional-scenarios.csv', modeled),
                         ('complete-2026-partial-country-allocations.csv', partial),
                         ('complete-2026-selected-and-ranges.csv', envelopes),
                         ('complete-2026-scope-decisions.csv', decisions)]:
        write_csv(output / name, result)
    summary = dict(selection=selection, historical_rows=len(historical), historical_predictions=len(predictions),
                   conditional_scenarios=len(modeled), scenario_decisions=len(decisions),
                   selected_rows=len(envelopes), partial_country_rows=len(partial),
                   incomplete_country_groups=len({r['group'] for r in partial}),
                   ballots=sum(benchmarks.values()),
                   population_2026_qualified=False, design_confidence_intervals=False,
                   score_rows=score_rows, income_source='CPS HEFAMINC, not CES composition scaled to CPS')
    (output / 'summary.json').write_text(json.dumps(summary, indent=2, sort_keys=True) + '\n')
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.inputs, args.output)))
