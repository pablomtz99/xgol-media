"""xGol 13 dic. Resumen sáb 12 dic + 4 ideas (13–14 dic). Sin xgol-data (repo privado no accesible en esta corrida).
Resumen: 8 probabilidades fijadas el 11 dic (portadas_1211, nba_copa_sab_1211.py). Resultados: ESPN recaps (401910090/91/93/96/97), ABC/AP (ORL–PHI),
VAVEL (NYK–MIA, MIN–PHX, DEN–UTA). Barça 6-0 en Málaga (LaLiga.com, Flashscore): no cuenta (la portada 1212 no fijó probabilidad del partido).
Ideas: NFL PIT@JAX (lun), NBA BOS fin de semana (BKN dom + WAS lun), NBA PHI@ORL revancha (lun), Liga MX final vuelta (dom)."""
import numpy as np, io, contextlib
from scipy.stats import norm, binom, binomtest
rng = np.random.default_rng(1213)
# ---------- Resumen
G = [('MEM', 'MIL', .796, 1, '136-103'), ('CHA', 'WAS', .523, 1, '96-90'), ('PHI', 'ORL', .666, 0, '100-118'), ('CLE', 'GSW', .686, 0, '106-116'),
     ('NYK', 'MIA', .569, 0, '98-104'), ('MIN', 'PHX', .531, 1, '131-119'), ('DEN', 'UTA', .642, 1, '137-123'), ('POR', 'ATL', .585, 0, '114-121')]
p = np.array([g[2] for g in G]); h = np.array([g[3] for g in G])
print('noche', h.sum(), 'de 8; esperado', p.sum().round(2), 'Brier', ((p - h) ** 2).mean().round(3), 'esperado', (p * (1 - p)).mean().round(3))
d = np.array([1.])
for q in p: d = np.convolve(d, [1 - q, q])
print('P(≤4)', d[:5].sum().round(3), 'P(=4)', d[4].round(3))
W = np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741,.537,.605,.404,.56,.589,.381,.565,.661,.516,.757,.577,.525,.636,.44,.555])
H = np.array([0,0,1,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,1,1,1,1,0,1,1,0])
W = np.r_[W, p]; H = np.r_[H, h]
d = np.array([1.])
for q in W: d = np.convolve(d, [1 - q, q])
print('acum', H.sum(), 'de', len(W), 'esp', W.sum().round(1), '80%', np.searchsorted(d.cumsum(), [.1, .9]), 'P(≤obs)', d[:H.sum() + 1].sum().round(3), 'Brier', ((W - H) ** 2).mean().round(3), 'esp', (W * (1 - W)).mean().round(3))
for lo, hi in [(0, .5), (.5, .6), (.6, 1)]:
    k = (W >= lo) & (W < hi); print(' ', lo, hi, 'n', k.sum(), 'dijimos', W[k].mean().round(3), 'pasó', H[k].mean().round(3))
# visitantes ganaron 6 de 8: prueba vs localía esperada
pl = np.array([.796, .477, .666, .686, .431, .469, .358, .585])  # P(local) del modelo
dl = np.array([1.])
for q in pl: dl = np.convolve(dl, [1 - q, q])
loc_w = [1, 0, 0, 0, 1, 0, 0, 0]  # MEM, WAS(no), PHI no, CLE no, MIA sí, PHX no, UTA no, POR no
print('locales ganaron', sum(loc_w), 'esperado', pl.sum().round(2), 'P(≤2)', dl[:sum(loc_w) + 1].sum().round(3))

# ---------- NBA (tabla de nba_copa_sab_1211 + resultados del 12)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('studio/models/nba_copa_sab_1211.py').read().split("print('calidad")[0])
upd = {'MEM': (1, 33), 'MIL': (0, -33), 'CHA': (1, 6), 'WAS': (0, -6), 'ORL': (1, 18), 'PHI': (0, -18), 'GSW': (1, 10), 'CLE': (0, -10), 'MIA': (1, 6), 'NYK': (0, -6),
       'MIN': (1, 12), 'PHX': (0, -12), 'DEN': (1, 14), 'UTA': (0, -14), 'ATL': (1, 7), 'POR': (0, -7)}
for t, (w, m) in upd.items():
    a, b, c = T[t]; nn = a + b; T[t] = (a + w, b + 1 - w, (c * nn + m) / (nn + 1))
# BKN: legz/Athlon dicen 8-15 (tenía 7-15 al 10 dic: ganó el 11 o 12; margen no verificado → dif sin cambio)
T['BKN'] = (8, 15, T['BKN'][2])
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}
B2B = -2.1
print('\nBOS', T['BOS'], 'Q', round(Q['BOS'], 2), 'BKN', T['BKN'], round(Q['BKN'], 2), 'WAS', T['WAS'], round(Q['WAS'], 2))
for lab, adj in [('completo', 0), ('sin George −2', -2)]:
    m1 = Q['BKN'] - Q['BOS'] + H - adj  # margen local BKN
    p1 = 1 - norm.cdf(m1 / SIG)
    m2 = Q['WAS'] - Q['BOS'] + H - adj - B2B  # BOS en back-to-back el lunes
    p2 = 1 - norm.cdf(m2 / SIG)
    print(lab, 'P(BOS en BKN)', round(p1, 3), 'margen BOS', round(-m1, 1), '| P(BOS en WAS, b2b)', round(p2, 3), 'margen', round(-m2, 1), '| P(2-0)', round(p1 * p2, 3), 'P(0-2)', round((1 - p1) * (1 - p2), 3))
N = 200000
qb = rng.normal(Q['BOS'], se('BOS'), N); qk = rng.normal(Q['BKN'], se('BKN'), N); qw = rng.normal(Q['WAS'], se('WAS'), N)
s1 = qb - qk - H + rng.normal(0, SIG, N); s2 = qb - qw - H + B2B + rng.normal(0, SIG, N)
pp1 = norm.cdf((qb - qk - H) / SIG); pp2 = norm.cdf((qb - qw - H + B2B) / SIG)
print('MC: P(2-0)', ((s1 > 0) & (s2 > 0)).mean().round(3), '80% P(BKN)', np.percentile(pp1, [10, 90]).round(3), '80% P(WAS)', np.percentile(pp2, [10, 90]).round(3), 'P(ambos por 10+)', ((s1 >= 10) & (s2 >= 10)).mean().round(3))
pg = lambda t: np.clip(.5 + .0325 * T[t][2], .02, .98)
for t in ['BOS', 'PHI', 'ORL', 'BKN', 'WAS']:
    print(t, T[t], 'dif', round(T[t][2], 2), 'V esperadas', round(pg(t) * n(t), 1), 'P(≥V)', round(binom.sf(T[t][0] - 1, n(t), pg(t)), 4), 'calidad', round(Q[t], 2), 'rank', sorted(Q, key=Q.get, reverse=True).index(t) + 1)
# PHI @ ORL (lun): escenarios Wagner
print()
for lab, adj in [('ORL completo', 0), ('ORL sin F. Wagner −3', -3), ('sin Wagner −4', -4)]:
    m = Q['ORL'] - Q['PHI'] + H + adj; q = m + rng.normal(0, np.hypot(se('ORL'), se('PHI')), N)
    print(lab, 'P(ORL)', round(norm.cdf(m / SIG), 3), 'margen ORL', round(m, 1), '80%', np.percentile(norm.cdf(q / SIG), [10, 90]).round(3))
wag = rng.random(N) < .7  # supuesto: 70% de que no juegue
q = Q['ORL'] - Q['PHI'] + H - np.where(wag, 3, 0) + rng.normal(0, np.hypot(se('ORL'), se('PHI')), N); sc = q + rng.normal(0, SIG, N)
print('MC Wagner 70% fuera: P(ORL)', (sc > 0).mean().round(3), 'P(PHI por 10+)', (sc <= -10).mean().round(3), 'P(≤5)', (abs(sc) <= 5).mean().round(3))
# Líder del Este con números de equipo promedio: brecha récord vs puntos (PHI la mayor de la liga?)
gap = {t: T[t][0] - pg(t) * n(t) for t in T}; print('PHI brecha', round(gap['PHI'], 1), 'rank', sorted(gap, key=gap.get, reverse=True).index('PHI') + 1, 'top3', sorted(gap, key=gap.get, reverse=True)[:3])
# regresión a la media: proyección final PHI 82 juegos, ritmo por calidad
rest = 82 - n('PHI'); pq = norm.cdf(Q['PHI'] / SIG)  # vs rival promedio, neutral
fin = T['PHI'][0] + rng.binomial(rest, np.clip(rng.normal(pq, .05, N), 0, 1))
print('PHI final V media', fin.mean().round(1), '80%', np.percentile(fin, [10, 90]), 'ritmo actual', round(T['PHI'][0] / n('PHI') * 82, 1), 'p por partido', round(pq, 3))

# ---------- NFL PIT @ JAX (tabla champsorchumps al 7 dic; ideas_1212)
F = {'PIT': (8, 4, 254, 216), 'JAX': (8, 4, 333, 214)}
dh = (333 - 214) / 12; da = (254 - 216) / 12; m = .5 * (dh - da) + 1.5
q = m + .5 * rng.normal(0, 13.5 / np.sqrt(12) * np.sqrt(2), N); sc = q + rng.normal(0, 13.5, N)
print('\nPIT@JAX margen JAX', round(m, 2), 'P(JAX)', round(norm.cdf(m / 13.5), 3), '80%', np.percentile(norm.cdf(q / 13.5), [10, 90]).round(3), 'P(≤8)', (abs(sc) <= 8).mean().round(3), 'P(JAX 10+)', (sc >= 10).mean().round(3), 'P(PIT gana)', (sc < 0).mean().round(3))
for t, (w, l, pf, pa) in F.items():
    pe = pf ** 2.37 / (pf ** 2.37 + pa ** 2.37); print(t, 'ppg', round(pf / 12, 1), 'pa', round(pa / 12, 1), 'dif/p', round((pf - pa) / 12, 1), 'pitag V', round(pe * 12, 1), 'P(≥8 | pitag)', round(binom.sf(w - 1, 12, pe), 3))
# Diferencia entre ambos (mismo récord, distinta dif): prueba de que la dif predice → r de la tabla (ideas_1212: r V vs dif)
# tamaño del efecto: diferencia de 6.6 pts/p en dif por partido = d de Cohen con sd de dif/p entre equipos
S = '''SF 11 1 369 246;BUF 10 2 350 244;CHI 10 2 328 241;KC 9 3 298 186;DET 9 3 343 271;MIN 9 3 244 192;DEN 9 3 282 247;JAX 8 4 333 214;CIN 8 4 327 251;PIT 8 4 254 216;NYG 7.5 4.5 283 277;SEA 7 5 276 205;LA 7 5 284 217;NE 7 5 282 276;GB 7 5 272 267;CLE 7 5 228 246;CAR 6 6 309 319;WAS 5.5 6.5 265 287;HOU 5 7 295 258;LV 5 7 290 339;TB 4 8 263 259;NYJ 4 8 244 290;BAL 4 8 265 320;PHI 4 8 244 314;NO 3 9 244 309;ATL 3 9 227 306;IND 3 9 241 331;TEN 2 10 244 347;LAC 1 11 190 321;MIA 1 11 179 314'''
FF = {a: tuple(map(float, r)) for a, *r in (x.split() for x in S.split(';'))}
dd = np.array([(v[2] - v[3]) / 12 for v in FF.values()]); print('sd dif/p liga', dd.std(ddof=1).round(2), 'd', round((dh - da) / dd.std(ddof=1), 2), 'rank dif JAX', sorted(FF, key=lambda t: -(FF[t][2] - FF[t][3])).index('JAX') + 1, 'PIT', sorted(FF, key=lambda t: -(FF[t][2] - FF[t][3])).index('PIT') + 1)
pa_l = np.mean([v[3] / 12 for v in FF.values()]); pf_l = np.mean([v[2] / 12 for v in FF.values()]); print('liga ppg', round(pf_l, 1))
# ---------- Liga MX final (ligamx_vuelta_1211)
print()
src = open('studio/models/ligamx_vuelta_1211.py').read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src.split("R=vuelta()")[0])
R = vuelta(); c, a = R['c'], R['a']
print({k: round(v, 3) for k, v in R.items() if not isinstance(v, (tuple, np.ndarray))})
print('P(Chivas gana por 3+ como 1987)', (c - a >= 3).mean().round(3), 'P(campeón en penales)', R['pens'].round(3), 'P(Chivas 1-0 exacto)', ((c == 1) & (a == 0)).mean().round(3), 'P(CAZ anota ≥1)', (a >= 1).mean().round(3))
# remates ida 21 vs 6: prueba binomial de proporción de remates (simple) vs 50%
print('remates 21 vs 6: p binomial', binomtest(21, 27, .5).pvalue.round(4))
