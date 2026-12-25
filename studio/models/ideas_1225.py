"""xGol 25 dic. Resumen jue 24 (probabilidad fijada antes: portadas_1222 idea 4, NFL HOU@PHI: PHI 33% (80%: 26–40), total 43 (80%: 26–60)).
Resultado: HOU 17-13 PHI (nflverse games.csv + pbp semana 16; theScore event 140801: Stroud 16/28 114 2 TD; McKee 14/26 119 0 TD 0 INT;
TD decisivo Stroud→M. Harrison a 0:46). Récords tras el 24: HOU 6-9, PHI 4-11 (theScore). Sin xgol-data (repo privado no accesible en esta corrida).
4 ideas 26 dic: NFL CIN@IND (sáb 15:30 CDMX), NFL WAS@MIN (sáb 19:00 CDMX), Premier Newcastle–Man City (sáb 14:00 CDMX), Fulham–Brighton (sáb 9:00 CDMX).
Contexto: fox19 (Burrow limitado, 'expected to play', 22–23 dic), Bleacher Report (Chase Brown, tobillo, en duda), ESPN 401873145 (CIN 9-5, IND 4-10),
vikings.com reporte final 24 dic (MIN: fuera Van Noy, Oliver; WAS: fuera Burks, Q. Martin, Omenihu; Daniels sin designación), A to Z Sports (MIN clasifica con victoria),
footballwebpages (tabla PL tras J16, act. 21 dic), RotoWire/The Analyst/Sportsmole (NEW sin Wissa, suspendido; Livramento fuera; Burn y Botman tocados;
MCI sin Kovačić), Squawka/FootballDream (FUL sin Robinson y Charles, suspendidos; BHA sin Dunk, Ferguson, Mitoma, Yalcouyé)."""
import numpy as np, os, sys, io, contextlib, importlib.util
import pandas as pd
from scipy.stats import norm, poisson, pearsonr
rng = np.random.default_rng(1225)
ND = os.environ['NFL_DIR']; src20 = open('models/ideas_1220.py').read(); a_ = src20.index('ga = pd.read_csv('); b_ = src20.index('# ---- Idea 1: DEN @ LV')
exec(src20[a_:b_])
# ---------------- Resumen jueves 24: HOU@PHI
G = [('Texans 17-13 Eagles', .67, 1)]
p = np.array([.67]); h = np.array([1])
print('jue 1 de 1, Brier', ((p - h) ** 2).mean().round(3), '(moneda 0.25)')
print('  total real 30 vs 43 (80% 26–60): dentro; z', round((30 - 43) / 10.3, 2))
x = pb[pb.game_id.str.contains('2026_16_HOU_PHI')]
for t in ['HOU', 'PHI']:
    xx = x[x.posteam == t]; print(' ', t, 'EPA/jugada', round(xx.epa.mean(), 3), 'pase', round(xx[xx['pass'] == 1].epa.mean(), 3), 'n', len(xx))
pp = pb[(pb.posteam == 'PHI') & (pb['pass'] == 1)]; print('  McKee temporada EPA/pase', pp[pp.passer_player_name == 'T.McKee'].epa.agg(['mean', 'count']).round(3).to_dict())
print('  liga EPA/pase', round(pb[pb['pass'] == 1].epa.mean(), 3))
# hipótesis del post: 3.er QB → −4.3 pts vs esperado. PHI anotó 13. Esperado PHI (fijado): ver ideas_1222 (eP) — recomputar con semanas ≤15
g15 = g[g.week <= 15]; mu_ = (g15.home_score + g15.away_score).mean() / 2
def sh(v, k=4): return (v.sum() + k * mu_) / (len(v) + k)
_, fH, cH = margins('HOU', g15); _, fP, cP = margins('PHI', g15); eH = (sh(fH) + sh(cP)) / 2; eP = (sh(fP) + sh(cH)) / 2
print('  esperado HOU', round(eH, 1), 'PHI', round(eP, 1), '| PHI con −1.5', round(eP - 1.5, 1), 'real 13')

# ---------------- Idea 1: CIN @ IND
print('\n=== Idea 1 CIN@IND')
pi = nfl('CIN', 'IND')
for t in ['CIN', 'IND']:
    m, f, c = margins(t); print(' ', t, 'márgenes', m.astype(int).tolist(), 'pyth', round(pyth(f.sum(), c.sum(), len(m)), 1), 'V', (m > 0).sum())
# Regresión a la media: equipos 2010–2025 que tras semana 15 ganaron ≥1.5 más que su pitagórico. ¿Cómo les fue después (sem 16+)?
rows = []
for s in range(2010, 2026):
    gs = h0[h0.season == s]; A = gs[gs.week <= 15]; B = gs[gs.week > 15]
    for t in set(gs.home_team):
        ma, fa, ca = margins(t, A); mb, fb, cb = margins(t, B)
        if len(ma) < 10 or len(mb) == 0: continue
        wa = (ma > 0).sum() + .5 * (ma == 0).sum(); py = pyth(fa.sum(), ca.sum(), len(ma))
        rows.append(dict(s=s, t=t, luck=wa - py, wpa=wa / len(ma), pyp=py / len(ma), wb=((mb > 0).sum() + .5 * (mb == 0).sum()), nb=len(mb)))
R = pd.DataFrame(rows); hi = R[R.luck >= 1.5]
print('  n equipos +1.5 sobre pitagórico', len(hi), '| % antes', round(hi.wpa.mean(), 3), 'pitag', round(hi.pyp.mean(), 3), '| después', round(hi.wb.sum() / hi.nb.sum(), 3), 'n partidos', hi.nb.sum())
r_, pv_ = pearsonr(R.luck, R.wb / R.nb - R.pyp); print('  corr(suerte, después − pitag) r', round(r_, 3), 'p', round(pv_, 3), 'n', len(R))
r2, pv2 = pearsonr(R.wpa, R.wb / R.nb); r3, pv3 = pearsonr(R.pyp, R.wb / R.nb); print('  predice después: récord r', round(r2, 3), '| pitagórico r', round(r3, 3))
lo = R[R.luck <= -1.5]; print('  −1.5 bajo pitag: después', round(lo.wb.sum() / lo.nb.sum(), 3), 'n', len(lo))

# ---------------- Idea 2: WAS @ MIN. Margen de pérdidas +11
print('\n=== Idea 2 WAS@MIN')
pm = nfl('WAS', 'MIN')
pf_ = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['game_id', 'week', 'posteam', 'defteam', 'interception', 'fumble_lost', 'season_type'])
pf_ = pf_[pf_.season_type == 'REG'].dropna(subset=['posteam']); pf_['to'] = pf_.interception.fillna(0) + pf_.fumble_lost.fillna(0)
def tom(w0, w1):
    z = pf_[pf_.week.between(w0, w1)]; give = z.groupby('posteam').to.sum(); take = z.groupby('defteam').to.sum(); return (take - give).fillna(0)
T_all = tom(1, 16); T1 = tom(1, 8); T2 = tom(9, 16)
print('  margen pérdidas temporada WAS', T_all['WAS'], 'MIN', T_all['MIN'], 'rk WAS', int((T_all > T_all['WAS']).sum() + 1))
print('  WAS 1–8', T1['WAS'], '9–16', T2['WAS'], '| MIN', T1['MIN'], T2['MIN'])
r_, pv_ = pearsonr(T1, T2); print('  persistencia margen pérdidas sem 1–8 → 9–16: r', round(r_, 3), 'p', round(pv_, 3), 'n 32')
def epa_net(w0, w1):
    z = pb[pb.week.between(w0, w1)]; return z.groupby('posteam').epa.mean() - z.groupby('defteam').epa.mean()
E1 = epa_net(1, 8); E2 = epa_net(9, 16); r_e, pv_e = pearsonr(E1, E2); print('  persistencia EPA neta: r', round(r_e, 3), 'p', round(pv_e, 4))
# ¿cuánto vale el margen de pérdidas en puntos? ~4 pts por pérdida (regla común) → no. Usar regresión: margen de puntos vs margen pérdidas 2026
gm = []
for t in T_all.index:
    m, f, c = margins(t); gm.append((t, m.sum(), T_all[t], net.get(t, np.nan)))
GM = pd.DataFrame(gm, columns=['t', 'pd', 'to', 'net']).dropna(); bb = np.polyfit(GM.to, GM.pd, 1); print('  pts por pérdida (2026, entre equipos)', round(bb[0], 2))
m, f, c = margins('WAS'); print('  WAS dif puntos', m.sum(), '→ sin pérdidas a media 0:', round(m.sum() - bb[0] * T_all['WAS'], 1))
# MIN clasificar: P(MIN gana) y P(clasifica) no calculado (sin simulación de liga)
print('  WAS V-D-E', (m > 0).sum(), (m < 0).sum(), (m == 0).sum(), 'pyth', round(pyth(f.sum(), c.sum(), len(m)), 1))
m, f, c = margins('MIN'); print('  MIN', (m > 0).sum(), (m < 0).sum(), 'pyth', round(pyth(f.sum(), c.sum(), len(m)), 1), 'PC/p', round(c.mean(), 1))

# ---------------- Premier (modelo Europa v0)
spec = importlib.util.spec_from_file_location('e', 'models/europa_v0_1127.py')
with contextlib.redirect_stdout(io.StringIO()):
    e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
S = """Arsenal 16 11 4 1 28 14 37;Man City 16 9 4 3 32 21 31;Brighton 16 9 3 4 32 11 30;Liverpool 16 8 5 3 23 16 29;Leeds 16 7 6 3 22 12 27;Brentford 16 6 7 3 29 17 25;
Aston Villa 16 6 7 3 29 23 25;Newcastle 16 7 4 5 25 21 25;Hull 16 6 6 4 22 16 24;Chelsea 16 7 2 7 30 29 23;Bournemouth 16 6 5 5 22 22 23;Tottenham 16 5 5 6 17 17 20;
Nottingham Forest 16 4 6 6 17 21 18;Everton 16 4 6 6 18 23 18;Coventry 16 5 1 10 17 34 16;Sunderland 16 3 5 8 14 25 14;Fulham 16 2 7 7 15 23 13;Crystal Palace 16 3 3 10 22 38 12;
Ipswich 16 3 3 10 18 35 12;Man Utd 16 2 5 9 21 35 11"""
PL = {}
for r in S.replace('\n', '').split(';'):
    *nm, P, W, D, L, F, A, Pt = r.split(); PL[' '.join(nm)] = tuple(int(v) for v in (P, W, D, L, F, A, Pt))
assert all(v[1] * 3 + v[2] == v[6] and sum(v[1:4]) == v[0] for v in PL.values()) and sum(v[4] for v in PL.values()) == sum(v[5] for v in PL.values())
M = e.mu(PL); print('\nPL goles/partido', round(M, 3))
print('\n=== Idea 3 Newcastle–Man City'); e.report(PL, 'Newcastle', 'Man City')
lh, la, pw, pd__, pl_, x, y = e.match(PL, 'Newcastle', 'Man City'); print('  ambos anotan', ((x > 0) & (y > 0)).mean().round(3), '3+', (x + y >= 3).mean().round(3))
for t in ['Newcastle', 'Man City']: e.pts_vs_goals(PL, t)
# sensibilidad Wissa (−8% goles NEW) y Kovačić (sin ajuste)
r_ = np.random.default_rng(4); x2 = r_.poisson(lh * .92, 400000); y2 = r_.poisson(la, 400000); print('  sens NEW −8% goles: L', (x2 > y2).mean().round(3), 'E', (x2 == y2).mean().round(3), 'V', (x2 < y2).mean().round(3))
# Newcastle: 3 GC en sus últimos 5 (The Analyst) vs su promedio 21/16: P(≤3 en 5)
lam = 21 / 16 * 5; print('  NEW ≤3 GC en 5 | su media', round(lam, 2), 'P', poisson.cdf(3, lam).round(3), '| media liga', round(M / 2 * 5, 2), 'P', poisson.cdf(3, M / 2 * 5).round(3))
print('  Opta: MCI 40.9 E 25.6 NEW 33.5 (The Analyst)')
print('\n=== Idea 4 Fulham–Brighton'); e.report(PL, 'Fulham', 'Brighton')
lh, la, pw, pd__, pl_, x, y = e.match(PL, 'Fulham', 'Brighton'); print('  BHA portería a cero', (x == 0).mean().round(3), 'FUL no anota', (x == 0).mean().round(3), 'menos de 3', (x + y < 3).mean().round(3))
lam = M / 2 * 16; print('  BHA 11 GC en 16 vs media liga', round(lam, 1), 'P(≤11)', poisson.cdf(11, lam).round(5))
e.pts_vs_goals(PL, 'Brighton'); e.pts_vs_goals(PL, 'Fulham')
# ¿Brighton defensa real o suerte? sin xGA disponible; prueba de persistencia no posible → regresión: K=8 encoge su DG 21/16 → (21)/(24)
print('  BHA fuerza (DG/(PJ+8))', round(21 / 24, 3), 'vs bruta', round(21 / 16, 3))
# Fulham 9 sin ganar: P(0 V en 9 | su nivel ~ goles) 
v = PL['Fulham']; r_ = np.random.default_rng(6); xa = r_.poisson(v[4] / 16, (400000, 9)); ya = r_.poisson(v[5] / 16, (400000, 9)); print('  FUL P(0 V en 9 | sus goles)', ((xa > ya).sum(1) == 0).mean().round(3))

# ---- extras
print('\n=== extras')
rows = []
for s in range(2010, 2026):
    gs = h0[h0.season == s]; A = gs[gs.week <= 15]; B = gs[gs.week > 15]
    for t in set(gs.home_team):
        ma, _, _ = margins(t, A); mb, _, _ = margins(t, B)
        cl = (np.abs(ma) <= 8) & (ma != 0); clb = (np.abs(mb) <= 8) & (mb != 0)
        if cl.sum() >= 6: rows.append(dict(cw=(ma[cl] > 0).mean(), nb=clb.sum(), wb=(mb[clb] > 0).sum()))
C = pd.DataFrame(rows); lo_ = C[C.cw <= .25]; x_ = lo_.wb.sum(); n_ = lo_.nb.sum(); zz = (x_ / n_ - .5) / np.sqrt(.25 / n_)
print('  cerrados ≤25% (n equipos', len(lo_), ') después', x_, 'de', n_, round(x_ / n_, 3), 'p vs 50%', round(2 * norm.sf(abs(zz)), 3))
m, f, c = margins('IND'); cl = (np.abs(m) <= 8) & (m != 0); print('  IND cerrados', (m[cl] > 0).sum(), '-', (m[cl] < 0).sum())
m, f, c = margins('CIN'); cl = (np.abs(m) <= 8) & (m != 0); print('  CIN cerrados', (m[cl] > 0).sum(), '-', (m[cl] < 0).sum())
v = PL['Brighton']; r_ = np.random.default_rng(5); xa = r_.poisson(v[4] / 16, (400000, 16)); ya = r_.poisson(v[5] / 16, (400000, 16)); pts = (3 * (xa > ya) + (xa == ya)).sum(1)
print('  BHA P(pts ≤ 30 | sus goles)', (pts <= 30).mean().round(3), 'media', pts.mean().round(1))
print('  P(algún equipo de 20 con ≤11 GC | media liga)', round(1 - (1 - poisson.cdf(11, M / 2 * 16)) ** 20, 3))
print('  BHA pts por DG vs ARS: ARS', PL['Arsenal'][6], 'BHA', v[6])
