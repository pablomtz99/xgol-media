"""xGol 24 dic. Resumen mié 23 (probabilidades fijadas antes: portadas_1222 DEN@LAL (LAL 63%) y SAS@BKN (SAS 72%); portadas_1223 noche de
back-to-back DET@ATL (DET 42%), OKC@NOP (OKC 52%), DAL@SAC (DAL 51%), GSW@LAC (GSW 27%) y MIN@MIL (MIL 25%)) + 4 ideas de Navidad (25 dic).
Sin xgol-data (repo privado no accesible en esta corrida). Resultados 23 dic verificados: ESPN recaps (401910172 ATL 129-102 DET; 401910182 OKC 108-98
en NOP; 401910185 DAL 117-111 en SAC; 401910186 box LAC 114-109 GSW; 401910181 MIN 104-96 en MIL; 401910178 UTA 127-114 en NYK; 401910177 CHI 143-110
en MIA; 401910179 HOU 124-97 en PHI), ESPN game 401910184 + NerdSports (DEN 132-110 en LAL), ESPN 401910176 + NerdSports (SAS 94-90 en BKN),
ESPN 401910173 (CHA 129-114 en ORL). Récords tras el 23: ESPN standings en recaps. BOS 22-8 (10 seguidas; marcador vs POR sin verificar).
Bajas de Navidad: Hoops Nightly (23 dic), Rotowire (23 dic), Yahoo/ClutchPoints (Dončić, 24 dic). NFL: nflverse games.csv + pbp 2026 (semanas 1–15);
GB@CHI contexto: SI (21 dic), Bleacher Nation y Yahoo/AOL (23 dic)."""
import numpy as np, re, os
import pandas as pd
from scipy.stats import norm, binom, chi2
src = open('models/ideas_1223.py').read()
exec(src[:src.index('# ---- Idea 1: Noche de back-to-back')])
rng = np.random.default_rng(1224)
# ---------------- Resumen miércoles 23 (probabilidad del lado que el modelo favorecía)
G = [('Hawks 129-102 Pistons', .58, 1), ('Thunder 108-98 Pelicans', .52, 1), ('Mavericks 117-111 Kings', .51, 1),
     ('Clippers 114-109 Warriors', .73, 1), ('Timberwolves 104-96 Bucks', .75, 1), ('Nuggets 132-110 Lakers', .63, 0),
     ('Spurs 94-90 Nets', .72, 1)]
p = np.array([g[1] for g in G]); h = np.array([g[2] for g in G]); d = np.array([1.])
for q in p: d = np.convolve(d, [1 - q, q])
print('\nmié', h.sum(), 'de', len(G), 'esp', p.sum().round(2), 'Brier', ((p - h) ** 2).mean().round(3), 'P(k)', d.round(3), 'P(≥6)', d[6:].sum().round(3))
for g_ in G: print('  ', g_, 'Brier', round((g_[1] - g_[2]) ** 2, 3))
W3 = np.r_[W2, p]; H3 = np.r_[H2, h]; assert len(W3) == 86 and H3.sum() == 52
z = (H3.sum() - W3.sum()) / np.sqrt((W3 * (1 - W3)).sum()); chi = 0
print('acum NBA', H3.sum(), 'de', len(W3), 'esp', W3.sum().round(2), 'Brier', ((W3 - H3) ** 2).mean().round(3), 'z', round(z, 2), 'p', round(2 * norm.sf(abs(z)), 2))
for lo, hi in [(0, .5), (.5, .6), (.6, .7), (.7, 1)]:
    k = (W3 >= lo) & (W3 < hi); e = W3[k].sum(); o = H3[k].sum(); chi += (o - e) ** 2 / (W3[k] * (1 - W3[k])).sum()
    print(' ', lo, hi, 'n', k.sum(), 'dijimos', W3[k].mean().round(3), 'pasó', H3[k].mean().round(3), int(o))
print('  p calibración', round(chi2.sf(chi, 4), 2))
# back-to-back: los 4 equipos en 2.ª noche ganaron 2 (OKC, DAL); esperábamos 1.71
print('  back-to-back: ganaron 2 de 4; esperado 1.71; P(2) = 0.369')
# GSW: supusimos Curry y Green fuera (−6.5) y jugaron. Qué habría dicho el modelo con ellos (bajas: Butler+Porzingis −3.5, Horford −1; LAC sin Beal −1.5)
for lab, adj in [('fijado (sin Curry ni Green)', -(-5 - 1.5 - 3.5 - 1) - 1.5 + 2.1), ('con Curry y Green', -(-3.5 - 1) - 1.5 + 2.1)]:
    pr, i, sc = game('LAC', 'GSW', adj); print(f'  LAC {lab}: {pr:.3f}')
# ---------------- actualizar tabla con 23 dic (verificados)
R23 = [('DET', 102, 'ATL', 129), ('OKC', 108, 'NOP', 98), ('DAL', 117, 'SAC', 111), ('GSW', 109, 'LAC', 114), ('MIN', 104, 'MIL', 96),
       ('DEN', 132, 'LAL', 110), ('SAS', 94, 'BKN', 90), ('UTA', 127, 'NYK', 114), ('CHI', 143, 'MIA', 110), ('HOU', 124, 'PHI', 97), ('CHA', 129, 'ORL', 114)]
for a, sa, hm, sh in R23:
    for t, m in [(hm, sh - sa), (a, sa - sh)]:
        n0 = T[t][0] + T[t][1]; T[t][2] = (n0 * T[t][2] + m) / (n0 + 1); T[t][0 if m > 0 else 1] += 1
print('récords tabla', {t: T[t][:2] for t in ['SAS', 'NYK', 'MIA', 'BOS', 'PHI', 'LAL', 'OKC', 'MIN', 'DEN', 'GSW']})
# récords reales (ESPN 23–24 dic): SAS 26-6, NYK 15-15, MIA 20-10, BOS 22-8, PHI 19-11, LAL 23-7, OKC 16-14, MIN 21-10, DEN 16-12, GSW 15-15
REAL = dict(SAS=(26, 6), NYK=(15, 15), MIA=(20, 10), BOS=(22, 8), PHI=(19, 11), LAL=(23, 7), OKC=(16, 14), MIN=(21, 10), DEN=(16, 12), GSW=(15, 15))
for t, r in REAL.items():
    if tuple(T[t][:2]) != r: print('  ajuste récord (partidos sin marcador verificado; diferencia sin cambio)', t, T[t][:2], '→', r); T[t][0], T[t][1] = r
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}; rkq = sorted(Q, key=Q.get, reverse=True)
for t in REAL: print(' ', t, T[t][:2], 'dif', round(T[t][2], 2), 'nivel', round(Q[t], 2), 'rk', rkq.index(t) + 1)

# ---- Idea 1: SAS @ NYK (vie 25, 11:00 CDMX). Revancha de la Final. Spurs 26-6 (14-2 fuera); Knicks 15-15, 3 de sus últimos 12.
print('\nIdea 1 SAS @ NYK')
# bajas: SAS sin Fox (−2.5) ni K. Johnson (−1); NYK sin McBride, Shamet, Clarkson (−2) ; Brunson jugó el 23 (29 pts)
adj1 = -(-2.5 - 1) - 2
pr, i, sc = game('NYK', 'SAS', adj1); print(f'  NYK {pr:.3f} 80% {i.round(3)} margen {sc.mean():.1f} | SAS {1 - pr:.3f}')
pr0, i0, _ = game('NYK', 'SAS', 0); print(f'  sin bajas NYK {pr0:.3f}')
# Prueba 1: Knicks 3 de 12 recientes (ESPN/Heavy: perdieron 8 de 11 antes del 23 + derrota) con su nivel. ¿Es caída real o ruido?
pk = norm.cdf(Q['NYK'] / SIG); print('  NYK p partido promedio', round(pk, 3), 'P(≤3 de 12)', binom.cdf(3, 12, pk).round(4))
# con 30 equipos y ventanas: ¿cuántos equipos tendrían una racha así en algún tramo de 12? Monte Carlo sobre la temporada de 30 partidos
sims = rng.random((100000, 30)) < pk; cs = np.cumsum(np.c_[np.zeros(100000), sims], 1); w12 = cs[:, 12:] - cs[:, :-12]
pw = (w12.min(1) <= 3).mean(); print('  P(algún tramo de 12 con ≤3 V en 30 partidos | nivel)', pw.round(3))
# Prueba 2: SAS 14-2 fuera vs su nivel
ps = norm.cdf((Q['SAS'] - HA) / SIG); print('  SAS p fuera', round(ps, 3), 'P(≥14 de 16)', binom.sf(13, 16, ps).round(3))
# diferencia por partido, regresión a la media: NYK diferencia +2.4 (Hoops Nightly) vs récord .500
w, l, dd_ = T['NYK']; print('  NYK V por dif', round((41 + 2.7 * dd_) / 82 * 30, 1), 'reales', w, '| dif', round(dd_, 2))
w, l, dd_ = T['SAS']; print('  SAS V por dif', round((41 + 2.7 * dd_) / 82 * 32, 1), 'reales', w, '| dif', round(dd_, 2))

# ---- Idea 2: OKC @ MIN (vie 25, 19:00 CDMX). Ambos mermados.
print('\nIdea 2 OKC @ MIN')
# OKC sin Holmgren −2.5, J. Williams −1.5, Wallace −1, Mitchell −1, Caruso −1 (duda) ; MIN sin Edwards −5, DiVincenzo −1.5
adj2 = -(-2.5 - 1.5 - 1 - 1 - 1) + (-5 - 1.5)
pr, i, sc = game('MIN', 'OKC', adj2); print(f'  MIN {pr:.3f} 80% {i.round(3)} margen {sc.mean():.1f}')
for lab, a_ in [('sin bajas', 0), ('solo bajas OKC', 7), ('solo bajas MIN', -6.5)]:
    pr_, i_, _ = game('MIN', 'OKC', a_); print(f'  {lab}: MIN {pr_:.3f}')
# Bajas en puntos: OKC pierde 7 de nivel, MIN 6.5. Tensión: récord OKC 16-14 con diferencia vs nivel
for t in ['OKC', 'MIN']: w, l, dd_ = T[t]; print(' ', t, w, l, 'dif', round(dd_, 2), 'V por dif', round((41 + 2.7 * dd_) / 82 * (w + l), 1), 'nivel', round(Q[t], 2))
# Calendario (Hoops Nightly): dificultad OKC 89 vs MIN 38. Ajuste por rival no disponible sin xgol-data: se reporta sin usar.
# MIN fuera 11-3 vs casa 10-7: ¿brecha real? Fisher exacto
from scipy.stats import fisher_exact
print('  MIN casa 10-7 vs fuera 11-3 Fisher p', round(fisher_exact([[10, 7], [11, 3]])[1], 3))

# ---- Idea 4: Navidad NBA, 5 partidos. Probabilidad compuesta.
print('\nIdea 4 Navidad (5 partidos)')
# MIA@BOS: sin bajas listadas. PHI@LAL: PHI sin Embiid (−3); Dončić duda 50% (−5 si no juega); LeBron (PHI) duda 50% (−1.5).
# DEN@GSW: GSW sin Butler ni Porzingis (−3.5); Curry jugó el 23 (32 pts, codo); Horford −1.
mc = lambda pr, v: np.where(rng.random(N) < pr, v, 0)
X = [('NYK', 'SAS', adj1, None), ('BOS', 'MIA', 0, None), ('LAL', 'PHI', 3, mc(.5, -5) + mc(.5, 1.5)), ('MIN', 'OKC', adj2, None), ('GSW', 'DEN', -3.5 - 1, None)]
fav = []; sims = []
for hm, aw, a_, s_ in X:
    pr_, i_, sc_ = game(hm, aw, a_, s_); f = hm if pr_ >= .5 else aw; pf = max(pr_, 1 - pr_)
    fav.append((f, pf)); sims.append((sc_ > 0) if f == hm else (sc_ < 0))
    print(f'  {aw}@{hm}: {hm} {pr_:.3f} 80% {i_.round(3)} margen {sc_.mean():.1f} → fav {f} {pf:.3f}')
pv = np.array([x[1] for x in fav]); dd = np.array([1.])
for q in pv: dd = np.convolve(dd, [1 - q, q])
print('  favoritos esperados', pv.sum().round(2), 'P(k)', dd.round(3), 'P(5)', dd[5].round(3), '1 en', round(1 / dd[5], 1), 'P(≥1 sorpresa)', round(1 - dd[5], 3))
S_ = np.vstack(sims).sum(0); print('  MC', S_.mean().round(2), 'P(5)', (S_ == 5).mean().round(3))
# Dončić: con y sin
for lab, a_ in [('Dončić juega, LeBron juega', 3 - 1.5), ('Dončić fuera, LeBron juega', 3 - 5 - 1.5), ('Dončić juega, LeBron fuera', 3), ('ambos fuera', 3 - 5)]:
    pr_, i_, _ = game('LAL', 'PHI', a_); print(f'  LAL {lab}: {pr_:.3f}')
for t in ['BOS', 'MIA', 'LAL', 'PHI', 'DEN', 'GSW']: w, l, dd_ = T[t]; print(' ', t, w, l, 'dif', round(dd_, 2), 'V por dif', round((41 + 2.7 * dd_) / 82 * (w + l), 1), 'nivel', round(Q[t], 2))
# Celtics 10 seguidas: P(10 seguidas en algún tramo de 30 | su nivel)
pb_ = norm.cdf(Q['BOS'] / SIG); sm = rng.random((100000, 30)) < pb_
run = np.zeros(100000); cur = np.zeros(100000)
for j in range(30): cur = np.where(sm[:, j], cur + 1, 0); run = np.maximum(run, cur)
print('  BOS p', round(pb_, 3), 'P(racha ≥10 en 30)', (run >= 10).mean().round(3))

# ---------------- NFL
ND = os.environ['NFL_DIR']; src20 = open('models/ideas_1220.py').read(); a_ = src20.index('ga = pd.read_csv('); b_ = src20.index('# ---- Idea 1: DEN @ LV'); exec(src20[a_:b_])
print('\nNFL semanas', g.week.max())
# ---- Idea 3: GB @ CHI (vie 25, 12:00 CDMX).
pch = nfl('GB', 'CHI')
for t in ['GB', 'CHI']:
    m, f, c = margins(t); print(' ', t, 'márgenes', m.astype(int).tolist())
# Prueba: récord en partidos de una anotación persiste? (lab: DEN 7-0 → regresión). Aquí CHI. 2010–2025: equipos con ≥ 75% en cerrados (≥6) en semanas 1–15, ¿qué % ganan después?
rows = []
for s in range(2010, 2026):
    gs = h0[h0.season == s]
    a = gs[gs.week <= 15]; b = gs[gs.week > 15]
    for t in set(gs.home_team):
        ma, _, _ = margins(t, a); mb, _, _ = margins(t, b)
        cl = (np.abs(ma) <= 8) & (ma != 0); clb = (np.abs(mb) <= 8) & (mb != 0)
        if cl.sum() >= 6: rows.append(dict(cw=(ma[cl] > 0).mean(), nb=clb.sum(), wb=(mb[clb] > 0).sum()))
R_ = pd.DataFrame(rows); hi = R_[R_.cw >= .75]
print('  cerrados ≥75% (n equipos', len(hi), ') después: ganan', hi.wb.sum(), 'de', hi.nb.sum(), '=', round(hi.wb.sum() / hi.nb.sum(), 3))
lo_ = R_[R_.cw <= .25]; print('  cerrados ≤25% (n', len(lo_), ') después', round(lo_.wb.sum() / lo_.nb.sum(), 3))
x_ = hi.wb.sum(); n_ = hi.nb.sum(); zz = (x_ / n_ - .5) / np.sqrt(.25 / n_); print('  vs 50%: z', round(zz, 2), 'p', round(2 * norm.sf(abs(zz)), 3))
# Probabilidad compuesta playoffs GB (Next Gen Stats vía Yahoo: 36% con victoria, 6% con derrota)
pgb = 1 - pch; print('  P(GB)', round(pgb, 3), '→ playoffs', round(pgb * .36 + (1 - pgb) * .06, 3), '(NGS 18%)')
print('  mercado CHI (spread 3.5)', round(norm.cdf(3.5 / 13.5), 3))
