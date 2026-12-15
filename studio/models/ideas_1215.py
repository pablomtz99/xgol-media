"""xGol 15 dic. Resumen lun 14 dic + 4 ideas (15–16 dic). Sin xgol-data (repo privado no adjuntado en esta corrida).
Resumen: probabilidades fijadas antes del lunes: portadas_1213 (PIT@JAX: JAX 64%; BOS doble: lun 75%; PHI@ORL: ORL 46% sin F. Wagner),
portadas_1214 (GSW@MEM: MEM 62%; NOP@LAL: LAL 74%).
Resultados: ESPN/PFT (JAX 27-9), ABC/AP (LAL 111-103, MEM 135-129), AP/Boston Globe (BOS 134-103, en Boston), NBA.com (ORL 133-101).
Tabla NBA: champsorchumps (hasta 13 dic) + márgenes conocidos del 14. Splits MEM: sportbusy (14 dic)."""
import numpy as np, re
from scipy.stats import norm, binom, fisher_exact, linregress
rng = np.random.default_rng(1215)
# ---------------- Resumen lunes 14
G = [('JAX', 'PIT', .64, 1, '27-9'), ('BOS', 'WAS', .749, 1, '134-103'), ('PHI', 'ORL', .542, 0, 'ORL 133-101'),
     ('MEM', 'GSW', .623, 1, '135-129'), ('LAL', 'NOP', .738, 1, '111-103')]
p = np.array([g[2] for g in G]); h = np.array([g[3] for g in G])
d = np.array([1.])
for q in p: d = np.convolve(d, [1 - q, q])
print('lun', h.sum(), 'de', len(p), 'esp', p.sum().round(2), 'Brier', ((p - h) ** 2).mean().round(3), '80%', np.searchsorted(d.cumsum(), [.1, .9]), 'dist', d.round(3))
print('P(PHI pierde por 30+) aprox con margen -1.6 (ORL)', round(norm.sf(30, 1.6, 14.7), 4))
W = np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741,.537,.605,.404,.56,.589,.381,.565,.661,.516,.757,.577,.525,.636,.44,.555,
              .796,.523,.666,.686,.569,.531,.642,.585, .61,.58,.784,.75,.624])
H = np.array([0,0,1,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,1,1,1,1,0,1,1,0, 1,1,0,0,0,1,1,0, 1,1,1,1,1])
assert len(W) == len(H) == 40 and H.sum() == 22
W = np.r_[W, p]; H = np.r_[H, h]
d = np.array([1.])
for q in W: d = np.convolve(d, [1 - q, q])
print('acum', H.sum(), 'de', len(W), 'esp', W.sum().round(1), '80%', np.searchsorted(d.cumsum(), [.1, .9]),
      'Brier', ((W - H) ** 2).mean().round(3), 'esp', (W * (1 - W)).mean().round(3))
for lo, hi in [(0, .5), (.5, .6), (.6, 1)]:
    k = (W >= lo) & (W < hi); print(' ', lo, hi, 'n', k.sum(), 'dijimos', W[k].mean().round(3), 'pasó', H[k].mean().round(3), H[k].sum())
k = W >= .7; print('  70%+', k.sum(), W[k].mean().round(3), H[k].sum())
# ---------------- Tabla NBA (champsorchumps hasta 13 dic: W L PPG OPP)
S = '''SAS 21 5 117.2 106.7;HOU 19 6 118.3 109.5;LAL 18 6 117.4 112.0;MIN 19 7 115.8 106.9;PHI 18 8 111.7 111.5;BOS 17 8 111.4 102.8;MIA 16 8 118.8 116.3;
MEM 17 9 115.6 108.3;DET 15 9 110.9 106.2;ATL 15 9 114.5 111.7;POR 15 10 114.0 110.6;GSW 14 10 112.8 112.1;DAL 13 10 112.7 112.0;DEN 13 10 115.3 116.1;
ORL 12 11 108.3 109.1;NYK 13 12 109.2 106.2;OKC 13 12 113.2 110.7;TOR 10 14 113.2 112.0;PHX 10 14 112.2 115.0;CHI 10 14 114.2 119.7;IND 10 15 113.3 114.1;
CLE 10 15 114.9 117.9;WAS 9 16 109.1 115.1;BKN 8 16 111.0 116.8;NOP 8 18 114.7 120.3;UTA 7 19 110.4 115.8;CHA 6 17 102.4 109.9;LAC 5 19 109.3 115.2;
MIL 5 21 110.2 120.7;SAC 3 21 106.3 118.6'''
T = {}
for x in S.replace('\n', '').split(';'):
    a, w, l, pf, pa = x.split(); T[a] = [int(w), int(l), float(pf) - float(pa)]
assert len(T) == 30
# lunes 14: márgenes conocidos; MIN y MIA ganaron (sportbusy 20-7 y 17-8), margen desconocido → se conserva su promedio
for t, wn, m in [('LAL', 1, 8), ('NOP', 0, -8), ('MEM', 1, 6), ('GSW', 0, -6), ('BOS', 1, 31), ('WAS', 0, -31), ('ORL', 1, 32), ('PHI', 0, -32),
                 ('MIN', 1, None), ('MIA', 1, None)]:
    a, b, c = T[t]; nn = a + b; mm = c if m is None else m; T[t] = [a + wn, b + 1 - wn, (c * nn + mm) / (nn + 1)]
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
def info(t):
    print(' ', t, T[t][:2], 'dif', round(T[t][2], 2), 'calidad', round(Q[t], 2), 'rank', rank.index(t) + 1, 'V por puntos', round(pg(t) * n(t), 1),
          'P(≥V)', round(binom.sf(T[t][0] - 1, n(t), pg(t)), 3), 'V25', W25[t])
def game(hm, aw, adj=0, lab='', adjs=None):
    base = Q[hm] - Q[aw] + HA + adj
    m = base + (adjs if adjs is not None else 0) + rng.normal(0, np.hypot(se(hm), se(aw)), N)
    sc = m + rng.normal(0, SIG, N); pr = (sc > 0).mean()
    i = np.percentile(norm.cdf(m / SIG), [10, 90])
    print(f'  {aw}@{hm} {lab}: P({hm})', round(pr, 3), 'margen', round(np.mean(m), 1), '80%', i.round(3), 'P(≤5)', (abs(sc) <= 5).mean().round(3),
          f'P({hm} 10+)', (sc >= 10).mean().round(3), f'P({aw} 10+)', (sc <= -10).mean().round(3))
    return pr
print('\nranking', [(t, round(Q[t], 1)) for t in rank[:10]])
# 1) DEN @ POR (mar 15, 23:00 ET = 22:00 CDMX). POR: Holiday y Sharpe fuera (−3 supuesto), Lillard día a día (50%: −1.5)
print('\n1) DEN@POR'); info('POR'); info('DEN')
game('POR', 'DEN', 0, 'completos')
game('POR', 'DEN', -3, 'sin Holiday ni Sharpe')
lil = rng.random(N) < .5
game('POR', 'DEN', -3, 'MC Lillard 50%', adjs=np.where(lil, -1.5, 0))
# DEN: 13-10 con −0.8: ¿récord inflado? y nivel 2025-26 (54 V)
print('  DEN V por puntos', round(pg('DEN') * n('DEN'), 1), 'P(≥13|dif)', round(binom.sf(12, 23, pg('DEN')), 3), 'W25', W25['DEN'])
# 2) LAL @ MIN (mié 16, 21:30 ET = 20:30 CDMX). MIN sin Edwards desde 29 oct. LAL: Dončić día a día (MC 50%, −5 si falta)
print('\n2) LAL@MIN'); info('MIN'); info('LAL')
game('MIN', 'LAL', 0, 'Dončić juega')
game('MIN', 'LAL', 5, 'sin Dončić')
dl = rng.random(N) < .5
game('MIN', 'LAL', 0, 'MC Dončić 50%', adjs=np.where(dl, 5, 0))
# LAL récord vs puntos
print('  LAL V por puntos', round(pg('LAL') * n('LAL'), 1), 'tiene', T['LAL'][0], 'P(≥)', round(binom.sf(T['LAL'][0] - 1, n('LAL'), pg('LAL')), 3))
# 3) MIA @ MEM (mié 16, 20:00 ET = 19:00 CDMX). Prueba: MEM local 7-6 vs visita 11-3 (sportbusy)
print('\n3) MIA@MEM'); info('MEM'); info('MIA')
game('MEM', 'MIA', 0, 'base')
o, pv = fisher_exact([[7, 6], [11, 3]]); print('  Fisher MEM casa 7-6 vs visita 11-3: OR', round(o, 2), 'p', round(pv, 3))
# ¿de visita gana más? P(dif ≥ obs | misma prob) por permutación simple binomial
pa = 18 / 27; print('  P(casa ≤7 de 13 | p=.667)', round(binom.cdf(7, 13, pa), 3))
# liga: localía histórica 2025-26 ~ +2 pts; % equipos con mejor récord de visita que de local en 27 partidos (simulación)
sim = rng.binomial(13, .5 + .0325 * 2 / 1, 100000) / 13 - rng.binomial(14, .5 - .0325 * 0, 100000) / 14
print('  P(visita − casa ≥ 0.25 | localía normal)', ((-sim) >= (11 / 14 - 7 / 13)).mean().round(3))
print('  MIA V por puntos', round(pg('MIA') * n('MIA'), 1), 'tiene', T['MIA'][0], 'P(≥)', round(binom.sf(T['MIA'][0] - 1, n('MIA'), pg('MIA')), 3))
# 4) Ranking: Monte Carlo resto de temporada; P(1.º de conferencia)
WEST = 'SAS HOU LAL MIN MEM POR GSW DAL DEN OKC PHX NOP UTA LAC SAC'.split()
EAST = [t for t in T if t not in WEST]
S_ = 20000; first = {t: 0 for t in T}; wins = {t: [] for t in T}; teams = list(T)
qa = np.array([Q[t] for t in teams]); sea = np.array([se(t) for t in teams])
for s in range(S_):
    qs = qa + rng.normal(0, sea)
    fw = []
    for i, t in enumerate(teams):
        rem = 82 - n(t); opp = rng.integers(0, 30, rem); opp[opp == i] = (i + 1) % 30
        hm = rng.random(rem) < .5
        mar = qs[i] - qs[opp] + np.where(hm, HA, -HA)
        fw.append(T[t][0] + (rng.random(rem) < norm.cdf(mar / SIG)).sum())
    fw = np.array(fw) + rng.random(30) * 1e-3
    for conf in (WEST, EAST):
        ids = [teams.index(t) for t in conf]; first[teams[ids[int(np.argmax(fw[ids]))]]] += 1
    for i, t in enumerate(teams): wins[t].append(fw[i])
print('\n4) ranking MC')
for r_, t in enumerate(rank[:12], 1):
    print(' ', r_, t, T[t][:2], 'calidad', round(Q[t], 1), '±', round(1.28 * se(t), 1), 'P(1.º conf)', round(first[t] / S_, 3),
          'V final', round(np.mean(wins[t]), 1), np.percentile(wins[t], [10, 90]).round())
for t in ['PHI', 'DEN', 'MIA', 'CLE']:
    print('  ', t, rank.index(t) + 1, round(Q[t], 1), 'P1', round(first[t] / S_, 3), 'V', round(np.mean(wins[t]), 1), np.percentile(wins[t], [10, 90]).round())
r = linregress([T[t][2] for t in T], [T[t][0] / n(t) for t in T]); print('r dif vs %V', round(r.rvalue, 3))
