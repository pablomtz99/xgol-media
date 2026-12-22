"""xGol 22 dic. Resumen lun 21 (probabilidades fijadas antes: NE@KC de portadas_1220 (KC 77%) y total 40 de portadas_1221; PHI@CHA (CHA 52%) y
Chelsea–Aston Villa (CHE 44 / E 21 / AVL 36; 3+ goles 76%) de portadas_1221) + 4 ideas (22–24 dic). Sin xgol-data (repo privado no accesible en esta corrida).
Resultados 21 dic: NE 23-20 KC (nflverse games.csv + patriots.com); Hornets 107-96 76ers (NBA.com recap); Chelsea 0-2 Aston Villa (avfc.co.uk, Archysport).
NBA 21 dic con marcador verificado: CHA 107-96 PHI, LAL 109-108 IND, DEN 126-88 LAC (Hoops Nightly). Los otros 7 partidos del lunes no se pudieron verificar:
sus equipos conservan diferencia hasta el 20 dic (ninguno está en las ideas salvo SAS, que se marca)."""
import numpy as np, re, os
import pandas as pd
from scipy.stats import norm, binom, poisson, chi2
rng = np.random.default_rng(1222)
# ---------------- Resumen lunes 21 (probabilidad del favorito)
G = [('Patriots 23-20 Chiefs', .77, 0), ('Hornets 107-96 76ers', .52, 1), ('Chelsea 0-2 Villa', .44, 0)]
p = np.array([g[1] for g in G]); h = np.array([g[2] for g in G])
d = np.array([1.])
for q in p: d = np.convolve(d, [1 - q, q])
print('lun', h.sum(), 'de 3 esp', p.sum().round(2), 'Brier', ((p - h) ** 2).mean().round(3), 'P(k)', d.round(3))
for g in G: print('  ', g, 'Brier', round((g[1] - g[2]) ** 2, 3))
pv = np.array([.44, .21, .36]); print('  Chelsea 3 vías Brier', round(((pv - [0, 0, 1]) ** 2).sum(), 3), '(uniforme 0.667)')
print('  3+ goles 76% → 2 goles: Brier', round(.76 ** 2, 3), '| P(≤2 goles)', .24)
print('  NE@KC total: esperado 40 (80%: 23–57), real 43 → dentro; z', round((43 - 40) / 13.2, 2))
print('  P(NE gana | 23%) → 1 de', round(1 / .23, 1))
# Upsets históricos: KC local con 77% (2010–2025): ¿cuántas veces pierde un favorito de 75–80%? → simplemente 1−p
# ---------------- acumulado NBA
s19 = open('models/resumen_1219_calc.py').read(); src20 = open('models/ideas_1220.py').read()
W = np.array(eval(re.search(r'W = np.array\((\[.*?\])\)', s19, re.S).group(1))); H = np.array(eval(re.search(r'H = np.array\((\[.*?\])\)', s19, re.S).group(1)))
exec(re.search(r'P18 = .*', src20).group(0)); W = np.r_[W, P18, .52, .73, .52]; H = np.r_[H, H18, 0, 1, 1]; assert len(W) == 77 and H.sum() == 46
z = (H.sum() - W.sum()) / np.sqrt((W * (1 - W)).sum()); chi = 0
print('acum NBA', H.sum(), 'de', len(W), 'esp', W.sum().round(2), 'Brier', ((W - H) ** 2).mean().round(3), 'p', round(2 * norm.sf(abs(z)), 2))
for lo, hi in [(0, .5), (.5, .6), (.6, .7), (.7, 1)]:
    k = (W >= lo) & (W < hi); e = W[k].sum(); o = H[k].sum(); chi += (o - e) ** 2 / (W[k] * (1 - W[k])).sum(); print(' ', lo, hi, 'n', k.sum(), 'dijimos', W[k].mean().round(3), 'pasó', H[k].mean().round(3), H[k].sum())
print('  p calibración', round(chi2.sf(chi, 4), 2))
# todo lo fijado del 13 al 21 dic (multideporte): usar solo NBA como acumulado oficial

# ---------------- NBA tabla: ideas_1220 (hasta 19) + 20 dic + 21 dic verificados
a_ = src20.index('# ---------------- NBA: tabla de ideas_1219'); b_ = src20.index("Q = {t: (n(t) * T[t][2]"); exec(src20[a_:b_])
R20 = [('WAS',102,'BKN',105),('HOU',106,'TOR',108),('PHX',105,'MEM',96),('SAC',107,'MIA',119),('UTA',115,'CLE',119),('OKC',120,'ATL',110),
       ('SAS',109,'NOP',96),('DET',115,'BOS',118),('GSW',116,'MIL',101),('IND',132,'LAC',124)]
R21 = [('PHI',96,'CHA',107),('IND',108,'LAL',109),('DEN',126,'LAC',88)]
for a, sa, hm, sh in R20 + R21:
    for t, m in [(hm, sh - sa), (a, sa - sh)]:
        n0 = T[t][0] + T[t][1]; T[t][2] = (n0 * T[t][2] + m) / (n0 + 1); T[t][0 if m > 0 else 1] += 1
# récords verificados (Hoops Nightly 22 dic)
for t, r in dict(PHI=(19, 10), CHA=(10, 18), LAL=(23, 6), DEN=(15, 12), DAL=(16, 11), GSW=(15, 13), HOU=(21, 8), DET=(16, 12), OKC=(15, 13)).items():
    assert tuple(T[t][:2]) == r, (t, T[t])
print('SAS hasta 20 dic', T['SAS'], '(real 25-6 tras MIL; marcador sin verificar)')
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}; rkq = sorted(Q, key=Q.get, reverse=True)
print('nivel', ', '.join(f'{t} {Q[t]:+.1f}' for t in rkq))
def val(t): w, l, dd = T[t]; pw = (41 + 2.7 * dd) / 82; return w, l, round(dd, 2), round(pw * (w + l), 1), pw

# ---- Idea 1: DAL @ GSW (mar 22, 21:30 CDMX). GSW 10-2 en casa, 5-11 fuera (Hoops Nightly).
print('\nDAL', val('DAL'), 'rk', rkq.index('DAL') + 1, '| GSW', val('GSW'), 'rk', rkq.index('GSW') + 1)
hw, hl, aw_, al = 10, 2, 5, 11
# prueba: ¿la diferencia casa−fuera de GSW (83% vs 31% = 52 pts) es más que la localía normal? Liga: local gana ~ 55–58%.
# Nulo: misma fuerza en ambos lados, efecto local estándar. Fuerza GSW ~ promedio (15-13): p_casa = Φ((Q+2)/14.7), p_fuera = Φ((Q−2)/14.7)
pc, pf_ = norm.cdf((Q['GSW'] + 2) / SIG), norm.cdf((Q['GSW'] - 2) / SIG); print('  nulo p_casa', pc.round(3), 'p_fuera', pf_.round(3))
obs = hw / 12 - aw_ / 16
sim = rng.binomial(12, pc, 400000) / 12 - rng.binomial(16, pf_, 400000) / 16; pval = (sim >= obs).mean(); print('  brecha obs', round(obs, 3), 'esperada', round(pc - pf_, 3), 'p (una cola)', pval.round(4))
# ¿Algún equipo de 30 con brecha así? (multiplicidad) ~ 1−(1−p)^30
print('  P(algún equipo de 30 con brecha ≥ obs)', round(1 - (1 - pval) ** 30, 3))
# Fisher exacto
from scipy.stats import fisher_exact
print('  Fisher', fisher_exact([[hw, hl], [aw_, al]]))
# regresión a la media: encogimiento empírico del efecto local de un equipo. Literatura (sd real del efecto local por equipo ≈ 1 pt);
# Bayesiano normal: brecha observada en pts. Usamos varianza binomial: var(brecha) = pc(1-pc)/12 + pf(1-pf)/16
v_noise = pc * (1 - pc) / 12 + pf_ * (1 - pf_) / 16; v_true = (1.0 / SIG * norm.pdf(0) * 2) ** 2  # sd real ≈ 1 pt de localía extra → en prob
sh_ = v_true / (v_true + v_noise); print('  peso de la brecha (encogimiento)', round(sh_, 3), '→ brecha creíble', round((pc - pf_) + sh_ * (obs - (pc - pf_)), 3))
for lab, adj in [('sin bajas', 0), ('DAL sin Irving, Lively, Washington −5; GSW sin Butler, Porzingis −3.5', 1.5), ('+ Green fuera −1.5', 0)]:
    pr, i, sc = game('GSW', 'DAL', adj); print(f'  {lab}: GSW {pr:.3f} 80% {i.round(3)} margen {sc.mean():.1f}')
pr_d, i_d, _ = game('GSW', 'DAL', 1.5)
pr_x, i_x, _ = game('GSW', 'DAL', 1.5 + 3)  # si su localía "real" fuera +5 en vez de +2
print('  con localía GSW de +5 (lo que sugiere 10-2):', round(pr_x, 3))

# ---- Idea 2: DEN @ LAL (mié 23, 21:00 CDMX). LAL 23-6, 6 seguidas.
print('\nLAL', val('LAL'), 'rk', rkq.index('LAL') + 1, 'W25', W25['LAL'], '| DEN', val('DEN'), 'rk', rkq.index('DEN') + 1, 'W25', W25['DEN'])
w, l, dd, ew, pw = val('LAL'); print('  P(≥23 de 29 | diferencia)', binom.sf(22, 29, pw).round(4), 'exceso', round(23 - ew, 1))
exc = 23 - ew; pv_ = np.array([val(t)[4] for t in T]).clip(.03, .97); nn = np.array([n(t) for t in T]); sm_ = rng.binomial(nn, pv_, (100000, 30)) - nn * pv_
print('  P(algún equipo ≥ +%.1f)' % exc, (sm_.max(1) >= exc).mean().round(3))
gap = sorted([(round(T[t][0] - val(t)[3], 1), t) for t in T], reverse=True); print('  exceso V', gap[:5], gap[-3:])
for lab, adj in [('sin bajas (ambos completos)', 0)]:
    pr, i, sc = game('LAL', 'DEN', adj); print(f'  {lab}: LAL {pr:.3f} 80% {i.round(3)} margen {sc.mean():.1f}')
# Monte Carlo resto de temporada: récord vs nivel
for t in ['LAL', 'DEN']:
    o = Q[t] + rng.normal(0, se(t), 100000); w_ = T[t][0] + rng.binomial(82 - n(t), norm.cdf(o / SIG)); print(' ', t, 'final 10/50/90', np.percentile(w_, [10, 50, 90]), 'P(≥60)', (w_ >= 60).mean().round(3))
# récord en cerrados LAL? no verificado → no usar

# ---- Idea 3: SAS @ BKN (mié 23, 18:30 CDMX). SAS 25-6 (marcador del lun sin verificar), sin Fox, Vassell, K. Johnson.
print('\nSAS', val('SAS'), 'rk', rkq.index('SAS') + 1, 'W25', W25['SAS'], '| BKN', val('BKN'), 'rk', rkq.index('BKN') + 1)
TS = list(T['SAS']); TS[0] = 25  # récord real 25-6; diferencia hasta 20 dic
nS = 31
for lab, adj in [('sin bajas', 0), ('sin Fox y Vassell −4', 4), ('+ Wemby descansa −6 más', 10)]:
    pr, i, sc = game('BKN', 'SAS', adj); print(f'  {lab}: SAS {1 - pr:.3f} 80% {(1 - i[::-1]).round(3)} margen SAS {-sc.mean():.1f}')
o = Q['SAS'] + rng.normal(0, se('SAS'), 200000); w_ = 25 + rng.binomial(82 - nS, norm.cdf(o / SIG))
print('  SAS final 10/50/90', np.percentile(w_, [10, 50, 90]), 'P(≥65)', (w_ >= 65).mean().round(3), 'P(≥70)', (w_ >= 70).mean().round(3), 'P(≥73)', (w_ >= 73).mean().round(4))
# visitante 13-2 (Hoops Nightly, antes de MIL; 14-2? MIL fue en SAS → sigue 13-2 fuera). Prueba: fuera vs casa
print('  SAS fuera 13-2, casa', 25 - 13, '-', 6 - 2)
pc, pf_ = norm.cdf((Q['SAS'] + 2) / SIG), norm.cdf((Q['SAS'] - 2) / SIG); print('  esperado casa', pc.round(3), 'fuera', pf_.round(3), 'P(≥13 de 15 fuera)', binom.sf(12, 15, pf_).round(3))
# probabilidad compuesta: P(SAS termina con el mejor récord) – Monte Carlo liga completa contra rival promedio
sims = {}
for t in T:
    o = Q[t] + rng.normal(0, se(t), 50000); wt = (25 if t == 'SAS' else T[t][0]); nt = (31 if t == 'SAS' else n(t)); sims[t] = wt + rng.binomial(82 - nt, norm.cdf(o / SIG))
M = np.vstack([sims[t] for t in T]); best = np.array(list(T))[M.argmax(0)]; vc = pd.Series(best).value_counts(normalize=True); print('  mejor récord', vc.head(5).round(3).to_dict())

# ---- Idea 4: NFL HOU @ PHI (jue 24, 19:15 CDMX). PHI con su 3.er QB (McKee) probable; Hurts IR desde 17 oct, Milton esguince alto.
ND = os.environ['NFL_DIR']; a_ = src20.index('ga = pd.read_csv('); b_ = src20.index('# ---- Idea 1: DEN @ LV'); exec(src20[a_:b_])
print('\nNFL semanas', g.week.max(), 'pbp hasta', pb.week.max())
ph = nfl('HOU', 'PHI')
for t in ['HOU', 'PHI']:
    m, f, c = margins(t); print(' ', t, f'{(m > 0).sum()}-{(m < 0).sum()}-{(m == 0).sum()}', 'PF/p', f.mean().round(1), 'PC/p', c.mean().round(1), 'últimos 4 PF', f[-4:].astype(int).tolist())
pp = pb[pb.posteam == 'PHI']; print('  PHI pase por QB:', pp[pp['pass'] == 1].groupby('passer_player_name').epa.agg(['mean', 'count']).round(3).sort_values('count', ascending=False).head(4).to_dict('index'))
# histórico 2010–2025: QB que es el 3.er titular distinto de su equipo en la temporada
Q2 = []
for sd in ['home', 'away']:
    x = h0[['game_id', 'season', 'week', f'{sd}_team', f'{sd}_qb_name', f'{sd}_score', 'spread_line', 'total_line', 'home_team']].copy()
    x.columns = ['game_id', 'season', 'week', 'team', 'qb', 'pf', 'sp', 'tl', 'ht']; x['home'] = sd == 'home'; Q2.append(x)
Q2 = pd.concat(Q2).dropna(subset=['qb']).sort_values(['season', 'team', 'week'])
def order(gr):
    seen = []; o_ = []
    for q in gr.qb:
        if q not in seen: seen.append(q)
        o_.append(seen.index(q) + 1)
    return pd.Series(o_, index=gr.index)
Q2['ord'] = Q2.groupby(['season', 'team'], group_keys=False).apply(order)
Q2['imp'] = Q2.tl / 2 + np.where(Q2.home, Q2.sp / 2, -Q2.sp / 2)
opp = h0[['game_id', 'home_score', 'away_score']]; Q2 = Q2.merge(opp, on='game_id'); Q2['pa'] = np.where(Q2.home, Q2.away_score, Q2.home_score); Q2['win'] = (Q2.pf > Q2.pa).astype(float) + .5 * (Q2.pf == Q2.pa)
Q2['pm'] = norm.cdf(np.where(Q2.home, Q2.sp, -Q2.sp) / 13.5)  # prob mercado aprox. desde la línea
def tt(x): e = x.std() / np.sqrt(len(x)); return f'n {len(x)} media {x.mean():.2f} ee {e:.2f} p {2 * norm.sf(abs(x.mean() / e)):.3f}'
for lab, k in [('1.er QB', Q2.ord == 1), ('2.º', Q2.ord == 2), ('3.º o más', Q2.ord >= 3)]:
    x = Q2[k].dropna(subset=['imp']); print(' ', lab, 'pts', x.pf.mean().round(1), 'gana', x.win.mean().round(3), 'mercado', x.pm.mean().round(3), '| pts − esperado', tt(x.pf - x.imp), '| gana − mercado', tt(x.win - x.pm))
x3 = Q2[(Q2.ord >= 3)].dropna(subset=['imp']); x1 = Q2[Q2.ord == 1].dropna(subset=['imp'])
dd_ = x3.pf.mean() - x1.pf.mean(); e = np.sqrt(x3.pf.var() / len(x3) + x1.pf.var() / len(x1)); print('  dif pts 3.º vs 1.º', round(dd_, 2), 'p', 2 * norm.sf(abs(dd_ / e)), 'd', round(dd_ / Q2.pf.std(), 2))
# modelo con ajuste: 3.er QB vs el 2.º (lo que el modelo ya ve en las últimas semanas) – diferencia entre ord 3 y ord 2 en pts vs esperado
x2 = Q2[Q2.ord == 2].dropna(subset=['imp']); r3 = (x3.pf - x3.imp); r2 = (x2.pf - x2.imp); print('  pts vs esperado 3.º', r3.mean().round(2), '2.º', r2.mean().round(2))
# Puntos esperados del juego (mismo método que NE@KC): encogidos a media de liga, 4 partidos
mu_ = (g.home_score + g.away_score).mean() / 2
def sh(v, k=4): return (v.sum() + k * mu_) / (len(v) + k)
_, fH, cH = margins('HOU'); _, fP, cP = margins('PHI'); eH = (sh(fH) + sh(cP)) / 2; eP = (sh(fP) + sh(cH)) / 2
print('  esperado HOU', round(eH, 1), 'PHI', round(eP, 1), 'total', round(eH + eP, 1), 'liga', round(2 * mu_, 1))
hh = h0[h0.total_line.notna()].copy(); hh['r'] = hh.home_score + hh.away_score - hh.total_line; sdT = hh.r.std()
for adj in [0, -1.5]:
    ph2 = norm.cdf((0.5 * (net['PHI'] - net['HOU']) * 61.6 + 1.5 + adj) / 13.5); print('  P(PHI) con ajuste', adj, round(ph2, 3))
bh, ba = boot('PHI'), boot('HOU'); pb_ = norm.cdf((0.5 * (bh - ba) * 61.6 + 1.5 - 1.5) / 13.5); print('  80% con ajuste', np.percentile(pb_, [10, 90]).round(3))
tot = eH + eP - 1.5; print('  total con ajuste', round(tot, 1), '80%', (tot + np.array([-1, 1]) * 1.2816 * sdT).round(0), 'P(<37)', norm.cdf((36.5 - tot) / sdT).round(3))
