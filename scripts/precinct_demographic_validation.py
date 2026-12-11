"""Audit nationwide precinct context against source-defined 2026 participation."""

import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import io
import json
import math
from pathlib import Path
import statistics

from scripts.demographic_pilot_sources import encoded, verify_inputs
from scripts.precinct_ecological_pilot import bounded_fit, fold_for, prepare
from scripts.national_demographic_pilot import bounds, calibrate


DIMENSIONS = ('age', 'race', 'sex', 'ethnicity')
RACES = {'A': 'Asian', 'B': 'Black', 'I': 'American Indian / Alaska Native',
         'M': 'Two or more races', 'O': 'Other race', 'P': 'Native Hawaiian / Pacific Islander',
         'U': 'Undesignated race', 'W': 'White', '': 'Unknown race ()'}
SEX = {'F': 'Female', 'M': 'Male', 'U': 'Undesignated sex'}
ETHNICITY = {'HL': 'Hispanic / Latino', 'NL': 'Not Hispanic / Latino', 'UN': 'Undesignated ethnicity'}


def load(path):
    body = path.read_bytes()
    return json.loads(gzip.decompress(body) if path.suffix == '.gz' else body)


def write_rows(path, rows):
    rows = iter(rows)
    first = next(rows, None)
    if first is None:
        raise ValueError('A complete output cannot silently disappear: ' + path.name)
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=list(first), lineterminator='\n')
    writer.writeheader()
    writer.writerow(first)
    writer.writerows(rows)
    path.write_bytes(gzip.compress(stream.getvalue().encode(), mtime=0))


def finite(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def total(value):
    return next((value[k] for k in ('estimated_universe', 'source_total') if value.get(k) is not None), None)


def profile_audit(profile):
    failures = []
    population = profile['resident_population']['estimate']
    for name in ('age', 'race_ethnicity'):
        section = profile[name]
        values = [r['estimate'] for r in section['groups']]
        parent = total(section)
        if parent is None and name == 'race_ethnicity':
            parent = population
        if finite(parent) and all(finite(v) for v in values):
            if not math.isclose(math.fsum(values), parent, rel_tol=1e-10, abs_tol=1e-7):
                failures.append(name + '_native_partition_difference')
            if any(v < 0 for v in values):
                failures.append(name + '_negative_native_component')
    income = profile['household_income_distribution']
    values = [r['estimate'] for r in income['bins'].values()]
    if finite(total(income)) and all(finite(v) for v in values):
        if not math.isclose(math.fsum(values), total(income), rel_tol=1e-10, abs_tol=1e-7):
            failures.append('income_native_partition_difference')
    if profile['geography']['level'] == 'precinct_reference':
        if profile.get('voter_participation_rate') is not None:
            failures.append('resident_context_promoted_to_voter_turnout')
        if profile['median_household_income']['estimate'] is not None:
            failures.append('allocated_exact_income_median')
    return failures


def join_context(observation, layer, shard, profiles, key):
    if shard.get('precinct_source', {}).get('sha256') != layer['geometry_sha256']:
        return None, 'incompatible_context_reference_hash'
    join = observation['geography']['join']
    if join['status'] != 'approved' or join['reference_id'] != layer['geometry_sha256'] or join['feature_key'] != key:
        return None, 'unapproved_or_incompatible_count_reference'
    if key not in profiles:
        held = {r['key'] for r in shard.get('precinct_reference_holds', [])}
        return None, 'explicit_context_geometry_hold' if key in held else 'context_profile_not_supplied'
    return profiles[key], 'same_exact_previously_qualified_reference'


def native_source(row):
    observation = row['observation']
    value = observation['count']['value']
    native_count = row['properties']
    path = row.get('paths', {}).get('count',
        ['participation', 'ballots'] if 'participation' in native_count else ['ballots'])
    try:
        for field in path:
            native_count = native_count[field]
    except (KeyError, TypeError) as error:
        raise ValueError('Missing declared native count path') from error
    if observation['view'].get('ballots') != value or native_count != value:
        raise ValueError('Current native count mirrors differ')
    successor = row.get('count_successor')
    if successor is not None:
        if (successor.get('contract') != 'participation.reviewed_native_layer_count_successor.v1'
                or successor.get('authority', {}).get('historical_pre_successor_facts_retained') != ['observation.source.fields']
                or successor.get('facts', {}).get('ballots') != value
                or successor['facts'].get('source_clock') != observation['source_clock']['literal']):
            raise ValueError('Reviewed native successor does not bind current facts')
        return observation['view'], successor['current_count_source']['url'], True
    fields = observation['source']['fields']
    if observation['count']['status'] == 'reported' and value != fields.get('ballots'):
        raise ValueError('Native count differs without a reviewed source successor')
    return observation['view'], observation['source']['url'], False


def predictors(profile):
    race = {r['id']: r.get('percent') for r in profile['race_ethnicity']['groups']}
    age = {r['id']: r.get('percent') for r in profile['age']['groups']}
    income = profile['household_income_distribution']
    selected = [income['bins'].get(str(k).zfill(3), {}).get('estimate') for k in range(2, 11)]
    stock = total(income)
    return dict(resident_65plus_pct=age.get('65plus'), resident_under18_pct=age.get('under18'),
        resident_nh_black_pct=race.get('nh_black'), resident_hispanic_pct=race.get('hispanic_any_race'),
        resident_bachelors_age25plus_pct=profile['education'].get('bachelors_or_higher_pct'),
        households_below_50000_2024USD_pct=100 * math.fsum(selected) / stock
        if finite(stock) and stock > 0 and all(finite(v) for v in selected) else None)


def correlation(xs, ys):
    if len(xs) < 30:
        return None
    xbar, ybar = statistics.fmean(xs), statistics.fmean(ys)
    xx = math.fsum((x - xbar) ** 2 for x in xs)
    yy = math.fsum((y - ybar) ** 2 for y in ys)
    return math.fsum((x - xbar) * (y - ybar) for x, y in zip(xs, ys)) / math.sqrt(xx * yy) if xx and yy else None


def national_audit(inputs):
    native = load(inputs / 'native/index.json')
    resident = load(inputs / 'resident/index.json')
    uf = {r['state_code']: r for r in load(inputs / 'UF-2026.json')['rows']}
    codes = set(uf) - {'US'}
    if len(codes) != 51 or set(resident['states']) != codes:
        raise ValueError('National validation must retain all 50 states and DC')
    source_rows, context_rows, inventory = [], [], []
    associations = defaultdict(list)
    for code in sorted(codes):
        shard = load(inputs / 'resident' / resident['states'][code]['file'])
        profiles = {r['geography']['reference_key']: r for r in shard['precincts']}
        if len(profiles) != len(shard['precincts']):
            raise ValueError('Duplicate resident reference identity')
        for level in ('counties', 'precincts'):
            for profile in shard[level]:
                failures = profile_audit(profile)
                context_rows.append(dict(state_code=code, level=profile['geography']['level'],
                    key=profile['geography'].get('reference_key', profile['geography'].get('census_geoid')),
                    name=profile['name'], population=profile['resident_population']['estimate'],
                    source_period=shard['source_period'], source_conflicts=';'.join(map(str, profile['conflicts'])),
                    arithmetic_status=';'.join(failures) or 'passed',
                    voter_group_turnout_measured=False, **predictors(profile)))
        mapped, joined, reported, fractions = 0, 0, 0, 0
        for family, declaration in native['layers'].items():
            if family.split('/')[-1] != code:
                continue
            data = load(inputs / 'native' / declaration['file'])
            keys = set()
            for row in data['rows']:
                key, observation = row['key'], row['observation']
                if key in keys or observation['geography']['state_code'] != code or observation['election']['year'] != 2026:
                    raise ValueError('Duplicate, wrong-state or wrong-election precinct count')
                keys.add(key)
                value = observation['count']['value']
                if value is not None and (not isinstance(value, int) or isinstance(value, bool) or value < 0):
                    raise ValueError('Invalid native count')
                fields, current_source_url, source_successor = native_source(row)
                profile, disposition = join_context(observation, declaration, shard, profiles, key)
                denominator = observation['denominator']
                usable = (value is not None and denominator is not None and denominator['qualified']
                    and finite(denominator['value']) and denominator['value'] > 0 and value <= denominator['value'])
                fraction = 100 * value / denominator['value'] if usable else None
                county = fields.get('county_fips') or fields.get('county_id') or observation['geography']['parent_id']
                contest = fields.get('contest_votes')
                record = dict(state_code=code, representation=family, key=key, source_unit=observation['geography']['name'],
                    county_or_source_parent=county, source_count=value, source_count_status=observation['count']['status'],
                    source_denominator=denominator['value'] if denominator else None,
                    source_denominator_basis=denominator['basis'] if denominator else None,
                    source_fraction_pct=fraction, context_join_disposition=disposition,
                    native_contest_selections=contest if finite(contest) else None,
                    count_minus_native_contest_selections=value - contest if value is not None and finite(contest) else None,
                    contest_difference_is_not_measured_abstention=True,
                    source_update_literal=observation['source_clock']['literal'],
                    source_url=current_source_url, reviewed_count_successor_validated=source_successor,
                    reference_sha256=declaration['geometry_sha256'],
                    measured_demographic_voter_turnout=False)
                record.update(predictors(profile) if profile else {name: None for name in (
                    'resident_65plus_pct', 'resident_under18_pct', 'resident_nh_black_pct',
                    'resident_hispanic_pct', 'resident_bachelors_age25plus_pct', 'households_below_50000_2024USD_pct')})
                source_rows.append(record)
                mapped += 1
                joined += profile is not None
                reported += value is not None
                fractions += fraction is not None
                if profile is not None and fraction is not None:
                    for name, predictor in predictors(profile).items():
                        if finite(predictor):
                            associations[code, denominator['basis'], name].append((predictor, fraction))
        table = native['reporting_tables'].get(code)
        inventory.append(dict(state_code=code, state_name=uf[code]['state'], target_year=2026,
            direct_county_Census_profiles=len(shard['counties']), precinct_context_profiles=len(profiles),
            precinct_context_geometry_holds=len(shard.get('precinct_reference_holds', {})),
            current_mapped_source_units=mapped, mapped_reported_counts=reported,
            exact_context_count_joins=joined, native_qualified_source_fractions=fractions,
            native_reporting_table_appearances=table['rows'] if table else 0,
            direct_precinct_group_truth_selected=code == 'NC',
            religion_precinct_population_or_outcome_supplied=False,
            source_ballot_benchmark=uf[code]['ballots'],
            disposition='matched_context_and_native_counts' if joined else
                'native_counts_without_matched_Census_profile' if mapped else
                'native_reporting_table_without_qualified_context_join' if table else
                'direct_demographic_history_labels_not_polygon_qualified' if code == 'NC' else
                'no_matched_precinct_pair_in_accepted_inputs_not_global_source_absence',
            next_evidence='Compatible same-election precinct counts, matched denominators and exact reference geography; religion needs a directly measured group source.'))
    association_rows = [dict(state_code=code, native_denominator=basis, resident_context_predictor=name,
        matched_units=len(pairs), descriptive_Pearson_r=correlation([r[0] for r in pairs], [r[1] for r in pairs]),
        p_value=None, design_confidence_interval=None, individual_group_effect_identified=False,
        geographically_dependent_units=True, interpretation='Within-source ecological association, not demographic turnout or a causal effect.')
        for (code, basis, name), pairs in sorted(associations.items())]
    return inventory, source_rows, context_rows, association_rows


def reporting_audit(inputs):
    index = load(inputs / 'native/index.json')
    result = []
    for code, declaration in sorted(index['reporting_tables'].items()):
        table = load(inputs / 'native' / declaration['file'])
        if len(table['records']) != declaration['rows']:
            raise ValueError('Reporting source table inventory differs')
        for row in table['records']:
            fields, url, successor = native_source(row)
            observation = row['observation']
            result.append(dict(state_code=code, source_observation_id=observation['id'],
                source_unit=observation['geography']['name'], source_count=observation['count']['value'],
                count_status=observation['count']['status'],
                literal_source_clock=observation['source_clock']['literal'], source_url=url,
                county_or_parent=observation['geography']['parent_id'],
                current_count_mirrors_exact=True, reviewed_successor=successor,
                source_unit_kind=fields.get('unit_kind', fields.get('reporting_unit_kind')),
                representations_may_overlap_mapped_rows=True,
                demographic_turnout_or_spatial_assignment_added=False))
    return result


def source_agreement(inputs):
    _, source = nc_target(inputs)
    index = load(inputs / 'counts/index.json')
    data = load(inputs / 'counts' / index['states']['NC']['file'])
    by_id = {r['id']: r['view'] for r in data['records']}
    counties = {r['county']: r for r in source if r['level'] == 'county' and r['dimension'] == 'overall'}
    output = []
    for identity in data['views']['official']['counties']:
        observation = by_id[identity]
        row = counties[observation['county']]
        output.append(dict(state_code='NC', county=observation['county'],
            administrative_ballots=observation['ballots'], history_credits=int(row['history_credits']),
            history_minus_administrative_ballots=int(row['history_credits']) - observation['ballots'],
            history_update_date=row['history_update_date'],
            administrative_source_clock=observation['source_update_label'],
            history_registration_stock=int(row['election_day_registration_stock']),
            administrative_registration_stock=observation['denominator'],
            denominator_or_native_clocks_assumed_equal=False,
            difference_is_not_a_model_error_or_observed_abstention=True))
    return output


def nc_target(inputs):
    records, source = [], []
    with gzip.open(inputs / 'NC-2026.csv.gz', 'rt', newline='') as stream:
        for row in csv.DictReader(stream):
            source.append(row)
            if row['level'] != 'precinct_label':
                continue
            dimension, group = row['dimension'], row['group_code']
            if dimension == 'race_code':
                dimension, group = 'race', RACES[group]
            elif dimension == 'sex_code':
                dimension, group = 'sex', SEX[group]
            elif dimension == 'ethnic_code':
                dimension, group = 'ethnicity', ETHNICITY[group]
            voters, stock = int(row['history_credits']), int(row['election_day_registration_stock'])
            records.append(dict(county=row['county'], precinct=row['precinct_abbrv'],
                dimension=dimension, group=group, participants=voters, registered=stock,
                quality=['native_history_exceeds_registration_stock'] if voters > stock else []))
    return dict(records=records), source


def model_backtest(inputs):
    native, source = nc_target(inputs)
    predictions, decisions, fits = [], [], []
    for dimension in DIMENSIONS:
        names, units, qualification = prepare(native, dimension)
        decisions.extend(dict(row, target_year=2026) for row in qualification)
        for prior_year in (2022, 2024):
            historical = load(inputs / f'NC-{prior_year}.json.gz')
            summaries = historical['summary']['statewide']
            overall = next(r for r in summaries if r['dimension'] == 'overall')
            prior_rows = {r['group']: r for r in summaries if r['dimension'] == dimension}
            priors = [prior_rows[name]['participants'] / prior_rows[name]['registered']
                if name in prior_rows and prior_rows[name]['registered'] > 0
                else overall['participants'] / overall['registered'] for name in names]
            for fold in range(5):
                train = [r for r in units if fold_for(r['county']) != fold]
                test = [r for r in units if fold_for(r['county']) == fold]
                if not train or not test:
                    raise ValueError('Empty county fold')
                x = [[v / r['total_registered'] for v in r['registered']] for r in train]
                y = [r['total_participants'] / r['total_registered'] for r in train]
                coefficients = {}
                for method, strength in [('unregularized_ecological', 0), ('historical_prior_ridge_1', 1)]:
                    values, diagnostic = bounded_fit(x, y, [r['total_registered'] for r in train],
                        prior=priors if strength else None, strength=strength)
                    coefficients[method] = values
                    fits.append(dict(dimension=dimension, prior_year=prior_year, fold=fold, method=method,
                        groups=names, coefficients=values, training_counties=sorted({r['county'] for r in train}),
                        heldout_counties=sorted({r['county'] for r in test}), **diagnostic))
                for unit in test:
                    stocks, truth, voters = unit['registered'], unit['participants'], unit['total_participants']
                    feasible = bounds(stocks, voters)
                    estimates = dict(historical_prior_unconditional=[n * p for n, p in zip(stocks, priors)],
                        historical_prior_calibrated=calibrate(stocks, priors, voters),
                        proportional=[n * voters / unit['total_registered'] for n in stocks])
                    estimates.update({method: calibrate(stocks, values, voters) for method, values in coefficients.items()})
                    for method, values in estimates.items():
                        if method != 'historical_prior_unconditional' and not math.isclose(sum(values), voters, abs_tol=1e-6):
                            raise ValueError('Calibrated allocation fails its actual midterm total')
                        for name, n, actual, estimated, (lower, upper) in zip(names, stocks, truth, values, feasible):
                            predictions.append(dict(state_code='NC', year=2026, prior_year=prior_year,
                                county=unit['county'], precinct=unit['precinct'], dimension=dimension,
                                group=name, fold=fold, method=method, registered=n,
                                actual_history_credits=actual, estimated_history_credits=estimated,
                                error_pp=100 * (estimated - actual) / n if n else None,
                                source_fraction_pct=100 * actual / n if n else None,
                                estimated_fraction_pct=100 * estimated / n if n else None,
                                exact_aggregate_feasible_lower=lower, exact_aggregate_feasible_upper=upper,
                                actual_precinct_total_supplied=method != 'historical_prior_unconditional',
                                target_group_outcomes_used_as_predictors=False,
                                measured_eligible_population_turnout=False))
    scores = []
    for minimum in (1, 100):
        cells = defaultdict(list)
        for row in predictions:
            if row['registered'] >= minimum:
                cells[row['prior_year'], row['dimension'], row['method']].append(row)
        for (prior, dimension, method), rows in sorted(cells.items()):
            stock = sum(r['registered'] for r in rows)
            errors = sorted(abs(r['error_pp']) for r in rows)
            counties = defaultdict(list)
            for row in rows:
                counties[row['county']].append(row)
            county_errors = [sum(abs(r['error_pp']) * r['registered'] for r in group) /
                sum(r['registered'] for r in group) for group in counties.values()]
            scores.append(dict(prior_year=prior, dimension=dimension, method=method,
                minimum_group_registration_stock=minimum, group_cells=len(rows), counties=len(counties),
                registration_weighted_MAE_pp=sum(abs(r['error_pp']) * r['registered'] for r in rows) / stock,
                registration_weighted_RMSE_pp=math.sqrt(sum(r['error_pp'] ** 2 * r['registered'] for r in rows) / stock),
                registration_weighted_bias_pp=sum(r['error_pp'] * r['registered'] for r in rows) / stock,
                county_macro_MAE_pp=statistics.fmean(county_errors), cell_macro_MAE_pp=statistics.fmean(errors),
                p90_cell_absolute_error_pp=errors[math.ceil(.9 * len(errors)) - 1],
                worst_cell_absolute_error_pp=errors[-1],
                actual_precinct_total_supplied=method != 'historical_prior_unconditional',
                target_group_outcomes_used_in_fitting=False, confidence_interval=None))
    return predictions, decisions, fits, scores, source


def detailed_scores(predictions, fields):
    groups = defaultdict(lambda: [0, 0, 0, 0.0, 0.0, 0.0])
    for row in predictions:
        n = row['registered']
        if n <= 0:
            continue
        key = tuple(row[field] for field in fields)
        values = groups[key]
        values[0] += 1
        values[1] += n
        values[2] += row['actual_history_credits']
        values[3] += row['estimated_history_credits']
        values[4] += abs(row['estimated_history_credits'] - row['actual_history_credits'])
        values[5] += abs(row['error_pp'])
    return [dict(zip(fields, key), group_cells=values[0], registered=values[1],
        actual_history_credits=values[2], estimated_history_credits=values[3],
        source_fraction_pct=100 * values[2] / values[1], estimated_fraction_pct=100 * values[3] / values[1],
        registration_weighted_MAE_pp=100 * values[4] / values[1], cell_macro_MAE_pp=values[5] / values[0],
        measured_eligible_population_turnout=False)
        for key, values in sorted(groups.items())]


def build(inputs, output, *, skip_model=False):
    manifest = verify_inputs(inputs)
    output.mkdir()
    inventory, source, contexts, associations = national_audit(inputs)
    reporting = reporting_audit(inputs)
    agreements = source_agreement(inputs)
    for name, rows in [('complete-all-51-state-decisions', inventory), ('complete-2026-precinct-count-context-joins', source),
                       ('complete-national-Census-context-checks', contexts), ('complete-source-fraction-context-associations', associations),
                       ('complete-native-reporting-table-checks', reporting), ('complete-NC-county-native-source-agreement', agreements)]:
        write_rows(output / (name + '.csv.gz'), rows)
    summary = dict(contract='participation.precinct_demographic_validation.v1', target_year=2026,
        jurisdictions=len(inventory), states_excluding_DC=50, source_runtime_version=manifest['source_runtime_version'],
        native_mapped_source_rows=len(source), exact_context_count_joins=sum(r['context_join_disposition'] ==
            'same_exact_previously_qualified_reference' for r in source),
        Census_context_rows=len(contexts), context_arithmetic_holds=sum(r['arithmetic_status'] != 'passed' for r in contexts),
        source_associations=len(associations), direct_precinct_demographic_validation_jurisdictions=['NC'],
        native_reporting_table_appearances=len(reporting), reporting_appearances_are_not_additive_people=True,
        NC_history_minus_current_administrative_ballots=sum(r['history_minus_administrative_ballots'] for r in agreements),
        national_individual_demographic_turnout_validated=False,
        religion_inferred_from_geography=False, statewide_models_distributed_to_precincts=False,
        new_2026_geometry_approved=False, model_selection_on_2026_errors=False)
    if not skip_model:
        predictions, decisions, fits, scores, native = model_backtest(inputs)
        for name, rows in [('complete-NC-2026-precinct-group-predictions', predictions),
                           ('complete-NC-2026-precinct-admission-decisions', decisions),
                           ('complete-NC-2026-precinct-validation-scores', scores)]:
            write_rows(output / (name + '.csv.gz'), rows)
        (output / 'complete-ecological-fit-checks.json').write_bytes(encoded(fits))
        write_rows(output / 'complete-NC-2026-validation-by-group.csv.gz',
            detailed_scores(predictions, ('prior_year', 'dimension', 'group', 'method')))
        write_rows(output / 'complete-NC-2026-validation-by-county.csv.gz',
            detailed_scores(predictions, ('prior_year', 'dimension', 'county', 'method')))
        summary.update(complete_group_predictions=len(predictions), admitted_precinct_decisions=
            dict(Counter(r['dimension'] for r in decisions if r['disposition'] == 'exact_source_partition_in_backtest')),
            scores=scores)
    (output / 'summary.json').write_bytes(encoded(summary))
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--skip-model', action='store_true')
    args = parser.parse_args()
    result = build(args.inputs, args.output, skip_model=args.skip_model)
    print(json.dumps({k: v for k, v in result.items() if k != 'scores'}), flush=True)
