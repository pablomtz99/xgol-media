"""xGol 28 dic. Resumen domingo 27: probabilidades fijadas ANTES (portadas_1226 y portadas_1227; propuestas, no publicadas en Instagram).
NFL: nflverse games.csv (todos los marcadores del 27) + pbp; hitos de Dallas: pbp + Dallas Sports Journal / Cowboys Wire (Williams 999, Prescott 4,001, Pickens 1,053).
NBA: OKC 119-102 en HOU (ESPN recap 401910195, Squawka, Archysport; OKC sin 9 jugadores incl. Gilgeous-Alexander, Sporting News/Yahoo).
Premier: Crystal Palace 1-1 Arsenal (theScore 98431, ESPN, NBC, South London News: Havertz 71', Disasi 80')."""
import numpy as np, os, io, contextlib
import pandas as pd
from scipy.stats import norm, chi2
NFLG = [('TB@ATL', .551, 1), ('CLE@BAL', .528, 1), ('LAC@MIA', .536, 0), ('ARI@NO', .618, 1), ('NE@NYJ', .516, 1), ('CAR@PIT', .503, 1),
        ('TEN@LV', .546, 1), ('SF@KC (SF)', .506, 0), ('JAX@DAL (JAX)', .620, 1)]
p = np.array([x[1] for x in NFLG]); h = np.array([x[2] for x in NFLG])
ALL_p = np.r_[p, .756, .599]; ALL_h = np.r_[h, 0, 0]
d = np.array([1.])
for q in ALL_p: d = np.convolve(d, [1 - q, q])
print('Con favorito', ALL_h.sum(), 'de', len(ALL_p), 'esperados', ALL_p.sum().round(2), 'P(≥7)', d[7:].sum().round(3), '80%', np.searchsorted(np.cumsum(d), .1), np.searchsorted(np.cumsum(d), .9))
print('NFL', h.sum(), 'de 9 esperados', p.sum().round(2), 'Brier NFL', ((p - h) ** 2).mean().round(3))
for x in NFLG: print('  ', x, 'error', round((x[1] - x[2]) ** 2, 3))
d7 = np.array([1.]); 
for q in p[:7]: d7 = np.convolve(d7, [1 - q, q])
print('Domingo compuesta: favoritos', h[:7].sum(), 'de 7, esperados', p[:7].sum().round(2), 'P(≥6)', d7[6:].sum().round(3), '≈ 1 en', round(1 / d7[6:].sum(), 1))
print('NBA HOU .756 → error', round(.756 ** 2, 3))
def b3(pv, r): o = np.zeros(3); o[r] = 1; return ((np.array(pv) - o) ** 2).sum()
print('Premier CRY–ARS 3 vías (.186,.215,.599) empate → Brier', round(b3([.186, .215, .599], 1), 3), 'parejo', round(b3([1/3]*3, 1), 3))
# hitos Dallas
H3 = [('Williams ≥43', .643, 0, 42), ('Pickens ≥40', .714, 1, 93), ('Prescott ≥286', .355, 1, 287)]
print('Hitos', H3, 'acertados con favorito (>50%): Williams ✗ Pickens ✓; Prescott (36%) sí llegó; los 3 (21%) no')
# NFL OOS acumulado
ND = '/tmp/nfl'; g = pd.read_csv(f'{ND}/games.csv'); g = g[(g.season == 2026) & g.home_score.notna() & (g.game_type == 'REG')]
pb = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['week', 'posteam', 'defteam', 'epa', 'play_type', 'season_type'])
pb = pb[pb.play_type.isin(['pass', 'run']) & pb.epa.notna() & (pb.season_type == 'REG')]
rows = []
for w in range(3, 17):
    pbw = pb[pb.week < w]; n_ = pbw.groupby('posteam').epa.mean() - pbw.groupby('defteam').epa.mean()
    for _, r in g[g.week == w].iterrows():
        if r.home_score == r.away_score: continue
        ph = norm.cdf((0.5 * (n_[r.home_team] - n_[r.away_team]) * 61.6 + (1.5 if r.location == 'Home' else 0)) / 13.5)
        rows.append((ph, int(r.home_score > r.away_score)))
C = pd.DataFrame(rows, columns=['p', 'h']); C['f'] = np.maximum(C.p, 1 - C.p); C['hit'] = ((C.p >= .5) == (C.h == 1)).astype(int)
chi = 0
for lo, hi in [(.5, .6), (.6, .7), (.7, 1)]:
    k = C[(C.f >= lo) & (C.f < hi)]; e = k.f.sum(); o = k.hit.sum(); chi += (o - e) ** 2 / (k.f * (1 - k.f)).sum()
    print('  tramo', lo, hi, 'n', len(k), 'dijimos', round(k.f.mean(), 3), 'pasó', round(k.hit.mean(), 3), int(o))
print('NFL OOS', C.hit.sum(), 'de', len(C), 'Brier', round(((C.p - C.h) ** 2).mean(), 3), 'calibración chi2', round(chi, 2), 'p', round(chi2.sf(chi, 3), 2))
# NBA acumulado: 91 hasta Navidad (ideas_1226) + HOU .756 ✗
src = open('models/ideas_1226.py').read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index('# ---------------- actualizar tabla NBA')])
W5 = np.r_[W4, .756]; H5 = np.r_[H4, 0]; chi = 0
for lo, hi in [(0, .5), (.5, .6), (.6, .7), (.7, 1)]:
    k = (W5 >= lo) & (W5 < hi); chi += (H5[k].sum() - W5[k].sum()) ** 2 / (W5[k] * (1 - W5[k])).sum()
print('NBA acumulado', H5.sum(), 'de', len(W5), 'esp', W5.sum().round(1), 'Brier', ((W5 - H5) ** 2).mean().round(3), 'calibración p', round(chi2.sf(chi, 4), 2))
