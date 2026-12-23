"""xGol 23 dic. Resumen mar 22 (probabilidades fijadas antes: portadas_1221 DET@OKC, OKC 59%; portadas_1222 DAL@GSW, GSW 59%) + 4 ideas (23–25 dic).
Sin xgol-data (repo privado no accesible en esta corrida). Resultados 22 dic: DET 127-117 en OKC (fantasyteamadvice, play-by-play final);
DAL 128-118 en GSW (NBA.com game page + SportBusy). Curry y Green no jugaron (box de NBA.com; Covers: Curry fuera, codo, 21 dic).
Calendario 23 dic: legz.com.au (15 partidos). Bajas: Covers (estado al 21 dic). NFL: nflverse games.csv + pbp 2026 (semanas 1–15)."""
import numpy as np, re, os
import pandas as pd
from scipy.stats import norm, binom, chi2
src = open('models/ideas_1222.py').read()
exec(src[:src.index('# ---- Idea 1: DAL @ GSW')])
rng = np.random.default_rng(1223)
# ---------------- Resumen martes 22
G = [('Pistons 127-117 Thunder', .59, 0), ('Mavericks 128-118 Warriors', .59, 0)]
p = np.array([g[1] for g in G]); h = np.array([g[2] for g in G]); d = np.array([1.])
for q in p: d = np.convolve(d, [1 - q, q])
print('\nmar', h.sum(), 'de 2 esp', p.sum().round(2), 'Brier', ((p - h) ** 2).mean().round(3), 'P(k)', d.round(3))
W2 = np.r_[W, .59, .59]; H2 = np.r_[H, 0, 0]; assert len(W2) == 79 and H2.sum() == 46
z = (H2.sum() - W2.sum()) / np.sqrt((W2 * (1 - W2)).sum()); chi = 0
print('acum NBA', H2.sum(), 'de', len(W2), 'esp', W2.sum().round(2), 'Brier', ((W2 - H2) ** 2).mean().round(3), 'z', round(z, 2), 'p', round(2 * norm.sf(abs(z)), 2))
for lo, hi in [(0, .5), (.5, .6), (.6, .7), (.7, 1)]:
    k = (W2 >= lo) & (W2 < hi); e = W2[k].sum(); o = H2[k].sum(); chi += (o - e) ** 2 / (W2[k] * (1 - W2[k])).sum()
    print(' ', lo, hi, 'n', k.sum(), 'dijimos', W2[k].mean().round(3), 'pasó', H2[k].mean().round(3), int(o))
print('  p calibración', round(chi2.sf(chi, 4), 2))
# ¿qué habría dicho el modelo con Curry y Green fuera (no lo teníamos)? Curry −5, Green −1.5 adicionales
for lab, adj in [('fijado (DAL −5, GSW −3.5)', 1.5), ('+ Curry y Green fuera', 1.5 - 6.5)]:
    pr, i, sc = game('GSW', 'DAL', adj); print(f'  GSW {lab}: {pr:.3f}')
# racha de 0 de 2 con 59% cada uno
print('  P(0 de 2)', round(.41 ** 2, 3), '1 en', round(1 / .41 ** 2, 1))
# ---------------- actualizar tabla con 22 dic (verificados)
R22 = [('DET', 127, 'OKC', 117), ('DAL', 128, 'GSW', 118)]
for a, sa, hm, sh in R22:
    for t, m in [(hm, sh - sa), (a, sa - sh)]:
        n0 = T[t][0] + T[t][1]; T[t][2] = (n0 * T[t][2] + m) / (n0 + 1); T[t][0 if m > 0 else 1] += 1
T['MIL'][1] += 1  # derrota en SAS el 21 (marcador sin verificar): récord 5-26 (legz, 22 dic); diferencia hasta 20 dic
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}
for t in ['DET', 'OKC', 'DAL', 'GSW', 'ATL', 'NOP', 'SAC', 'LAC', 'MIN', 'MIL']: print(' ', t, T[t][:2], round(T[t][2], 2), 'nivel', round(Q[t], 2))

# ---- Idea 1: Noche de back-to-back (mié 23). DET@ATL 18:00, OKC@NOP 19:00, DAL@SAC 21:00, GSW@LAC 21:30 CDMX.
B2B = -2.1   # lab NBA 2025-26: segundo juego seguido −2.1 al margen (p = 0.011)
print('\nIdea 1 back-to-back')
L = [('ATL', 'DET', 'DET sin Cunningham (−4) ni Duren (−2); ATL sin Wiggins, McCollum, J. Johnson (+4)', -(-6) * -1 + 0),
     ]
sets = [('ATL', 'DET', -( -4 - 2) - 4, 'DET sin Cunningham −4, Duren −2; ATL sin Wiggins, McCollum, J. Johnson −4'),
        ('NOP', 'OKC', -(-2.5 - 2 - 1.5) - 1, 'OKC sin Holmgren −2.5, Caruso −2, J. Williams −1.5; NOP sin Mathurin −1'),
        ('SAC', 'DAL', -(-5) - 0, 'DAL sin Irving, Lively, Washington −5'),
        ('LAC', 'GSW', -(-5 - 1.5 - 3.5 - 1) - 1.5, 'GSW sin Curry −5, Green −1.5, Butler+Porzingis −3.5, Horford −1; LAC sin Beal −1.5')]
res = {}
for hm, aw, adj, lab in sets:
    pr0, i0, sc0 = game(hm, aw, adj); pr1, i1, sc1 = game(hm, aw, adj - B2B)
    res[aw] = (1 - pr1, 1 - pr0, sc1)
    print(f'  {aw} @ {hm}: P({aw}) descansado {1 - pr0:.3f} | con back-to-back {1 - pr1:.3f} 80% {(1 - i1[::-1]).round(3)} margen {-sc1.mean():.1f} | {lab}')
pv = np.array([res[t][0] for t in res]); pv0 = np.array([res[t][1] for t in res])
dd = np.array([1.])
for q in pv: dd = np.convolve(dd, [1 - q, q])
print('  victorias esperadas de los 4 en back-to-back', pv.sum().round(2), '(sin cansancio', pv0.sum().round(2), ') P(k)', dd.round(3))
print('  P(los 4 ganan)', dd[4].round(3), 'P(ninguno)', dd[0].round(3), 'P(≥3)', dd[3:].sum().round(3))
# Monte Carlo con correlación por error de nivel: ya incluido por juego; independencia entre juegos
sim = np.vstack([(res[t][2] < 0) for t in res]).sum(0); print('  MC: media', sim.mean().round(2), 'P(4)', (sim == 4).mean().round(3), 'P(0)', (sim == 0).mean().round(3))
# Prueba: ¿cansancio pesa más que las bajas? (puntos de margen)
print('  bajas DET 6 pts vs cansancio 2.1 → razón', round(6 / 2.1, 1))

# ---- Idea 2: MIN @ MIL (mié 23, 19:00 CDMX). Bucks 5-26. Monte Carlo del resto.
print('\nIdea 2 Bucks')
for t in ['MIL', 'SAC', 'LAC', 'WAS', 'NOP']:
    w, l, dd_ = T[t]; pw = (41 + 2.7 * dd_) / 82; print(' ', t, w, l, 'dif', round(dd_, 2), 'V por dif', round(pw * (w + l), 1), 'nivel', round(Q[t], 2))
sims = {}
for t in T:
    o = Q[t] + rng.normal(0, se(t), 100000); sims[t] = T[t][0] + rng.binomial(82 - n(t), norm.cdf(o / SIG))
M = np.vstack([sims[t] for t in T]); teams = np.array(list(T))
mil = sims['MIL']; print('  MIL final 10/50/90', np.percentile(mil, [10, 50, 90]), 'P(≤9)', (mil <= 9).mean().round(3), 'P(≤12)', (mil <= 12).mean().round(3), 'P(≤15)', (mil <= 15).mean().round(3))
print('  MIL ritmo actual', round(5 / 31 * 82, 1), 'P(próximos 51: ≥ 13 V)', ((mil - 5) >= 13).mean().round(3))
worst = teams[M.argmin(0)]; print('  peor récord', pd.Series(worst).value_counts(normalize=True).head(5).round(3).to_dict())
sac = sims['SAC']; print('  SAC final 10/50/90', np.percentile(sac, [10, 50, 90]), 'P(≤9)', (sac <= 9).mean().round(3))
# regresión a la media: ¿su diferencia (−10.6) es peor que su récord? V por diferencia vs reales
w, l, dd_ = T['MIL']; pw = (41 + 2.7 * dd_) / 82; print('  MIL V por dif', round(pw * 31, 1), 'P(≤5 de 31 | dif)', binom.cdf(5, 31, pw).round(3))
for lab, adj in [('sin bajas', 0), ('MIN sin Edwards −5; MIL sin LeVert, Jaquez, Turner −3', -(-5) - 3)]:
    pr, i, sc = game('MIL', 'MIN', adj); print(f'  {lab}: MIL {pr:.3f} 80% {i.round(3)} margen {sc.mean():.1f}')

# ---------------- NFL
ND = os.environ['NFL_DIR']; src20 = open('models/ideas_1220.py').read(); a_ = src20.index('ga = pd.read_csv('); b_ = src20.index('# ---- Idea 1: DEN @ LV'); exec(src20[a_:b_])
print('\nNFL semanas', g.week.max())
# ---- Idea 3: LA @ SEA (vie 25, 19:15 CDMX). SEA 5 de 6.
pse = nfl('LA', 'SEA')
for t in ['LA', 'SEA']:
    m, f, c = margins(t); print(' ', t, 'últimos 6', (m[-6:] > 0).sum(), 'márgenes', m.astype(int).tolist())
    x = g[(g.home_team == t) | (g.away_team == t)].sort_values('week'); 
# 2010–2025: equipos que llegan habiendo ganado 5+ de sus últimos 6 (semana ≥ 9): ¿ganan más de lo que dice el mercado?
rows = []
for s in range(2010, 2026):
    gs = h0[h0.season == s].sort_values(['week'])
    for t in set(gs.home_team):
        x = gs[(gs.home_team == t) | (gs.away_team == t)].sort_values('week')
        hm_ = (x.home_team == t).values; mg = np.where(hm_, x.home_score - x.away_score, x.away_score - x.home_score)
        sp = np.where(hm_, x.spread_line, -x.spread_line)
        for i in range(6, len(x)):
            if np.isnan(sp[i]): continue
            rows.append(dict(w6=(mg[i - 6:i] > 0).sum(), win=(mg[i] > 0) + .5 * (mg[i] == 0), pm=norm.cdf(sp[i] / 13.5), cover=mg[i] - sp[i]))
S = pd.DataFrame(rows); hot = S[S.w6 >= 5]; cold = S[S.w6 <= 1]
def tt(x): e = x.std() / np.sqrt(len(x)); return f'n {len(x)} media {x.mean():.3f} ee {e:.3f} p {2 * norm.sf(abs(x.mean() / e)):.3f}'
print('  racha 5+ de 6: gana', hot.win.mean().round(3), 'esperado', hot.pm.mean().round(3), '| gana − esperado', tt(hot.win - hot.pm), '| margen − esperado', tt(hot.cover))
print('  racha ≤1 de 6: gana', cold.win.mean().round(3), 'esperado', cold.pm.mean().round(3), '| ', tt(cold.win - cold.pm))
# Prob. compuesta: playoffs Rams (ESPN 25%; con victoria ~50%, con derrota <1%, SI) → P(LA)·0.5
pla = 1 - pse; print('  P(LA)', round(pla, 3), '→ playoffs ≈', round(pla * .5 + (1 - pla) * .01, 3), '(ESPN 25%)')

# ---- Idea 4: BUF @ DEN (vie 25, 15:30 CDMX). Altitud.
pde = nfl('BUF', 'DEN')
hh = h0.copy(); hh['hm'] = hh.home_score - hh.away_score; hh['res'] = hh.hm + hh.spread_line * 0  # spread_line = margen esperado local
hh['vs'] = hh.hm - hh.spread_line
den = hh[hh.home_team == 'DEN']; oth = hh[hh.home_team != 'DEN']
d_ = den.hm.mean() - oth.hm.mean(); e = np.sqrt(den.hm.var() / len(den) + oth.hm.var() / len(oth))
print('  DEN local margen', den.hm.mean().round(2), 'n', len(den), '| liga', oth.hm.mean().round(2), 'dif', round(d_, 2), 'p', round(2 * norm.sf(abs(d_ / e)), 3))
# ajustado por calidad: vs lo esperado antes del juego (local), DEN en casa vs DEN fuera
dena = hh[hh.away_team == 'DEN']
hv = den.hm.mean() + dena.hm.mean()  # ventaja casa DEN ≈ (margen casa − margen fuera)/2
print('  DEN margen casa', den.hm.mean().round(2), 'fuera (del rival)', dena.hm.mean().round(2), '→ localía DEN ≈', round((den.hm.mean() + dena.hm.mean()) / 2, 2))
loc = {}
for t in set(hh.home_team):
    a = hh[hh.home_team == t].hm; b = hh[hh.away_team == t].hm; loc[t] = ((a.mean() + b.mean()) / 2, np.sqrt(a.var() / len(a) + b.var() / len(b)) / 2)
L_ = pd.DataFrame(loc, index=['ha', 'se']).T.sort_values('ha', ascending=False); print(L_.head(6).round(2).to_dict('index')); print('  liga', L_.ha.mean().round(2), 'DEN rank', list(L_.index).index('DEN') + 1)
dz = (L_.loc['DEN', 'ha'] - L_.ha.mean()) / L_.loc['DEN', 'se']; print('  DEN vs media z', round(dz, 2), 'p', round(2 * norm.sf(abs(dz)), 3), '| BH 32 equipos: p×32/rank1', round(min(1, 2 * norm.sf(abs(dz)) * 32), 3))
print('  vs mercado (DEN local, margen − esperado)', tt(den.vs.dropna()))
# visitantes del este (zona horaria) en DEN
for t in ['BUF', 'DEN']:
    m, f, c = margins(t); print(' ', t, f'{(m > 0).sum()}-{(m < 0).sum()}', 'últimos 4', m[-4:].astype(int).tolist())
