"""xGol 29 dic. Resumen lun 28 (NYG@DET; probabilidad fijada antes en portadas_1227: DET 63% (80%: 55–71), capturas esperadas 3 a 4; propuesta, no publicada).
Resultado: nflverse games.csv + pbp (DET 17-10; capturas de DET 2; St. Brown jugó, 104 yd). Sin xgol-data (repo privado no accesible).
4 ideas: NBA MIL@OKC (mar 29, 19:00 CDMX; ESPN preview 401910216, NBC/CBS: SGA fuera del reporte); NFL BAL@CIN (jue 31, 19:15 CDMX; bengals.com reporte 28 dic);
Premier Man Utd–Sunderland y Ipswich–Chelsea (mié 30; footballwebpages, Sports Mole, Khelnow, The False 9). Tabla PL tras el 27 dic: ideas_1228."""
import numpy as np, os, io, contextlib, importlib.util
import pandas as pd
from scipy.stats import norm, binom, poisson, chi2, ttest_ind
os.environ.setdefault('NFL_DIR', '/tmp/nfl'); ND = os.environ['NFL_DIR']
rng = np.random.default_rng(1229)
# ================= Resumen lunes 28
print('=== Resumen NYG@DET: DET 63% → DET 17-10 ✓; Brier', round((1 - .63) ** 2, 3))
# NFL OOS acumulado semanas 3–16 (incluye el lunes)
g = pd.read_csv(f'{ND}/games.csv'); g26 = g[(g.season == 2026) & g.home_score.notna() & (g.game_type == 'REG')]
pb = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['game_id', 'week', 'posteam', 'defteam', 'epa', 'play_type', 'season_type', 'sack', 'qb_dropback', 'passer_player_name', 'pass', 'rush', 'success'])
pbr = pb[pb.season_type == 'REG']; pb2 = pbr[pbr.play_type.isin(['pass', 'run']) & pbr.epa.notna()]
rows = []
for w in range(3, 17):
    pw = pb2[pb2.week < w]; n_ = pw.groupby('posteam').epa.mean() - pw.groupby('defteam').epa.mean()
    for _, r in g26[g26.week == w].iterrows():
        if r.home_score == r.away_score: continue
        ph = norm.cdf((0.5 * (n_[r.home_team] - n_[r.away_team]) * 61.6 + (1.5 if r.location == 'Home' else 0)) / 13.5)
        rows.append((ph, int(r.home_score > r.away_score)))
C = pd.DataFrame(rows, columns=['p', 'h']); C['f'] = np.maximum(C.p, 1 - C.p); C['hit'] = ((C.p >= .5) == (C.h == 1)).astype(int); chi = 0
for lo, hi in [(.5, .6), (.6, .7), (.7, 1)]:
    k = C[(C.f >= lo) & (C.f < hi)]; e = k.f.sum(); o = k.hit.sum(); chi += (o - e) ** 2 / (k.f * (1 - k.f)).sum()
    print('  tramo', lo, hi, 'n', len(k), 'dijimos', round(k.f.mean(), 3), 'pasó', round(k.hit.mean(), 3), int(o))
print('  NFL OOS', C.hit.sum(), 'de', len(C), 'esp', C.f.sum().round(1), 'Brier', round(((C.p - C.h) ** 2).mean(), 3), 'calibración p', round(chi2.sf(chi, 3), 2))
z = pbr[pbr.game_id == '2026_16_NYG_DET']; db = z[(z.posteam == 'NYG') & (z.qb_dropback == 1)]
print('  capturas DET', int(db.sack.sum()), 'en', len(db), 'intentos; esperábamos tasa 10.3% →', round(.103 * len(db), 1), '| P(≤2 | Poisson 3.7)', round(poisson.cdf(2, .103 * len(db)), 3))
for t in ['DET', 'NYG']:
    x = g26[(g26.home_team == t) | (g26.away_team == t)]; m = np.where(x.home_team == t, x.home_score - x.away_score, x.away_score - x.home_score)
    print(' ', t, f'{(m>0).sum()}-{(m<0).sum()}-{(m==0).sum()}')

# ================= Idea 1: NBA MIL @ OKC (mar 29, 19:00 CDMX)
print('\n=== Idea 1 MIL@OKC')
src = open('models/ideas_1226.py').read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index('# ---- Idea 1: OKC @ HOU')])
# 27 dic: OKC 119-102 en HOU (verificado en resumen_1228). MIL: una derrota 26–28 dic sin marcador verificado → se imputa su margen medio (supuesto, se dice).
for t, m in [('OKC', 17), ('MIL', T['MIL'][2])]:
    n0 = T[t][0] + T[t][1]; T[t][2] = (n0 * T[t][2] + m) / (n0 + 1); T[t][0 if m > 0 else 1] += 1
assert T['OKC'][:2] == [18, 14] and T['MIL'][:2] == [5, 28]
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}; rkq = sorted(Q, key=Q.get, reverse=True)
for t in ['MIL', 'OKC']: print(' ', t, T[t][:2], 'dif', round(T[t][2], 2), 'nivel', round(Q[t], 2), 'rk', rkq.index(t) + 1, 'W25', W25[t])
adj = -7 + 1.5   # OKC sin J. Williams, Holmgren, Wallace, Mitchell, Sorber, Jaylin Williams (−7, mismo supuesto del 27); MIL sin Turner (−1.5)
pr, i, sc = game('OKC', 'MIL', adj); print(f'  OKC {pr:.3f} 80% {i.round(3)} margen {sc.mean():.1f}')
pr0, _, _ = game('OKC', 'MIL', 0); print(f'  sin bajas OKC {pr0:.3f}')
# Regresión / suerte: victorias esperadas por diferencia
w, l, d_ = T['MIL']; ng = w + l; ew = (41 + 2.7 * d_) / 82 * ng; print('  MIL V por diferencia', round(ew, 1), 'real', w)
# Prueba: si MIL tuviera su nivel 2025-26 (32 V), ¿qué tan raro es 5-28?
pk = norm.cdf(((W25['MIL'] - 41) / 2.7) / SIG); print('  p partido nivel 2025-26', round(pk, 3), 'P(≤5 de 33)', f'{binom.cdf(5, 33, pk):.2e}')
# Racha 0-10 con su nivel actual (rival medio, mitad fuera): Monte Carlo
pg = norm.cdf(Q['MIL'] / SIG); print('  p partido nivel actual', round(pg, 3), 'P(0 de 10)', round((1 - pg) ** 10, 3))
# 1-15 fuera (ESPN): prueba binomial vs su p fuera (nivel − 2)
pa = norm.cdf((Q['MIL'] - 2) / SIG); print('  p fuera', round(pa, 3), 'P(≤1 de 16)', round(binom.cdf(1, 16, pa), 3))
# OKC: con bajas 4-? Ganó 3 seguidas; nivel actual vs 2025-26
print('  OKC p con nivel 2025-26', round(norm.cdf(((W25['OKC'] - 41) / 2.7) / SIG), 3), 'P(≤18 de 32)', round(binom.cdf(18, 32, norm.cdf(((W25['OKC'] - 41) / 2.7) / SIG)), 4))

# ================= Idea 2: NFL BAL @ CIN (jue 31, 19:15 CDMX)
src20 = open('models/ideas_1220.py').read(); a_ = src20.index('ga = pd.read_csv('); b_ = src20.index('# ---- Idea 1: DEN @ LV')
with contextlib.redirect_stdout(io.StringIO()):
    exec(src20[a_:b_])
print('\n=== Idea 2 BAL@CIN; semanas', pb.week.max())
p_cin = nfl('BAL', 'CIN')
# QB de BAL por partido
qb = pb[pb.posteam == 'BAL'].groupby(['week', 'passer_player_name']).size().unstack().fillna(0); print(qb.idxmax(axis=1).to_dict())
ep = pb[pb.posteam == 'BAL'].groupby('week').epa.mean(); st = qb.idxmax(axis=1)
a = ep[st == 'L.Jackson']; b = ep[st != 'L.Jackson']; t_, p_ = ttest_ind(a, b, equal_var=False)
pooled = np.sqrt((a.var() + b.var()) / 2); print('  BAL EPA/j con Jackson', round(a.mean(), 3), 'n', len(a), '| sin', round(b.mean(), 3), 'n', len(b), 't', round(t_, 2), 'p', round(p_, 3), 'd', round((a.mean() - b.mean()) / pooled, 2))
# variante: net solo con partidos sin Jackson para BAL
wk_nj = list(b.index); pbx = pb[~((pb.posteam == 'BAL') & ~pb.week.isin(wk_nj)) & ~((pb.defteam == 'BAL') & ~pb.week.isin(wk_nj))]
netx = pbx.groupby('posteam').epa.mean() - pbx.groupby('defteam').epa.mean()
m1 = 0.5 * (netx['CIN'] - netx['BAL']) * 61.6 + 1.5; print('  P(CIN) solo partidos sin Jackson', round(norm.cdf(m1 / 13.5), 3))
# CIN: récord vs pitagórica y cerrados; Burrow por partido
for t in ['CIN', 'BAL']:
    m, f, c = margins(t); cl = (np.abs(m) <= 8) & (m != 0); print(' ', t, f'{(m>0).sum()}-{(m<0).sum()}-{(m==0).sum()}', 'pyth', round(pyth(f.sum(), c.sum(), len(m)), 1), 'cerrados', (m[cl] > 0).sum(), '-', (m[cl] < 0).sum(), 'dif', m.sum())
m, f, c = margins('CIN'); cl = (np.abs(m) <= 8) & (m != 0); k = (m[cl] > 0).sum(); nn = cl.sum(); print('  CIN cerrados P(≥', k, 'de', nn, '| moneda)', round(binom.sf(k - 1, nn, .5), 3))
print('  CIN QB', pb[pb.posteam == 'CIN'].groupby(['week', 'passer_player_name']).size().unstack().fillna(0).idxmax(axis=1).to_dict())
# AFC North
for t in ['CIN', 'PIT', 'BAL', 'CLE']:
    m, _, _ = margins(t); print('  ', t, f'{(m>0).sum()}-{(m<0).sum()}-{(m==0).sum()}')
# primer duelo BAL–CIN 2026
x = g[((g.home_team == 'BAL') & (g.away_team == 'CIN')) | ((g.home_team == 'CIN') & (g.away_team == 'BAL'))]; print(x[['week', 'away_team', 'away_score', 'home_team', 'home_score']])

# ================= Premier (tabla tras el 27 dic, de ideas_1228)
src = open('models/ideas_1228.py').read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index('# Idea 1 Hull–Leeds')])
for h, a_ in [('Man Utd', 'Sunderland'), ('Ipswich', 'Chelsea')]:
    print(f'\n=== {h}–{a_}'); [info(t) for t in [h, a_]]; e.report(PL, h, a_)
    lh, la, *_ , x, y = e.match(PL, h, a_); print('  goles esp', round(lh, 2), round(la, 2), '3+', (x + y >= 3).mean().round(3), 'ambos anotan', ((x > 0) & (y > 0)).mean().round(3), 'local sin recibir', (y == 0).mean().round(3), 'visita sin recibir', (x == 0).mean().round(3))
    for t in [h, a_]: e.pts_vs_goals(PL, t)
# Man Utd: 14 pts con 23 GF (rk) — puntos vs goles ya arriba. Sunderland 4 sin perder: P(≥4 sin perder en 4 | sus goles)
v = PL['Sunderland']; r_ = np.random.default_rng(6); xs = r_.poisson(v[4] / 17, (400000, 4)); ys = r_.poisson(v[5] / 17, (400000, 4)); print('  SUN P(4 sin perder | sus goles)', ((xs >= ys).all(1)).mean().round(3))
# Chelsea: goles totales en sus partidos vs media liga (Poisson)
v = PL['Chelsea']; tot = v[4] + v[5]; lam = M * 17; print('  CHE goles en sus partidos', tot, 'media liga', round(lam, 1), 'P(≥)', round(poisson.sf(tot - 1, lam), 4), '| con 20 equipos', round(1 - (1 - poisson.sf(tot - 1, lam)) ** 20, 3))
v = PL['Ipswich']; print('  IPS GC', v[5], 'media', round(M / 2 * 17, 1), 'P(≥)', round(poisson.sf(v[5] - 1, M / 2 * 17), 4), '| con 20', round(1 - (1 - poisson.sf(v[5] - 1, M / 2 * 17)) ** 20, 3))
# sensibilidad Chelsea sin João Pedro (supuesto −10% de ataque)
lh, la, *_ , x, y = e.match(PL, 'Ipswich', 'Chelsea'); r_ = np.random.default_rng(4); x2 = r_.poisson(lh, 400000); y2 = r_.poisson(la * .90, 400000)
print('  sens CHE −10% ataque: IPS', (x2 > y2).mean().round(3), 'E', (x2 == y2).mean().round(3), 'CHE', (x2 < y2).mean().round(3))
