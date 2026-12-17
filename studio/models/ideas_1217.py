"""xGol 17 dic. Resumen mié 16 dic (13 partidos NBA, idea «noche de 13» de portadas_1216) + 4 ideas (17–18 dic).
Sin xgol-data (repo privado no adjuntado en esta corrida).
Resultados: Basketball-Reference boxscores 16 dic (actualizado 17 dic 5:06). Tabla: champsorchumps (hasta 15 dic) + márgenes del 16.
Bajas: Athlon (ATL-DEN, 17 dic), iHeart (DAL-PHI, POR-IND, 17 dic), 49erswebzone/SI (SF-LAC, 16 dic).
NFL: nflverse games.csv + play_by_play_2026 (semanas 1–14). NFL_DIR = carpeta con games.csv y pbp.csv.gz."""
import numpy as np, re, os
import pandas as pd
from scipy.stats import norm, binom
rng = np.random.default_rng(1217)
# ---------------- Resumen miércoles 16 (favorito, local, visita, P(fav), acierto, marcador)
G = [('BOS','BOS','WAS',.858,1,'119-114'), ('CHA','CHA','LAC',.547,1,'109-86'), ('DET','DET','PHX',.602,0,'PHX 120-108'),
     ('GSW','IND','GSW',.554,0,'IND 129-106'), ('ORL','ORL','CLE',.511,0,'CLE 130-112'), ('DAL','BKN','DAL',.536,1,'124-118'),
     ('SAS','TOR','SAS',.599,1,'106-93'), ('MEM','MEM','MIA',.574,1,'113-106'), ('NYK','NOP','NYK',.675,1,'114-113'),
     ('OKC','OKC','SAC',.861,1,'113-102'), ('CHI','CHI','UTA',.581,1,'131-96'), ('HOU','HOU','MIL',.840,1,'122-111'),
     ('MIN','MIN','LAL',.656,0,'LAL 121-118')]
p = np.array([g[3] for g in G]); h = np.array([g[4] for g in G])
d = np.array([1.])
for q in p: d = np.convolve(d, [1 - q, q])
print('mié', h.sum(), 'de', len(p), 'esp', p.sum().round(2), 'Brier', ((p - h) ** 2).mean().round(3), '80%', np.searchsorted(d.cumsum(), [.1, .9]),
      'P(=9)', d[9].round(3), 'P(≥9)', d[9:].sum().round(3), 'moda', d.argmax())
for lo, hi in [(.5, .6), (.6, .7), (.7, 1)]:
    k = (p >= lo) & (p < hi); print('  noche', lo, hi, k.sum(), h[k].sum())
W = np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741,.537,.605,.404,.56,.589,.381,.565,.661,.516,.757,.577,.525,.636,.44,.555,
              .796,.523,.666,.686,.569,.531,.642,.585, .61,.58,.784,.75,.624, .64,.749,.542,.623,.738, .70,.52])
H = np.array([0,0,1,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,1,1,1,1,0,1,1,0, 1,1,0,0,0,1,1,0, 1,1,1,1,1, 1,1,0,1,1, 1,1])
assert len(W) == len(H) == 47 and H.sum() == 28
W = np.r_[W, p]; H = np.r_[H, h]
d = np.array([1.])
for q in W: d = np.convolve(d, [1 - q, q])
print('acum', H.sum(), 'de', len(W), 'esp', W.sum().round(1), '80%', np.searchsorted(d.cumsum(), [.1, .9]),
      'Brier', ((W - H) ** 2).mean().round(3), 'esp', (W * (1 - W)).mean().round(3))
for lo, hi in [(0, .5), (.5, .6), (.6, .7), (.7, 1)]:
    k = (W >= lo) & (W < hi); print(' ', lo, hi, 'n', k.sum(), 'dijimos', W[k].mean().round(3), 'pasó', H[k].mean().round(3), H[k].sum())
# z de calibración global (Spiegelhalter-like: aciertos vs esperados)
z = (H.sum() - W.sum()) / np.sqrt((W * (1 - W)).sum()); print('  z aciertos', round(z, 2), 'p', round(2 * norm.sf(abs(z)), 3))
# ---------------- Tabla NBA (champsorchumps hasta 15 dic) + márgenes 16 dic
S = '''SAS 22 5 117.2 107.0;LAL 19 6 117.2 111.7;MIN 20 7 116.0 107.2;HOU 19 7 117.8 109.7;BOS 18 8 112.3 102.8;MIA 17 8 119.0 116.5;MEM 18 9 116.3 109.0;
PHI 18 9 111.3 112.3;DET 15 10 110.7 106.3;ATL 15 10 114.1 112.2;DAL 14 10 113.0 111.6;DEN 14 10 115.5 115.9;POR 15 11 113.8 110.9;GSW 14 11 113.4 113.0;
ORL 13 11 109.3 108.8;NYK 14 12 109.3 106.3;OKC 13 12 113.2 110.7;PHX 11 14 112.6 114.7;TOR 10 15 112.7 111.9;IND 10 15 113.3 114.1;CHI 10 15 114.5 119.9;
CLE 10 16 114.8 117.9;BKN 9 16 110.9 116.4;WAS 9 17 108.9 115.8;NOP 8 19 114.3 120.0;CHA 7 17 102.7 109.5;UTA 7 20 110.6 115.9;LAC 5 19 109.3 115.2;
MIL 5 22 110.0 120.6;SAC 3 21 106.3 118.6'''
T = {}
for x in S.replace('\n', '').split(';'):
    a, w, l, pf, pa = x.split(); T[a] = [int(w), int(l), float(pf) - float(pa)]
assert len(T) == 30
R16 = [('WAS',114,'BOS',119),('DAL',124,'BKN',118),('UTA',96,'CHI',131),('LAC',86,'CHA',109),('PHX',120,'DET',108),('MIL',111,'HOU',122),
       ('GSW',106,'IND',129),('MIA',106,'MEM',113),('LAL',121,'MIN',118),('NYK',114,'NOP',113),('SAC',102,'OKC',113),('CLE',130,'ORL',112),('SAS',106,'TOR',93)]
for a, sa, hm, sh in R16:
    for t, m in [(hm, sh - sa), (a, sa - sh)]:
        n0 = T[t][0] + T[t][1]; T[t][2] = (n0 * T[t][2] + m) / (n0 + 1); T[t][0 if m > 0 else 1] += 1
# comprobar con la tabla de Basketball-Reference (17 dic)
BR = dict(BOS=(19,8),SAS=(23,5),LAL=(20,6),MIN=(20,8),PHI=(18,9),DAL=(15,10),ATL=(15,10),DEN=(14,10),POR=(15,11),IND=(11,15),CLE=(11,16),ORL=(13,12))
for t, r in BR.items(): assert tuple(T[t][:2]) == r, (t, T[t][:2], r)
src = open('studio/models/nba_srs_1119.py').read(); w = eval(re.search(r'W25=(\{.*?\})', src, re.S).group(1))
nm = {"Hawks":"ATL","Celtics":"BOS","Nets":"BKN","Hornets":"CHA","Bulls":"CHI","Cavaliers":"CLE","Mavericks":"DAL","Nuggets":"DEN","Pistons":"DET","Warriors":"GSW","Rockets":"HOU","Pacers":"IND","Clippers":"LAC","Lakers":"LAL","Grizzlies":"MEM","Heat":"MIA","Bucks":"MIL","Timberwolves":"MIN","Pelicans":"NOP","Knicks":"NYK","Thunder":"OKC","Magic":"ORL","76ers":"PHI","Suns":"PHX","Trail Blazers":"POR","Kings":"SAC","Spurs":"SAS","Raptors":"TOR","Jazz":"UTA","Wizards":"WAS"}
W25 = {nm[k]: v for k, v in w.items()}
K, HA, SIG, B2B = 16, 2.0, 14.7, -2.1
n = lambda t: T[t][0] + T[t][1]
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}
se = lambda t: SIG / np.sqrt(n(t) + K)
rank = sorted(Q, key=Q.get, reverse=True)
N = 200000
def info(t):
    print(' ', t, T[t][:2], 'dif', round(T[t][2], 2), 'calidad', round(Q[t], 2), 'rank', rank.index(t) + 1, 'V25', W25[t])
def game(hm, aw, adj=0, lab=''):
    m = Q[hm] - Q[aw] + HA + adj + rng.normal(0, np.hypot(se(hm), se(aw)), N)
    sc = m + rng.normal(0, SIG, N); pr = (sc > 0).mean()
    i = np.percentile(norm.cdf(m / SIG), [10, 90])
    print(f'  {aw}@{hm} {lab}: P({hm})', round(pr, 3), 'margen', round(np.mean(m), 1), '80%', i.round(3), 'P(≤5)', (abs(sc) <= 5).mean().round(3))
    return pr, sc
print('ranking', [(t, round(Q[t], 1)) for t in rank[:10]])
# 1) DAL @ PHI (jue 17, 19:00 ET = 18:00 CDMX). DAL: 2.ª noche (ganó en BKN el 16), sin Washington ni Lively (supuesto −3); Irving día a día.
print('\n1) DAL@PHI'); info('PHI'); info('DAL')
game('PHI', 'DAL', 0, 'completos, sin cansancio')
p1, sc1 = game('PHI', 'DAL', -B2B + 3, 'DAL B2B + sin Washington/Lively')
# Regresión a la media: récord de PHI vs su diferencia de puntos (pitagórica NBA exp 14)
for t in ['PHI', 'DAL', 'ATL', 'DEN']:
    pg = norm.cdf(T[t][2] / 12.0)   # P(ganar) dado margen promedio, σ partido ≈ 12 (margen real vs esperado)
    print(' ', t, 'V reales', T[t][0], 'V esperadas por puntos', round(pg * n(t), 1), 'P(≥V | puntos)', round(binom.sf(T[t][0] - 1, n(t), pg), 4))
# PHI: proyección resto de temporada MC
rem = 82 - n('PHI'); qs = Q['PHI'] + rng.normal(0, se('PHI'), 20000); fw = T['PHI'][0] + rng.binomial(rem, norm.cdf(qs / SIG))
print('  PHI V final', fw.mean().round(1), np.percentile(fw, [10, 90]), 'ritmo actual', round(T['PHI'][0] / n('PHI') * 82, 1))
# 2) ATL @ DEN (jue 17, 21:00 ET = 20:00 CDMX). ATL sin J. Johnson ni McCollum (supuesto −5). DEN sin S. Jones.
print('\n2) ATL@DEN'); info('DEN'); info('ATL')
game('DEN', 'ATL', 0, 'completos')
p2, sc2 = game('DEN', 'ATL', 5, 'ATL sin Johnson y McCollum')
game('DEN', 'ATL', 3, 'sensibilidad −3'); game('DEN', 'ATL', 7, 'sensibilidad −7')
print('  DEN defensa permitida', 115.9, '→ con 16 dic sin juego; ATL ataque', 114.1)
# 3) LAL @ MIN (vie 18, 20:00 ET = 19:00 CDMX): revancha en el mismo lugar 48 h después.
print('\n3) LAL@MIN vie'); info('MIN'); info('LAL')
p3, sc3 = game('MIN', 'LAL', 0, 'revancha')
# ¿cuánto mueve el miércoles? calidad sin el partido del 16
T2 = {t: list(v) for t, v in T.items()}
for t, m in [('MIN', -3), ('LAL', 3)]:
    n1 = n(t); T2[t][2] = (n1 * T[t][2] - m) / (n1 - 1)
Qm = (n('MIN') - 1) * T2['MIN'][2] / (n('MIN') - 1 + K) + K * .9 * (W25['MIN'] - 41) / 2.7 / (n('MIN') - 1 + K)
Ql = (n('LAL') - 1) * T2['LAL'][2] / (n('LAL') - 1 + K) + K * .9 * (W25['LAL'] - 41) / 2.7 / (n('LAL') - 1 + K)
pm = norm.cdf((Qm - Ql + HA) / np.hypot(SIG, np.hypot(se('MIN'), se('LAL'))))
print('  P(MIN) antes del miércoles', round(pm, 3), 'ahora', round(p3, 3), 'Δ', round(p3 - pm, 3))
# P(MIN) el miércoles era 0.656 con Dončić 50% duda. Probabilidad de que LAL gane ambos (desde antes del miércoles)
print('  P(LAL gana los 2) desde el martes', round((1 - .656) * (1 - p3), 3), 'P(split)', round(.656 * (1 - p3) + (1 - .656) * p3, 3))
# 4) Viernes 18: 12 partidos (legz) — sólo informativo
# ---------------- NFL: SF @ LAC + prueba «jueves»
ND = os.environ.get('NFL_DIR', '.')
ga = pd.read_csv(f'{ND}/games.csv')
g = ga[(ga.season == 2026) & ga.home_score.notna() & (ga.game_type == 'REG')]
pb = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['game_id', 'week', 'posteam', 'defteam', 'epa', 'play_type', 'pass', 'rush', 'success', 'sack', 'qb_dropback', 'season_type'])
pb = pb[pb.play_type.isin(['pass', 'run']) & pb.epa.notna() & (pb.season_type == 'REG')]
off = pb.groupby('posteam').epa.mean(); de = pb.groupby('defteam').epa.mean(); net = off - de
m0 = 0.5 * (net['LAC'] - net['SF']) * 61.6 + 1.5; print('\nSF@LAC margen LAC', round(m0, 2), 'P(SF)', round(1 - norm.cdf(m0 / 13.5), 3),
    'rank SF', int((net > net['SF']).sum() + 1), 'rank LAC', int((net > net['LAC']).sum() + 1))
for t in ['SF', 'LAC']:
    gg = g[(g.home_team == t) | (g.away_team == t)]; pf_ = np.where(gg.home_team == t, gg.home_score, gg.away_score); pa_ = np.where(gg.home_team == t, gg.away_score, gg.home_score)
    mg = pf_ - pa_; l3 = gg.sort_values('gameday').tail(3); 
    print(' ', t, 'V', (mg > 0).sum(), 'D', (mg < 0).sum(), 'dif/p', mg.mean().round(1), 'EPA of', round(off[t], 3), 'def', round(de[t], 3))
# Prueba: ¿los favoritos fallan más en jueves? 2010–2025, temporada regular, favoritos por el mercado (σ 13.5)
h0 = ga[(ga.season.between(2010, 2025)) & (ga.game_type == 'REG') & ga.spread_line.notna() & ga.home_score.notna() & (ga.spread_line != 0)].copy()
h0['pf'] = norm.cdf(h0.spread_line.abs() / 13.5)
h0['fav_win'] = np.where(h0.spread_line > 0, h0.home_score > h0.away_score, h0.away_score > h0.home_score).astype(float)
h0.loc[h0.home_score == h0.away_score, 'fav_win'] = .5
h0['jue'] = h0.weekday == 'Thursday'
h0 = h0[~h0.gameday.str[5:].isin(['11-22','11-23','11-24','11-25','11-26','11-27','11-28'])]  # quitar Acción de Gracias
for lab, k in [('jueves', h0.jue), ('domingo', h0.weekday == 'Sunday')]:
    x = h0[k]; dlt = x.fav_win.mean() - x.pf.mean(); sd = np.sqrt((x.pf * (1 - x.pf)).sum()) / len(x)
    print(' ', lab, 'n', len(x), 'fav gana', x.fav_win.mean().round(3), 'esperado', x.pf.mean().round(3), 'dif', round(dlt, 3), 'z', round(dlt / sd, 2), 'p', round(2 * norm.sf(abs(dlt / sd)), 3))
    for lo in [.75]:
        y = x[x.pf >= lo]; dy = y.fav_win.mean() - y.pf.mean(); sy = np.sqrt((y.pf * (1 - y.pf)).sum()) / len(y)
        print('    fav ≥75%', 'n', len(y), 'gana', y.fav_win.mean().round(3), 'esp', y.pf.mean().round(3), 'z', round(dy / sy, 2), 'p', round(2 * norm.sf(abs(dy / sy)), 3),
              'perdió', int((y.fav_win == 0).sum()))
# jueves: visitante favorito (como SF)
x = h0[h0.jue & (h0.spread_line < 0) & (h0.pf >= .7)]; dx = x.fav_win.mean() - x.pf.mean(); sx = np.sqrt((x.pf * (1 - x.pf)).sum()) / len(x)
print('  jueves visitante fav ≥70% n', len(x), 'gana', x.fav_win.mean().round(3), 'esp', x.pf.mean().round(3), 'z', round(dx / sx, 2), 'p', round(2 * norm.sf(abs(dx / sx)), 3))
# margen vs esperado en jueves (puntos)
h0['res'] = np.where(h0.spread_line > 0, h0.home_score - h0.away_score, h0.away_score - h0.home_score) - h0.spread_line.abs()
for lab, k in [('jueves', h0.jue), ('domingo', h0.weekday == 'Sunday')]:
    x = h0[k]; print(' ', lab, 'margen fav − esperado', x.res.mean().round(2), '±', (x.res.std() / np.sqrt(len(x))).round(2))
# v0 fuera de muestra 2026 sem 5–14
res = []
for wk in range(5, 15):
    pw = pb[pb.week < wk]; o = pw.groupby('posteam').epa.mean(); dd = pw.groupby('defteam').epa.mean(); nt = o - dd
    for _, x in g[g.week == wk].iterrows():
        if x.home_score == x.away_score: continue
        mm = 0.5 * (nt[x.home_team] - nt[x.away_team]) * 61.6 + 1.5; res.append((norm.cdf(mm / 13.5), int(x.home_score > x.away_score)))
res = np.array(res); k = (res[:, 0] >= .75) | (res[:, 0] <= .25)
print('  v0 OOS n', len(res), 'aciertos', round(((res[:, 0] > .5) == res[:, 1]).mean(), 3), 'Brier', round(((res[:, 0] - res[:, 1]) ** 2).mean(), 3),
      'fav 75%+ n', k.sum(), 'aciertos', round(((res[k, 0] > .5) == res[k, 1]).mean(), 3))
