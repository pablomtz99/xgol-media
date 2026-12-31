"""xGol 31 dic. Resumen mié 30 (probabilidades fijadas ANTES; propuestas, no publicadas):
portadas_1228: Villa–Liverpool AVL 45/E 25/LIV 30; Fulham–Arsenal FUL 22/E 23/ARS 55; carrera: ventaja de Arsenal ≥4 tras J18 63%.
portadas_1229: Man Utd–Sunderland MUN 41/E 25/SUN 33, ambos anotan 57%; Ipswich–Chelsea IPS 27/E 24/CHE 49, 3+ goles 54%.
portadas_1230: Coventry–Brentford COV 19/E 22/BRE 60; HOU@GSW HOU 58% (80%: 48–68).
Resultados (30 dic): Villa 2-5 Liverpool (Fox 891236; Mings roja 40'; xG 1.55–2.03; tiros 13–18). Fulham 1-2 Arsenal (sportytrader, ontourfootball).
Man Utd 2-0 Sunderland (ESPN 401879188, Archysport: Rashford 2', Fernandes 67', penal atajado 25'). Ipswich 0-4 Chelsea (Fox 891242: xG 0.22–1.59, tiros 4–20; Caicedo 2).
Coventry 1-3 Brentford (theScore 98442, ontourfootball). Warriors 106-105 Rockets (Archysport, Yardbarker, Yahoo/SB Nation; Curry y Durant fuera; HOU 18 de 27 TL).
Tabla tras J18 (sport.sky.de, 30 dic 22:09): ARS 41, MCI 35, BHA 34, LIV 33, LEE 30, BRE 29."""
import numpy as np, io, contextlib
from scipy.stats import chi2, binom
def b3(pv, r): o = np.zeros(3); o[r] = 1; return ((np.array(pv) - o) ** 2).sum()
PL = [('Villa–Liverpool', [.45, .25, .30], 2, 0), ('Fulham–Arsenal', [.22, .23, .55], 2, 2), ('Man Utd–Sunderland', [.41, .25, .33], 0, 0),
      ('Ipswich–Chelsea', [.27, .24, .49], 2, 2), ('Coventry–Brentford', [.19, .22, .60], 2, 2)]
fav = []
for n, p, r, fi in PL:
    f = int(np.argmax(p)); fav.append((max(p), int(r == f))); print(n, 'favorito', f, max(p), 'resultado', r, '✓' if r == f else '✗', 'Brier3', round(b3(p, r), 3))
print('Premier 3 vías media', round(np.mean([b3(p, r) for _, p, r, _ in PL]), 3), '| reparto parejo', round(b3([1/3]*3, 0), 3))
fav.append((.58, 0)); P = np.array([a for a, _ in fav]); H = np.array([b for _, b in fav])
print('Favoritos', H.sum(), 'de', len(H), 'esperado', P.sum().round(2), 'Brier binario', ((P - H) ** 2).mean().round(3))
# Probabilidad compuesta de ≥4 de 6 (Poisson-binomial exacta)
d = np.array([1.0])
for p in P: d = np.convolve(d, [1 - p, p])
print('Distribución aciertos', d.round(3), 'P(≥4)', d[4:].sum().round(3), 'P(6)', d[6].round(4))
print('Mercados: ambos anotan 57% ✗ (2-0) Brier', round(.57**2, 3), '| 3+ goles Chelsea 54% ✓ (0-4) Brier', round(.46**2, 3), '| ventaja ARS ≥4 63% ✓ (6) Brier', round(.37**2, 3))
print('HOU 58% ✗ Brier', round(.58**2, 3))
# NBA acumulado: 93 hasta el 29 (resumen_1230) + HOU .58 ✗
src = open('models/resumen_1228_calc.py').read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[src.index('# NBA acumulado'):])
W = np.r_[W5, .73, .58]; Hh = np.r_[H5, 1, 0]; chi = 0
for lo, hi in [(0, .5), (.5, .6), (.6, .7), (.7, 1)]:
    k = (W >= lo) & (W < hi); chi += (Hh[k].sum() - W[k].sum()) ** 2 / (W[k] * (1 - W[k])).sum()
    print(' NBA tramo', lo, hi, 'n', k.sum(), 'dijimos', W[k].mean().round(3), 'pasó', Hh[k].mean().round(3))
print('NBA acumulado', int(Hh.sum()), 'de', len(W), 'esp', W.sum().round(1), 'Brier', ((W - Hh) ** 2).mean().round(3), 'calibración p', round(chi2.sf(chi, 4), 2))
k = (W >= .5) & (W < .6); print('NBA 50–60%:', int(Hh[k].sum()), 'de', k.sum())
