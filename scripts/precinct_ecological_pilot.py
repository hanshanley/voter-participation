"""Backtest aggregate turnout allocation against held-out public group counts."""

import argparse
from collections import defaultdict
import hashlib
import json
import math
import sys
from itertools import product
from pathlib import Path

import numpy as np

from scripts.demographic_pilot_sources import csv_bytes, encoded, verify_inputs
from scripts.national_demographic_pilot import bounds, calibrate


def bounded_fit(x, y, weights, prior=None, strength=0.0):
    x, y, weights = np.asarray(x, dtype=float), np.asarray(y, dtype=float), np.asarray(weights, dtype=float)
    if (x.ndim != 2 or y.shape != (len(x),) or weights.shape != y.shape or len(x) < x.shape[1]
            or not np.isfinite(x).all() or not np.isfinite(y).all() or not np.isfinite(weights).all()
            or (weights <= 0).any() or (x < 0).any() or (y < 0).any() or (y > 1).any()
            or not np.allclose(x.sum(axis=1), 1)):
        raise ValueError('Invalid ecological regression frame')
    weights = weights / weights.sum()
    gram = x.T @ (x * weights[:, None])
    rhs = x.T @ (y * weights)
    values = np.full(x.shape[1], np.average(y, weights=weights)) if prior is None else np.asarray(prior, dtype=float).copy()
    if values.shape != (x.shape[1],) or not np.isfinite(values).all() or (values < 0).any() or (values > 1).any() or strength < 0:
        raise ValueError('Invalid ecological prior')
    if strength:
        penalty = strength * (x.T @ weights)
        gram = gram + np.diag(penalty)
        rhs = rhs + penalty * values
    unsupported = np.diag(gram) == 0
    error = float('inf')
    for iteration in range(50000):
        for column in range(x.shape[1]):
            if not unsupported[column]:
                values[column] = np.clip(values[column] + (rhs[column] - gram[column] @ values) / gram[column, column], 0, 1)
        gradient = gram @ values - rhs
        violations = np.where(values <= 1e-12, np.minimum(gradient, 0),
                              np.where(values >= 1 - 1e-12, np.maximum(gradient, 0), gradient))
        error = float(np.max(np.abs(violations[~unsupported]))) if (~unsupported).any() else 0.0
        if error < 1e-10:
            break
    if error >= 1e-8:
        raise ValueError('Bounded ecological regression failed its KKT check')
    condition = float(np.linalg.cond(gram))
    return values.tolist(), dict(iterations=iteration + 1, kkt_error=error,
                                 unsupported_columns=np.where(unsupported)[0].tolist(),
                                 gram_condition_number=condition if math.isfinite(condition) else None,
                                 rank_deficient=not math.isfinite(condition) or condition > 1e12)


def prepare(value, dimension):
    rows = value['records']
    inventory = sorted({row['group'] for row in rows if row['dimension'] == dimension})
    by_unit = defaultdict(dict)
    for row in rows:
        if row['dimension'] not in ('overall', dimension):
            continue
        key = row['county'], row['precinct']
        label = 'overall' if row['dimension'] == 'overall' else row['group']
        if label in by_unit[key]:
            raise ValueError('Duplicate published unit/group aggregate')
        by_unit[key][label] = row
    accepted, decisions = [], []
    for (county, precinct), groups in sorted(by_unit.items()):
        overall = groups.get('overall')
        reason = None
        if not precinct.strip():
            reason = 'unassigned_reporting_unit_not_a_residential_precinct'
        elif overall is None:
            reason = 'missing_overall_control'
        elif any(token in precinct.upper() for token in ('ABSENTEE', 'PROVISIONAL', 'ONE STOP', 'ONE-STOP', 'MAIL')):
            reason = 'central_or_mode_reporting_unit_not_a_residential_precinct'
        elif any(row['participants'] is None or row['registered'] is None or row['quality']
                 or not 0 <= row['participants'] <= row['registered'] for row in groups.values()):
            reason = 'native_missing_conflicting_or_qualified_counts'
        elif overall['registered'] <= 0:
            reason = 'no_positive_registration_control'
        else:
            children = [row for group, row in groups.items() if group != 'overall']
            if (sum(row['registered'] for row in children) != overall['registered']
                    or sum(row['participants'] for row in children) != overall['participants']):
                reason = 'native_demographic_partition_does_not_match_overall'
        decision = dict(county=county, precinct=precinct, dimension=dimension,
                        disposition=reason or 'exact_source_partition_in_backtest',
                        absent_categories_zero_only_under_exact_nonnegative_partition=reason is None,
                        geographic_reference_join_added=False)
        decisions.append(decision)
        if reason is None:
            accepted.append(dict(county=county, precinct=precinct,
                                 registered=[groups[name]['registered'] if name in groups else 0 for name in inventory],
                                 participants=[groups[name]['participants'] if name in groups else 0 for name in inventory],
                                 total_registered=overall['registered'], total_participants=overall['participants']))
    return inventory, accepted, decisions


def fold_for(county):
    return int(hashlib.sha256(('ecological-pilot-v1|' + county).encode()).hexdigest()[:8], 16) % 5


def build(inputs, output, target_year=2024, prior_year=2022):
    verify_inputs(inputs)
    output.mkdir()
    native = json.loads((inputs / f'NC-{target_year}-published-aggregates.json').read_text())
    historical = json.loads((inputs / f'NC-{prior_year}-published-aggregates.json').read_text())
    if (target_year not in (2022, 2024) or prior_year + 2 != target_year
            or native['summary']['year'] != target_year or native['summary']['status'] != 'aggregated'
            or historical['summary']['year'] != prior_year or historical['summary']['status'] != 'aggregated'):
        raise ValueError('Wrong held-out administrative source')
    all_decisions, predictions, fit_checks, summaries = [], [], [], []
    for dimension in ('race', 'age'):
        names, units, decisions = prepare(native, dimension)
        old_names, old_units, old_decisions = prepare(historical, dimension)
        all_decisions.extend(dict(row, source_year=prior_year) for row in old_decisions)
        all_decisions.extend(dict(row, source_year=target_year) for row in decisions)
        if len(units) < 100:
            raise ValueError('Too few reconciled source units for the pilot')
        old_total = sum(unit['total_registered'] for unit in old_units)
        old_voters = sum(unit['total_participants'] for unit in old_units)
        old_indices = {name: index for index, name in enumerate(old_names)}
        historical_prior = []
        missing_prior = []
        for name in names:
            index = old_indices.get(name)
            stock = sum(unit['registered'][index] for unit in old_units) if index is not None else 0
            votes = sum(unit['participants'][index] for unit in old_units) if index is not None else 0
            historical_prior.append(votes / stock if stock else old_voters / old_total)
            if not stock:
                missing_prior.append(name)
        methods = [('unregularized_ecological', 0.0), ('historical_prior_only', None),
                   ('historical_prior_ridge_0.1', .1), ('historical_prior_ridge_1', 1.0), ('historical_prior_ridge_10', 10.0)]
        for fold in range(5):
            train = [unit for unit in units if fold_for(unit['county']) != fold]
            test = [unit for unit in units if fold_for(unit['county']) == fold]
            train_counties = {unit['county'] for unit in train}
            test_counties = {unit['county'] for unit in test}
            if not train or not test or train_counties & test_counties:
                raise ValueError('County-level holdout is empty or contaminated')
            x = [[n / unit['total_registered'] for n in unit['registered']] for unit in train]
            y = [unit['total_participants'] / unit['total_registered'] for unit in train]
            for method, strength in methods:
                if strength is None:
                    coefficients, diagnostics = historical_prior, dict(iterations=0, kkt_error=None)
                else:
                    coefficients, diagnostics = bounded_fit(x, y, [unit['total_registered'] for unit in train],
                                                           prior=historical_prior if strength else None,
                                                           strength=strength)
                fit_checks.append(dict(dimension=dimension, fold=fold, method=method, training_units=len(train),
                                       heldout_units=len(test), training_counties=sorted(train_counties),
                                       heldout_counties=sorted(test_counties), source_groups=names,
                                       historical_prior_year=prior_year, coefficients=coefficients, **diagnostics))
                fit_checks[-1]['historical_group_prior_unavailable'] = missing_prior
                for unit in test:
                    stocks, actual, total = unit['registered'], unit['participants'], unit['total_participants']
                    predicted = calibrate(stocks, coefficients, total)
                    feasible = bounds(stocks, total)
                    proportional = [total * n / unit['total_registered'] for n in stocks]
                    for group, n, truth, estimate, baseline, (lower, upper) in zip(names, stocks, actual, predicted, proportional, feasible):
                        if not lower <= truth <= upper:
                            raise ValueError('Source truth violates the aggregate constraints')
                        predictions.append(dict(state_code='NC', year=target_year, county=unit['county'], precinct=unit['precinct'],
                                            dimension=dimension, group=group, fold=fold,
                                            method=method,
                                            registered=n, actual_source_participants=truth,
                                            conditional_inferred_participants=estimate,
                                            proportional_participants=baseline,
                                            exact_feasible_min_participants=lower, exact_feasible_max_participants=upper,
                                            source_turnout_pct=100 * truth / n if n else None,
                                            inferred_pct=100 * estimate / n if n else None,
                                            error_pp=100 * (estimate - truth) / n if n else None,
                                            proportional_error_pp=100 * (baseline - truth) / n if n else None,
                                            conditional_on_known_heldout_aggregate=True,
                                            is_independent_population_validation=False))
        selected = [row for row in predictions if row['dimension'] == dimension and row['registered'] > 0]
        for (method, _), group in product(methods, names):
            chosen = [row for row in selected if row['group'] == group and row['method'] == method]
            total = sum(row['registered'] for row in chosen)
            if not total:
                continue
            summaries.append(dict(state_code='NC', year=target_year, dimension=dimension, group=group, method=method,
                                  registered_in_selected_units=total, selected_units=len(chosen),
                                  source_participation_pct=100 * sum(row['actual_source_participants'] for row in chosen) / total,
                                  inferred_pct=100 * sum(row['conditional_inferred_participants'] for row in chosen) / total,
                                  group_rate_MAE_pp=sum(abs(row['error_pp']) * row['registered'] for row in chosen) / total,
                                  proportional_MAE_pp=sum(abs(row['proportional_error_pp']) * row['registered'] for row in chosen) / total,
                                  exact_feasible_min_pct=100 * sum(row['exact_feasible_min_participants'] for row in chosen) / total,
                                  exact_feasible_max_pct=100 * sum(row['exact_feasible_max_participants'] for row in chosen) / total,
                                  reflects_only_reconciled_source_subset=True))
    for name, rows in [('complete-precinct-admission-decisions.csv', all_decisions),
                       ('complete-county-heldout-precinct-predictions.csv', predictions),
                       ('complete-ecological-validation-by-group.csv', summaries)]:
        (output / name).write_bytes(csv_bytes(rows))
    (output / 'complete-ecological-fit-checks.json').write_bytes(encoded(fit_checks))
    summary = dict(status='conditional_ecological_allocation_backtest_not_a_2026_Census_join',
                   numerical_runtime=dict(implementation=sys.implementation.name, python_major_minor=list(sys.version_info[:2]), numpy=np.__version__),
                   jurisdiction='NC', year=target_year, denominator='native_source_registered_voters',
                   observed_precinct_group_outcomes_used_as_prediction_features=False,
                   observed_group_registration_margins_used=True,
                   group_outcomes_hidden_from_fit=True, entire_counties_held_out=True,
                   prior_year=prior_year, prior_strengths_prespecified_not_selected_from_target_group_errors=[.1, 1, 10],
                   exploratory_method_development_after_2024_baseline_review=True,
                   locked_additional_target_year=target_year == 2022,
                   new_ecological_research_models_fitted=True, existing_live_models_unchanged=True,
                   heldout_aggregate_totals_supplied=True, historical_source_subset_only=True,
                   groups=summaries, all_admission_decisions=len(all_decisions),
                   complete_heldout_group_predictions=len(predictions), religion_inferred_from_geography=False,
                   original_source_invalid_rates=native['summary']['invalid_rates'],
                   official_ballots_and_registered_history_are_not_identical=True)
    (output / 'summary.json').write_bytes(encoded(summary))
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--target-year', type=int, default=2024)
    parser.add_argument('--prior-year', type=int, default=2022)
    args = parser.parse_args()
    print(json.dumps(build(args.inputs, args.output, args.target_year, args.prior_year), sort_keys=True))
