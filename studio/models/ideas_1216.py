"""xGol 16 dic. Resumen mar 15 dic + 4 ideas (16–17 dic). Sin xgol-data (repo privado no adjuntado en esta corrida).
Resumen: probabilidades fijadas antes: portadas_1214 (SAS@CLE: SAS 70%), portadas_1215 (DEN@POR: POR 48% → DEN 52%).
Resultados: ESPN/AP (SAS 117-113 en Cleveland), AP vía ABC News (DEN 120-111 en Portland).
Tabla NBA: Basketball-Reference NBA_2027 (actualizada 16 dic 05:05). Bajas: TalkBasket (16 dic 8:15 ET), iHeart, Heavy.
NFL: nflverse games.csv + play_by_play_2026 (hasta semana 14). Ejecutar desde la raíz del repo; NFL_DIR = carpeta con games.csv y pbp.csv.gz."""
import numpy as np, re, os
import pandas as pd
from scipy.stats import norm, binom, linregress
rng = np.random.default_rng(1216)
# ---------------- Resumen martes 15
G = [('SAS', 'CLE', .70, 1, '117-113'), ('DEN', 'POR', .52, 1, '120-111')]
p = np.array([g[2] for g in G]); h = np.array([g[3] for g in G])
print('mar', h.sum(), 'de', len(p), 'esp', p.sum().round(2), 'Brier', ((p - h) ** 2).mean().round(3), 'P(2 de 2)', p.prod().round(3))
W = np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741,.537,.605,.404,.56,.589,.381,.565,.661,.516,.757,.577,.525,.636,.44,.555,
              .796,.523,.666,.686,.569,.531,.642,.585, .61,.58,.784,.75,.624, .64,.749,.542,.623,.738])
H = np.array([0,0,1,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,1,1,1,1,0,1,1,0, 1,1,0,0,0,1,1,0, 1,1,1,1,1, 1,1,0,1,1])
assert len(W) == len(H) == 45 and H.sum() == 26
W = np.r_[W, p]; H = np.r_[H, h]
d = np.array([1.])
for q in W: d = np.convolve(d, [1 - q, q])
print('acum', H.sum(), 'de', len(W), 'esp', W.sum().round(1), '80%', np.searchsorted(d.cumsum(), [.1, .9]),
      'Brier', ((W - H) ** 2).mean().round(3), 'esp', (W * (1 - W)).mean().round(3))
for lo, hi in [(0, .5), (.5, .6), (.6, .7), (.7, 1)]:
    k = (W >= lo) & (W < hi); print(' ', lo, hi, 'n', k.sum(), 'dijimos', W[k].mean().round(3), 'pasó', H[k].mean().round(3), H[k].sum())
k = W >= .6; print('  60%+', k.sum(), W[k].mean().round(3), H[k].sum())
# ---------------- Tabla NBA (Basketball-Reference, 16 dic): W L PS/G PA/G
S = '''BOS 18 8 112.3 102.8;MIA 17 8 119.0 116.5;PHI 18 9 111.3 112.3;ATL 15 10 114.1 112.2;DET 15 10 110.7 106.3;ORL 13 11 109.3 108.8;NYK 14 12 109.3 106.3;
TOR 10 15 112.7 111.9;CHI 10 15 114.5 119.9;IND 10 15 113.3 114.1;CLE 10 16 114.8 117.9;BKN 9 16 110.9 116.4;WAS 9 17 108.9 115.8;CHA 7 17 102.7 109.5;
MIL 5 22 110.0 120.6;SAS 22 5 117.2 107.0;LAL 19 6 117.2 111.7;MIN 20 7 116.0 107.2;HOU 19 7 117.8 109.7;MEM 18 9 116.3 109.0;DAL 14 10 113.0 111.6;
DEN 14 10 115.5 115.9;POR 15 11 113.8 110.9;GSW 14 11 113.4 113.0;OKC 13 12 113.2 110.7;PHX 11 14 112.6 114.7;NOP 8 19 114.3 120.0;UTA 7 20 110.6 115.9;
LAC 5 19 109.3 115.3;SAC 3 21 106.3 118.6'''
T = {}
for x in S.replace('\n', '').split(';'):
    a, w, l, pf, pa = x.split(); T[a] = [int(w), int(l), float(pf) - float(pa)]
assert len(T) == 30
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
    print(' ', t, T[t][:2], 'dif', round(T[t][2], 2), 'calidad', round(Q[t], 2), 'rank', rank.index(t) + 1, 'V por puntos', round(pg(t) * n(t), 1), 'V25', W25[t])
def game(hm, aw, adj=0, lab='', adjs=None, quiet=False):
    m = Q[hm] - Q[aw] + HA + adj + (adjs if adjs is not None else 0) + rng.normal(0, np.hypot(se(hm), se(aw)), N)
    sc = m + rng.normal(0, SIG, N); pr = (sc > 0).mean()
    i = np.percentile(norm.cdf(m / SIG), [10, 90])
    if not quiet:
        print(f'  {aw}@{hm} {lab}: P({hm})', round(pr, 3), 'margen', round(np.mean(m), 1), '80%', i.round(3), 'P(≤5)', (abs(sc) <= 5).mean().round(3))
    return pr, sc
print('ranking', [(t, round(Q[t], 1)) for t in rank[:8]])
# 1) SAS @ TOR (19:30 ET = 18:30 CDMX). SAS: 2.ª noche seguida (−2.1), sin Fox ni K. Johnson (supuesto −3). TOR: sin Kawhi (supuesto −3).
print('\n1) SAS@TOR'); info('SAS'); info('TOR')
game('TOR', 'SAS', 0, 'completos, sin cansancio')
game('TOR', 'SAS', -B2B, 'solo 2.ª noche SAS')
p1, sc1 = game('TOR', 'SAS', -B2B + 3 - 3, 'B2B + bajas ambos')
# racha: SAS 5 seguidas; P(6.ª) = 1-p1
print('  P(SAS gana)', round(1 - p1, 3), 'P(SAS por 10+)', (sc1 <= -10).mean().round(3))
# ¿B2B del n.º 1? cuántas victorias pierde por temporada por B2B: 14 B2B × ΔP
dp = norm.cdf((Q['SAS'] + 0) / SIG) - norm.cdf((Q['SAS'] - 2.1) / SIG); print('  ΔP por B2B (vs rival prom.)', round(dp, 3))
# 2) CLE @ ORL (19:00 ET = 18:00 CDMX). ORL sin Banchero ni F. Wagner (supuesto −5). CLE 2.ª noche (−2.1).
print('\n2) CLE@ORL'); info('CLE'); info('ORL')
game('ORL', 'CLE', 0, 'completos, sin cansancio')
p2, sc2 = game('ORL', 'CLE', -5 - B2B, 'ORL sin Banchero y Wagner; CLE B2B')
# Regresión a la media: CLE 52 V en 2025-26 (r arranque→futuro 0.40 del laboratorio). Nivel actual vs anterior.
lvl25 = (W25['CLE'] - 41) / 2.7; print('  CLE nivel 25-26', round(lvl25, 1), 'actual', T['CLE'][2], 'mezcla modelo', round(Q['CLE'], 2))
# 8 derrotas en 9: P con su nivel actual (dif −3.1) y con su nivel 25-26
pc = norm.cdf(T['CLE'][2] / SIG); pl = norm.cdf(lvl25 / SIG); pq = norm.cdf(Q['CLE'] / SIG)
print('  P(≤1 de 9) nivel actual', round(binom.cdf(1, 9, pc), 3), 'nivel 25-26', round(binom.cdf(1, 9, pl), 4), 'modelo', round(binom.cdf(1, 9, pq), 3))
# prueba: ¿el nivel cambió? z de dif por partido actual vs nivel 25-26 (σ partido 13 ≈ desviación del margen vs esperado)
z = (T['CLE'][2] - lvl25) / (13 / np.sqrt(n('CLE'))); print('  z cambio nivel', round(z, 2), 'p (2 colas)', round(2 * norm.sf(abs(z)), 4))
# victorias finales MC (resto vs rival promedio, localía neutra)
rem = 82 - n('CLE'); qs = Q['CLE'] + rng.normal(0, se('CLE'), 20000)
fw = T['CLE'][0] + rng.binomial(rem, norm.cdf(qs / SIG)); print('  CLE V final', fw.mean().round(1), np.percentile(fw, [10, 90]), 'P(≥41)', (fw >= 41).mean().round(3))
# 4) Noche de 13 partidos (compuesta). Supuestos de bajas (puntos): estrellas listadas OUT nuevas o en duda.
print('\n4) noche 13 partidos')
games = [('BOS', 'WAS', 0, 'White dudoso → −1 BOS'), ('CHA', 'LAC', 0, ''), ('DET', 'PHX', -4, 'DET sin Cunningham −4'),
         ('IND', 'GSW', 0, 'Haliburton en duda MC'), ('ORL', 'CLE', -5 - B2B, ''), ('BKN', 'DAL', 1.5, 'DAL Irving duda, Washington dudoso'),
         ('TOR', 'SAS', -B2B, ''), ('MEM', 'MIA', 0, ''), ('NOP', 'NYK', 0, ''), ('OKC', 'SAC', 0, ''), ('CHI', 'UTA', 0, ''),
         ('HOU', 'MIL', 0, 'Sengun duda MC'), ('MIN', 'LAL', 0, 'Dončić duda MC')]
fav = []
for hm, aw, adj, lab in games:
    adjs = None
    if hm == 'BOS': adj = -1
    if hm == 'IND': adjs = np.where(rng.random(N) < .5, -2, 0)
    if hm == 'HOU': adjs = np.where(rng.random(N) < .5, -2.5, 0)
    if hm == 'MIN': adjs = np.where(rng.random(N) < .5, 5, 0)
    pr, sc = game(hm, aw, adj, lab, adjs, quiet=True)
    f, pf = (hm, pr) if pr >= .5 else (aw, 1 - pr)
    fav.append((f, hm, aw, pf)); print(f'  {aw}@{hm}: fav {f} {pf:.3f}')
pf = np.array([x[3] for x in fav]); d = np.array([1.])
for q in pf: d = np.convolve(d, [1 - q, q])
print('  esperados', pf.sum().round(2), '80%', np.searchsorted(d.cumsum(), [.1, .9]), 'P(13 de 13)', pf.prod().round(5), '≈ 1 en', int(round(1 / pf.prod())),
      'P(≥11)', d[11:].sum().round(3), 'P(≤7)', d[:8].sum().round(3), 'moda', d.argmax())
# calibración histórica cuando favoritos de 50-60%: de nuestras 47
k = (W >= .5) & (W < .6); print('  50-60% hist', k.sum(), H[k].mean().round(3))
# ---------------- 3) NFL: 49ers @ Chargers (jue 17, 20:15 ET = 19:15 CDMX)
ND = os.environ.get('NFL_DIR', '.')
g = pd.read_csv(f'{ND}/games.csv'); g = g[(g.season == 2026) & g.home_score.notna() & (g.game_type == 'REG')]
pb = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['game_id', 'week', 'posteam', 'defteam', 'epa', 'play_type', 'pass', 'rush', 'success', 'sack', 'qb_dropback', 'season_type'])
pb = pb[pb.play_type.isin(['pass', 'run']) & pb.epa.notna() & (pb.season_type == 'REG')]
off = pb.groupby('posteam').epa.mean(); de = pb.groupby('defteam').epa.mean(); net = off - de
def rec(t):
    gg = g[(g.home_team == t) | (g.away_team == t)]
    pf_ = np.where(gg.home_team == t, gg.home_score, gg.away_score); pa_ = np.where(gg.home_team == t, gg.away_score, gg.home_score)
    mg = pf_ - pa_; one = np.abs(mg) <= 8
    pyth = (pf_.sum() ** 2.37) / (pf_.sum() ** 2.37 + pa_.sum() ** 2.37) * len(gg)
    return dict(W=(mg > 0).sum(), L=(mg < 0).sum(), PF=pf_.sum(), PA=pa_.sum(), dif=mg.mean().round(1), pyth=round(pyth, 1),
                one=f'{(mg[one] > 0).sum()}-{(mg[one] < 0).sum()}', n=len(gg), mg=mg)
print('\n3) SF@LAC')
for t in ['SF', 'LAC']:
    r = rec(t); pp = pb[pb.posteam == t]; dp_ = pb[pb.defteam == t]
    print(' ', t, {k: v for k, v in r.items() if k != 'mg'}, 'EPA of', round(off[t], 3), 'def', round(de[t], 3), 'net', round(net[t], 3), 'rank', int((net > net[t]).sum() + 1),
          'pase of', round(pp[pp['pass'] == 1].epa.mean(), 3), 'carrera of', round(pp[pp.rush == 1].epa.mean(), 3),
          'pase def', round(dp_[dp_['pass'] == 1].epa.mean(), 3), 'carrera def', round(dp_[dp_.rush == 1].epa.mean(), 3),
          'éxito of', round(pp.success.mean(), 3), 'capturas %', round(pp[pp.qb_dropback == 1].sack.mean(), 3), 'capturas def %', round(dp_[dp_.qb_dropback == 1].sack.mean(), 3))
m0 = 0.5 * (net['LAC'] - net['SF']) * 61.6 + 1.5; print('  margen LAC', round(m0, 2), 'P(SF)', round(1 - norm.cdf(m0 / 13.5), 3))
# incertidumbre: bootstrap por partido de la EPA neta
def boot(t, B=4000):
    ids_o = pb[pb.posteam == t].groupby('game_id').epa.agg(['sum', 'count']); ids_d = pb[pb.defteam == t].groupby('game_id').epa.agg(['sum', 'count'])
    gid = ids_o.index.values; out = []
    for _ in range(B):
        s = rng.choice(gid, len(gid)); o = ids_o.loc[s]; dd = ids_d.loc[s]
        out.append(o['sum'].sum() / o['count'].sum() - dd['sum'].sum() / dd['count'].sum())
    return np.array(out)
bs, bl = boot('SF'), boot('LAC'); mb = 0.5 * (bl - bs) * 61.6 + 1.5; pb_ = 1 - norm.cdf(mb / 13.5)
print('  P(SF) 80%', np.percentile(pb_, [10, 90]).round(3), 'P(SF por 14+)', round(norm.sf(14, -m0, 13.5), 3), 'P(LAC gana)', round(norm.cdf(m0 / 13.5), 3))
# pitagórica: ¿Chargers 2-11 con mala suerte? binomial con p pitagórica
for t in ['SF', 'LAC']:
    r = rec(t); pp_ = r['pyth'] / r['n']
    print(' ', t, 'V', r['W'], 'pyth', r['pyth'], 'P(≤W|pyth)' if t == 'LAC' else 'P(≥W|pyth)',
          round(binom.cdf(r['W'], r['n'], pp_), 3) if t == 'LAC' else round(binom.sf(r['W'] - 1, r['n'], pp_), 3), 'one-score', r['one'])
# validación modelo v0 fuera de muestra en 2026: predicción con EPA hasta semana anterior
res = []
for wk in range(5, 15):
    pw = pb[pb.week < wk]; o = pw.groupby('posteam').epa.mean(); dd = pw.groupby('defteam').epa.mean(); nt = o - dd
    for _, x in g[g.week == wk].iterrows():
        mm = 0.5 * (nt[x.home_team] - nt[x.away_team]) * 61.6 + 1.5; pr = norm.cdf(mm / 13.5)
        if x.home_score == x.away_score: continue
        res.append((pr, int(x.home_score > x.away_score)))
res = np.array(res); acc = ((res[:, 0] > .5) == res[:, 1]).mean(); br = ((res[:, 0] - res[:, 1]) ** 2).mean()
k = (res[:, 0] >= .75) | (res[:, 0] <= .25)
print('  v0 OOS sem 5-14 n', len(res), 'aciertos', round(acc, 3), 'Brier', round(br, 3), 'fav 75%+ n', k.sum(), 'aciertos', round(((res[k, 0] > .5) == res[k, 1]).mean(), 3))
