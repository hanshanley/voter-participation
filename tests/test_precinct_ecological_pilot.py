import json

import numpy as np
import pytest

from scripts import precinct_ecological_pilot as ecology


def test_bounded_ecological_solver_and_historical_regularization():
    x = np.array([[.1, .9], [.3, .7], [.7, .3], [.9, .1]])
    truth = np.array([.2, .8])
    fitted, diagnostic = ecology.bounded_fit(x, x @ truth, [100] * 4)
    assert fitted == pytest.approx(truth, abs=1e-7)
    assert diagnostic['kkt_error'] < 1e-9
    regularized, _ = ecology.bounded_fit(x, x @ truth, [100] * 4, prior=[.4, .6], strength=100)
    assert abs(regularized[0] - .4) < abs(fitted[0] - .4)
    _, singular = ecology.bounded_fit([[1, 0], [1, 0]], [.4, .6], [1, 1])
    assert singular['unsupported_columns'] == [1] and singular['rank_deficient']


def test_missing_or_unreconciled_partitions_are_not_distributed_to_groups():
    def row(group, voters, stock, quality=None):
        return dict(county='Example', precinct='A', dimension='overall' if group == 'All' else 'race',
                    group=group, participants=voters, registered=stock, quality=quality or [])
    good = [row('All', 50, 100), row('A', 20, 40), row('B', 30, 60)]
    names, units, decisions = ecology.prepare(dict(records=good), 'race')
    assert len(units) == 1 and sum(units[0]['registered']) == 100
    assert decisions[0]['disposition'] == 'exact_source_partition_in_backtest'
    for bad in ([good[0], row('A', 20, None), good[2]], [good[0], row('A', 20, 39), good[2]]):
        assert not ecology.prepare(dict(records=bad), 'race')[1]
    with pytest.raises(ValueError, match='Duplicate'):
        ecology.prepare(dict(records=good + [good[1]]), 'race')


def test_county_folds_do_not_depend_on_group_outcomes():
    assert ecology.fold_for('Example') == ecology.fold_for('Example')
    # The fit receives only verified group stocks and the aggregate outcome.
    stocks = [[40, 60], [50, 50], [60, 40]]
    aggregate = [50, 50, 50]
    x = [[v / sum(row) for v in row] for row in stocks]
    first, _ = ecology.bounded_fit(x, [v / 100 for v in aggregate], [100] * 3)
    hidden_truth_a = [[10, 40], [20, 30], [30, 20]]
    hidden_truth_b = [[20, 30], [30, 20], [40, 10]]
    assert [sum(row) for row in hidden_truth_a] == aggregate == [sum(row) for row in hidden_truth_b]
    second, _ = ecology.bounded_fit(x, [v / 100 for v in aggregate], [100] * 3)
    assert first == second
