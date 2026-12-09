import copy
from decimal import Decimal
import json
from pathlib import Path
import tempfile
from unittest.mock import patch
import zipfile

import pytest

from scripts import additional_demographic_evidence as evidence
from scripts import religion_participation_scenarios as religion
from scripts.cps_state_groups import STATE_CODES


def archive(tmp_path, field=None, value=None, duplicate=False):
    fields = evidence.HISTORY_FIELDS
    row = dict.fromkeys(fields, '')
    row.update(county_desc='WAKE', precinct_abbrv='01', vtd_abbrv='01', age='Age 18 - 25',
               party_cd='UNA', race_code='U', ethnic_code='UN', sex_code='U', total_voters='1',
               election_date='11/03/2026', stats_type='history', update_date='11/24/2026',
               voting_method='EV', voting_method_desc='EARLYVOTE', voted_party_cd='\x00')
    if field:
        row[field] = value
    body = '\t'.join(fields) + '\n' + '\t'.join(row[key] for key in fields) + '\n'
    if duplicate:
        body += '\t'.join(row[key] for key in fields) + '\n'
    path = tmp_path / 'history.zip'
    with zipfile.ZipFile(path, 'w') as stream:
        stream.writestr('history_stats_20261103.txt', body)
    return path


def test_native_ballot_style_nul_is_not_dropped_or_counted_as_missing_history(tmp_path):
    rows = list(evidence.nc_records(archive(tmp_path), 'history'))
    assert rows[0][0]['voted_party_cd'] == '\x00'
    assert rows[0][1] == 1
    with pytest.raises(ValueError, match='NUL outside'):
        list(evidence.nc_records(archive(tmp_path, 'race_code', '\x00'), 'history'))


@pytest.mark.parametrize(('field', 'value'), [('election_date', '11/05/2024'), ('total_voters', '-1'), ('total_voters', '')])
def test_native_wrong_election_or_unknown_counts_refuse(tmp_path, field, value):
    with pytest.raises(ValueError):
        list(evidence.nc_records(archive(tmp_path, field, value), 'history'))


def test_duplicate_aggregate_identity_cannot_inflate_counts(tmp_path):
    with pytest.raises(ValueError, match='Duplicate native'):
        evidence.nc_tallies(archive(tmp_path, duplicate=True), 'history')


def test_precinct_stock_mismatch_is_not_clipped_into_turnout(tmp_path):
    history = evidence.Counter({('precinct_label', 'WAKE', '01', 'overall', 'All'): 3,
                                ('state', '', '', 'overall', 'All'): 3})
    stock = evidence.Counter({('precinct_label', 'WAKE', '01', 'overall', 'All'): 2,
                              ('state', '', '', 'overall', 'All'): 4,
                              ('precinct_label', 'WAKE', '01', 'race_code', ''): 1})
    meta = dict(update_dates=['11/03/2026'])
    (tmp_path / 'NC-published-demographic-controls.json').write_text(json.dumps(dict(groups=[], overall_history_credits=3)))
    with patch.object(evidence, 'nc_tallies', side_effect=[(history, meta), (stock, meta)]):
        rows, _, _ = evidence.nc_evidence(tmp_path)
    exceeded = next(row for row in rows if row['level'] == 'precinct_label' and row['dimension'] == 'overall')
    blank = next(row for row in rows if row['dimension'] == 'race_code')
    assert exceeded['source_registered_fraction_pct'] is None
    assert exceeded['history_credits'] == 3 and exceeded['election_day_registration_stock'] == 2
    assert blank['group_code'] == '' and blank['history_credits'] == 0
    assert blank['individual_nonvoting_identified'] is False


def test_tiny_native_weight_rounding_is_interval_checked_not_relaxed():
    n, d = Decimal('.000001'), Decimal('.000003')
    assert evidence.rounded_percent_consistent(n, d, Decimal('40'))
    assert not evidence.rounded_percent_consistent(n, d, Decimal('95'))
    assert not evidence.rounded_percent_consistent(Decimal('1'), Decimal('10'), None)


def ces_fixture():
    tables = ['CES Cumulative Dataset 2024<table><tr><td>Filter</td><td>year(2024)</td></tr><tr><td>Filter</td><td>citizen(1)</td></tr></table>']
    codes = [*map(str, range(1, 13)), '.']
    def cells(percent, n):
        return ''.join('<td>{}<br>{}<br>{}</td>'.format(percent, n, n) for _ in codes) + '<td>{}<br>{}<br>{}</td>'.format(percent, n * 13, n * 13)
    for code in STATE_CODES:
        tables.append('<table class="dflt"><tr><th>Statistics for state = {}(Synthetic)</th></tr>'.format(int(code))
                      + '<tr>' + ''.join('<th>{}<br>Faith {}</th>'.format(group, group) for group in codes) + '<th>ROW<br>TOTAL</th></tr>'
                      + '<tr><th rowspan="3">voted_turnout_self</th><td>1: Yes</td>' + cells(60, 60) + '</tr>'
                      + '<tr><td>2: No</td>' + cells(30, 30) + '</tr><tr><td>.</td>' + cells(10, 10) + '</tr>'
                      + '<tr><td>COL TOTAL</td>' + cells(100, 100) + '</tr></table>')
    receipt = dict(parameters=dict(filters='year(2024); citizen(1)', control='state', column='religion',
                                   includemd='on', row='voted_turnout_self', weightlist='weight'))
    return ''.join(tables).encode(), receipt


def test_state_religion_keeps_full_denominator_and_unknown_outcomes():
    body, receipt = ces_fixture()
    cells = evidence.ces_state_cells(body, 'synthetic', receipt)
    rows = evidence.ces_descriptions(cells)
    row = next(row for row in rows if row['state_code'] == 'NC' and row['group_code'] == '1')
    assert row['native_positive_pct'] == 60 and row['source_cases'] == 100
    assert row['calibrated_state_population_representativeness_qualified'] is False


@pytest.mark.parametrize('change', ['filter', 'missing_state', 'weight_mass'])
def test_state_religion_refuses_changed_scope_inventory_or_accounting(change):
    body, receipt = ces_fixture()
    if change == 'filter':
        body = body.replace(b'citizen(1)', b'citizen(2)')
    elif change == 'missing_state':
        body = body.replace(b'Statistics for state = 37(', b'Statistics for state = 999(')
    else:
        body = body.replace(b'60<br>60<br>60', b'60<br>60<br>65', 1)
    with pytest.raises(ValueError):
        evidence.ces_state_cells(body, 'synthetic', receipt)


def country_inputs():
    codes = sorted(set(STATE_CODES.values()) - {'DC'})
    masses = [200, 200, 20, 10, 30, 10, 10, 10, 100, 100, 170, 130, 10]
    cells = []
    for year in (2022, 2024):
        for state in [*codes, 'DC']:
            for group, mass in zip([*map(str, range(1, 13)), '.'], masses):
                cells.append(dict(query='CES-2024-state-religion.html' if year == 2024 else 'CES-2022-state-religion-record.html',
                                  state_code=state, group_code=group, outcome='1: Yes' if year == 2024 else '1: Voted',
                                  weight='weight', group_weighted_cases=str(mass), group_source_cases=mass))
    poll = dict(state_code='US', race_type='HG', question_id=100326, election_date='2026-11-03',
                population='all_voters_source_subset', source={},
                answers=[dict(label=label, native_percent=pct) for label, pct in zip(religion.POLL_LABELS, [21, 20, 1, 17, 3, 1, 10, 27])])
    cps = [dict(year=2024, dimension='overall', state_code=code, denominator='civilian_noninstitutionalized_adult_citizens',
                weight_scale=10000, denominator_weight_units=1000 * 10000) for code in codes]
    uf = [dict(state_code=code, ballots=500) for code in codes]
    uf.extend([dict(state_code='DC', ballots=9000000), dict(state_code='US', ballots=99999999)])
    return cells, [poll], cps, uf


def test_current_religion_source_must_be_national_house_and_complete():
    _, sources, _, _ = country_inputs()
    assert sum(religion.current_composition(sources[0]).values()) == 1
    changed = copy.deepcopy(sources[0])
    changed['race_type'] = 'SG'
    with pytest.raises(ValueError, match='national House'):
        religion.current_composition(changed)
    changed = copy.deepcopy(sources[0])
    changed['answers'][0]['native_percent'] = -1
    with pytest.raises(ValueError, match='suppressed'):
        religion.current_composition(changed)


def test_country_scenarios_match_us50_and_preserve_infeasible_assumptions():
    summary, cases, meta = religion.build(*country_inputs())
    assert meta['UF_ballot_total'] == '25000'
    assert sum(Decimal(row['conditional_group_ballots']) for row in summary) == 25000
    assert any(not row['feasible'] and Decimal(row['raw_conditional_ratio_pct']) > 100 for row in cases)
    assert all(row['rate_pct'] is None for row in cases if not row['feasible'])
    assert next(row for row in summary if row['group'] == 'Catholic')['conditional_rate_pct'] == 50


def test_religion_reference_never_fills_a_missing_state_from_national_data():
    args = list(country_inputs())
    args[0] = [row for row in args[0] if not (row['state_code'] == 'NC' and row['query'] == 'CES-2024-state-religion.html')]
    with pytest.raises(ValueError, match='every supplied US50'):
        religion.build(*args)


def test_nonresponse_is_hypothetical_and_marginal_not_renormalized():
    share = Decimal('.01')
    assert religion.composition_interval(share, Decimal('.05'), 'high') == Decimal('.06425')
    assert religion.composition_interval(share, Decimal('.05'), 'central') == share
    with pytest.raises(ValueError):
        religion.composition_interval(share, Decimal('.05'), 'unexpected')
