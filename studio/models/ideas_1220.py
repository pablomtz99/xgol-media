"""xGol 20 dic. Resumen sáb 19 (3 probabilidades fijadas antes: CHI@BUF de portadas_1218; LAL@DEN y Barcelona–Real Sociedad de portadas_1219)
+ 4 ideas (20–21 dic). Sin xgol-data (repo privado no adjuntado en esta corrida).
Resultados 19 dic: ESPN/AP (BUF 34-28 CHI; LAL 114-106 en DEN), ESPN + beIN (Barcelona 3-0 Real Sociedad). NBA 19 dic: Canadian Press (cfjctoday).
NFL: nflverse games.csv + pbp 2026 (semanas 1–15 hasta sábado)."""
import numpy as np, re, os
import pandas as pd
from scipy.stats import norm, binom, poisson
rng = np.random.default_rng(1220)
# ---------------- Resumen sábado 19
G = [('CHI@BUF', 'BUF', .57, 1, 'BUF 34-28'), ('LAL@DEN', 'DEN', .52, 0, 'LAL 114-106'), ('RSO@BAR', 'BAR', .89, 1, 'BAR 3-0')]
p = np.array([g[2] for g in G]); h = np.array([g[3] for g in G])
d = np.array([1.])
for q in p: d = np.convolve(d, [1 - q, q])
print('sáb', h.sum(), 'de 3 esp', p.sum().round(2), 'Brier', ((p - h) ** 2).mean().round(3), 'P(k)', d.round(3))
for g in G: print('  ', g, 'Brier', round((g[2] - g[3]) ** 2, 3))
# Barça 3 vías: Brier multiclase (L .89, E .07, V .05 → L)
pv = np.array([.89, .07, .05]); print('  Barça Brier 3 vías', round(((pv - [1, 0, 0]) ** 2).sum(), 3))
# acumulado NBA (74 hasta 18 dic, de resumen_1219_calc) + LAL@DEN
src = open('models/resumen_1219_calc.py').read()
W = np.array(eval(re.search(r'W = np.array\((\[.*?\])\)', src, re.S).group(1)))
H = np.array(eval(re.search(r'H = np.array\((\[.*?\])\)', src, re.S).group(1)))
P18 = np.array([.543,.715,.559,.574,.514,.850,.802,.586,.713,.525,.687,.706]); H18 = np.array([1,0,0,1,0,1,0,1,1,0,1,0])
W = np.r_[W, P18, .52]; H = np.r_[H, H18, 0]; assert len(W) == 75 and H.sum() == 44
z = (H.sum() - W.sum()) / np.sqrt((W * (1 - W)).sum())
print('acum NBA', H.sum(), 'de', len(W), 'esp', W.sum().round(1), 'Brier', ((W - H) ** 2).mean().round(3), 'z', round(z, 2), 'p', round(2 * norm.sf(abs(z)), 2))
from scipy.stats import chi2
chi = 0
for lo, hi in [(0, .5), (.5, .6), (.6, .7), (.7, 1)]:
    k = (W >= lo) & (W < hi); e = W[k].sum(); o = H[k].sum(); chi += (o - e) ** 2 / (W[k] * (1 - W[k])).sum()
    print(' ', lo, hi, 'n', k.sum(), 'dijimos', W[k].mean().round(3), 'pasó', H[k].mean().round(3))
print('  chi2', round(chi, 2), 'p', round(chi2.sf(chi, 4), 2))
# LAL@DEN: escenario con Dončić fuera (sabido después): −5 a LAL → P(DEN)?
# ---------------- NBA: tabla de ideas_1219 (hasta 18 dic) + 19 dic
src = open('models/ideas_1218.py').read()
exec(src[src.index('# ---------------- Tabla NBA'):src.index("print('\\n2) Noche de 12")])
R18 = [('GSW',112,'TOR',115),('NYK',105,'WAS',108),('OKC',109,'CHA',121),('CLE',109,'DET',118),('ORL',101,'BKN',97),('UTA',129,'BOS',144),
       ('CHI',111,'SAS',107),('HOU',131,'MEM',104),('LAC',106,'MIA',117),('LAL',131,'MIN',116),('PHX',119,'MIL',113),('SAC',123,'NOP',112)]
R19 = [('POR',119,'CHA',108),('ORL',91,'ATL',99),('DAL',128,'CHI',107),('LAL',114,'DEN',106)]   # local/visita solo importa para el margen
for a, sa, hm, sh in R18 + R19:
    for t, m in [(hm, sh - sa), (a, sa - sh)]:
        n0 = T[t][0] + T[t][1]; T[t][2] = (n0 * T[t][2] + m) / (n0 + 1); T[t][0 if m > 0 else 1] += 1
assert tuple(T['LAL'][:2]) == (22, 6), T['LAL']
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}
rkq = sorted(Q, key=Q.get, reverse=True)
print('\nNBA nivel (pts/partido ajustado):', ', '.join(f'{t} {Q[t]:+.1f}' for t in rkq))
SUN = [('WAS','BKN'),('HOU','TOR'),('PHX','MEM'),('SAC','MIA'),('UTA','CLE'),('OKC','ATL'),('SAS','NOP'),('DET','BOS'),('GSW','MIL'),('IND','LAC')]
MON = [('NYK','CLE'),('SAC','ORL'),('PHI','CHA'),('CHI','MIA'),('POR','BKN'),('MEM','NOP'),('MIL','SAS'),('PHX','MIN'),('IND','LAL'),('DEN','LAC')]
for lab, L in [('dom 20', SUN), ('lun 21', MON)]:
    print(lab)
    for aw, hm in L:
        pr, i, sc = game(hm, aw)
        print(f'  {aw} {T[aw][:2]} @ {hm} {T[hm][:2]}: P({hm}) {pr:.3f} 80% {i.round(2)}  dif {T[aw][2]:+.1f} / {T[hm][2]:+.1f}')
# ---------------- NFL
ND = os.environ.get('NFL_DIR', '.')
ga = pd.read_csv(f'{ND}/games.csv')
g = ga[(ga.season == 2026) & ga.home_score.notna() & (ga.game_type == 'REG')]
pb = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['game_id', 'week', 'posteam', 'defteam', 'epa', 'play_type', 'pass', 'rush', 'success', 'season_type', 'passer_player_name'])
pb = pb[pb.play_type.isin(['pass', 'run']) & pb.epa.notna() & (pb.season_type == 'REG')]
off = pb.groupby('posteam').epa.mean(); de = pb.groupby('defteam').epa.mean(); net = off - de
rk = lambda s, t, asc=False: int((s < s[t]).sum() + 1) if asc else int((s > s[t]).sum() + 1)
def margins(t, gg=g):
    x = gg[(gg.home_team == t) | (gg.away_team == t)]
    return np.where(x.home_team == t, x.home_score - x.away_score, x.away_score - x.home_score), np.where(x.home_team == t, x.home_score, x.away_score), np.where(x.home_team == t, x.away_score, x.home_score)
def pyth(pf, pa, n_): return pf ** 2.37 / (pf ** 2.37 + pa ** 2.37) * n_
def boot(t, B=3000, gid_filter=None):
    io = pb[pb.posteam == t].groupby('game_id').epa.agg(['sum', 'count']); idd = pb[pb.defteam == t].groupby('game_id').epa.agg(['sum', 'count'])
    gid = io.index.values; out = []
    for _ in range(B):
        s = rng.choice(gid, len(gid)); o = io.loc[s]; dd = idd.loc[s]
        out.append(o['sum'].sum() / o['count'].sum() - dd['sum'].sum() / dd['count'].sum())
    return np.array(out)
def nfl(aw, hm, extra=0.0, netx=None):
    nt = net if netx is None else netx
    print(f'\n{aw}@{hm}')
    for t in [aw, hm]:
        m, pf, pa = margins(t); pp = pb[pb.posteam == t]; dp_ = pb[pb.defteam == t]
        print(' ', t, f'{(m>0).sum()}-{(m<0).sum()}', 'PF', pf.sum(), 'PA', pa.sum(), 'pyth', round(pyth(pf.sum(), pa.sum(), len(m)), 1), '1 posesión', f'{((m>0)&(m<=8)).sum()}-{((m<0)&(m>=-8)).sum()}',
              '| EPA of', round(off[t], 3), f'({rk(off, t)}.º)', 'def', round(de[t], 3), f'({rk(de, t, True)}.º)', 'net', f'({rk(net, t)}.º)',
              'pase of', round(pp[pp['pass'] == 1].epa.mean(), 3), 'carrera of', round(pp[pp.rush == 1].epa.mean(), 3),
              'pase def', round(dp_[dp_['pass'] == 1].epa.mean(), 3), 'carrera def', round(dp_[dp_.rush == 1].epa.mean(), 3), 'éxito', round(pp.success.mean(), 3), 'éxito def', round(dp_.success.mean(), 3))
    m0 = 0.5 * (nt[hm] - nt[aw]) * 61.6 + 1.5 + extra; ph = norm.cdf(m0 / 13.5)
    bh, ba = boot(hm), boot(aw); pbh = norm.cdf((0.5 * (bh - ba) * 61.6 + 1.5 + extra) / 13.5)
    print('  margen', hm, round(m0, 2), 'P(', hm, ')', round(ph, 3), '80%', np.percentile(pbh, [10, 90]).round(3))
    return ph
h0 = ga[(ga.season.between(2010, 2025)) & (ga.game_type == 'REG') & ga.home_score.notna()].copy()
# ---- Idea 1: DEN @ LV — récord vs realidad
p_lv = nfl('DEN', 'LV')
m, pf, pa = margins('DEN'); print('  DEN márgenes', m.astype(int).tolist(), 'P(7-0 en 1 posesión | 50%)', round(.5 ** 7, 4))
# histórico 2010–2025: semanas 1–14 vs resto. ¿Persisten récord en 1 posesión y récord sobre pitagórica?
rows = []
for s in range(2010, 2026):
    gs = h0[h0.season == s]
    for t in set(gs.home_team):
        a = gs[(gs.week <= 14)]; b = gs[gs.week > 14]
        ma, pfa, paa = margins(t, a); mb, _, _ = margins(t, b)
        if len(ma) < 11 or len(mb) < 2: continue
        close = (np.abs(ma) <= 8) & (ma != 0); cw = (ma[close] > 0).mean() if close.sum() else np.nan
        mbc = mb[(np.abs(mb) <= 8) & (mb != 0)]
        rows.append(dict(s=s, t=t, wa=(ma > 0).mean() + .5 * (ma == 0).mean(), pya=pyth(pfa.sum(), paa.sum(), 1), cw=cw, nc=close.sum(),
                         wb=(mb > 0).mean() + .5 * (mb == 0).mean(), nb=len(mb), cwb=(mbc > 0).mean() if len(mbc) else np.nan, ncb=len(mbc)))
R = pd.DataFrame(rows); R['luck'] = R.wa - R.pya
from scipy.stats import pearsonr, linregress
k = R.cw.notna() & R.cwb.notna(); r_, p_ = pearsonr(R.cw[k], R.cwb[k]); print('  1 posesión sem≤14 vs resto: r', round(r_, 3), 'p', round(p_, 3), 'n', k.sum())
lr = linregress(R[['wa']].values.ravel(), R.wb); lr2 = linregress(R.pya, R.wb)
print('  resto ~ récord: r', round(lr.rvalue, 3), '| resto ~ pitagórica: r', round(lr2.rvalue, 3), 'n', len(R))
import statsmodels.api as sm
X = sm.add_constant(R[['pya', 'luck']]); fit = sm.WLS(R.wb, X, weights=R.nb).fit(); print(fit.params.round(3).to_dict(), 'p', fit.pvalues.round(3).to_dict())
lucky = R[R.luck >= .12]; print('  equipos ≥ +0.12 sobre pitagórica (≈ +1.5 V en 13): n', len(lucky), 'récord', lucky.wa.mean().round(3), 'pitag', lucky.pya.mean().round(3), '→ resto', lucky.wb.mean().round(3))
dw = (m > 0).mean(); print('  DEN récord', round(dw, 3), 'pitag', round(pyth(pf.sum(), pa.sum(), 1), 3), 'luck', round(dw - pyth(pf.sum(), pa.sum(), 1), 3),
      'pred resto', round(fit.params['const'] + fit.params['pya'] * pyth(pf.sum(), pa.sum(), 1) + fit.params['luck'] * (dw - pyth(pf.sum(), pa.sum(), 1)), 3))
cl = R[(R.cw >= .85) & (R.nc >= 6)]; print('  equipos ≥85% en 1 posesión (≥6): n', len(cl), 'antes', cl.cw.mean().round(3), 'después', cl.cwb.mean().round(3), 'n juegos 1pos después', cl.ncb.sum())
# ---- Idea 2: NE @ KC (lun 21) — Patriots sin Maye (DeVito desde sem 13)
p_kc = nfl('NE', 'KC')
ne = pb[pb.posteam == 'NE']; print('  NE ataque EPA sem 1–12 (Maye)', round(ne[ne.week <= 12].epa.mean(), 3), 'n', (ne.week <= 12).sum(), '| sem 13–14 (DeVito)', round(ne[ne.week >= 13].epa.mean(), 3), 'n', (ne.week >= 13).sum(),
      '| éxito', round(ne[ne.week <= 12].success.mean(), 3), round(ne[ne.week >= 13].success.mean(), 3), '| pase', round(ne[(ne.week <= 12) & (ne['pass'] == 1)].epa.mean(), 3), round(ne[(ne.week >= 13) & (ne['pass'] == 1)].epa.mean(), 3))
# histórico: QB suplente (no el que más inició esa temporada) 2010–2025
rows = []
for side in ['home', 'away']:
    o = 'away' if side == 'home' else 'home'
    x = h0[['season', 'week', f'{side}_team', f'{side}_qb_name', f'{side}_score', f'{o}_score', 'spread_line']].copy()
    x.columns = ['season', 'week', 'team', 'qb', 'pf', 'pa', 'sp']; x['m'] = x.pf - x.pa; x['exp'] = x.sp if side == 'home' else -x.sp; rows.append(x)
Q2 = pd.concat(rows).dropna(subset=['qb']); prim = Q2.groupby(['season', 'team']).qb.agg(lambda s: s.value_counts().index[0]).rename('prim')
Q2 = Q2.join(prim, on=['season', 'team']); Q2['bk'] = Q2.qb != Q2.prim
d_ = []
for (s, t), x in Q2.groupby(['season', 'team']):
    if x.bk.sum() >= 1 and (~x.bk).sum() >= 4: d_.append((x[x.bk].m.mean() - x[~x.bk].m.mean(), x.bk.sum(), x[x.bk].exp.mean() - x[~x.bk].exp.mean()))
d_ = np.array(d_); wbar = np.average(d_[:, 0], weights=d_[:, 1]); se_ = np.sqrt(np.average((d_[:, 0] - wbar) ** 2, weights=d_[:, 1]) / len(d_))
print('  suplente vs titular (misma temporada): margen', round(wbar, 2), 'ee', round(se_, 2), 'p', round(2 * norm.sf(abs(wbar / se_)), 4), 'equipos', len(d_), 'partidos', int(d_[:, 1].sum()),
      '| mercado lo movió', round(np.average(d_[:, 2][~np.isnan(d_[:, 2])], weights=d_[:, 1][~np.isnan(d_[:, 2])]), 2))
bk = Q2[Q2.bk & Q2.exp.notna()]; res = bk.m - bk.exp; print('  suplentes: margen real − esperado mercado', round(res.mean(), 2), 'ee', round(res.std() / np.sqrt(len(res)), 2), 'p', round(2 * norm.sf(abs(res.mean()) / (res.std() / np.sqrt(len(res)))), 3), 'n', len(res))
BK = wbar
for lab, ex in [('sin ajuste', 0), (f'NE suplente {BK:.1f}', -BK)]:
    mm = 0.5 * (net['KC'] - net['NE']) * 61.6 + 1.5 + ex; print('  ', lab, 'margen KC', round(mm, 2), 'P(KC)', round(norm.cdf(mm / 13.5), 3))
bh, ba = boot('KC'), boot('NE'); pk = norm.cdf((0.5 * (bh - ba) * 61.6 + 1.5 - BK) / 13.5); print('   80% con ajuste', np.percentile(pk, [10, 90]).round(3), 'mercado', round(norm.cdf(10.5 / 13.5), 3))
# totales: puntos esperados (PF/PA ajustados simples) y P(los dos < 20)
for t in ['NE', 'KC']: m_, pf_, pa_ = margins(t); print('  ', t, 'PF/p', round(pf_.mean(), 1), 'PA/p', round(pa_.mean(), 1))
# ---- Idea 3: DET @ BOS (dom 20, 19:00 CDMX). Bajas iHeart/ESPN 19–20 dic: DET sin Cunningham ni Prince; Duren, Green, Reed duda; BOS Queta duda.
print('\nDET@BOS')
for lab, adj, adjs in [('base', 0, None), ('DET sin Cunningham (+4 BOS)', 4, None), ('+ Duren 50% (+1.5) + Queta 50% (−1)', 4, mc(.5, 1.5) - mc(.5, 1))]:
    pr, i, sc = game('BOS', 'DET', adj, adjs); print(f'  {lab}: P(BOS) {pr:.3f} 80% {i.round(3)} margen {np.mean(sc):.1f}')
for t in ['BOS', 'DET']:
    w, l, dd = T[t]; ew = (41 + 2.7 * dd) / 82 * (w + l); print(' ', t, w, l, 'dif', round(dd, 2), 'V por dif', round(ew, 1), 'nivel', round(Q[t], 2), 'rk', rkq.index(t) + 1, 'W25', W25[t])
# Boston: 20-8 con +9.5. P(≤20 V en 28 | p de su diferencia) — prueba binomial
pb_ = (41 + 2.7 * T['BOS'][2]) / 82; print('  BOS P(≤20 de 28 | p=%.3f)' % pb_, round(binom.cdf(20, 28, pb_), 3))
# ---- Idea 4: LaLiga Deportivo – Real Madrid (dom 20, 21:00 España = 14:00 CDMX). Tabla de ideas_1219 (goal.com/101greatgoals 18–19 dic); Barça ya jugó (no entra).
src = open('models/ideas_1219.py').read(); exec(src[src.index("LL = {"):src.index("lh, la = ll_match('Barcelona'")])
lh, la = ll_match('Deportivo', 'Real Madrid'); rr = np.random.default_rng(20)
x = rr.poisson(lh, 400000); y = rr.poisson(la, 400000)
print(f'\nDeportivo–Real Madrid: goles {lh:.2f}-{la:.2f}  L {(x>y).mean():.3f} E {(x==y).mean():.3f} V {(x<y).mean():.3f}  Depor marca {(x>0).mean():.3f}  0-0 {((x==0)&(y==0)).mean():.3f}')
WW = []; EE = []
sk = np.subtract.outer(np.arange(12), np.arange(12))
for i in range(3000):
    sv = LL.copy()
    for t in ['Deportivo', 'Real Madrid']:
        v = LL[t]; LL[t] = (v[0], v[1], v[2], v[3], rr.poisson(v[4]), rr.poisson(v[5]), v[6])
    a_, b_ = ll_match('Deportivo', 'Real Madrid'); LL.update(sv)
    pm = np.outer(poisson.pmf(np.arange(12), a_), poisson.pmf(np.arange(12), b_)); WW.append(pm[sk < 0].sum()); EE.append(pm[sk == 0].sum())
print('  80% V(RM)', np.percentile(WW, [10, 90]).round(3), 'E', np.percentile(EE, [10, 90]).round(3))
for Kk, H_ in [(3, 1.15), (10, 1.15), (6, 1.0), (6, 1.3)]:
    a_, b_ = ll_match('Deportivo', 'Real Madrid', Kk, H_); pm = np.outer(poisson.pmf(np.arange(12), a_), poisson.pmf(np.arange(12), b_)); print('  sens K', Kk, 'loc', H_, 'V', pm[sk < 0].sum().round(3), 'E', pm[sk == 0].sum().round(3))
P_ = sum(v[0] for v in LL.values()); pe = sum(v[2] for v in LL.values()) / P_ / 1  # proporción equipo-partido con empate = % de partidos empatados
print('  liga % empates', round(pe, 3), '| Depor', LL['Deportivo'], 'empates 7 de 16: P(≥7 | p=%.3f) =' % pe, round(binom.sf(6, 16, pe), 3))
X = np.array([(v[4]-v[5]) / v[0] for v in LL.values()]); Y = np.array([v[6] / v[0] for v in LL.values()]); bb, aa = np.polyfit(X, Y, 1)
for t in ['Real Madrid', 'Deportivo']:
    v = LL[t]; e = (aa + bb * (v[4]-v[5]) / v[0]) * v[0]; print(' ', t, 'pts', v[6], 'esperados por DG', round(e, 1), 'GF/p', round(v[4]/v[0], 2), 'GC/p', round(v[5]/v[0], 2))
# empates: ¿persisten? correlación tasa de empates 1.ª vs 2.ª mitad no disponible aquí → se dice "indicio"
# Barça 51 (18 PJ) vs Madrid 40 (17): con 3 puntos Madrid queda a 8
# Monte Carlo de la Liga: Barça 51 (18 PJ, tras 3-0 a la Real), Madrid 40 (17 PJ). 38 jornadas. Rivales promedio (mitad local, mitad visita).
LL['Barcelona'] = (18, 17, 0, 1, 71, 18, 51)
def ppm(t, NN=200000):
    v = LL[t]; at = (v[4] + 6 * mu) / (v[0] + 6) / mu; df = (v[5] + 6 * mu) / (v[0] + 6) / mu
    out = []
    for hadv in [1.15, 1 / 1.15]:
        a_ = rr.poisson(mu * at * np.sqrt(hadv), NN); b_ = rr.poisson(mu * df / np.sqrt(hadv), NN); out.append(np.where(a_ > b_, 3, np.where(a_ == b_, 1, 0)))
    return np.concatenate(out)
pB, pR = ppm('Barcelona'), ppm('Real Madrid')
print('\nPuntos por partido vs rival promedio: Barça', pB.mean().round(2), 'Madrid', pR.mean().round(2))
S = 100000
def season(first):  # first = puntos de Madrid hoy (None = simular)
    rB = rr.choice(pB, (S, 20)).sum(1) + 51
    rR = rr.choice(pR, (S, 20)).sum(1) + 40 + (first if first is not None else rr.choice([3, 1, 0], S, p=[.646, .198, .156]))
    tie = rB == rR
    return ((rR > rB) + .5 * tie).mean(), np.percentile(rB - rR, [10, 50, 90])
for lab, f in [('hoy simulado', None), ('Madrid gana', 3), ('empata', 1), ('pierde', 0)]:
    pm_, q = season(f); print(f'  P(Madrid campeón | {lab}) {pm_:.3f}  diferencia final 10/50/90 {q}')
# incertidumbre: niveles con error Poisson (300 réplicas)
res = []
LL0 = LL.copy()
for i in range(300):
    for t in ['Barcelona', 'Real Madrid']:
        v = LL0[t]; LL[t] = (v[0], v[1], v[2], v[3], rr.poisson(v[4]), rr.poisson(v[5]), v[6])
    pB, pR = ppm('Barcelona', 20000), ppm('Real Madrid', 20000); S = 4000; res.append(season(None)[0])
LL.update(LL0); print('  80% P(Madrid campeón)', np.percentile(res, [10, 90]).round(3))
