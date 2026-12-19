import csv
import io
import json
import zipfile

from scripts import switching_nc_voter_history as panel
from scripts import switching_nc_voter_history_decomposition as decomp

HISTORY = ['ncid', 'election_lbl', 'voted_county_id', 'voted_county_desc', 'voted_party_cd', 'voting_method']
VOTER = ['ncid', 'status_cd', 'birth_year', 'gender_code', 'race_code', 'ethnic_code']


def tsv_zip(path, header, rows):
    text = io.StringIO()
    writer = csv.writer(text, delimiter='\t', quoting=csv.QUOTE_ALL)
    writer.writerow(header); writer.writerows(rows)
    with zipfile.ZipFile(path, 'w') as z:z.writestr('data.txt', text.getvalue().encode('latin-1'))
    return path


def history(ncid, label, party='DEM', county=('1', 'ALAMANCE ')):
    return [ncid, label, county[0], county[1], f'{party}  ', 'EARLY VOTING IN-PERSON']


def build(tmp_path, hist, voters):
    return panel.build(tsv_zip(tmp_path / 'h.zip', HISTORY, hist), tsv_zip(tmp_path / 'v.zip', VOTER, voters))


def transitions(cells):
    out = {}
    for key, n in cells.items():out[key[0]] = out.get(key[0], 0) + n
    return out


def test_transition_classes_and_duplicate_credits(tmp_path):
    hist = [history('A', '11/08/2022'), history('A', '11/03/2026'), history('A', '11/03/2026'),   # BOTH, duplicate ignored
            history('B', '11/08/2022', 'REP'),                                                     # DROPOFF
            history('C', '11/05/2024'), history('C', '11/03/2026'),                                # RETURNING
            history('D', '11/03/2026'),                                                            # NEW_AGE (born 2006)
            history('E', '11/03/2026'),                                                            # NEW_OTHER
            history('F', '03/05/2024')]                                                            # primary only: not in panel
    voters = [['A', 'A', '1970', 'F', 'W', 'NL'], ['B', 'R', '1950', 'M', 'B', 'NL'], ['C', 'A', '1990', 'M', 'W', 'HL'],
              ['D', 'A', '2006', 'F', 'A', 'NL'], ['E', 'A', '1980', 'U', 'W', 'NL'], ['F', 'A', '1980', 'F', 'W', 'NL']]
    cells, switch, meta = build(tmp_path, hist, voters)
    assert transitions(cells) == {'BOTH':1, 'DROPOFF':1, 'RETURNING':1, 'NEW_AGE':1, 'NEW_OTHER':1}
    assert meta['panel_people'] == 5 and meta['duplicate_general_credits'] == {'5':1}
    assert switch == {('DEM', 'DEM'):1}
    keys = {k[0]:k for k in cells}
    assert keys['RETURNING'][3] == 'HISPANIC'          # ethnicity HL overrides race
    assert keys['DROPOFF'][2] == 'REP' and keys['DROPOFF'][6] == 'R'
    assert keys['BOTH'][1] == 'ALAMANCE'               # quoted, padded fields are stripped


def test_live_record_preferred_over_removed_and_unmatched_kept(tmp_path):
    hist = [history('A', '11/08/2022'), history('Z', '11/08/2022')]
    voters = [['A', 'R', '1970', 'F', 'W', 'NL'], ['A', 'A', '1970', 'F', 'B', 'NL'], ['A', 'R', '1970', 'F', 'W', 'NL']]
    cells, _, meta = build(tmp_path, hist, voters)
    status = {k[6]:n for k, n in cells.items()}
    assert status == {'A':1, 'NOT_IN_REGISTRATION_FILE':1}
    assert meta['matched_to_registration'] == 1


def test_party_at_time_of_vote_tracks_reregistration(tmp_path):
    hist = [history('A', '11/08/2022', 'DEM'), history('A', '11/03/2026', 'UNA')]
    cells, switch, _ = build(tmp_path, hist, [['A', 'A', '1970', 'F', 'W', 'NL']])
    assert switch == {('DEM', 'OTHER'):1}
    assert next(iter(cells))[2] == 'OTHER'


def synthetic_tables(tmp_path):
    tables = tmp_path / 'tables'; tables.mkdir()
    rows = [('BOTH', 'DEM', 'A', 'WHITE', 40), ('BOTH', 'REP', 'A', 'WHITE', 50), ('BOTH', 'OTHER', 'A', 'BLACK', 10),
            ('DROPOFF', 'REP', 'A', 'WHITE', 20), ('DROPOFF', 'DEM', 'R', 'BLACK', 5),
            ('RETURNING', 'DEM', 'A', 'BLACK', 15), ('NEW_AGE', 'OTHER', 'A', 'ASIAN', 4), ('NEW_OTHER', 'REP', 'A', 'HISPANIC', 6)]
    decomp.write(tables / 'transitions-statewide.csv', ['transition', 'party_at_vote', 'registration_status', 'race', 'people'], rows)
    decomp.write(tables / 'continuing-voters-party-2022-by-2026.csv', ['party_2022', 'party_2026', 'people'],
                 [('DEM', 'DEM', 35), ('DEM', 'OTHER', 5), ('REP', 'REP', 50), ('OTHER', 'OTHER', 5), ('OTHER', 'DEM', 5)])
    nat = tmp_path / 'n05'; nat.mkdir()
    decomp.write(nat / 'party-composition.csv', ['state', 'year', 'party', 'voter_share_pct', 'turnout_pct', 'dem_two_party_pct'],
                 [('NC', y, p, 0, 0, s) for y in ('2022', '2026') for p, s in (('DEM', 93), ('REP', 4), ('OTHER', 55))])
    with open(nat / 'group-turnout-and-vote.csv', 'w', newline='') as f:
        w = csv.writer(f)
        for y in ('2022', '2026'):
            for g, s in zip(decomp.RACES, (40, 85, 55, 65, 50)):w.writerow(['NC', y, 'race', g, 0, 0, 0, 20, s])
    return tables, nat


def test_decomposition_terms_add_up_exactly(tmp_path):
    tables, nat = synthetic_tables(tmp_path)
    result = decomp.decompose(tables, nat, tmp_path / 'out')
    m = {'DEM':86, 'REP':-92, 'OTHER':10}
    v22 = {'DEM':45, 'REP':70, 'OTHER':10}; v26 = {'DEM':55, 'REP':56, 'OTHER':14}   # 2022 uses 2022 party of continuing voters
    total = sum(v26[p] * m[p] for p in m) / 125 - sum(v22[p] * m[p] for p in m) / 125
    r = result['party_variants']['mean_of_2022_and_2026']
    assert abs(r['check_total_pp'] - total) < 1e-6
    assert abs(r['who_voted_pp'] + r['reregistration_pp'] - total) < 1e-3
    assert abs(sum(r['dropoff_by_registration_status_pp'].values()) - r['dropoff_pp']) < 1e-3
    assert abs(sum(r['entry_by_type_pp'].values()) - r['entry_pp']) < 1e-3
    assert abs(r['vote_choice_residual_pp'] + r['who_voted_pp'] + r['reregistration_pp'] - decomp.OFFICIAL_SWING_PP) < 1e-3
    pr = result['party_race_variant']
    assert abs(pr['who_voted_pp'] + pr['reregistration_pp'] + pr['vote_choice_residual_pp'] - decomp.OFFICIAL_SWING_PP) < 1e-3


def test_aggregate_suppresses_small_geographic_cells(tmp_path):
    src = tmp_path / 'panel'; src.mkdir()
    decomp.write(src / 'transition-cells.csv', ['transition', 'county', 'party_at_vote', 'race', 'age_2026', 'gender', 'registration_status', 'people'],
                 [('BOTH', 'WAKE', 'DEM', 'WHITE', '25-34', 'F', 'A', 12), ('BOTH', 'TYRRELL', 'UNKNOWN', 'ASIAN', '65+', 'M', 'A', 3)])
    decomp.write(src / 'registration-party-switch.csv', ['party_2022', 'party_2026', 'people'], [('DEM', 'DEM', 15)])
    decomp.aggregate(src, tmp_path / 'out')
    county = list(csv.DictReader(open(tmp_path / 'out' / 'transitions-by-county-party.csv')))
    assert {(r['county'], r['party_at_vote'], r['people']) for r in county} == {('WAKE', 'DEM', '12'), ('TYRRELL', 'OTHER', '')}
    state = list(csv.DictReader(open(tmp_path / 'out' / 'transitions-statewide.csv')))
    assert sum(int(r['people']) for r in state) == 15
