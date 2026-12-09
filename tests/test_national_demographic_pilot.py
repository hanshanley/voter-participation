import csv
import io
import json
import math
import re

import pytest

from scripts import demographic_pilot_sources as sources
from scripts import national_demographic_pilot as pilot
from scripts import build_demographic_pilot_viewer as viewer


def test_log_odds_projection_preserves_aggregate_and_conditional_bounds():
    populations, priors = [50, 20, 30], [.8, .4, .2]
    values = pilot.calibrate(populations, priors, 42)
    assert sum(values) == pytest.approx(42, abs=1e-10)
    shifts = [pilot.logit(v / n) - pilot.logit(p) for n, p, v in zip(populations, priors, values)]
    assert max(shifts) - min(shifts) < 1e-10
    assert all(lo <= value <= hi for value, (lo, hi) in zip(values, pilot.bounds(populations, 42)))
    assert pilot.bounds([30, 70], 80) == [(10, 30), (50, 70)]


def test_incompatible_frames_cannot_be_clipped_to_a_nice_answer():
    for people, votes in [([30, 70], 101), ([30, -1], 10), ([], 0), ([0, 0], 0)]:
        with pytest.raises(ValueError):
            pilot.calibrate(people, [.5] * len(people), votes)
    with pytest.raises(ValueError, match='prior'):
        pilot.calibrate([10, 20], [.5, float('nan')], 10)
    assert pilot.calibrate([10, 20], [.2, .8], 0) == [0, 0]
    assert pilot.calibrate([10, 20], [.2, .8], 30) == [10, 20]


def test_absent_reference_cell_is_not_zero_population_or_zero_turnout():
    row = pilot.point_row('ND', 'race_ethnicity', 'Asian', 0, 0, 0, 0, [], 0, 'test source')
    assert row['conditional_voting_pct'] is None
    assert row['modeled_ballots'] is None and row['reference_citizens'] is None
    assert row['administratively_observed_group_turnout'] is False
    assert row['confidence_interval'] is None


def public_cps_cells():
    rows = []
    for year in [2022, 2024]:
        for fips in sources.STATE_CODES:
            row = dict(year=year, state_fips=fips, age_group=sources.GROUPS['age_group'][0],
                       sex='Female', education=sources.GROUPS['education'][0],
                       race_ethnicity=sources.GROUPS['race_ethnicity'][0], sample_n=4,
                       citizens_weighted=400, reported_voters_weighted=100, reported_nonvoters_weighted=100)
            for outcome in sources.OUTCOMES:
                row[outcome + '_n'] = 1 if outcome in ['yes', 'no'] else 2 if outcome == 'supplement_noninterview' else 0
                row[outcome + '_weighted'] = 100 * row[outcome + '_n']
            rows.append(row)
    return rows


def test_public_joint_cells_keep_noninterviews_in_the_full_group_denominator(tmp_path):
    path = tmp_path / 'cells.csv'
    rows = public_cps_cells()
    path.write_bytes(sources.csv_bytes(rows))
    values = sources.cps_tallies(path)
    row = next(row for row in sources.source_rows(values)
               if row['state_code'] == 'US' and row['dimension'] == 'overall' and row['year'] == 2024)
    assert row['reported_voting_pct'] == 25 and row['unknown_pct'] == 50
    assert row['known_response_voting_pct'] == 50
    path.write_bytes(sources.csv_bytes(rows[:-1]))
    with pytest.raises(ValueError, match='every state'):
        sources.cps_tallies(path)
    path.write_bytes(sources.csv_bytes(rows + [rows[0]]))
    with pytest.raises(ValueError, match='duplicate'):
        sources.cps_tallies(path)


def ces_html():
    parts = ['CES Cumulative Dataset 2024 citizen(1) vv_turnout_gvm']
    for year in range(2006, 2025):
        headers = ''.join(f'<td>{code}<br>Group {code}</td>' for code in range(1, 13)) + '<td>.<br></td><th>ROW<br>TOTAL</th>'
        rows = []
        values = [('1: Voted', 1), ('2: No Record of Voting', 2), ('3: No Voter File', 1), ('.', 0)]
        for label, amount in values:
            cases = amount if year == 2022 else 0
            percentage = str(amount * 25) if year == 2022 else '---'
            cells = ''.join(f'<td>{percentage}<br>{cases}<br>{cases}.000000</td>' for _ in range(13))
            cells += f'<td>{percentage}<br>{cases * 13}<br>{cases * 13}.000000</td>'
            rows.append(f'<tr><td>{label}</td>{cells}</tr>')
        total = 4 if year == 2022 else 0
        pct = '100' if total else '---'
        foot = ''.join(f'<td>{pct}<br>{total}<br>{total}.000000</td>' for _ in range(13))
        foot += f'<td>{pct}<br>{total * 13}<br>{total * 13}.000000</td>'
        parts.append(f'<table class="dflt"><tr><th>Statistics for year = {year}</th></tr><tr>{headers}</tr>' + ''.join(rows) + f'<tr><th>COL TOTAL</th>{foot}</tr></table>')
    return '\n'.join(parts).encode()


def test_native_ces_missingness_and_record_matching_are_not_abstention():
    receipt = dict(url='fixture://public-aggregates', parameters=dict(row='vv_turnout_gvm', column='religion', includemd='on', weightlist='weight'))
    cells = sources.ces_cells(ces_html(), 'validated-year-weight', receipt)
    rows = sources.ces_groups(cells)
    current = rows['validated-year-weight', 2022, '1']
    assert current['yes'] == 1 and current['no'] == 2 and current['unknown'] == 1
    unavailable = rows['validated-year-weight', 2024, '1']
    assert unavailable['available'] is False
    output = pilot.religion_series(rows)
    assert next(row for row in output if row['year'] == 2024)['source_weighted_positive_pct'] is None
    assert next(row for row in output if row['year'] == 2022)['negative_means'] == 'no_record_including_unmatched_not_confirmed_abstention'
    with pytest.raises(ValueError, match='meanings'):
        sources.ces_cells(ces_html().replace(b'1: Voted', b'1: Did not vote'), 'validated-year-weight', receipt)


def test_offline_viewer_preserves_literal_data_without_script_injection(tmp_path):
    (tmp_path / 'national').mkdir()
    data = dict(metadata=dict(jurisdiction_names={'AL': 'Alabama'}),
                scenarios=[], CPS=[{'group': '</script><script>unexpected()</script>'}], CES=[])
    (tmp_path / 'national/viewer-data.json').write_text(json.dumps(data))
    path = tmp_path / 'index.html'
    viewer.build(tmp_path, path)
    page = path.read_text()
    body = re.search(r'<script type="application/json" id="pilot-data">(.*?)</script>', page, re.S)[1]
    assert json.loads(body) == data
    assert '<script>unexpected()' not in body


def test_changed_public_aggregate_cannot_be_silently_reused(tmp_path):
    (tmp_path / 'native.csv').write_text('changed')
    (tmp_path / 'source-manifest.json').write_text(json.dumps(dict(private_individual_records_included=False,
        files={'native.csv': dict(bytes=1, sha256='a' * 64)})))
    with pytest.raises(ValueError, match='Changed pilot input'):
        sources.verify_inputs(tmp_path)
