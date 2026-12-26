"""xGol 26 dic. Resumen vie 25 (Navidad; probabilidades fijadas antes en portadas_1224: SAS@NYK SAS 56%, OKC@MIN MIN 61%, GB@CHI CHI 56%,
Navidad NBA: BOS 71%, LAL 72%, DEN 65%). Ninguna se publicó en Instagram (propuestas, sin elección). Sin xgol-data (repo privado no accesible).
Resultados 25 dic: SAS 93-91 en NYK (ESPN 401909097; Wembanyama 41 pts y 13 reb; SAS 27-6, NYK 15-16); BOS 131-85 MIA (NBC Sports Boston, Yahoo,
IBTimes: Tatum 30; 11 seguidas); PHI 126-104 en LAL (Lakers Nation, Pump It Up, RespectMyRegion; Dončić fuera, contusión de cuádriceps; Embiid fuera);
OKC 114-107 en MIN (ESPN 401909100 título, Yahoo box, Bleacher Report; Edwards fuera: TeamRankings); DEN 116-108 en GSW (ESPN 401909101, ABC/AP: Jokić
22-14-14, Murray 27); NFL GB 19-21 CHI, BUF 24-20 en DEN, LA 13-20 en SEA (nflverse games.csv).
4 ideas (dom 27): NBA OKC@HOU (14:30 CDMX), NFL SF@KC (15:25 CDMX), NFL JAX@DAL (19:20 CDMX), Premier Crystal Palace–Arsenal (13:00 CDMX)."""
import numpy as np, os, io, contextlib, importlib.util
import pandas as pd
from scipy.stats import norm, binom, chi2, pearsonr, poisson
src = open('models/ideas_1224.py').read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index('# ---- Idea 1: SAS @ NYK')])
rng = np.random.default_rng(1226)
# ---------------- Resumen viernes 25 (probabilidad del lado favorecido; 1 = acierto)
G = [('Spurs 93-91 Knicks', .56, 1, 'NBA'), ('Celtics 131-85 Heat', .71, 1, 'NBA'), ('76ers 126-104 Lakers', .72, 0, 'NBA'),
     ('Thunder 114-107 Timberwolves', .61, 0, 'NBA'), ('Nuggets 116-108 Warriors', .65, 1, 'NBA'), ('Bears 21-19 Packers', .56, 1, 'NFL')]
p = np.array([g[1] for g in G]); h = np.array([g[2] for g in G]); d = np.array([1.])
for q in p: d = np.convolve(d, [1 - q, q])
print('vie', h.sum(), 'de', len(G), 'esp', p.sum().round(2), 'Brier', ((p - h) ** 2).mean().round(3), 'P(k)', d.round(3), 'P(≥4)', d[4:].sum().round(3))
for g_ in G: print('  ', g_[0], g_[1], 'Brier', round((g_[1] - g_[2]) ** 2, 3))
pn = p[:5]; hn = h[:5]; dn = np.array([1.])
for q in pn: dn = np.convolve(dn, [1 - q, q])
print('  NBA Navidad: favoritos', hn.sum(), 'de 5; esperados', pn.sum().round(2), 'P(3)', dn[3].round(3), 'P(5)', dn[5].round(3))
# LAL: fijamos 72% como mezcla (Dončić 50%). Sin Dončić el modelo decía 60%.
print('  LAL fijado 72% (Dončić 50%); sin Dončić 60% → Brier', round(.6 ** 2, 3), 'vs', round(.72 ** 2, 3))
W4 = np.r_[W3, pn]; H4 = np.r_[H3, hn]; assert len(W4) == 91
z = (H4.sum() - W4.sum()) / np.sqrt((W4 * (1 - W4)).sum()); chi = 0
print('acum NBA', H4.sum(), 'de', len(W4), 'esp', W4.sum().round(2), 'Brier', ((W4 - H4) ** 2).mean().round(3), 'z', round(z, 2), 'p', round(2 * norm.sf(abs(z)), 2))
for lo, hi in [(0, .5), (.5, .6), (.6, .7), (.7, 1)]:
    k = (W4 >= lo) & (W4 < hi); e = W4[k].sum(); o = H4[k].sum(); chi += (o - e) ** 2 / (W4[k] * (1 - W4[k])).sum()
    print(' ', lo, hi, 'n', k.sum(), 'dijimos', W4[k].mean().round(3), 'pasó', H4[k].mean().round(3), int(o))
print('  p calibración', round(chi2.sf(chi, 4), 2))
# ---------------- actualizar tabla NBA con 25 dic
R25 = [('SAS', 93, 'NYK', 91), ('MIA', 85, 'BOS', 131), ('PHI', 126, 'LAL', 104), ('OKC', 114, 'MIN', 107), ('DEN', 116, 'GSW', 108)]
for a, sa, hm, sh in R25:
    for t, m in [(hm, sh - sa), (a, sa - sh)]:
        n0 = T[t][0] + T[t][1]; T[t][2] = (n0 * T[t][2] + m) / (n0 + 1); T[t][0 if m > 0 else 1] += 1
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}; rkq = sorted(Q, key=Q.get, reverse=True)
for t in ['OKC', 'HOU', 'MIN', 'SAS', 'BOS']: print(' ', t, T[t][:2], 'dif', round(T[t][2], 2), 'nivel', round(Q[t], 2), 'rk', rkq.index(t) + 1)

# ---- Idea 1: OKC @ HOU (dom 27, 14:30 CDMX). OKC sin J. Williams, Holmgren, Wallace, Mitchell, Jaylin Williams, Sorber; HOU sin Jabari Smith Jr.
print('\nIdea 1 OKC @ HOU')
if T['HOU'][:2] != [22, 8]: print('  ajuste récord HOU', T['HOU'][:2], '→ 22-8 (SportBusy)'); T['HOU'][0], T['HOU'][1] = 22, 8
adjH = 7 - 1.5  # OKC −7 (igual que el 25); HOU sin Smith −1.5
pr, i, sc = game('HOU', 'OKC', adjH); print(f'  HOU {pr:.3f} 80% {i.round(3)} margen {sc.mean():.1f} | OKC {1 - pr:.3f}')
pr0, _, _ = game('HOU', 'OKC', 0); print(f'  sin bajas HOU {pr0:.3f}')
# Prueba: el 25, OKC con −7 ganó en MIN (le dábamos 39%). ¿Las bajas valen menos de lo que suponemos? Con 1 partido no se puede: P(ganar | 39%) = 0.39.
# Regresión a la media: OKC 17-14 con diferencia vs su nivel y vs su temporada pasada
for t in ['OKC', 'HOU']:
    w, l, dd_ = T[t]; print(' ', t, w, l, 'dif', round(dd_, 2), 'V por dif', round((41 + 2.7 * dd_) / 82 * (w + l), 1), 'nivel', round(Q[t], 2), 'W25', W25[t])
# OKC: de 68 victorias (W25) a 17-14: probabilidad de un arranque tan bajo si su nivel siguiera siendo el de 2025-26
pk = norm.cdf(((W25['OKC'] - 41) / 2.7) / SIG); print('  OKC p partido con nivel 2025-26', round(pk, 3), 'P(≤17 de 31)', binom.cdf(17, 31, pk).round(5))
# HOU en casa
print('  HOU nivel rk', rkq.index('HOU') + 1)

# ---------------- NFL
ND = os.environ['NFL_DIR']; src20 = open('models/ideas_1220.py').read(); a_ = src20.index('ga = pd.read_csv('); b_ = src20.index('# ---- Idea 1: DEN @ LV')
exec(src20[a_:b_])
print('\nNFL semanas en pbp', pb.week.max(), 'partidos', len(g))
# OOS de las 3 de Navidad (con datos de semanas ≤15)
pb_all, g_all = pb, g
pb = pb_all[pb_all.week <= 15]; g = g_all[g_all.week <= 15]
off = pb.groupby('posteam').epa.mean(); de = pb.groupby('defteam').epa.mean(); net = off - de
oos = []
for aw, hm, res in [('GB', 'CHI', 1), ('BUF', 'DEN', 0), ('LA', 'SEA', 1)]:
    m0 = 0.5 * (net[hm] - net[aw]) * 61.6 + 1.5; ph = norm.cdf(m0 / 13.5); fav = ph >= .5; hit = int(fav == bool(res)); oos.append((max(ph, 1 - ph), hit, (ph - res) ** 2))
    print(f'  OOS {aw}@{hm}: P(local) {ph:.3f} local ganó {res} acierto {hit}')
print('  NFL OOS acumulado', 125 + sum(o[1] for o in oos), 'de', 191 + 3, '| Brier acumulado ≈', round((0.224 * 191 + sum(o[2] for o in oos)) / 194, 3))
pb, g = pb_all, g_all
off = pb.groupby('posteam').epa.mean(); de = pb.groupby('defteam').epa.mean(); net = off - de

# ---- Idea 2: SF @ KC (dom 27, 15:25 CDMX). 49ers 13-1.
print('\n=== Idea 2 SF@KC')
pk_ = nfl('SF', 'KC')
for t in ['SF', 'KC']:
    m, f, c = margins(t); cl = (np.abs(m) <= 8) & (m != 0)
    print(' ', t, 'V', (m > 0).sum(), 'pyth', round(pyth(f.sum(), c.sum(), len(m)), 1), 'dif', m.sum(), 'cerrados', (m[cl] > 0).sum(), '-', (m[cl] < 0).sum())
# Regresión a la media: equipos 2010–2025 con ≥12 V en sus primeros 14 partidos. ¿Cómo les fue en el resto vs su pitagórica?
rows = []
for s in range(2010, 2026):
    gs = h0[h0.season == s]
    for t in set(gs.home_team):
        x = gs[(gs.home_team == t) | (gs.away_team == t)].sort_values('gameday')
        mm = np.where(x.home_team == t, x.home_score - x.away_score, x.away_score - x.home_score)
        ff = np.where(x.home_team == t, x.home_score, x.away_score); cc = np.where(x.home_team == t, x.away_score, x.home_score)
        a, b = mm[:14], mm[14:]
        if len(b) == 0: continue
        wa = (a > 0).sum() + .5 * (a == 0).sum(); py = pyth(ff[:14].sum(), cc[:14].sum(), 14)
        rows.append(dict(s=s, t=t, wa=wa, py=py, wb=((b > 0).sum() + .5 * (b == 0).sum()), nb=len(b)))
R = pd.DataFrame(rows); hi = R[R.wa >= 12]
print('  equipos ≥12 V en 14:', len(hi), '| V/14 antes', round(hi.wa.mean(), 2), 'pitag', round(hi.py.mean(), 2), '| después ganan', round(hi.wb.sum() / hi.nb.sum(), 3), 'de', hi.nb.sum())
print('  pitag/14 de esos', round(hi.py.mean() / 14, 3), '→ récord/14', round(hi.wa.mean() / 14, 3))
r1, p1 = pearsonr(R.wa / 14, R.wb / R.nb); r2, p2 = pearsonr(R.py / 14, R.wb / R.nb); print('  predice resto: récord r', round(r1, 3), 'pitag r', round(r2, 3), 'n', len(R))
# KC mercado (spread −2.5 SF según TeamRankings) — solo como probabilidad del mercado aprox
print('  mercado SF aprox', round(norm.cdf(2.5 / 13.5), 3))

# ---- Idea 3: JAX @ DAL (dom 27, 19:20 CDMX). Hitos: Javonte Williams 43 yd carrera, Pickens 40 yd recepción, Prescott 286 yd pase.
print('\n=== Idea 3 JAX@DAL')
pj = nfl('JAX', 'DAL')
for t in ['JAX', 'DAL']:
    m, f, c = margins(t); print(' ', t, 'V', (m > 0).sum(), 'pyth', round(pyth(f.sum(), c.sum(), len(m)), 1), 'dif', m.sum())
pp = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['game_id', 'week', 'season_type', 'posteam', 'defteam', 'rusher_player_name', 'receiver_player_name',
                                                                 'passer_player_name', 'rushing_yards', 'receiving_yards', 'passing_yards', 'complete_pass'])
pp = pp[pp.season_type == 'REG']
ry = pp[pp.posteam == 'DAL'].groupby(['game_id', 'rusher_player_name']).rushing_yards.sum().unstack().fillna(0)
cy = pp[pp.posteam == 'DAL'].groupby(['game_id', 'receiver_player_name']).receiving_yards.sum().unstack().fillna(0)
py_ = pp[pp.posteam == 'DAL'].groupby(['game_id', 'passer_player_name']).passing_yards.sum().unstack().fillna(0)
print('  candidatos', [c for c in ry.columns if 'Williams' in c], [c for c in cy.columns if 'Pickens' in c], [c for c in py_.columns if 'Prescott' in c])
jw = ry['J.Williams']; gp = cy['G.Pickens']; dp = py_['D.Prescott']
jw = jw[jw != 0] if (jw > 0).sum() > 0 else jw; dp = dp[dp > 0]
print('  J.Williams temporada', jw.sum(), 'partidos', len(jw), 'media', round(jw.mean(), 1), 'P(≥43)', round((jw >= 43).mean(), 3))
gp = gp[gp.index.isin(dp.index)]
print('  Pickens', gp.sum(), 'n', len(gp), 'media', round(gp.mean(), 1), 'P(≥40)', round((gp >= 40).mean(), 3))
print('  Prescott', dp.sum(), 'n', len(dp), 'media', round(dp.mean(), 1), 'P(≥286)', round((dp >= 286).mean(), 3))
# Defensa JAX por jugada vs liga (ajuste por rival): yardas permitidas por carrera / por pase
z = pp[pp.defteam == 'JAX']; zl = pp
print('  JAX permite carrera/p', round(z.rushing_yards.mean(), 2), 'liga', round(zl.rushing_yards.mean(), 2), '| pase/intento', round(z.passing_yards.fillna(0)[z.passer_player_name.notna()].mean(), 2), 'liga', round(zl.passing_yards.fillna(0)[zl.passer_player_name.notna()].mean(), 2))
fr = z.rushing_yards.mean() / zl.rushing_yards.mean(); fp = z.passing_yards.fillna(0)[z.passer_player_name.notna()].mean() / zl.passing_yards.fillna(0)[zl.passer_player_name.notna()].mean()
# Monte Carlo por remuestreo de partidos, escalado por defensa de JAX; correlación entre hitos conservada (mismo partido)
idx = dp.index.intersection(gp.index).intersection(jw.index)
J = jw.loc[idx].values * fr; P_ = gp.loc[idx].values * fp; D_ = dp.loc[idx].values * fp
S = rng.integers(0, len(idx), 200000)
a1, a2, a3 = J[S] >= 43, P_[S] >= 40, D_[S] >= 286
print('  n partidos comunes', len(idx), 'ajuste defensa carrera', round(fr, 3), 'pase', round(fp, 3))
print('  P(J≥43)', a1.mean().round(3), 'P(Pick≥40)', a2.mean().round(3), 'P(Dak≥286)', a3.mean().round(3), 'P(los 3)', (a1 & a2 & a3).mean().round(3), 'indep', round(a1.mean() * a2.mean() * a3.mean(), 3))
# incertidumbre por bootstrap de partidos
bs = []
for _ in range(2000):
    ii = rng.integers(0, len(idx), len(idx)); jj = rng.integers(0, len(idx), 4000); k_ = ii[jj]
    bs.append(((J[k_] >= 43) & (P_[k_] >= 40) & (D_[k_] >= 286)).mean())
print('  80% P(los 3)', np.percentile(bs, [10, 90]).round(3))

# ---------------- Premier (modelo Europa v0): Crystal Palace–Arsenal (tabla tras J16; ninguno jugó el 26)
spec = importlib.util.spec_from_file_location('e', 'models/europa_v0_1127.py')
with contextlib.redirect_stdout(io.StringIO()):
    e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
S_ = open('models/ideas_1225.py').read(); s0 = S_.index('S = """'); s1 = S_.index('M = e.mu(PL)'); exec(S_[s0:s1])
print('\n=== Idea 4 Crystal Palace–Arsenal'); e.report(PL, 'Crystal Palace', 'Arsenal')
lh, la, pw, pd__, pl_, x, y = e.match(PL, 'Crystal Palace', 'Arsenal')
print('  goles esp', round(lh, 2), round(la, 2), 'ARS portería a cero', (x == 0).mean().round(3), 'CRY anota', (x > 0).mean().round(3), '3+', (x + y >= 3).mean().round(3))
for t in ['Crystal Palace', 'Arsenal']: e.pts_vs_goals(PL, t)
M = e.mu(PL); lam = M / 2 * 16
print('  CRY 38 GC vs media liga', round(lam, 1), 'P(≥38)', round(poisson.sf(37, lam), 5), '| con 20 equipos', round(1 - (1 - poisson.sf(37, lam)) ** 20, 4))
print('  CRY 22 GF: rk', sorted([v[4] for v in PL.values()], reverse=True).index(22) + 1)
print('  ARS 14 GC: P(≤14 | media)', round(poisson.cdf(14, lam), 5))
# sensibilidad sin Mateta (−10% goles CRY, supuesto) y sin Saka (−8% goles ARS)
r_ = np.random.default_rng(4); x2 = r_.poisson(lh * .90, 400000); y2 = r_.poisson(la * .92, 400000)
print('  sens sin Mateta y sin Saka: L', (x2 > y2).mean().round(3), 'E', (x2 == y2).mean().round(3), 'V', (x2 < y2).mean().round(3))
