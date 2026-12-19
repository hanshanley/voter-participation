"""Charts for the national stay-home vs vote-choice model. Usage: python switching_national_charts.py <inputs> <results>.

Requires matplotlib; county boundaries are read with the vendored pyshp (MIT) from the pinned Census cartographic files.
"""

import csv
import io
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

sys.path.insert(0, str(Path(__file__).resolve().parent / 'vendor_pyshp'))
import shapefile  # pyshp 3.1.6, MIT licence in vendor_pyshp/

KANSAS_CITY = ('29095', '29047', '29165', '29037')
STATE_FIPS = ('01', '02', '04', '05', '06', '08', '09', '10', '11', '12', '13', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25',
              '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '44', '45', '46', '47', '48',
              '49', '50', '51', '53', '54', '55', '56')
CROSS_OFFICE = ('ND',)

BG, TEXT, MUTED, GRID, ACCENT, BLUE, MISSING = '#F7F5F0', '#1A1A1A', '#6B6B6B', '#D6D3CC', '#C85A3D', '#3D6F8C', '#B9B4AA'
NAMES = {'AL':'Alabama', 'AK':'Alaska', 'AZ':'Arizona', 'AR':'Arkansas', 'CA':'California', 'CO':'Colorado', 'CT':'Connecticut', 'DE':'Delaware',
         'DC':'D.C.', 'FL':'Florida', 'GA':'Georgia', 'HI':'Hawaii', 'ID':'Idaho', 'IL':'Illinois', 'IN':'Indiana', 'IA':'Iowa', 'KS':'Kansas',
         'KY':'Kentucky', 'LA':'Louisiana', 'ME':'Maine', 'MD':'Maryland', 'MA':'Massachusetts', 'MI':'Michigan', 'MN':'Minnesota',
         'MS':'Mississippi', 'MO':'Missouri', 'MT':'Montana', 'NE':'Nebraska', 'NV':'Nevada', 'NH':'New Hampshire', 'NJ':'New Jersey',
         'NM':'New Mexico', 'NY':'New York', 'NC':'North Carolina', 'ND':'North Dakota', 'OH':'Ohio', 'OK':'Oklahoma', 'OR':'Oregon',
         'PA':'Pennsylvania', 'RI':'Rhode Island', 'SC':'South Carolina', 'SD':'South Dakota', 'TN':'Tennessee', 'TX':'Texas', 'UT':'Utah',
         'VT':'Vermont', 'VA':'Virginia', 'WA':'Washington', 'WV':'West Virginia', 'WI':'Wisconsin', 'WY':'Wyoming'}


def style():
    plt.rcParams.update({'figure.facecolor':BG, 'axes.facecolor':BG, 'savefig.facecolor':BG, 'font.family':'serif',
                         'font.serif':['Georgia', 'DejaVu Serif'], 'text.color':TEXT, 'axes.labelcolor':TEXT, 'xtick.color':MUTED,
                         'ytick.color':TEXT, 'axes.edgecolor':GRID, 'svg.hashsalt':'voter-participation', 'svg.fonttype':'none'})


def save(fig, out, name):
    fig.savefig(out / f'{name}.png', dpi=200, metadata={'Software':None})
    fig.savefig(out / f'{name}.svg', metadata={'Date':None, 'Creator':None})
    plt.close(fig)


def read_csv(path):
    with open(path, newline='') as stream:return list(csv.DictReader(stream))


def state_chart(rows, out):
    rows = [r for r in rows if len(r['scope']) == 2]
    rows.sort(key=lambda r:float(r['modeled_change_pp']))
    fig = plt.figure(figsize=(12, 15)); ax = fig.add_axes([0.19, 0.08, 0.77, 0.845])
    y = np.arange(len(rows))
    comp = np.array([float(r['population_change_pp']) + float(r['differential_turnout_pp']) for r in rows])
    choice = np.array([float(r['vote_choice_pp']) for r in rows]); total = comp + choice
    lo = np.array([float(r['differential_turnout_5pct']) + float(r['population_change_pp']) for r in rows])
    hi = np.array([float(r['differential_turnout_95pct']) + float(r['population_change_pp']) for r in rows])
    ax.axvline(0, color=TEXT, linewidth=1)
    for i in y:ax.plot([min(comp[i], choice[i], 0), max(comp[i], choice[i], 0)], [i, i], color=GRID, linewidth=1, zorder=1)
    ax.hlines(y, lo, hi, color=BLUE, linewidth=4, alpha=0.35, zorder=2)
    ax.scatter(comp, y, s=55, color=BLUE, zorder=3, label='Who voted (turnout and population mix)')
    ax.scatter(choice, y, s=55, color=ACCENT, zorder=3, label='How groups voted (vote choice)')
    ax.scatter(total, y, s=40, marker='|', color=TEXT, linewidths=1.6, zorder=4, label='Total modeled swing')
    ax.set_yticks(y, [NAMES[r['scope']] + (' *' if r['scope'] in CROSS_OFFICE else '') for r in rows], fontsize=10.5)
    ax.tick_params(axis='y', length=0); ax.tick_params(axis='x', labelsize=12)
    ax.set_xlabel('Contribution to the change in Democratic two-party margin, 2022 to 2026 (points)', fontsize=13, color=MUTED)
    ax.grid(axis='x', color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    for side in ('top', 'right', 'left'):ax.spines[side].set_visible(False)
    ax.set_ylim(-0.8, len(rows) - 0.2)
    national = [r for r in read_csv(out / 'swing-decomposition-by-state.csv') if r['scope'] == 'All 50 states and DC'][0]
    share = float(national['composition_share_of_modeled_change_pct'])
    fig.text(0.02, 0.972, 'Who voted helped Democrats almost everywhere; vote choice set the size of the swing', fontsize=19, weight='bold')
    fig.text(0.02, 0.948, f'Across all 50 states and DC, who voted explains about {share:.0f}% of the modeled +{float(national["modeled_change_pp"]):.1f}-point swing '
             f'(bootstrap range {float(national["composition_share_5pct"]):.0f}-{float(national["composition_share_95pct"]):.0f}%).',
             fontsize=13, color=MUTED)
    ax.legend(loc='lower right', frameon=False, fontsize=12)
    fig.text(0.02, 0.018, 'Blue bars: 5-95% bootstrap range for the turnout contribution. Same office both years: governor (36 states), US Senate (KY, LA, NC), '
             'US House (DC and 10 states).\n* Different offices: North Dakota (2022 Senate, 2026 House; its 2022 House race had no Democrat). Groups: race x age x college degree.\n'
             'Source: NPR/AP and state county results; ACS 5-year and Census population estimates; CES and CPS 2022 anchors. Ecological estimates; individual switching is not observed.',
             fontsize=10.5, color=MUTED)
    save(fig, out, 'state-swing-composition-vs-choice')
    return [dict(state=r['scope'], composition_pp=round(c, 3), vote_choice_pp=round(v, 3), total_pp=round(t, 3)) for r, c, v, t in zip(rows, comp, choice, total)]


def albers(lon, lat, lon0=-96, lat0=23, p1=29.5, p2=45.5):
    lon, lat, lon0, lat0, p1, p2 = map(np.radians, (lon, lat, lon0, lat0, p1, p2))
    n = (np.sin(p1) + np.sin(p2)) / 2; c = np.cos(p1) ** 2 + 2 * n * np.sin(p1)
    rho = np.sqrt(c - 2 * n * np.sin(lat)) / n; rho0 = np.sqrt(c - 2 * n * np.sin(lat0)) / n
    return rho * np.sin(n * (lon - lon0)), rho0 - rho * np.cos(n * (lon - lon0))


def shapes(path, key):
    with zipfile.ZipFile(path) as archive:
        name = [n for n in archive.namelist() if n.endswith('.shp')][0][:-4]
        reader = shapefile.Reader(shp=io.BytesIO(archive.read(name + '.shp')), dbf=io.BytesIO(archive.read(name + '.dbf')))
        fields = [f[0] for f in reader.fields[1:]]; key = fields.index(key)
        out = {}
        for rec, shp in zip(reader.records(), reader.shapes()):
            parts = list(shp.parts) + [len(shp.points)]; polys = []
            for a, b in zip(parts[:-1], parts[1:]):
                pts = np.array(shp.points[a:b])
                if len(pts) < 3:continue
                polys.append(pts)
            out[rec[key]] = polys
    return out


def place(polys, state_fips):
    """Project; move Alaska and Hawaii into insets."""
    res = []
    for p in polys:
        lon, lat = p[:, 0], p[:, 1]
        if state_fips == '02':
            lon = np.where(lon > 0, lon - 360, lon); x, y = albers(lon, lat, lon0=-154, lat0=50, p1=55, p2=65); x, y = x * 0.35 - 0.33, y * 0.35 - 0.09
        elif state_fips == '15':
            x, y = albers(lon, lat, lon0=-157, lat0=13, p1=8, p2=18); x, y = x - 0.1, y - 0.165
        else:x, y = albers(lon, lat)
        res.append(np.column_stack([x, y]))
    return res


def county_map(raw, out):
    values = {}
    for r in read_csv(out / 'county-swing-decomposition.csv'):
        v = float(r['differential_turnout_pp']) + float(r['population_change_pp']); g = r['geo_id']
        if g.startswith('0400000US'):values[g[9:11]] = v
        elif g.endswith('KC'):values.update({f:v for f in KANSAS_CITY})
        else:values[g[9:]] = v
    keep = set(STATE_FIPS)
    counties = {k:v for k, v in shapes(Path(raw) / 'geo' / 'cb_2024_us_county_20m.zip', 'GEOID').items() if k[:2] in keep}
    states = {k:v for k, v in shapes(Path(raw) / 'geo' / 'cb_2024_us_state_20m.zip', 'GEOID').items() if k in keep}
    limit = float(np.ceil(np.percentile(np.abs(list(values.values())), 98)))
    cmap = LinearSegmentedColormap.from_list('div', [ACCENT, '#E9C9BC', BG, '#BFD0DB', BLUE]); norm = TwoSlopeNorm(vcenter=0, vmin=-limit, vmax=limit)
    fig = plt.figure(figsize=(12, 8.2)); ax = fig.add_axes([0.01, 0.1, 0.98, 0.8]); ax.set_axis_off(); ax.set_aspect('equal')
    polys, colors, shown = [], [], 0
    for geoid, parts in counties.items():
        val = values.get(geoid, values.get(geoid[:2]))
        shown += val is not None
        for p in place(parts, geoid[:2]):
            polys.append(p); colors.append(cmap(norm(np.clip(val, -limit, limit))) if val is not None else MISSING)
    ax.add_collection(PolyCollection(polys, facecolors=colors, edgecolors='none'))
    ax.add_collection(PolyCollection([p for k, v in states.items() for p in place(v, k)], facecolors='none', edgecolors='white', linewidths=0.6))
    ax.autoscale_view()
    fig.text(0.02, 0.95, 'Differences in who voted moved most counties toward Democrats', fontsize=19, weight='bold')
    fig.text(0.02, 0.915, 'Contribution of turnout and population mix to the change in Democratic two-party margin, 2022 to 2026, points', fontsize=13, color=MUTED)
    cax = fig.add_axes([0.62, 0.13, 0.3, 0.02]); bar = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cmap), cax=cax, orientation='horizontal')
    bar.outline.set_visible(False); bar.ax.tick_params(labelsize=11, length=0)
    bar.set_ticks([-limit, 0, limit], labels=[f'{-limit:.0f} toward R', '0', f'+{limit:.0f} toward D'])
    fig.text(0.02, 0.03, 'Grey: no comparable results (House districts without both parties). Alaska and Connecticut are modeled statewide. Colors capped at the '
             '98th percentile.\nSource: NPR/AP and state county results; ACS and Census population estimates; turnout by race x age x college degree anchored to CPS 2022.',
             fontsize=10.5, color=MUTED)
    save(fig, out, 'county-turnout-contribution-map')
    return shown



def party_chart(out):
    """Composition contribution (points of margin) with and without the party layer, for states with voters by party."""
    path = out / 'party-adjusted-decomposition.csv'
    if not path.exists():return []
    party = [r for r in read_csv(path) if len(r['scope']) == 2]; base = {r['scope']:r for r in read_csv(out / 'swing-decomposition-by-state.csv')}
    rows = []
    for r in party:
        b = base[r['scope']]
        rows.append(dict(state=r['scope'], swing=float(r['modeled_change_pp']),
                         without=float(b['population_change_pp']) + float(b['differential_turnout_pp']),
                         with_party=float(r['population_registration_pp']) + float(r['differential_turnout_pp']),
                         lo=float(r['composition_5pct']), hi=float(r['composition_95pct'])))
    rows.sort(key=lambda r:r['with_party'] - r['without'])
    fig = plt.figure(figsize=(12, 6.2)); ax = fig.add_axes([0.2, 0.2, 0.74, 0.55]); y = np.arange(len(rows))
    for i, r in enumerate(rows):
        ax.plot([r['without'], r['with_party']], [i, i], color=GRID, linewidth=2, zorder=1)
        ax.hlines(i, r['lo'], r['hi'], color=BLUE, linewidth=5, alpha=0.3, zorder=2)
        ax.annotate(f"swing +{r['swing']:.0f}", (max(r['without'], r['with_party'], r['hi']) + 0.4, i), va='center', fontsize=11, color=MUTED)
    ax.scatter([r['without'] for r in rows], y, s=70, color=MUTED, zorder=3, label='Race x age x degree only')
    ax.scatter([r['with_party'] for r in rows], y, s=70, color=BLUE, zorder=3, label='Adding registered party')
    ax.axvline(0, color=TEXT, linewidth=1); ax.set_yticks(y, [NAMES[r['state']] for r in rows], fontsize=13); ax.tick_params(axis='y', length=0)
    ax.tick_params(axis='x', labelsize=12); ax.grid(axis='x', color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    for side in ('top', 'right', 'left'):ax.spines[side].set_visible(False)
    ax.set_xlabel('Contribution of who voted to the change in Democratic two-party margin (points)', fontsize=13, color=MUTED)
    handles, labels = ax.get_legend_handles_labels()
    fig.legend(handles, labels, loc='upper left', bbox_to_anchor=(0.015, 0.85), ncol=2, frameon=False, fontsize=12)
    ax.set_xlim(min(0, min(r['without'] for r in rows)) - 1, max(max(r['hi'], r['with_party']) for r in rows) + 4)
    fig.text(0.02, 0.93, 'Counting registered party changes how much turnout mattered, in both directions', fontsize=19, weight='bold')
    fig.text(0.02, 0.88, 'States that publish county counts of who voted by registered party in 2022 and 2026', fontsize=13, color=MUTED)
    fig.text(0.02, 0.03, 'Blue bars: 5-95% bootstrap range with party. Who voted includes population and registration change. Source: official county turnout by party '
             '(NC, LA, MD, CO);\nNPR/AP county results; ACS; CES 2022 validated voters by official registration. Ecological estimates.', fontsize=10.5, color=MUTED)
    save(fig, out, 'party-adjusted-turnout-contribution')
    return rows

if __name__ == '__main__':
    raw, out = Path(sys.argv[1]), Path(sys.argv[2]); style()
    plotted = state_chart(read_csv(out / 'swing-decomposition-by-state.csv'), out)
    shown = county_map(raw, out)
    party_rows = party_chart(out)
    (out / 'chart-data-state-swing.json').write_text(json.dumps(dict(states=plotted, counties_colored=shown, party=party_rows), indent=1) + '\n')
