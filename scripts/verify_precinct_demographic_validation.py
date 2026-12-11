"""Independently verify precinct validation queries from full numerical inputs."""

import argparse
from collections import defaultdict
import csv
import gzip
import hashlib
import json
import math
from pathlib import Path


def rows(path):
    with gzip.open(path, 'rt', newline='') as stream:
        yield from csv.DictReader(stream)


def read(path):
    body = path.read_bytes()
    return json.loads(gzip.decompress(body) if path.suffix == '.gz' else body)


def verify(inputs, output):
    count = 0

    def check(value, label):
        nonlocal count
        count += 1
        if not value:
            raise ValueError(label)

    manifest = read(inputs / 'source-manifest.json')
    for name, pin in manifest['files'].items():
        body = (inputs / name).read_bytes()
        check(len(body) == pin['bytes'] and hashlib.sha256(body).hexdigest() == pin['sha256'], 'input ' + name)
    inventory = list(rows(output / 'complete-all-51-state-decisions.csv.gz'))
    check(len(inventory) == 51 and len({r['state_code'] for r in inventory}) == 51, 'all state inventory')
    native_index = read(inputs / 'native/index.json')
    native = {}
    for family, declaration in native_index['layers'].items():
        for row in read(inputs / 'native' / declaration['file'])['rows']:
            native[family, row['key']] = row['observation']
    joins = list(rows(output / 'complete-2026-precinct-count-context-joins.csv.gz'))
    check(len(joins) == len(native), 'all native precinct appearances retained')
    for row in joins:
        original = native[row['representation'], row['key']]
        value = original['count']['value']
        check(row['source_count'] == (str(value) if value is not None else ''), 'native count equality')
        denominator = original['denominator']
        if row['source_fraction_pct']:
            check(denominator is not None and denominator['qualified'] and denominator['value'] > 0,
                  'qualified native denominator')
            check(abs(float(row['source_fraction_pct']) - 100 * value / denominator['value']) < 1e-10,
                  'native source fraction')
        check(row['measured_demographic_voter_turnout'] == 'False', 'context not group turnout')
    check(sum(1 for _ in rows(output / 'complete-native-reporting-table-checks.csv.gz')) ==
          sum(r['rows'] for r in native_index['reporting_tables'].values()), 'all reporting appearances retained')
    census = list(rows(output / 'complete-national-Census-context-checks.csv.gz'))
    resident_index = read(inputs / 'resident/index.json')
    check(len(census) == resident_index['complete_native_counties'] + resident_index['modeled_precincts'],
          'complete Census inventory')
    check(all(r['arithmetic_status'] == 'passed' for r in census), 'all source partitions')
    native_nc = list(rows(inputs / 'NC-2026.csv.gz'))
    source = {(r['county'], r['precinct_abbrv'], r['dimension'], r['group_code']):
        (int(r['history_credits']), int(r['election_day_registration_stock']))
        for r in native_nc if r['level'] == 'precinct_label'}
    race = {'Asian': 'A', 'Black': 'B', 'American Indian / Alaska Native': 'I', 'Two or more races': 'M',
            'Other race': 'O', 'Native Hawaiian / Pacific Islander': 'P', 'Undesignated race': 'U',
            'White': 'W', 'Unknown race ()': ''}
    sex = {'Female': 'F', 'Male': 'M', 'Undesignated sex': 'U'}
    ethnicity = {'Hispanic / Latino': 'HL', 'Not Hispanic / Latino': 'NL', 'Undesignated ethnicity': 'UN'}
    lookup = {'race': ('race_code', race), 'sex': ('sex_code', sex), 'ethnicity': ('ethnic_code', ethnicity)}
    units = defaultdict(lambda: [0.0, 0, 0, set()])
    scores = defaultdict(lambda: [0, 0.0, 0.0])
    prediction_count = 0
    for row in rows(output / 'complete-NC-2026-precinct-group-predictions.csv.gz'):
        prediction_count += 1
        n, actual, estimate = int(row['registered']), int(row['actual_history_credits']), float(row['estimated_history_credits'])
        dimension, group = row['dimension'], row['group']
        field, labels = lookup.get(dimension, (dimension, None))
        code = labels[group] if labels else group
        check((actual, n) == source.get((row['county'], row['precinct'], field, code), (0, 0)), 'direct native group truth')
        check(0 <= actual <= n and -1e-7 <= estimate <= n + 1e-7, 'nonnegative bounded native prediction')
        expected_fold = int(hashlib.sha256(('ecological-pilot-v1|' + row['county']).encode()).hexdigest()[:8], 16) % 5
        check(int(row['fold']) == expected_fold and row['target_group_outcomes_used_as_predictors'] == 'False', 'whole county holdout')
        key = (row['prior_year'], dimension, row['method'], row['county'], row['precinct'])
        unit = units[key]
        check(group not in unit[3], 'unique predicted group')
        unit[3].add(group)
        unit[0] += estimate
        unit[1] += actual
        unit[2] += n
        overall = source[row['county'], row['precinct'], 'overall', 'All']
        lower = max(0, overall[0] - (overall[1] - n))
        upper = min(n, overall[0])
        check(float(row['exact_aggregate_feasible_lower']) == lower and float(row['exact_aggregate_feasible_upper']) == upper,
              'independent exact group feasibility')
        if n:
            error = 100 * (estimate - actual) / n
            check(abs(float(row['error_pp']) - error) < 1e-10, 'group percentage-point error')
            for minimum in (1, 100):
                if n >= minimum:
                    s = scores[row['prior_year'], dimension, row['method'], str(minimum)]
                    s[0] += n
                    s[1] += abs(estimate - actual)
                    s[2] += estimate - actual
        else:
            check(row['error_pp'] == '' and actual == 0, 'zero-stock rate unavailable')
    for key, unit in units.items():
        overall = source[key[3], key[4], 'overall', 'All']
        check(unit[1:3] == list(overall), 'complete native partition totals')
        if key[2] != 'historical_prior_unconditional':
            check(abs(unit[0] - overall[0]) < 1e-6, 'conditional aggregate reconstruction')
    for row in rows(output / 'complete-NC-2026-precinct-validation-scores.csv.gz'):
        s = scores[row['prior_year'], row['dimension'], row['method'], row['minimum_group_registration_stock']]
        check(abs(float(row['registration_weighted_MAE_pp']) - 100 * s[1] / s[0]) < 1e-9, 'independent weighted MAE')
        check(abs(float(row['registration_weighted_bias_pp']) - 100 * s[2] / s[0]) < 1e-9, 'independent weighted bias')
    fit_checks = read(output / 'complete-ecological-fit-checks.json')
    for fit in fit_checks:
        check(not set(fit['training_counties']) & set(fit['heldout_counties']), 'no heldout county training contamination')
        check(all(0 <= value <= 1 for value in fit['coefficients']), 'bounded fitted coefficients')
    summary = read(output / 'summary.json')
    check(prediction_count == summary['complete_group_predictions'], 'all complete prediction queries checked')
    agreement = list(rows(output / 'complete-NC-county-native-source-agreement.csv.gz'))
    check(len(agreement) == 100, 'all NC administrative source comparisons')
    for row in agreement:
        check(int(row['history_credits']) - int(row['administrative_ballots']) == int(row['history_minus_administrative_ballots']),
              'native source differences preserved')
    return dict(status='passed', checks=count, jurisdictions=51, full_predictions_verified=prediction_count,
        mapped_source_rows_verified=len(joins), complete_Census_profiles=len(census),
        estimator_imported=False, new_native_source_reduction_claimed=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--proof', type=Path)
    args = parser.parse_args()
    proof = verify(args.inputs, args.output)
    if args.proof:
        args.proof.write_text(json.dumps(proof, indent=2) + '\n')
    print(json.dumps(proof), flush=True)
