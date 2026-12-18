"""xGol 18 dic. Resumen jue 17 dic (3 probabilidades publicadas en portadas_1217: SF@LAC, DAL@PHI, ATL@DEN) + 4 ideas (18–20 dic).
Sin xgol-data (repo privado no adjuntado en esta corrida).
Resultados 17 dic: CBS/AP (PHI 111-108 DAL), ESPN + JOX (ATL 122-115 en DEN), ESPN + 49erswebzone (SF 31-21 en LAC), ESPN (POR 108-100 en IND, sin probabilidad publicada).
Bajas vie 18: TalkBasket (8:15 a.m. ET 18 dic) + KFAN/Fastbreak Journal (Edwards fuera). NFL: nflverse games.csv + pbp 2026 (hasta sem. 15 jueves).
PL: tabla antes de la J16 — Sport News Africa (17 dic; solo DG, sin GF/GC)."""
import numpy as np, re, os
import pandas as pd
from scipy.stats import norm, binom, poisson
rng = np.random.default_rng(1218)
# ---------------- Resumen jueves 17: (favorito, P(fav), acierto)
G = [('SF@LAC', 'SF', .787, 1, '31-21'), ('DAL@PHI', 'PHI', .700, 1, '111-108'), ('ATL@DEN', 'DEN', .670, 0, 'ATL 122-115')]
p = np.array([g[2] for g in G]); h = np.array([g[3] for g in G])
d = np.array([1.])
for q in p: d = np.convolve(d, [1 - q, q])
print('jue', h.sum(), 'de', len(p), 'esp', p.sum().round(2), 'Brier', ((p - h) ** 2).mean().round(3), 'P(k)', d.round(3), 'P(3 de 3)', p.prod().round(3))
for g in G: print('  ', g[0], g[1], g[2], 'Brier', round((g[2] - g[3]) ** 2, 3))
# acumulado NBA (60 del 30 nov al 16 dic) + 2 NBA del 17
W = np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741,.537,.605,.404,.56,.589,.381,.565,.661,.516,.757,.577,.525,.636,.44,.555,
              .796,.523,.666,.686,.569,.531,.642,.585, .61,.58,.784,.75,.624, .64,.749,.542,.623,.738, .70,.52,
              .858,.547,.602,.554,.511,.536,.599,.574,.675,.861,.581,.840,.656])
H = np.array([0,0,1,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,1,1,1,1,0,1,1,0, 1,1,0,0,0,1,1,0, 1,1,1,1,1, 1,1,0,1,1, 1,1,
              1,1,0,0,0,1,1,1,1,1,1,1,0])
assert len(W) == len(H) == 60 and H.sum() == 37
W = np.r_[W, .700, .670]; H = np.r_[H, 1, 0]
d = np.array([1.])
for q in W: d = np.convolve(d, [1 - q, q])
print('acum NBA', H.sum(), 'de', len(W), 'esp', W.sum().round(1), '80%', np.searchsorted(d.cumsum(), [.1, .9]),
      'Brier', ((W - H) ** 2).mean().round(3))
for lo, hi in [(0, .5), (.5, .6), (.6, .7), (.7, 1)]:
    k = (W >= lo) & (W < hi); print(' ', lo, hi, 'n', k.sum(), 'dijimos', W[k].mean().round(3), 'pasó', H[k].mean().round(3), H[k].sum())
z = (H.sum() - W.sum()) / np.sqrt((W * (1 - W)).sum()); print('  z', round(z, 2), 'p', round(2 * norm.sf(abs(z)), 3))
k = W >= .7; print('  70%+ P(todos | calibrado)', W[k].prod().round(3), 'n', k.sum(), H[k].sum())
# ---------------- Tabla NBA (ideas_1217 + 16 dic) + 17 dic
S = '''SAS 22 5 117.2 107.0;LAL 19 6 117.2 111.7;MIN 20 7 116.0 107.2;HOU 19 7 117.8 109.7;BOS 18 8 112.3 102.8;MIA 17 8 119.0 116.5;MEM 18 9 116.3 109.0;
PHI 18 9 111.3 112.3;DET 15 10 110.7 106.3;ATL 15 10 114.1 112.2;DAL 14 10 113.0 111.6;DEN 14 10 115.5 115.9;POR 15 11 113.8 110.9;GSW 14 11 113.4 113.0;
ORL 13 11 109.3 108.8;NYK 14 12 109.3 106.3;OKC 13 12 113.2 110.7;PHX 11 14 112.6 114.7;TOR 10 15 112.7 111.9;IND 10 15 113.3 114.1;CHI 10 15 114.5 119.9;
CLE 10 16 114.8 117.9;BKN 9 16 110.9 116.4;WAS 9 17 108.9 115.8;NOP 8 19 114.3 120.0;CHA 7 17 102.7 109.5;UTA 7 20 110.6 115.9;LAC 5 19 109.3 115.2;
MIL 5 22 110.0 120.6;SAC 3 21 106.3 118.6'''
T = {}
for x in S.replace('\n', '').split(';'):
    a, w, l, pf, pa = x.split(); T[a] = [int(w), int(l), float(pf) - float(pa)]
R16 = [('WAS',114,'BOS',119),('DAL',124,'BKN',118),('UTA',96,'CHI',131),('LAC',86,'CHA',109),('PHX',120,'DET',108),('MIL',111,'HOU',122),
       ('GSW',106,'IND',129),('MIA',106,'MEM',113),('LAL',121,'MIN',118),('NYK',114,'NOP',113),('SAC',102,'OKC',113),('CLE',130,'ORL',112),('SAS',106,'TOR',93)]
R17 = [('DAL',108,'PHI',111),('ATL',122,'DEN',115),('POR',108,'IND',100)]
for a, sa, hm, sh in R16 + R17:
    for t, m in [(hm, sh - sa), (a, sa - sh)]:
        n0 = T[t][0] + T[t][1]; T[t][2] = (n0 * T[t][2] + m) / (n0 + 1); T[t][0 if m > 0 else 1] += 1
for t, r in dict(PHI=(19, 9), DAL=(15, 11), ATL=(16, 10), DEN=(14, 11)).items(): assert tuple(T[t][:2]) == r, (t, T[t][:2])
src = open('models/nba_srs_1119.py').read(); w = eval(re.search(r'W25=(\{.*?\})', src, re.S).group(1))
nm = {"Hawks":"ATL","Celtics":"BOS","Nets":"BKN","Hornets":"CHA","Bulls":"CHI","Cavaliers":"CLE","Mavericks":"DAL","Nuggets":"DEN","Pistons":"DET","Warriors":"GSW","Rockets":"HOU","Pacers":"IND","Clippers":"LAC","Lakers":"LAL","Grizzlies":"MEM","Heat":"MIA","Bucks":"MIL","Timberwolves":"MIN","Pelicans":"NOP","Knicks":"NYK","Thunder":"OKC","Magic":"ORL","76ers":"PHI","Suns":"PHX","Trail Blazers":"POR","Kings":"SAC","Spurs":"SAS","Raptors":"TOR","Jazz":"UTA","Wizards":"WAS"}
W25 = {nm[k]: v for k, v in w.items()}
K, HA, SIG = 16, 2.0, 14.7
n = lambda t: T[t][0] + T[t][1]
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}
se = lambda t: SIG / np.sqrt(n(t) + K)
N = 200000
def game(hm, aw, adj=0, adjs=None):
    m = Q[hm] - Q[aw] + HA + adj + (adjs if adjs is not None else 0) + rng.normal(0, np.hypot(se(hm), se(aw)), N)
    sc = m + rng.normal(0, SIG, N); pr = (sc > 0).mean(); i = np.percentile(norm.cdf(m / SIG), [10, 90])
    return pr, i, sc
mc = lambda pr, v: np.where(rng.random(N) < pr, v, 0)
print('\n2) Noche de 12 (vie 18). Supuestos de bajas en puntos (+ favorece al local)')
games = [('TOR', 'GSW', -5 + 1.5, mc(.5, 3), 'TOR sin Leonard ni Barnes −5; GSW sin Butler +1.5; Curry duda 50% +3'),
         ('WAS', 'NYK', 0, None, ''),
         ('CHA', 'OKC', 6 - 2.5, None, 'OKC sin Holmgren, J. Williams, Caruso, Wallace +6; CHA sin Knueppel y White −2.5'),
         ('DET', 'CLE', -4, None, 'DET sin Cunningham −4'),
         ('BKN', 'ORL', 5, None, 'ORL sin Banchero ni F. Wagner +5'),
         ('BOS', 'UTA', 0, mc(.5, -1), 'Pritchard duda'),
         ('SAS', 'CHI', -2, None, 'SAS sin Fox −2'),
         ('MEM', 'HOU', -1.5, None, 'MEM sin Jerome ni Boozer −1.5'),
         ('MIA', 'LAC', 1, None, 'LAC sin Beal +1'),
         ('MIN', 'LAL', -5, mc(.5, 5), 'MIN sin Edwards −5; Dončić duda 50% +5'),
         ('MIL', 'PHX', -2 + 1, mc(.5, -2), 'MIL sin Turner −2; PHX sin M. Williams +1; Herro duda'),
         ('NOP', 'SAC', 1.5, None, 'SAC sin K. Murray +1.5')]
fav = []
for hm, aw, adj, adjs, lab in games:
    pr, i, sc = game(hm, aw, adj, adjs)
    f, pf, lo, hi = (hm, pr, i[0], i[1]) if pr >= .5 else (aw, 1 - pr, 1 - i[1], 1 - i[0])
    fav.append((f, hm, aw, pf)); print(f'  {aw}@{hm}: fav {f} {pf:.3f} 80% {lo:.2f}-{hi:.2f}  {lab}  ({T[aw][:2]} en {T[hm][:2]})')
pf = np.array([x[3] for x in fav]); d = np.array([1.])
for q in pf: d = np.convolve(d, [1 - q, q])
print('  esperados', pf.sum().round(2), '80%', np.searchsorted(d.cumsum(), [.1, .9]), 'moda', d.argmax(), 'P(moda)', d.max().round(3),
      'P(12 de 12)', pf.prod().round(5), '≈ 1 en', int(round(1 / pf.prod())), 'P(≥10)', d[10:].sum().round(3))
print('  dist', {k: round(v, 3) for k, v in enumerate(d)})
# sin ajustes por bajas
pf0 = []
for hm, aw, *_ in games:
    pr, _, _ = game(hm, aw, 0); pf0.append(max(pr, 1 - pr))
print('  esperados sin bajas', np.sum(pf0).round(2))
# OKC campeón sin 4: calidad vs récord
for t in ['OKC', 'CHA', 'MIN', 'LAL']:
    print(' ', t, T[t][:2], 'dif', round(T[t][2], 2), 'calidad', round(Q[t], 2), 'V25', W25[t])
pr, i, sc = game('CHA', 'OKC', 0); print('  OKC@CHA completos P(OKC)', round(1 - pr, 3))
pr, i, sc = game('MIN', 'LAL', 0); print('  LAL@MIN sin bajas P(MIN)', round(pr, 3))
pr, i, sc = game('MIN', 'LAL', -5, mc(.5, 5)); print('  LAL@MIN Edwards fuera P(MIN)', round(pr, 3), i.round(3))
# ---------------- NFL
ND = os.environ.get('NFL_DIR', '.')
ga = pd.read_csv(f'{ND}/games.csv')
g = ga[(ga.season == 2026) & ga.home_score.notna() & (ga.game_type == 'REG')]
pb = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['game_id', 'week', 'posteam', 'defteam', 'epa', 'play_type', 'pass', 'rush', 'success', 'sack', 'qb_dropback', 'season_type', 'interception', 'fumble_lost'])
pb = pb[pb.play_type.isin(['pass', 'run']) & pb.epa.notna() & (pb.season_type == 'REG')]
off = pb.groupby('posteam').epa.mean(); de = pb.groupby('defteam').epa.mean(); net = off - de
def rec(t):
    gg = g[(g.home_team == t) | (g.away_team == t)]
    pf_ = np.where(gg.home_team == t, gg.home_score, gg.away_score); pa_ = np.where(gg.home_team == t, gg.away_score, gg.home_score)
    mg = pf_ - pa_; one = np.abs(mg) <= 8
    pyth = (pf_.sum() ** 2.37) / (pf_.sum() ** 2.37 + pa_.sum() ** 2.37) * len(gg)
    return dict(W=(mg > 0).sum(), L=(mg < 0).sum(), T=(mg == 0).sum(), PF=pf_.sum(), PA=pa_.sum(), dif=mg.mean().round(1), pyth=round(pyth, 1),
                one=f'{(mg[one] > 0).sum()}-{(mg[one] < 0).sum()}', n=len(gg))
def boot(t, B=4000):
    io = pb[pb.posteam == t].groupby('game_id').epa.agg(['sum', 'count']); idd = pb[pb.defteam == t].groupby('game_id').epa.agg(['sum', 'count'])
    gid = io.index.values; out = []
    for _ in range(B):
        s = rng.choice(gid, len(gid)); o = io.loc[s]; dd = idd.loc[s]
        out.append(o['sum'].sum() / o['count'].sum() - dd['sum'].sum() / dd['count'].sum())
    return np.array(out)
def nfl(aw, hm):
    print(f'\n{aw}@{hm}')
    for t in [aw, hm]:
        r = rec(t); pp = pb[pb.posteam == t]; dp_ = pb[pb.defteam == t]
        print(' ', t, {k: v for k, v in r.items()}, 'EPA of', round(off[t], 3), 'def', round(de[t], 3), 'net', round(net[t], 3), 'rank', int((net > net[t]).sum() + 1),
              '\n     pase of', round(pp[pp['pass'] == 1].epa.mean(), 3), 'carrera of', round(pp[pp.rush == 1].epa.mean(), 3),
              'pase def', round(dp_[dp_['pass'] == 1].epa.mean(), 3), 'carrera def', round(dp_[dp_.rush == 1].epa.mean(), 3),
              'éxito of', round(pp.success.mean(), 3), 'capt %', round(pp[pp.qb_dropback == 1].sack.mean(), 3), 'capt def %', round(dp_[dp_.qb_dropback == 1].sack.mean(), 3),
              'pérdidas of', int(pp.interception.sum() + pp.fumble_lost.sum()), 'recuperadas def', int(dp_.interception.sum() + dp_.fumble_lost.sum()))
        pp_ = r['pyth'] / r['n']; print('     P(≥W | pitagórica)', round(binom.sf(r['W'] - 1, r['n'], pp_), 3))
    m0 = 0.5 * (net[hm] - net[aw]) * 61.6 + 1.5; ph = norm.cdf(m0 / 13.5)
    bh, ba = boot(hm), boot(aw); mb = 0.5 * (bh - ba) * 61.6 + 1.5; pbh = norm.cdf(mb / 13.5)
    sims = m0 + rng.normal(0, 13.5, N)
    print('  margen', hm, round(m0, 2), 'P(', hm, ')', round(ph, 3), '80%', np.percentile(pbh, [10, 90]).round(3), 'P(≤3 pts)', (abs(sims) <= 3).mean().round(3), 'P(≤8)', (abs(sims) <= 8).mean().round(3))
    return ph
p_buf = nfl('CHI', 'BUF'); print('  mercado (BUF por 3, σ13.5): P(BUF)', round(norm.cdf(3 / 13.5), 3))
p_min = nfl('DET', 'MIN')
# Prueba: duelos de 11-2+ vs 11-2+ y duelos divisionales: ¿el local gana más de lo esperado por el mercado? 2010–2025
h0 = ga[(ga.season.between(2010, 2025)) & (ga.game_type == 'REG') & ga.spread_line.notna() & ga.home_score.notna()].copy()
h0['ph'] = norm.cdf(h0.spread_line / 13.5); h0['hw'] = (h0.home_score > h0.away_score).astype(float); h0.loc[h0.home_score == h0.away_score, 'hw'] = .5
for lab, k in [('divisional', h0.div_game == 1), ('no divisional', h0.div_game == 0)]:
    x = h0[k]; dl = x.hw.mean() - x.ph.mean(); sd = np.sqrt((x.ph * (1 - x.ph)).sum()) / len(x)
    print(' ', lab, 'n', len(x), 'local gana', x.hw.mean().round(3), 'esperado', x.ph.mean().round(3), 'z', round(dl / sd, 2), 'p', round(2 * norm.sf(abs(dl / sd)), 3))
    x2 = x[(x.ph > .4) & (x.ph < .6)]; print('    parejos (40-60%) n', len(x2), 'local', x2.hw.mean().round(3), 'esp', x2.ph.mean().round(3))
# récord previo de ambos ≥ .75 en sem 12+: ¿gana el local?
rows = []
for s in range(2010, 2026):
    gs = ga[(ga.season == s) & (ga.game_type == 'REG') & ga.home_score.notna()].sort_values('gameday')
    wl = {}
    for _, x in gs.iterrows():
        a, hh = wl.get(x.away_team, [0, 0]), wl.get(x.home_team, [0, 0])
        if x.week >= 12 and sum(a) >= 10 and sum(hh) >= 10 and a[0] / sum(a) >= .75 and hh[0] / sum(hh) >= .75 and not pd.isna(x.spread_line):
            rows.append((x.game_id, x.home_score > x.away_score, norm.cdf(x.spread_line / 13.5), abs(x.home_score - x.away_score)))
        hs, as_ = x.home_score, x.away_score
        wl.setdefault(x.home_team, [0, 0]); wl.setdefault(x.away_team, [0, 0])
        if hs != as_:
            wl[x.home_team][0 if hs > as_ else 1] += 1; wl[x.away_team][0 if as_ > hs else 1] += 1
r_ = np.array([(a, b, c) for _, a, b, c in rows], float)
print('  duelos de ≥75% (sem 12+) n', len(r_), 'local gana', r_[:, 0].mean().round(3), 'esperado', r_[:, 1].mean().round(3),
      'p', round(2 * norm.sf(abs(r_[:, 0].mean() - r_[:, 1].mean()) / (np.sqrt((r_[:, 1] * (1 - r_[:, 1])).sum()) / len(r_))), 3),
      'margen ≤8', (r_[:, 2] <= 8).mean().round(3))
# v0 OOS 2026 sem 5–15
res = []
for wk in range(5, 16):
    pw = pb[pb.week < wk]; o = pw.groupby('posteam').epa.mean(); dd = pw.groupby('defteam').epa.mean(); nt = o - dd
    for _, x in g[g.week == wk].iterrows():
        if x.home_score == x.away_score: continue
        mm = 0.5 * (nt[x.home_team] - nt[x.away_team]) * 61.6 + 1.5; res.append((norm.cdf(mm / 13.5), int(x.home_score > x.away_score)))
res = np.array(res); print('  v0 OOS n', len(res), 'aciertos', round(((res[:, 0] > .5) == res[:, 1]).mean(), 3), 'Brier', round(((res[:, 0] - res[:, 1]) ** 2).mean(), 3))
# ---------------- PL: Man City – Hull (sáb 19, 15:00 UK = 9:00 CDMX). Europa v0 con DG (sin GF/GC: μ goles = 2.8 supuesto)
PL = {'Arsenal':(15,10,4,1,13,34),'Man City':(15,8,4,3,10,28),'Brighton':(15,8,3,4,17,27),'Liverpool':(15,7,5,3,6,26),'Brentford':(15,6,7,2,15,25),
      'Hull':(15,6,6,3,7,24),'Leeds':(15,6,6,3,7,24),'Chelsea':(15,7,2,6,3,23),'Aston Villa':(15,5,7,3,4,22),'Newcastle':(15,6,4,5,1,22),
      'Bournemouth':(15,6,4,5,0,22),'Tottenham':(15,5,5,5,1,20),'Everton':(15,4,6,5,-4,18),'Nottingham Forest':(15,3,6,6,-5,15),'Coventry':(15,5,0,10,-17,15),
      'Fulham':(15,2,7,6,-5,13),'Sunderland':(15,3,4,8,-11,13),'Ipswich':(15,3,3,9,-13,12),'Man Utd':(15,2,5,8,-13,11),'Crystal Palace':(15,3,2,10,-16,11)}
assert all(v[1] * 3 + v[2] == v[5] and sum(v[1:4]) == v[0] for v in PL.values()) and sum(v[4] for v in PL.values()) == 0
M = 2.8
def match(h, a, Kk=8, HADV=.30, NN=400000, seed=1218):
    r = {k: v[4] / (v[0] + Kk) for k, v in PL.items()}; b = 2 / M; hh = HADV / M; dd = r[h] - r[a]
    lh = M / 2 * np.exp(b * dd / 2 + hh); la = M / 2 * np.exp(-b * dd / 2 - hh)
    rr = np.random.default_rng(seed); x = rr.poisson(lh, NN); y = rr.poisson(la, NN); return lh, la, (x > y).mean(), (x == y).mean(), (x < y).mean(), x, y
for h_, a_ in [('Man City', 'Hull'), ('Liverpool', 'Tottenham'), ('Arsenal', 'Man Utd')]:
    lh, la, pw, pd_, pl, x, y = match(h_, a_)
    print(f'\n{h_}–{a_}: goles {lh:.2f}-{la:.2f} L {pw:.3f} E {pd_:.3f} V {pl:.3f} | {a_} no pierde {(1 - pw):.3f} | {h_} sin recibir {(y == 0).mean():.3f}')
    for Kk, H_ in [(0, .3), (16, .3), (8, 0), (8, .5)]:
        r = match(h_, a_, Kk, H_, NN=100000, seed=3); print('  sens K', Kk, 'loc', H_, 'L', round(r[2], 3), 'E', round(r[3], 3), 'V', round(r[4], 3))
    rr = np.random.default_rng(9); WW = []
    for i in range(2000):  # incertidumbre: DG con error Poisson (σ ≈ √(goles totales) ≈ √(2.8×15)=6.5)
        dh = PL[h_][4] + rr.normal(0, 6.5); da = PL[a_][4] + rr.normal(0, 6.5)
        rh = dh / 23; ra = da / 23; b = 2 / M; dd = rh - ra
        lh2 = M / 2 * np.exp(b * dd / 2 + .3 / M); la2 = M / 2 * np.exp(-b * dd / 2 - .3 / M)
        sk = np.subtract.outer(np.arange(11), np.arange(11)); pm = np.outer(poisson.pmf(np.arange(11), lh2), poisson.pmf(np.arange(11), la2))
        WW.append(pm[sk > 0].sum())
    print('  80% L', np.percentile(WW, [10, 90]).round(3))
# Hull: puntos vs los que da su DG (regresión a la media). Puntos esperados ≈ 1.37 + 0.065·DG por partido (supuesto lineal; ver nota) → contraste simple
# Relación pts/partido ~ DG/partido en esta tabla (ajuste propio, n = 20)
X = np.array([v[4] / v[0] for v in PL.values()]); Y = np.array([v[5] / v[0] for v in PL.values()])
bb, aa = np.polyfit(X, Y, 1); res_ = Y - (aa + bb * X); s_ = res_.std(ddof=2)
for t in ['Hull', 'Man City', 'Arsenal', 'Brentford', 'Brighton', 'Coventry']:
    e = (aa + bb * PL[t][4] / 15) * 15; print(' ', t, 'pts', PL[t][5], 'esperados por DG', round(e, 1), 'residuo', round(PL[t][5] - e, 1), 'z', round((PL[t][5] / 15 - aa - bb * PL[t][4] / 15) / s_, 2))
print('  ajuste pts/p = ', round(aa, 3), '+', round(bb, 3), '× DG/p ; r', round(np.corrcoef(X, Y)[0, 1], 3))
