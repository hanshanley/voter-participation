"""Current-poll composition scenarios; not measured religious-group turnout."""

from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from itertools import product
from scripts.cps_state_groups import STATE_CODES


GROUPS = {
    'Catholic': ('2',), 'Mormon': ('3',), 'Jewish': ('5',), 'Muslim': ('6',),
    'No religious affiliation': ('9', '10', '11'),
    'All other / not classified for this comparison': ('1', '4', '7', '8', '12', '.'),
}
POLL_LABELS = ('Protestant', 'Catholic', 'Mormon', 'Other Christian', 'Jewish', 'Muslim',
               'Other religious affiliation', 'No religious affiliation')


def reference_composition(cells, year):
    query = 'CES-2024-state-religion.html' if year == 2024 else 'CES-2022-state-religion-record.html'
    rows = [row for row in cells if row['query'] == query and row['state_code'] != 'DC'
            and row['outcome'].startswith('1: ')]
    if {row['state_code'] for row in rows} != set(STATE_CODES.values()) - {'DC'} or len(rows) != 50 * 13:
        raise ValueError('Religion reference must retain every supplied US50 state/group')
    masses, cases = defaultdict(Decimal), Counter()
    seen = set()
    for row in rows:
        key = row['state_code'], row['group_code']
        if key in seen or row['weight'] != 'weight':
            raise ValueError('Duplicate religion reference or incompatible weighting frame')
        seen.add(key)
        masses[row['group_code']] += Decimal(row['group_weighted_cases'])
        cases[row['group_code']] += row['group_source_cases']
    total = sum(masses.values())
    if total <= 0 or set(masses) != {code for codes in GROUPS.values() for code in codes}:
        raise ValueError('Religion source reference partition changed')
    return {name: dict(share=sum(masses[code] for code in codes) / total,
                       cases=sum(cases[code] for code in codes)) for name, codes in GROUPS.items()}


def current_composition(source):
    if (source['state_code'] != 'US' or source['race_type'] != 'HG' or source['question_id'] != 100326
            or source['election_date'] != '2026-11-03' or source['population'] != 'all_voters_source_subset'):
        raise ValueError('National religion composition must use the actual national House source')
    rows = source['answers']
    if tuple(row['label'] for row in rows) != POLL_LABELS or any(row['native_percent'] < 0 for row in rows):
        raise ValueError('Missing, suppressed or changed source religious categories')
    if sum(Decimal(str(row['native_percent'])) for row in rows) != 100:
        raise ValueError('Do not silently renormalize an incomplete current religious partition')
    result = {row['label']: Decimal(str(row['native_percent'])) / 100 for row in rows}
    unmapped = next(name for name in GROUPS if name.startswith('All other'))
    return {name: (1 - sum(result[group] for group in GROUPS if group != unmapped)
                   if name == unmapped else result[name]) for name in GROUPS}


def composition_interval(source_share, nonresponse, position):
    if not 0 <= source_share <= 1 or not 0 <= nonresponse < 1:
        raise ValueError('Invalid share or hypothetical nonresponse assignment')
    if position == 'low':
        return (1 - nonresponse) * max(Decimal(0), source_share - Decimal('.005'))
    if position == 'high':
        return (1 - nonresponse) * min(Decimal(1), source_share + Decimal('.005')) + nonresponse
    if position != 'central':
        raise ValueError('Unknown marginal share position')
    return source_share


def build(cells, poll_sources, cps_rows, uf_rows):
    source, = [source for source in poll_sources if source['state_code'] == 'US'
               and source['race_type'] == 'HG' and source['question_id'] == 100326]
    populations = [row for row in cps_rows if int(row['year']) == 2024 and row['dimension'] == 'overall'
                   and row['state_code'] not in ('US', 'DC')]
    ballots = [row for row in uf_rows if row['state_code'] not in ('US', 'DC')]
    expected = set(STATE_CODES.values()) - {'DC'}
    if (len(populations) != 50 or len(ballots) != 50 or {row['state_code'] for row in populations} != expected
            or {row['state_code'] for row in ballots} != expected):
        raise ValueError('Country frames must both be all 50 states excluding DC')
    if any(row['denominator'] != 'civilian_noninstitutionalized_adult_citizens' or int(row['weight_scale']) != 10000 for row in populations):
        raise ValueError('CPS population reference changed')
    with localcontext() as context:
        context.prec = 70
        population = sum(Decimal(row['denominator_weight_units']) / 10000 for row in populations)
        ballot_total = sum(Decimal(row['ballots']) for row in ballots)
        current = current_composition(source)
        cases, centers = [], {}
        references = {year: reference_composition(cells, year) for year in (2022, 2024)}
        for year, ballot_factor, population_factor, unresolved, position in product(
                (2022, 2024), (Decimal('.97'), Decimal(1), Decimal('1.03')),
                (Decimal('.97'), Decimal(1), Decimal('1.03')),
                (Decimal(0), Decimal('.025'), Decimal('.05')), ('low', 'central', 'high')):
            for name in GROUPS:
                share = composition_interval(current[name], unresolved, position)
                denominator = population * population_factor * references[year][name]['share']
                numerator = ballot_total * ballot_factor * share
                raw_ratio = numerator * 100 / denominator if denominator else None
                feasible = denominator > 0 and 0 <= numerator <= denominator
                case = dict(group=name, source_reference_year=year, source_population_cases=references[year][name]['cases'],
                            ballot_factor=str(ballot_factor), reference_population_factor=str(population_factor),
                            hypothetical_unresolved_share=str(unresolved), marginal_share_position=position,
                            group_population_reference=str(denominator), conditional_group_ballots=str(numerator),
                            raw_conditional_ratio_pct=str(raw_ratio) if raw_ratio is not None else None,
                            feasible=feasible, rate_pct=str(raw_ratio) if feasible else None,
                            hold_reason=None if feasible else 'assumed_source_frames_infeasible_not_clipped')
                cases.append(case)
                if (year, ballot_factor, population_factor, unresolved, position) == (2024, Decimal(1), Decimal(1), Decimal(0), 'central'):
                    centers[name] = case
        if abs(sum(Decimal(case['conditional_group_ballots']) for case in centers.values()) - ballot_total) > Decimal('1e-50'):
            raise ValueError('National central group counts do not reconcile')
        summary = []
        for name, center in centers.items():
            group_cases = [case for case in cases if case['group'] == name]
            feasible = [Decimal(case['rate_pct']) for case in group_cases if case['feasible']]
            raw = [Decimal(case['raw_conditional_ratio_pct']) for case in group_cases if case['raw_conditional_ratio_pct'] is not None]
            summary.append(dict(group=name, conditional_rate_pct=float(center['rate_pct']) if center['feasible'] else None,
                                source_2026_voter_share_pct=float(current[name] * 100),
                                source_2024_population_share_pct=float(references[2024][name]['share'] * 100),
                                conditional_group_ballots=center['conditional_group_ballots'],
                                group_population_reference=center['group_population_reference'],
                                feasible_sensitivity_min_pct=float(min(feasible)) if feasible else None,
                                feasible_sensitivity_max_pct=float(max(feasible)) if feasible else None,
                                raw_sensitivity_min_pct=float(min(raw)) if raw else None,
                                raw_sensitivity_max_pct=float(max(raw)) if raw else None,
                                infeasible_cases=sum(not case['feasible'] for case in group_cases),
                                cases=len(group_cases), population_cases=center['source_population_cases'],
                                state_code='US50', measured_turnout=False, public_population_estimate_qualified=False,
                                confidence_interval=None, individual_history_identified=False))
        metadata = dict(geography='50 US states, excluding DC in both reference population and ballots',
                        CPS_reference_population=str(population), UF_ballot_total=str(ballot_total),
                        current_poll_source=source['source'], cases=len(cases),
                        source_question_id=100326, state_population_rates_qualified=False,
                        selection='Directly named compatible religion labels; all other source categories retained as opaque remainder',
                        assumptions=[
                            'Current poll response percentages apply to the whole UF ballot frame; not independently verified.',
                            'Citizen-filtered CES religious composition transports to frozen 2024 CPS civilian adult citizens and 2026; not verified.',
                            'Religious labels across sources are conditionally comparable; missing CES religion stays in the opaque remainder.',
                            'Historical composition, +/-3% population/ballot factors, native rounding and 0/2.5/5% hypothetical nonresponse are selected sensitivities, not confidence intervals.',
                            'Marginal low/high share assignments are not jointly attainable partitions. Infeasible cases remain explicit, never clipped.',
                            'Post-wave missingness, survey selection, demographic change, military/overseas and citizenship/eligibility mismatch remain unresolved.',
                        ])
    return summary, cases, metadata
