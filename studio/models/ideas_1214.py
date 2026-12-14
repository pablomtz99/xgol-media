"""xGol 14 dic. Resumen dom 13 dic + 4 ideas (14–15 dic + EPL sáb 19). Sin xgol-data (repo privado no accesible en esta corrida).
Resumen: probabilidades fijadas antes del domingo: portadas_1211 (LAR@SF 61%, final Liga MX CAZ campeón 62.4%), portadas_1212 (BUF@GB 58%,
KC@CIN 50/50, LAC@SAS 75% titular «3 de cada 4»), portadas_1213 (BOS en BKN 78%).
Resultados: Respect My Region (NFL), ESPN Deportes + ClaroSports (Liga MX), ESPN/GMA/Flashscore (NBA).
NBA: tabla CBS Sports (copia 14 dic 04:48 UTC) + NOP 122-110 en SAC (NBA.com). EPL: tabla legz (jornada 15)."""
import numpy as np
from scipy.stats import norm, binom, binomtest, linregress, poisson
rng = np.random.default_rng(1214)
# ---------------- Resumen domingo 13
G = [('SF', 'LAR', .61, 1, '27-12'), ('BUF', 'GB', .58, 1, '40-37'), ('BOS', 'BKN', .784, 1, '115-105'),
     ('SAS', 'LAC', .75, 1, '111-106 TE'), ('CAZ', 'CHV', .624, 1, 'global 3-3, penales 5-4')]
p = np.array([g[2] for g in G]); h = np.array([g[3] for g in G])
print('dom', h.sum(), 'de', len(p), 'esperado', p.sum().round(2), 'P(5/5)', p.prod().round(3), 'Brier', ((p - h) ** 2).mean().round(3),
      'con KC-CIN', ((np.r_[p, .5] - np.r_[h, 0]) ** 2).mean().round(3))
d = np.array([1.])
for q in p: d = np.convolve(d, [1 - q, q])
print('80% rango', np.searchsorted(d.cumsum(), [.1, .9]), 'dist', d.round(3))
W = np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741,.537,.605,.404,.56,.589,.381,.565,.661,.516,.757,.577,.525,.636,.44,.555,
              .796,.523,.666,.686,.569,.531,.642,.585])
H = np.array([0,0,1,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,1,1,1,1,0,1,1,0, 1,1,0,0,0,1,1,0])
assert len(W) == len(H) == 35 and H.sum() == 17
W = np.r_[W, p]; H = np.r_[H, h]
d = np.array([1.])
for q in W: d = np.convolve(d, [1 - q, q])
print('acum', H.sum(), 'de', len(W), 'esp', W.sum().round(1), '80%', np.searchsorted(d.cumsum(), [.1, .9]), 'P(≥obs)', d[H.sum():].sum().round(3),
      'Brier', ((W - H) ** 2).mean().round(3), 'esp', (W * (1 - W)).mean().round(3))
for lo, hi in [(0, .5), (.5, .6), (.6, 1)]:
    k = (W >= lo) & (W < hi); print(' ', lo, hi, 'n', k.sum(), 'dijimos', W[k].mean().round(3), 'pasó', H[k].mean().round(3), H[k].sum())
# Liga MX: lo que dijo el modelo vs lo que pasó (ligamx_vuelta_1211): tiempos extra 22%, penales 10.1%
print('Liga MX: P(TE)=.22 pasó; P(penales)=.101 pasó; P(CAZ campeón)=.624 pasó; P(Chivas gana vuelta en 90)=.22+.256 (por 1 en 90 = TE)')
# ---------------- NBA tabla (CBS) + NOP-SAC
S = '''PHI 18-8 0.2;BOS 17-8 8.6;MIA 16-8 2.5;ATL 15-9 2.8;DET 15-9 4.7;ORL 12-11 -0.8;NYK 13-12 3.0;TOR 10-14 1.3;CHI 10-14 -5.4;CLE 10-15 -3.0;IND 10-15 -0.8;WAS 9-16 -6.0;BKN 8-16 -5.8;CHA 6-17 -7.5;MIL 5-21 -10.5;
SAS 21-5 10.5;HOU 19-6 8.8;LAL 18-6 5.4;MIN 19-7 8.9;MEM 17-9 7.3;POR 15-10 3.4;GSW 14-10 0.7;DAL 13-10 0.7;DEN 13-10 -0.8;OKC 13-12 2.5;PHX 10-14 -2.8;NOP 7-18 -6.4;UTA 7-19 -5.4;LAC 5-19 -6.0;SAC 3-20 -12.3'''
T = {a: (int(b.split('-')[0]), int(b.split('-')[1]), float(c)) for a, b, c in (x.split() for x in S.replace('\n', '').split(';'))}
assert len(T) == 30
for t, w, m in [('NOP', 1, 12), ('SAC', 0, -12)]:
    a, b, c = T[t]; nn = a + b; T[t] = (a + w, b + 1 - w, (c * nn + m) / (nn + 1))
import re
src = open('studio/models/nba_srs_1119.py').read(); w = eval(re.search(r'W25=(\{.*?\})', src, re.S).group(1))
nm = {"Hawks":"ATL","Celtics":"BOS","Nets":"BKN","Hornets":"CHA","Bulls":"CHI","Cavaliers":"CLE","Mavericks":"DAL","Nuggets":"DEN","Pistons":"DET","Warriors":"GSW","Rockets":"HOU","Pacers":"IND","Clippers":"LAC","Lakers":"LAL","Grizzlies":"MEM","Heat":"MIA","Bucks":"MIL","Timberwolves":"MIN","Pelicans":"NOP","Knicks":"NYK","Thunder":"OKC","Magic":"ORL","76ers":"PHI","Suns":"PHX","Trail Blazers":"POR","Kings":"SAC","Spurs":"SAS","Raptors":"TOR","Jazz":"UTA","Wizards":"WAS"}
W25 = {nm[k]: v for k, v in w.items()}
K, HA, SIG, B2B = 16, 2.0, 14.7, -2.1
n = lambda t: T[t][0] + T[t][1]
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}
se = lambda t: SIG / np.sqrt(n(t) + K)
rank = sorted(Q, key=Q.get, reverse=True)
pg = lambda t: np.clip(.5 + .0325 * T[t][2], .02, .98)
N = 200000
def game(hm, aw, adj=0, lab=''):
    m = Q[hm] - Q[aw] + HA + adj; q = m + rng.normal(0, np.hypot(se(hm), se(aw)), N)
    pr = norm.cdf(m / SIG); i = np.percentile(norm.cdf(q / SIG), [10, 90]); sc = q + rng.normal(0, SIG, N)
    print(f'  {aw}@{hm} {lab}: P({hm})', round(pr, 3), 'margen', round(m, 1), '80%', i.round(3), 'P(≤5)', (abs(sc) <= 5).mean().round(3), f'P({hm} 10+)', (sc >= 10).mean().round(3))
    return pr, m, i
def info(t):
    print(' ', t, T[t][:2], 'dif', round(T[t][2], 2), 'calidad', round(Q[t], 2), 'rank', rank.index(t) + 1, 'V por puntos', round(pg(t) * n(t), 1),
          'P(≥V)', round(binom.sf(T[t][0] - 1, n(t), pg(t)), 3), 'P(≤V)', round(binom.cdf(T[t][0], n(t), pg(t)), 3), 'V25', W25[t])
gap = {t: T[t][0] - pg(t) * n(t) for t in T}; gr = sorted(gap, key=gap.get, reverse=True)
print('\nbrecha récord-puntos top', [(t, round(gap[t], 1)) for t in gr[:4]], 'bottom', [(t, round(gap[t], 1)) for t in gr[-4:]])
r = linregress([T[t][2] for t in T], [T[t][0] / n(t) for t in T]); print('r dif vs %V', round(r.rvalue, 3), 'pend', round(r.slope, 4))
# 1) NOP @ LAL (lun 22:00 ET): Dončić fuera (2.º seguido), NOP 2.º día seguido (ganó en SAC dom)
print('\n1) NOP@LAL'); info('LAL'); info('NOP')
for lab, a in [('completo', 0), ('sin Dončić −5', -5), ('sin Dončić −5, NOP b2b', -5 - B2B), ('sin Dončić −7, NOP b2b', -7 - B2B)]: game('LAL', 'NOP', a, lab)
# LAL proyección final por calidad (regresión a la media)
pq = norm.cdf(Q['LAL'] / SIG); fin = T['LAL'][0] + rng.binomial(82 - n('LAL'), np.clip(rng.normal(pq, .05, N), 0, 1))
print('  LAL final media', fin.mean().round(1), '80%', np.percentile(fin, [10, 90]), 'ritmo actual', round(T['LAL'][0] / n('LAL') * 82, 1))
# 2) GSW @ MEM (lun 20:00 ET): Butler fuera (−3), Draymond duda (50%: −1.5), Curry juega
print('\n2) GSW@MEM'); info('GSW'); info('MEM')
for lab, a in [('GSW sin Butler −3 (Curry juega)', 3), ('y sin Green −1.5', 4.5)]: game('MEM', 'GSW', a, lab)
dg = rng.random(N) < .5
mm = Q['MEM'] - Q['GSW'] + HA + 3 + np.where(dg, 1.5, 0) + rng.normal(0, np.hypot(se('MEM'), se('GSW')), N); sc = mm + rng.normal(0, SIG, N)
print('  MC Green 50%: P(MEM)', (sc > 0).mean().round(3), 'P(GSW gana)', (sc < 0).mean().round(3), 'P(MEM 3-0 en la serie dado 2-0)', (sc > 0).mean().round(3))
# 3) SAS @ CLE (mar 20:00 ET, NBC)
print('\n3) SAS@CLE'); info('SAS'); info('CLE')
game('CLE', 'SAS', 0, 'completos')
# CLE 2-8 últimos 10: prob dado su calidad (vs rival prom., local/visita promedio)
pc = norm.cdf(Q['CLE'] / SIG); print('  CLE p/partido', round(pc, 3), 'P(≤2 de 10)', round(binom.cdf(2, 10, pc), 4), 'p dif', round(pg('CLE'), 3), 'P(≤2|dif)', round(binom.cdf(2, 10, pg('CLE')), 4))
# SAS 21-5 vs por puntos
print('  SAS V por puntos', round(pg('SAS') * n('SAS'), 1))
# ---------------- 4) EPL: Man United 19.º (tabla legz tras jornada 15; HUL y TOT con 14). Sáb 19: Arsenal v Man United.
E = '''ARS 15 10 4 1 13;MCI 15 8 4 3 10;BHA 15 8 3 4 17;LIV 15 7 5 3 6;BRE 15 6 7 2 15;LEE 15 6 6 3 7;CHE 15 7 2 6 3;AVL 15 5 7 3 4;NEW 15 6 4 5 1;BOU 15 6 4 5 0;
HUL 14 5 6 3 5;TOT 14 5 5 4 3;EVE 15 4 6 5 -4;NFO 15 3 6 6 -5;COV 15 5 0 10 -17;FUL 15 2 7 6 -5;SUN 15 3 4 8 -11;IPS 15 3 3 9 -13;MUN 15 2 5 8 -13;CRY 15 3 2 10 -16'''
EP = {a: tuple(map(int, r)) for a, *r in (x.split() for x in E.replace('\n', '').split(';'))}
assert len(EP) == 20 and all(w * 3 + d <= 45 for _, w, d, l, g in EP.values())
pts = {t: 3 * v[1] + v[2] for t, v in EP.items()}; gdg = {t: v[4] / v[0] for t, v in EP.items()}
lr = linregress([gdg[t] for t in EP], [pts[t] / EP[t][0] for t in EP])
res = {t: pts[t] - (lr.intercept + lr.slope * gdg[t]) * EP[t][0] for t in EP}
print('\n4) EPL: r GD/p vs pts/p', round(lr.rvalue, 3), 'pts/p =', round(lr.intercept, 3), '+', round(lr.slope, 3), '× GD/p; resid sd', round(np.std(list(res.values()), ddof=2), 2))
for t in ['MUN', 'CRY', 'COV', 'IPS', 'SUN', 'FUL', 'BHA', 'ARS']:
    print(' ', t, EP[t], 'pts', pts[t], 'esperados por GD', round(pts[t] - res[t], 1), 'resid', round(res[t], 1))
# Monte Carlo resto de temporada: fuerza = GD/p encogida 50% hacia 0 (muestra corta; supuesto); goles Poisson con λ=1.35·exp(±(ri−rj)/2·0.6), local +0.15
teams = list(EP); idx = {t: i for i, t in enumerate(teams)}
r0 = np.array([.5 * gdg[t] for t in teams])
base, k, home = 1.35, .45, .12
def lam(i, j, hadv):  # λ para i (local si hadv) vs j
    return base * np.exp(k * (r0[i] - r0[j]) / 1 + (home if hadv else -home) * 0) * np.exp(home if hadv else 0)
# calendario restante: doble vuelta completa = 38; cada equipo juega 38−PJ partidos vs rivales aleatorios (aprox.)
S_ = 20000; rel = np.zeros(20); final = np.zeros((S_, 20))
for s in range(S_):
    P = np.array([pts[t] for t in teams], float)
    rs = r0 + rng.normal(0, .25, 20)  # incertidumbre en la fuerza
    for i, t in enumerate(teams):
        for g in range(38 - EP[t][0]):
            j = rng.choice([x for x in range(20) if x != i]); hadv = rng.random() < .5
            a = rng.poisson(base * np.exp(k * (rs[i] - rs[j])) * np.exp(home if hadv else -home))
            b = rng.poisson(base * np.exp(k * (rs[j] - rs[i])) * np.exp(-home if hadv else home))
            P[i] += 3 if a > b else (1 if a == b else 0)
    final[s] = P
    order = np.argsort(-(P + rng.random(20) * 1e-3)); rel[order[-3:]] += 1
pr = rel / S_
for t in sorted(teams, key=lambda t: -pr[idx[t]])[:7]:
    print('  P(descenso)', t, round(pr[idx[t]], 3), 'pts finales media', final[:, idx[t]].mean().round(1), '80%', np.percentile(final[:, idx[t]], [10, 90]))
# Arsenal v Man United (sáb 19): Poisson con fuerzas puntuales
la = base * np.exp(k * (r0[idx['ARS']] - r0[idx['MUN']])) * np.exp(home); lm = base * np.exp(k * (r0[idx['MUN']] - r0[idx['ARS']])) * np.exp(-home)
g = np.arange(11); M_ = np.outer(poisson.pmf(g, la), poisson.pmf(g, lm))
print('  ARS-MUN λ', round(la, 2), round(lm, 2), 'P(ARS)', np.tril(M_, -1).sum().round(3), 'E', np.trace(M_).round(3), 'P(MUN)', np.triu(M_, 1).sum().round(3))
# Prueba: ¿MUN tiene menos puntos de lo que dicen sus goles? residuo vs sd de residuos (z) y p
sd = np.std(list(res.values()), ddof=2); z = res['MUN'] / sd; print('  MUN z', round(z, 2), 'p una cola', round(norm.cdf(z), 3))
# Fuera de muestra (honesto): no hay validación EPL propia; supuesto
print('\nextra'); game('MEM', 'GSW', 0, 'base (Curry vuelve, Butler fuera: supuesto se compensan)'); game('MEM', 'GSW', 1.5, 'Green fuera')
game('ORL', 'PHI', -3, 'Wagner fuera (confirmado)'); game('WAS', 'BOS', -B2B, 'BOS b2b')
