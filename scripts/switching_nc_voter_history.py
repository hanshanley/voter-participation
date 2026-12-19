"""North Carolina 2022 -> 2026 turnout transitions measured from the statewide voter files.

Links every general-election participation record in the NCSBE statewide history file (ncvhis_Statewide) to the
statewide registration file (ncvoter_Statewide) by NCID and writes AGGREGATE cells only. No name, address, NCID,
date of birth or other person-level field leaves the stream.

Each person who voted in the 2022 or the 2026 general election is placed in one transition:
  BOTH          voted in both generals
  DROPOFF       voted in 2022, no 2026 general credit
  RETURNING     voted in 2026, not 2022, but has a 2016/2018/2020/2024 general credit in NC
  NEW_AGE       voted in 2026, no earlier NC general credit, born 2005 or later (under 18 on 8 Nov 2022)
  NEW_OTHER     voted in 2026, no earlier NC general credit, old enough to have voted earlier
                (moved into NC, newly registered, or credit lost to an NCID change)
Absence of a credit is not proof of non-voting: NCSBE warns history can take weeks to finalize, and NCID changes,
removals and moves break links. DROPOFF is split by current registration status so removed records are visible.

Cells: transition x county (where voted; 2026 county for 2026 voters, 2022 county otherwise) x party at the time of
voting (2026 party for 2026 voters, 2022 party otherwise; 2022 party for DROPOFF) x race/ethnicity x age band in 2026
x gender. Party at the time of each vote comes from voted_party_cd in the history file, not current registration.
A second table keeps 2022 party and 2026 party jointly for BOTH voters (party switching in registration).

Usage: python3 scripts/switching_nc_voter_history.py HISTORY_ZIP VOTER_ZIP OUTPUT_DIR
"""

import csv
import hashlib
import io
import json
import sys
import zipfile
from collections import Counter
from pathlib import Path

GENERALS = {'11/08/2016':0, '11/06/2018':1, '11/03/2020':2, '11/08/2022':3, '11/05/2024':4, '11/03/2026':5}
EARLIER = (1 << 0) | (1 << 1) | (1 << 2) | (1 << 4)
PARTY = {'DEM':0, 'REP':1}
PARTY_NAMES = ('DEM', 'REP', 'OTHER', 'UNKNOWN')
RACES = ('WHITE', 'BLACK', 'HISPANIC', 'ASIAN', 'OTHER', 'UNKNOWN')
GENDERS = ('F', 'M', 'U')
STATUS = ('A', 'I', 'R', 'D', 'S', 'NOT_IN_REGISTRATION_FILE')
AGES = ('18-24', '25-34', '35-49', '50-64', '65+', 'UNKNOWN')


def party(code):return PARTY.get(code.strip(), 2 if code.strip() else 3)


def race(race_code, ethnic):
    if ethnic == 'HL':return 2
    return {'W':0, 'B':1, 'A':3, 'I':4, 'O':4, 'M':4, 'P':4}.get(race_code, 5)


def age_band(birth_year):
    if not birth_year:return 5
    age = 2026 - birth_year
    return 0 if age < 25 else 1 if age < 35 else 2 if age < 50 else 3 if age < 65 else 4


def rows(path):
    with zipfile.ZipFile(path) as archive, archive.open(archive.namelist()[0]) as stream:
        reader = csv.reader(io.TextIOWrapper(stream, 'latin-1', newline=''), delimiter='\t')
        yield [h.strip() for h in next(reader)]
        for row in reader:yield [c.strip() for c in row]


def sha256(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as stream:
        for block in iter(lambda:stream.read(1 << 20), b''):digest.update(block)
    return digest.hexdigest()


def build(history_zip, voter_zip):
    # person: bits(6) | c22<<6 | c26<<13 | p22<<20 | p26<<22
    person, duplicates, county_names, method26 = {}, Counter(), {}, Counter()
    stream = rows(history_zip)
    h = {k:i for i, k in enumerate(next(stream))}
    history_rows = 0
    for row in stream:
        history_rows += 1
        bit = GENERALS.get(row[h['election_lbl']])
        if bit is None:continue
        ncid = row[h['ncid']]
        value = person.get(ncid, 0)
        if value >> bit & 1:duplicates[bit] += 1; continue
        value |= 1 << bit
        if bit in (3, 5):
            county = int(row[h['voted_county_id']] or 0)
            county_names[county] = row[h['voted_county_desc']]
            p = party(row[h['voted_party_cd']])
            value |= (county << 6 | p << 20) if bit == 3 else (county << 13 | p << 22)
            if bit == 5:method26[row[h['voting_method']]] += 1
        person[ncid] = value
    panel = {k:v for k, v in person.items() if v & (1 << 3 | 1 << 5)}
    del person
    # registration: race(3) | gender(2)<<3 | age band(3)<<5 | status(3)<<8 | new_age(1)<<11
    demo = {}
    stream = rows(voter_zip)
    v = {k:i for i, k in enumerate(next(stream))}
    registration_rows = 0
    for row in stream:
        registration_rows += 1
        ncid = row[v['ncid']]
        if ncid not in panel:continue
        status = STATUS.index(row[v['status_cd']]) if row[v['status_cd']] in STATUS[:5] else 4
        if ncid in demo and (demo[ncid] >> 8 & 7) != 2 and status == 2:continue   # keep a live record over a removed one
        try:birth = int(row[v['birth_year']])
        except ValueError:birth = 0
        gender = {'F':0, 'M':1}.get(row[v['gender_code']], 2)
        demo[ncid] = race(row[v['race_code']], row[v['ethnic_code']]) | gender << 3 | age_band(birth) << 5 | status << 8 | (birth >= 2005) << 11
    cells, switch, conflicts = Counter(), Counter(), Counter()
    for ncid, value in panel.items():
        bits = value & 63
        c22, c26, p22, p26 = value >> 6 & 127, value >> 13 & 127, value >> 20 & 3, value >> 22 & 3
        d = demo.get(ncid)
        r, g, a, s, new_age = (5, 2, 5, 5, 0) if d is None else (d & 7, d >> 3 & 3, d >> 5 & 7, d >> 8 & 7, d >> 11 & 1)
        voted22, voted26 = bits >> 3 & 1, bits >> 5 & 1
        if voted22 and new_age:conflicts['born_2005_or_later_with_2022_credit'] += 1
        if voted22 and voted26:
            transition, county, p = 'BOTH', c26, p26
            switch[(PARTY_NAMES[p22], PARTY_NAMES[p26])] += 1
        elif voted22:
            transition, county, p = 'DROPOFF', c22, p22
        elif bits & EARLIER:
            transition, county, p = 'RETURNING', c26, p26
        else:
            transition, county, p = ('NEW_AGE' if new_age else 'NEW_OTHER'), c26, p26
        cells[(transition, county_names.get(county, 'UNKNOWN'), PARTY_NAMES[p], RACES[r], AGES[a], GENDERS[g], STATUS[s])] += 1
    meta = dict(history_rows=history_rows, registration_rows=registration_rows, panel_people=len(panel),
                matched_to_registration=len(demo), duplicate_general_credits={str(k):n for k, n in sorted(duplicates.items())},
                voting_method_2026=dict(method26), conflicts=dict(conflicts))
    return cells, switch, meta


def main(history_zip, voter_zip, output):
    output = Path(output); output.mkdir(parents=True, exist_ok=False)
    cells, switch, meta = build(history_zip, voter_zip)
    with open(output / 'transition-cells.csv', 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['transition', 'county', 'party_at_vote', 'race', 'age_2026', 'gender', 'registration_status', 'people'])
        for key in sorted(cells):writer.writerow([*key, cells[key]])
    with open(output / 'registration-party-switch.csv', 'w', newline='') as stream:
        writer = csv.writer(stream); writer.writerow(['party_2022', 'party_2026', 'people'])
        for key in sorted(switch):writer.writerow([*key, switch[key]])
    meta['inputs'] = {Path(p).name:sha256(p) for p in (history_zip, voter_zip)}
    (output / 'panel-meta.json').write_text(json.dumps(meta, indent=1, sort_keys=True) + '\n')
    print(json.dumps(meta, indent=1))


if __name__ == '__main__':main(*sys.argv[1:])
