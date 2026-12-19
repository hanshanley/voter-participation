"""Who-voted decomposition of the North Carolina 2022 -> 2026 Senate swing from the linked voter-file panel.

Inputs are the AGGREGATE tables written by aggregate() (published in the release) plus the national-05 party and race
vote-choice estimates. The voter file measures who voted and with what registered party/race; it does not record vote
choice, so each party (or race) carries the national-05 two-party Democratic share. With margins m_g fixed, the change
in the electorate's mean margin is split exactly into
  dropoff          M(continuing voters, 2022 party) - M(2022 electorate)
  reregistration   M(continuing voters, 2026 party) - M(continuing voters, 2022 party)
  entry            M(2026 electorate) - M(continuing voters, 2026 party)
Dropoff and entry are further split by registration status and entrant type (each term w_k * (M_k - M_ref) sums
exactly). Vote choice is the residual against the official Senate swing.

Usage:
  python3 scripts/switching_nc_voter_history_decomposition.py aggregate PANEL_DIR OUT_DIR
  python3 scripts/switching_nc_voter_history_decomposition.py decompose TABLE_DIR NATIONAL05_DIR OUT_DIR
"""

import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

PARTIES = ('DEM', 'REP', 'OTHER')
RACES = ('WHITE', 'BLACK', 'HISPANIC', 'ASIAN', 'OTHER')
ENTRY = ('RETURNING', 'NEW_AGE', 'NEW_OTHER')
OFFICIAL_SWING_PP = 23.441614  # national-05 swing-decomposition-by-state.csv, NC US Senate
SUPPRESS_BELOW = 10


def party(p):return p if p in PARTIES else 'OTHER'  # 'UNKNOWN' (27 people) folds into OTHER


def write(path, header, rows):
    with open(path, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)


def aggregate(panel, out):
    """Coarsen the fine panel cells into release tables; cells under 10 people are written as blank (suppressed)."""
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    tables = {k:Counter() for k in ('state', 'county', 'race_age', 'gender')}
    for r in csv.DictReader(open(Path(panel) / 'transition-cells.csv')):
        n = int(r['people']); t, p = r['transition'], party(r['party_at_vote'])
        tables['state'][(t, p, r['registration_status'], r['race'])] += n
        tables['county'][(r['county'], t, p)] += n
        tables['race_age'][(t, p, r['race'], r['age_2026'])] += n
        tables['gender'][(t, p, r['gender'])] += n
    small = lambda n:'' if n < SUPPRESS_BELOW else n
    # statewide transition x party x status x race: unsuppressed (smallest cells are statewide totals in the thousands)
    write(out / 'transitions-statewide.csv', ['transition', 'party_at_vote', 'registration_status', 'race', 'people'],
          [list(k) + [v] for k, v in sorted(tables['state'].items())])
    write(out / 'transitions-by-county-party.csv', ['county', 'transition', 'party_at_vote', 'people'],
          [list(k) + [small(v)] for k, v in sorted(tables['county'].items())])
    write(out / 'transitions-by-party-race-age.csv', ['transition', 'party_at_vote', 'race', 'age_2026', 'people'],
          [list(k) + [small(v)] for k, v in sorted(tables['race_age'].items())])
    write(out / 'transitions-by-party-gender.csv', ['transition', 'party_at_vote', 'gender', 'people'],
          [list(k) + [small(v)] for k, v in sorted(tables['gender'].items())])
    switch = Counter()
    for r in csv.DictReader(open(Path(panel) / 'registration-party-switch.csv')):
        switch[(party(r['party_2022']), party(r['party_2026']))] += int(r['people'])
    write(out / 'continuing-voters-party-2022-by-2026.csv', ['party_2022', 'party_2026', 'people'],
          [list(k) + [v] for k, v in sorted(switch.items())])


def mean(counts, m):
    total = sum(counts.values()); return sum(counts[k] * m[k] for k in counts) / total


def decompose(tables, national05, out):
    tables, national05, out = Path(tables), Path(national05), Path(out); out.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(tables / 'transitions-statewide.csv')))
    both26, both22, drop, entry = Counter(), Counter(), defaultdict(Counter), defaultdict(Counter)
    race22, race26 = Counter(), Counter()
    for r in rows:
        n, t, p = int(r['people']), r['transition'], r['party_at_vote']
        if t == 'BOTH':both26[p] += n
        elif t == 'DROPOFF':drop[r['registration_status']][p] += n
        else:entry[t][p] += n
        if r['race'] in RACES:
            if t in ('BOTH', 'DROPOFF'):race22[r['race']] += n
            if t != 'DROPOFF':race26[r['race']] += n
    for r in csv.DictReader(open(tables / 'continuing-voters-party-2022-by-2026.csv')):both22[r['party_2022']] += int(r['people'])
    if sum(both22.values()) != sum(both26.values()):raise ValueError('continuing-voter totals disagree')
    dropall = sum(drop.values(), Counter()); entryall = sum(entry.values(), Counter())
    v22, v26 = both22 + dropall, both26 + entryall
    share = {p:{y:float(r['dem_two_party_pct']) for y, r in
                ((r['year'], r) for r in csv.DictReader(open(national05 / 'party-composition.csv')) if r['state'] == 'NC' and r['party'] == p)}
             for p in PARTIES}
    race_share = {}
    for r in csv.reader(open(national05 / 'group-turnout-and-vote.csv')):
        if r[0] == 'NC' and r[2] == 'race':race_share.setdefault(r[3], {})[r[1]] = float(r[8])
    margin = lambda s:2 * s - 100
    variants = {'mean_of_2022_and_2026':lambda d:(margin(d['2022']) + margin(d['2026'])) / 2,
                '2022_choice':lambda d:margin(d['2022']), '2026_choice':lambda d:margin(d['2026'])}
    result = dict(counts=dict(voters_2022=sum(v22.values()), voters_2026=sum(v26.values()), continuing=sum(both26.values()),
                              dropoff=sum(dropall.values()), **{k.lower():sum(entry[k].values()) for k in ENTRY}),
                  party_share_pct={k:{p:round(100 * c[p] / sum(c.values()), 4) for p in PARTIES} for k, c in
                                   (('2022_electorate', v22), ('2026_electorate', v26), ('continuing_2022_party', both22),
                                    ('continuing_2026_party', both26), ('dropoff', dropall), ('entrants', entryall))},
                  official_swing_pp=OFFICIAL_SWING_PP, party_variants={}, race_variants={})
    for name, f in variants.items():
        m = {p:f(share[p]) for p in PARTIES}
        exits = {s:sum(drop[s].values()) / sum(v22.values()) * (mean(both22, m) - mean(drop[s], m)) for s in sorted(drop)}
        enters = {k:sum(entry[k].values()) / sum(v26.values()) * (mean(entry[k], m) - mean(both26, m)) for k in ENTRY}
        rereg = mean(both26, m) - mean(both22, m)
        who = sum(exits.values()) + sum(enters.values())
        result['party_variants'][name] = dict(
            margin_by_party={p:round(m[p], 4) for p in PARTIES},
            dropoff_pp=round(sum(exits.values()), 4), dropoff_by_registration_status_pp={k:round(v, 4) for k, v in exits.items()},
            entry_pp=round(sum(enters.values()), 4), entry_by_type_pp={k:round(v, 4) for k, v in enters.items()},
            who_voted_pp=round(who, 4), who_voted_share_pct=round(100 * who / OFFICIAL_SWING_PP, 2),
            reregistration_pp=round(rereg, 4), vote_choice_residual_pp=round(OFFICIAL_SWING_PP - who - rereg, 4),
            check_total_pp=round(mean(v26, m) - mean(v22, m), 6))
        if abs(who + rereg - (mean(v26, m) - mean(v22, m))) > 1e-9:raise AssertionError('decomposition does not add up')
    for name, f in variants.items():
        m = {g:f(race_share[g]) for g in RACES}
        result['race_variants'][name] = dict(margin_by_race={g:round(m[g], 4) for g in RACES},
                                             composition_pp=round(mean(race26, m) - mean(race22, m), 4))
    # party x race: per year, an additive logit S[p, r] = sigmoid(a[p] + b[r]) fitted so the electorate's party shares
    # and race shares both match national-05 (known-race voters only); then the same fixed-margin split over 15 cells.
    cells22, cells26, both22pr, both26pr = Counter(), Counter(), Counter(), Counter()
    for r in rows:
        if r['race'] not in RACES:continue
        n, t, k = int(r['people']), r['transition'], (r['party_at_vote'], r['race'])
        if t != 'DROPOFF':cells26[k] += n
        if t == 'BOTH':both26pr[k] += n
        if t == 'DROPOFF':cells22[k] += n
    # continuing voters' 2022 party by race is not tabulated; reassign each race's continuing voters across 2022 parties
    # in proportion to the statewide party-switch matrix (an approximation used only for this variant)
    sw = Counter()
    for r in csv.DictReader(open(tables / 'continuing-voters-party-2022-by-2026.csv')):sw[(r['party_2022'], r['party_2026'])] += int(r['people'])
    for (p26, g), n in list(both26pr.items()):
        col = sum(sw[(q, p26)] for q in PARTIES)
        for q in PARTIES:
            both22pr[(q, g)] += n * sw[(q, p26)] / col; cells22[(q, g)] += n * sw[(q, p26)] / col
    def fit(cells, year):
        import math
        a = {p:0.0 for p in PARTIES}; b = {g:0.0 for g in RACES}
        sig = lambda x:1 / (1 + math.exp(-x))
        tp = {p:share[p][year] / 100 for p in PARTIES}; tr = {g:race_share[g][year] / 100 for g in RACES}
        for _ in range(500):
            for p in PARTIES:
                lo, hi = -20.0, 20.0
                for _ in range(60):
                    mid = (lo + hi) / 2; w = sum(cells[(p, g)] for g in RACES)
                    if not w:break
                    v = sum(cells[(p, g)] * sig(mid + b[g]) for g in RACES) / w
                    lo, hi = (mid, hi) if v < tp[p] else (lo, mid)
                a[p] = (lo + hi) / 2
            for g in RACES:
                lo, hi = -20.0, 20.0
                for _ in range(60):
                    mid = (lo + hi) / 2; w = sum(cells[(p, g)] for p in PARTIES)
                    if not w:break
                    v = sum(cells[(p, g)] * sig(a[p] + mid) for p in PARTIES) / w
                    lo, hi = (mid, hi) if v < tr[g] else (lo, mid)
                b[g] = (lo + hi) / 2
        return {(p, g):100 * sig(a[p] + b[g]) for p in PARTIES for g in RACES}
    pr22, pr26 = fit(cells22, '2022'), fit(cells26, '2026')
    m = {k:(margin(pr22[k]) + margin(pr26[k])) / 2 for k in pr22}
    exits = mean(both22pr, m) - mean(cells22, m); enters = mean(cells26, m) - mean(both26pr, m); rereg = mean(both26pr, m) - mean(both22pr, m)
    result['party_race_variant'] = dict(dem_two_party_pct={f'{y}/{p}/{g}':round(d[(p, g)], 3) for y, d in (('2022', pr22), ('2026', pr26)) for p, g in d},
                                        dropoff_pp=round(exits, 4), entry_pp=round(enters, 4), who_voted_pp=round(exits + enters, 4),
                                        who_voted_share_pct=round(100 * (exits + enters) / OFFICIAL_SWING_PP, 2), reregistration_pp=round(rereg, 4),
                                        vote_choice_residual_pp=round(OFFICIAL_SWING_PP - exits - enters - rereg, 4))
    result['race_share_pct'] = {y:{g:round(100 * c[g] / sum(c.values()), 4) for g in RACES} for y, c in (('2022', race22), ('2026', race26))}
    result['national05_race_share_pct'] = {y:{g:race_share_pct for g, race_share_pct in
                                              ((r[3], float(r[7])) for r in csv.reader(open(national05 / 'group-turnout-and-vote.csv'))
                                               if r[0] == 'NC' and r[1] == y and r[2] == 'race')} for y in ('2022', '2026')}
    (out / 'decomposition.json').write_text(json.dumps(result, indent=1, sort_keys=True) + '\n')
    return result


if __name__ == '__main__':
    if sys.argv[1] == 'aggregate':aggregate(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'decompose':print(json.dumps(decompose(*sys.argv[2:5]), indent=1))
    else:raise SystemExit(__doc__)
