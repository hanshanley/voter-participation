"""National-first turnout research: survey descriptions and conditional scenarios."""

import argparse
from collections import defaultdict
from itertools import product
import json
import math
import sys
from pathlib import Path

from scripts.demographic_pilot_sources import (
    DIMENSIONS, GROUPS, OUTCOMES, STATE_CODES, ces_cells, ces_groups,
    cps_tallies, csv_bytes, encoded, source_rows, verify_inputs,
)


CONTRACT = 'participation.national_demographic_pilot.v1'
CENTRAL = (2024, 2022, 0.0, 1.0, 1.0)
GRID = tuple(product((2022, 2024), (2022, 2024), (0.0, .5, 1.0), (.5, 1.0, 2.0), (.97, 1.0, 1.03)))


def logit(value):
    value = min(1 - 1e-8, max(1e-8, value))
    return math.log(value / (1 - value))


def logistic(value):
    return 1 / (1 + math.exp(-value)) if value >= 0 else math.exp(value) / (1 + math.exp(value))


def bounds(populations, ballots):
    total = sum(populations)
    if (not populations or not math.isfinite(ballots) or any(not math.isfinite(n) or n < 0 for n in populations)
            or not 0 <= ballots <= total or total <= 0):
        raise ValueError('Aggregate ballot/reference-population scenario is incompatible')
    return [(max(0.0, ballots - (total - n)), min(n, ballots)) for n in populations]


def calibrate(populations, priors, ballots, contrast=1.0):
    feasible = bounds(populations, ballots)
    if len(priors) != len(populations) or any(not math.isfinite(p) or not 0 <= p <= 1 for p in priors):
        raise ValueError('Invalid source-prior probabilities')
    total = sum(populations)
    if ballots in (0, total):
        return [n if ballots else 0.0 for n in populations]
    z = [contrast * logit(p) for p in priors]
    lower, upper = -60.0, 60.0
    target = ballots / total
    for _ in range(90):
        center = (lower + upper) / 2
        modeled = sum(n / total * logistic(value + center) for n, value in zip(populations, z))
        if modeled < target:
            lower = center
        else:
            upper = center
    values = [n * logistic(value + (lower + upper) / 2) for n, value in zip(populations, z)]
    if abs(sum(values) - ballots) > max(.001, total * 1e-11):
        raise ValueError('Conditional scenario did not retain the aggregate total')
    if any(v < lo - .001 or v > hi + .001 for v, (lo, hi) in zip(values, feasible)):
        raise ValueError('Conditional estimate is outside the aggregate feasible set')
    return values


def total_units(row):
    return sum(row[outcome + '_units'] for outcome in OUTCOMES)


def prior(tallies, year, code, dimension, group, unknown_assignment):
    local = tallies[year, code, dimension, group]
    national = tallies[year, 'US', dimension, group]

    def rate(row):
        total = total_units(row)
        unknown = total - row['yes_units'] - row['no_units']
        return (row['yes_units'] + unknown_assignment * unknown) / total if total else None

    global_rate = rate(national)
    if global_rate is None:
        raise ValueError('No national source prior for this group')
    local_rate = rate(local)
    if local_rate is None:
        return global_rate
    return (local['n'] * local_rate + 25 * global_rate) / (local['n'] + 25)


def cps_scenarios(tallies, uf):
    points, cases, checks = [], [], []
    national_cases = defaultdict(lambda: defaultdict(lambda: [0.0, 0.0, 0.0, 0.0]))
    national_states = defaultdict(int)
    for dimension in DIMENSIONS:
        for code in STATE_CODES.values():
            fixed_total = total_units(tallies[2024, code, 'overall', 'All']) / 10000
            names = GROUPS[dimension]
            central = None
            ranges = defaultdict(list)
            for setting in GRID:
                reference, source_year, unknown, contrast, factor = setting
                native_total = total_units(tallies[reference, code, 'overall', 'All'])
                populations = [fixed_total * total_units(tallies[reference, code, dimension, name]) / native_total for name in names]
                probabilities = [prior(tallies, source_year, code, dimension, name, unknown) for name in names]
                ballots = uf[code]['ballots'] * factor
                try:
                    modeled = calibrate(populations, probabilities, ballots, contrast)
                    feasible = bounds(populations, ballots)
                except ValueError as error:
                    checks.append(dict(state_code=code, dimension=dimension, setting=list(setting), status='rejected', reason=str(error)))
                    continue
                checks.append(dict(state_code=code, dimension=dimension, setting=list(setting), status='feasible',
                                   aggregate_ballots=ballots, modeled_sum=sum(modeled), reference_adult_citizens=fixed_total))
                national_states[dimension, setting] += 1
                for name, population, value, (lower, upper) in zip(names, populations, modeled, feasible):
                    ratio = 100 * value / population if population else None
                    cases.append(dict(state_code=code, dimension=dimension, group=name, reference_year=reference,
                                      prior_year=source_year, unknown_assignment=unknown, log_odds_contrast=contrast,
                                      ballot_factor=factor, reference_citizens=population, modeled_ballots=value,
                                      conditional_voting_pct=ratio, exact_feasible_min_pct=100 * lower / population if population else None,
                                      exact_feasible_max_pct=100 * (upper / population) if population else None))
                    national = national_cases[dimension, setting][name]
                    for i, amount in enumerate((population, value, lower, upper)):
                        national[i] += amount
                    if ratio is not None:
                        ranges[name].append(ratio)
                if setting == CENTRAL:
                    central = populations, modeled, feasible
            if central is None:
                raise ValueError('The central scenario is not feasible for every requested state')
            for name, population, value, (lower, upper) in zip(names, *central):
                target = tallies[2024, code, dimension, name]
                points.append(point_row(code, dimension, name, population, value, lower, upper, ranges[name],
                                        target['n'], 'CPS 2024 composition; partially pooled CPS 2022 reported-voting prior'))
    for dimension in DIMENSIONS:
        for name in GROUPS[dimension]:
            population, value, lower, upper = national_cases[dimension, CENTRAL][name]
            sensitivity = [100 * values[name][1] / values[name][0] for (dim, setting), values in national_cases.items()
                           if dim == dimension and values[name][0] > 0 and national_states[dim, setting] == len(STATE_CODES)]
            points.append(point_row('US', dimension, name, population, value, lower, upper, sensitivity,
                                    tallies[2024, 'US', dimension, name]['n'],
                                    'Sum of coherent state scenarios, not an average of state percentages'))
    return points, cases, checks


def point_row(code, dimension, group, population, value, lower, upper, sensitivity, n, source):
    return dict(year=2026, state_code=code, dimension=dimension, group=group,
                disposition='conditional_research_scenario' if population else 'no_observed_reference_cell_not_zero_population',
                reference_citizens=population if population else None, reference_source_cases=n,
                modeled_ballots=value if population else None,
                conditional_voting_pct=100 * value / population if population else None,
                sensitivity_min_pct=min(sensitivity) if sensitivity else None,
                sensitivity_max_pct=max(sensitivity) if sensitivity else None,
                exact_feasible_min_pct=100 * lower / population if population else None,
                exact_feasible_max_pct=100 * (upper / population) if population else None,
                source_assumption=source, administratively_observed_group_turnout=False,
                confidence_interval=None, individual_history_identified=False,
                frame_correspondence_assumed_not_verified=True,
                small_reference_sample=n < 100)


def religion_series(groups):
    rows = []
    for (query, year, code), row in sorted(groups.items()):
        total = row['total']
        linked = query.startswith('validated')
        rows.append(dict(source='CES', query=query, year=year, state_code='US', dimension='religion',
                         group_code=code, group=row['group'], source_cases=row['n'], weight=row['weight'],
                         measure='record_of_voting' if linked else 'self_reported_voting',
                         source_weighted_positive_pct=100 * row['yes'] / total if total and row['available'] else None,
                         source_weighted_negative_pct=100 * row['no'] / total if total and row['available'] else None,
                         source_weighted_unknown_pct=100 * row['unknown'] / total if total else None,
                         negative_means='no_record_including_unmatched_not_confirmed_abstention' if linked else 'self_reported_no',
                         positive_weight=row['yes'], negative_weight=row['no'], unknown_weight=row['unknown'],
                         denominator_weight=total, supported=row['supported'],
                         disposition='source_weighted_description' if row['available'] else 'outcome_not_available_not_zero',
                         design_confidence_interval=None, independently_measured_population_rate=False))
    return rows


def religion_scenarios(groups, tallies, uf):
    names = [str(n) for n in range(1, 13)] + ['.']
    reference_total = total_units(tallies[2024, 'US', 'overall', 'All']) / 10000
    ballots = sum(uf[code]['ballots'] for code in STATE_CODES.values())
    settings = list(product((2022, 2024), ('reported-post-weight:2022', 'reported-year-weight:2024', 'validated-year-weight:2022'),
                            (0.0, .5, 1.0), (.5, 1.0, 2.0), (.97, 1.0, 1.03)))
    central_setting = (2024, 'reported-post-weight:2022', 0.0, 1.0, 1.0)
    cases, checks, central, ranges = [], [], None, defaultdict(list)
    for setting in settings:
        ref_year, source, assignment, contrast, factor = setting
        query, raw_year = source.split(':')
        source_year = int(raw_year)
        references = [groups['reported-year-weight', ref_year, name] for name in names]
        denominator = sum(row['total'] for row in references)
        populations = [reference_total * row['total'] / denominator for row in references]
        priors = []
        for name in names:
            row = groups[query, source_year, name]
            # Missing voter-file matches cannot be treated as confirmed nonvoters.
            unknown = row['no'] + row['unknown'] if query.startswith('validated') else row['unknown']
            no = 0.0 if query.startswith('validated') else row['no']
            voting = row['yes'] + assignment * unknown
            nonvoting = no + (1 - assignment) * unknown
            priors.append(voting / (voting + nonvoting) if voting + nonvoting else .5)
        modeled = calibrate(populations, priors, ballots * factor, contrast)
        feasible = bounds(populations, ballots * factor)
        checks.append(dict(state_code='US', dimension='religion', setting=list(setting), status='feasible',
                           aggregate_ballots=ballots * factor, modeled_sum=sum(modeled), reference_adult_citizens=reference_total))
        for name, population, value, (lower, upper) in zip(names, populations, modeled, feasible):
            ratio = 100 * value / population if population else None
            cases.append(dict(state_code='US', dimension='religion', group=groups['reported-year-weight', 2024, name]['group'],
                              reference_year=ref_year, prior_source=source, unknown_assignment=assignment,
                              log_odds_contrast=contrast, ballot_factor=factor, reference_citizens=population,
                              modeled_ballots=value, conditional_voting_pct=ratio))
            if ratio is not None:
                ranges[name].append(ratio)
        if setting == central_setting:
            central = populations, modeled, feasible
    points = []
    for name, population, value, (lower, upper) in zip(names, *central):
        source = groups['reported-year-weight', 2024, name]
        row = point_row('US', 'religion', source['group'], population, value, lower, upper, ranges[name], source['n'],
                        'Observed 2024 CES religion composition scaled to CPS adult-citizen total; 2022 CES self-report prior')
        row['religion_population_counts_are_scenario_only'] = True
        row['source_supported'] = source['supported'] and groups['reported-post-weight', 2022, name]['supported'] and name != '.'
        points.append(row)
        for state in STATE_CODES.values():
            points.append(dict(year=2026, state_code=state, dimension='religion', group=source['group'],
                               disposition='held_no_reviewed_state_religion_population_reference',
                               conditional_voting_pct=None, reference_citizens=None,
                               religion_inferred_from_geography=False))
    return points, cases, checks


def cps_holdout(tallies):
    rows = []
    for dimension in DIMENSIONS:
        for code in STATE_CODES.values():
            names = GROUPS[dimension]
            populations = [total_units(tallies[2024, code, dimension, name]) / 10000 for name in names]
            actual = [tallies[2024, code, dimension, name]['yes_units'] / 10000 for name in names]
            predicted = calibrate(populations, [prior(tallies, 2022, code, dimension, name, 0.0) for name in names], sum(actual))
            baseline = sum(actual) / sum(populations)
            for name, n, yes, estimate in zip(names, populations, actual, predicted):
                rows.append(dict(state_code=code, dimension=dimension, group=name, training_year=2022, target_year=2024,
                                 target_reference_citizens=n, observed_source_voting_pct=100 * yes / n if n else None,
                                 inferred_conditional_pct=100 * estimate / n if n else None,
                                 equal_group_rate_baseline_pct=100 * baseline,
                                 error_pp=100 * (estimate - yes) / n if n else None,
                                 baseline_error_pp=100 * baseline - 100 * yes / n if n else None,
                                 target_state_total_supplied=True, independent_population_validation=False))
    return rows


def build(inputs, output):
    verify_inputs(inputs)
    output.mkdir()
    tallies = cps_tallies(inputs / 'CPS-joint-cells.csv')
    receipts = json.loads((inputs / 'CES-source-receipts.json').read_text())
    cells = []
    for name, receipt in receipts.items():
        cells.extend(ces_cells((inputs / (name + '.html')).read_bytes(), name, receipt))
    groups = ces_groups(cells)
    uf_release = json.loads((inputs / 'UF-current.json').read_text())
    uf = {row['state_code']: row for row in uf_release['rows']}
    if set(STATE_CODES.values()) - set(uf) or any(uf[code]['ballots'] is None for code in STATE_CODES.values()):
        raise ValueError('Every state and DC needs a reported benchmark')
    points, cases, checks = cps_scenarios(tallies, uf)
    religion_points, religion_cases, religion_checks = religion_scenarios(groups, tallies, uf)
    points.extend(religion_points)
    for row in points:
        row['ballot_benchmark_status'] = (uf[row['state_code']]['ballots_status'] if row['state_code'] != 'US'
                                          else 'sum_of_source_defined_state_and_DC_benchmarks_not_independent_certification')
    holdout = cps_holdout(tallies)
    files = {
        'complete-CPS-national-state-survey-estimates.csv': source_rows(tallies),
        'complete-CES-native-aggregate-query.csv': cells,
        'complete-CES-national-religion-descriptions.csv': religion_series(groups),
        'complete-2026-national-state-conditional-scenarios.csv': points,
        'complete-CPS-scenario-cases.csv': cases,
        'complete-religion-scenario-cases.csv': religion_cases,
        'complete-CPS-2022-to-2024-conditional-holdout.csv': holdout,
    }
    for name, rows in files.items():
        (output / name).write_bytes(csv_bytes(rows))
    (output / 'complete-aggregate-accounting-checks.json').write_bytes(encoded(checks + religion_checks))
    errors = {}
    for dimension in DIMENSIONS:
        selected = [row for row in holdout if row['dimension'] == dimension and row['error_pp'] is not None]
        denominator = sum(row['target_reference_citizens'] for row in selected)
        errors[dimension] = dict(
            source_population_weighted_MAE_pp=sum(abs(row['error_pp']) * row['target_reference_citizens'] for row in selected) / denominator,
            equal_group_baseline_MAE_pp=sum(abs(row['baseline_error_pp']) * row['target_reference_citizens'] for row in selected) / denominator)
    summary = dict(contract=CONTRACT, status='research_pilot_not_validated_2026_group_turnout',
                   numerical_runtime=dict(implementation=sys.implementation.name, python_major_minor=list(sys.version_info[:2])),
                   historical_CPS_years=[2022, 2024], jurisdictions=51,
                   CES_national_religion_years=list(range(2008, 2025, 2)),
                   CES_2024_validated_turnout_available=any(row['available'] for (query, year, _), row in groups.items() if query == 'validated-year-weight' and year == 2024),
                   national_scenario_rows=sum(row['state_code'] == 'US' for row in points),
                   scenario_rows=len(points), CPS_scenario_cases=len(cases), religion_scenario_cases=len(religion_cases),
                   conditional_holdout=errors, source_models_refitted=False,
                   measured_group_turnout_in_2026=False, current_private_CHEP_records_used=False,
                   public_2026_population_estimate_qualified=False, existing_live_models_unchanged=True,
                   fixed_national_prior_equivalent_cases=25,
                   jurisdiction_names={code: uf[code]['state'] for code in STATE_CODES.values()},
                   religion_inferred_from_geography=False, confidence_intervals=None,
                   ballot_target=sum(uf[code]['ballots'] for code in STATE_CODES.values()),
                   ballot_benchmark_source=uf_release['source'],
                   ballot_benchmark_edition=uf_release['csv_edition'],
                   separate_UF_US_row=uf['US']['ballots'],
                   assumptions=[
                       'Civilian noninstitutionalized adult citizens in the frozen 2024 CPS reference are not legal VEP.',
                       'All 2026 state ballot benchmarks are conditionally assigned to that reference frame; correspondence is assumed, not verified.',
                       'CPS 2022 or 2024 group shares/prior contrasts are transported, not observed 2026 group populations or behavior.',
                       'Religion population shares come from directly reported CES religion, not Census or precinct geography.',
                       'CES nonresponse, national weighting and voter-file matching limitations remain; No Record is not confirmed abstention.',
                       'Sensitivity spans selected assumptions, not confidence intervals or complete source/population uncertainty.',
                       'Exact feasibility ranges are conditional on fixed reference populations and observed aggregate totals.',
                       'Groupwise feasible extrema need not be jointly attainable for all groups at once.',
                       'Historical conditional holdout supplies the target state total and is not independent population validation.',
                       'Small or absent survey reference cells are not proof that a population is absent.',
                   ])
    (output / 'summary.json').write_bytes(encoded(summary))
    (output / 'viewer-data.json').write_bytes(encoded(dict(metadata=summary, scenarios=points,
                                                           CPS=source_rows(tallies), CES=religion_series(groups))))
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.inputs, args.output), sort_keys=True))
