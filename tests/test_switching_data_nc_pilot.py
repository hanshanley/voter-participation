import json
from pathlib import Path
import zipfile

import pytest

from scripts import switching_data_nc_pilot as pilot


def stats_zip(path, body):
    with zipfile.ZipFile(path, 'w') as archive:archive.writestr('stats.txt', body)
    return path


def test_nul_is_only_blanked_when_it_fills_a_known_non_key_field(tmp_path):
    header = 'county_desc\tprecinct_abbrv\tvtd_abbrv\ttotal_voters\tvoted_party_cd\r\n'
    body = header + 'WAKE\t01\t\x00\t1\t\x00\r\nWAKE\t02\t02\t2\t\r\n'
    rows, repaired = pilot.stats(stats_zip(tmp_path / 'ok.zip', body))
    assert repaired == {'voted_party_cd':1, 'vtd_abbrv':1}
    assert rows[0] == {'county_desc':'WAKE', 'precinct_abbrv':'01', 'vtd_abbrv':'', 'total_voters':'1', 'voted_party_cd':''}
    for bad in ('WAKE\t0\x001\t01\t1\t\r\n', 'WAKE\t\x00\t01\t1\t\r\n', 'WAKE\t01\t01\t1\tx\x00\r\n'):
        with pytest.raises(ValueError, match='NUL'):
            pilot.stats(stats_zip(tmp_path / 'bad.zip', header + bad))


def test_changed_pinned_input_is_refused(tmp_path):
    inputs = tmp_path / 'inputs'; inputs.mkdir()
    (inputs / 'source.zip').write_bytes(b'original')
    (inputs / 'input-pins.json').write_text(json.dumps({'source.zip':pilot.pin(b'changed')}))
    with pytest.raises(ValueError, match='Changed pinned input'):
        pilot.build(inputs, tmp_path / 'out')
    assert not (tmp_path / 'out').exists()
