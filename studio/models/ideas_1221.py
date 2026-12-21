"""xGol 21 dic. Resumen dom 20 (7 probabilidades fijadas antes: ARS–MUN y DET@MIN de portadas_1218; DAL@LAR y MIA@GB de portadas_1219;
DEN@LV, DET@BOS y Deportivo–Real Madrid de portadas_1220) + 4 ideas (21–22 dic). Sin xgol-data (repo privado no accesible en esta corrida).
Resultados: NFL nflverse games.csv + pbp 2026 y ESPN; NBA AP/Canadian Press (Lethbridge Herald), Hoops Nightly, NBA Scope; futbol Infobae, ESPN, Sky Sports."""
import numpy as np, re, os
import pandas as pd
from scipy.stats import norm, binom, poisson, chi2
rng = np.random.default_rng(1221)
# ---------------- Resumen domingo 20 (probabilidad del FAVORITO)
G = [('Broncos 31-30 Raiders', .58, 1), ('Celtics 118-115 Pistons', .73, 1), ('Madrid 3-0 Dépor', .65, 1), ('Rams 30-23 Cowboys', .65, 1),
     ('Packers 28-7 Dolphins', .72, 1), ('Arsenal 3-2 United', .71, 1), ('Lions 27-24 Vikings', .51, 1)]
p = np.array([g[1] for g in G]); h = np.array([g[2] for g in G])
d = np.array([1.])
for q in p: d = np.convolve(d, [1 - q, q])
print('dom', h.sum(), 'de 7 esp', p.sum().round(2), 'Brier', ((p - h) ** 2).mean().round(3), 'esperado', (p * (1 - p)).mean().round(3), 'P(k)', d.round(3), '1 en', round(1 / d[7], 1), 'sd', np.sqrt((p*(1-p)).sum()).round(2))
print('  sin el volado de Detroit: 6 de 6 =', round(np.prod(p[:6]), 3))
for g in G: print('  ', g, 'Brier', round((g[1] - g[2]) ** 2, 3))
src = open('models/ideas_1220.py').read()
s19 = open('models/resumen_1219_calc.py').read()
W = np.array(eval(re.search(r'W = np.array\((\[.*?\])\)', s19, re.S).group(1))); H = np.array(eval(re.search(r'H = np.array\((\[.*?\])\)', s19, re.S).group(1)))
exec(re.search(r'P18 = .*', src).group(0)); W = np.r_[W, P18, .52, .73]; H = np.r_[H, H18, 0, 1]; assert len(W) == 76 and H.sum() == 45
z = (H.sum() - W.sum()) / np.sqrt((W * (1 - W)).sum()); chi = 0
print('acum NBA', H.sum(), 'de', len(W), 'esp', W.sum().round(1), 'Brier', ((W - H) ** 2).mean().round(3), 'p', round(2 * norm.sf(abs(z)), 2))
for lo, hi in [(0, .5), (.5, .6), (.6, .7), (.7, 1)]:
    k = (W >= lo) & (W < hi); e = W[k].sum(); o = H[k].sum(); chi += (o - e) ** 2 / (W[k] * (1 - W[k])).sum(); print(' ', lo, hi, 'n', k.sum(), 'dijimos', W[k].mean().round(3), 'pasó', H[k].mean().round(3))
print('  p calibración', round(chi2.sf(chi, 4), 2))
# ---------------- NBA tabla + 20 dic
a_ = src.index('# ---------------- NBA: tabla de ideas_1219'); b_ = src.index("Q = {t: (n(t) * T[t][2]"); exec(src[a_:b_])
R20 = [('WAS',102,'BKN',105),('HOU',106,'TOR',108),('PHX',105,'MEM',96),('SAC',107,'MIA',119),('UTA',115,'CLE',119),('OKC',120,'ATL',110),
       ('SAS',109,'NOP',96),('DET',115,'BOS',118),('GSW',116,'MIL',101),('IND',132,'LAC',124)]
for a, sa, hm, sh in R20:
    for t, m in [(hm, sh - sa), (a, sa - sh)]:
        n0 = T[t][0] + T[t][1]; T[t][2] = (n0 * T[t][2] + m) / (n0 + 1); T[t][0 if m > 0 else 1] += 1
for t, r in dict(OKC=(15, 13), ATL=(17, 11), PHX=(14, 14), SAS=(24, 6), MIL=(5, 25), SAC=(4, 23), GSW=(15, 13), PHI=(19, 9), CHA=(9, 18), IND=(12, 16), LAL=(22, 6)).items(): assert tuple(T[t][:2]) == r, (t, T[t])
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}; rkq = sorted(Q, key=Q.get, reverse=True)
print('nivel', ', '.join(f'{t} {Q[t]:+.1f}' for t in rkq))
def val(t): w, l, dd = T[t]; pw = (41 + 2.7 * dd) / 82; return w, l, round(dd, 2), round(pw * (w + l), 1), pw
# ---- PHI@CHA: récord vs diferencia
print('\nPHI', val('PHI'), 'P(≥19 de 28)', binom.sf(18, 28, val('PHI')[4]).round(3), 'W25', W25['PHI'], '| CHA', val('CHA'), 'W25', W25['CHA'], 'P(≤9 de 27)', binom.cdf(9, 27, val('CHA')[4]).round(3))
for lab, adj in [('sin ajuste', 0), ('sin Embiid +3.5', 3.5), ('sin Embiid +3.5, sin Knueppel −2', 1.5), ('Embiid +5, Knueppel −2', 3), ('Embiid +2, Knueppel −3', -1)]:
    pr, i, sc = game('CHA', 'PHI', adj); print(f'  {lab}: CHA {pr:.3f} 80% {i.round(3)} margen {sc.mean():.1f}')
X = np.array([T[t][2] for t in T]); Y = np.array([T[t][0] / n(t) for t in T]); print('  r(récord, diferencia)', np.corrcoef(X, Y)[0, 1].round(3))
gap = sorted([(round(T[t][0] - val(t)[3], 1), t) for t in T], reverse=True); print('  exceso V', gap[:6], gap[-4:])
# Monte Carlo: P(que ALGÚN equipo de 30 tenga exceso ≥ el de PHI)
exc = T['PHI'][0] - val('PHI')[3]; pv = np.array([val(t)[4] for t in T]).clip(.03, .97); nn = np.array([n(t) for t in T]); sim = rng.binomial(nn, pv, (100000, 30)) - nn * pv
print('  P(algún equipo ≥ +%.1f) =' % exc, (sim.max(1) >= exc).mean().round(3))
# ---- DET@OKC mar 22
print('\nOKC', val('OKC'), 'rk', rkq.index('OKC') + 1, 'W25', W25['OKC'], 'P(≤15 de 28 | nivel 25-26)', binom.cdf(15, 28, W25['OKC'] / 82), '| DET', val('DET'), 'rk', rkq.index('DET') + 1, 'W25', W25['DET'])
for lab, adj in [('base', 0), ('DET sin Cunningham +4', 4), ('+ OKC sin Holmgren −2.5', 1.5)]:
    pr, i, sc = game('OKC', 'DET', adj); print(f'  {lab}: OKC {pr:.3f} 80% {i.round(3)} margen {sc.mean():.1f}')
# caída de récord del año pasado → hoy: regresión entre temporadas (30 equipos)
A = np.array([W25[t] / 82 for t in T]); print('  r(récord 25-26, hoy)', np.corrcoef(A, Y)[0, 1].round(3), 'pendiente', np.polyfit(A, Y, 1).round(3), 'OKC esperado', (np.polyval(np.polyfit(A, Y, 1), W25['OKC'] / 82) * 28).round(1))
drop = sorted([(round(T[t][0] / n(t) - W25[t] / 82, 3), t) for t in T]); print('  mayores caídas', drop[:4])
# ritmo a 82: Monte Carlo resto con nivel Q vs rival promedio
o = Q['OKC'] + rng.normal(0, se('OKC'), 100000); w_ = 15 + rng.binomial(54, norm.cdf(o / SIG)); print('  OKC total final 10/50/90', np.percentile(w_, [10, 50, 90]), 'P(≥50)', (w_ >= 50).mean().round(3))
# ---------------- NFL NE@KC: puntos
ND = os.environ['NFL_DIR']; src = open('models/ideas_1220.py').read()
a_ = src.index('ga = pd.read_csv('); b_ = src.index('# ---- Idea 1: DEN @ LV'); exec(src[a_:b_])
nfl('NE', 'KC')
ne = pb[pb.posteam == 'NE']
for lab, k in [('sem ≤12', ne.week <= 12), ('sem ≥13', ne.week >= 13)]: x = ne[k]; print(' ', lab, 'EPA', x.epa.mean().round(3), 'n', len(x), 'pase', x[x['pass'] == 1].epa.mean().round(3), 'éxito', x.success.mean().round(3))
gn = g[(g.home_team == 'NE') | (g.away_team == 'NE')][['week', 'away_team', 'away_score', 'home_team', 'home_score', 'away_qb_name', 'home_qb_name']]; print(gn.tail(5).to_string())
print('  promedio liga 2026 total', (g.home_score + g.away_score).mean().round(1))
for t in ['NE', 'KC']: m_, f_, c_ = margins(t); print(' ', t, 'PF', f_.mean().round(1), 'PC', c_.mean().round(1), 'totales', (f_ + c_).astype(int).tolist(), 'media', (f_ + c_).mean().round(1))
h0['tot'] = h0.home_score + h0.away_score; hh = h0[h0.total_line.notna()].copy()
Q2 = []
for sd in ['home', 'away']: x = h0[['game_id', 'season', f'{sd}_team', f'{sd}_qb_name']].copy(); x.columns = ['game_id', 'season', 'team', 'qb']; Q2.append(x)
Q2 = pd.concat(Q2).dropna(); prim = Q2.groupby(['season', 'team']).qb.agg(lambda s: s.value_counts().index[0]).rename('prim'); Q2 = Q2.join(prim, on=['season', 'team']); Q2['bk'] = (Q2.qb != Q2.prim).astype(int)
hh['nb'] = hh.game_id.map(Q2.groupby('game_id').bk.sum()); hh['r'] = hh.tot - hh.total_line
def tt(x): e = x.std() / np.sqrt(len(x)); return f'n {len(x)} media {x.mean():.2f} ee {e:.2f} p {2 * norm.sf(abs(x.mean() / e)):.3f}'
for lab, k in [('0 suplentes', hh.nb == 0), ('1 suplente', hh.nb == 1), ('2', hh.nb == 2)]: x = hh[k]; print(' ', lab, 'total', x.tot.mean().round(1), 'esperado mercado', x.total_line.mean().round(1), '| real−esperado', tt(x.r))
u, v = hh[hh.nb == 1].tot, hh[hh.nb == 0].tot; dd_ = u.mean() - v.mean(); e = np.sqrt(u.var() / len(u) + v.var() / len(v)); print('  dif total 1 vs 0 suplentes', dd_.round(2), 'ee', e.round(2), 'p', 2 * norm.sf(abs(dd_ / e)), 'd', (dd_ / hh.tot.std()).round(2))
x = hh[hh.total_line <= 38]; print('  esperado ≤38: total real', x.tot.mean().round(1), tt(x.r), 'P(≤38 real)', (x.tot <= 38).mean().round(3), 'P(≥45)', (x.tot >= 45).mean().round(3), 'sd', x.r.std().round(1))
late = hh[(hh.week >= 14) & (hh.roof == 'outdoors')]; print('  dic+ al aire libre', tt(late.r))

# expectativa propia de puntos: (PF propio + PC rival)/2 por lado, encogidos a la media de la liga (4 partidos)
mu_ = (g.home_score + g.away_score).mean() / 2
def sh(v, k=4): return (v.sum() + k * mu_) / (len(v) + k)
_, fN, cN = margins('NE'); _, fK, cK = margins('KC'); eN = (sh(fN) + sh(cK)) / 2; eK = (sh(fK) + sh(cN)) / 2
sdT = hh.r.std(); print('  esperado NE', round(eN, 1), 'KC', round(eK, 1), 'total', round(eN + eK, 1), '| con suplente', BKT := round(dd_, 1), '→', round(eN + eK + dd_, 1))
for lab, m_ in [('base', eN + eK), ('suplente', eN + eK + dd_)]: print('  ', lab, 'P(<41)', norm.cdf((40.5 - m_) / sdT).round(3), 'P(≤38)', norm.cdf((38.5 - m_) / sdT).round(3), '80%', (m_ + np.array([-1, 1]) * 1.2816 * sdT).round(0), 'sd', sdT.round(1))
# OOS del total simple 2026
ro = []
for wk in range(5, 16):
    pr_ = g[g.week < wk]; mw = (pr_.home_score + pr_.away_score).mean() / 2
    for _, x in g[g.week == wk].iterrows():
        def ex(t):
            _, f, c = margins(t, pr_); return (f.sum() + 4 * mw) / (len(f) + 4), (c.sum() + 4 * mw) / (len(c) + 4)
        fh, ch = ex(x.home_team); fa, ca = ex(x.away_team); ro.append(((fh + ca) / 2 + (fa + ch) / 2, x.home_score + x.away_score, x.total_line, 2 * mw))
ro = np.array(ro); print('  OOS total 2026 n', len(ro), 'MAE modelo', np.abs(ro[:, 0] - ro[:, 1]).mean().round(2), 'promedio liga', np.abs(ro[:, 3] - ro[:, 1]).mean().round(2), 'mercado', np.abs(ro[:, 2] - ro[:, 1]).mean().round(2), 'r', np.corrcoef(ro[:, 0], ro[:, 1])[0, 1].round(3))
# suplente visitante: puntos anotados por su equipo y P(NE < 14)
rows = []
for sd, ot in [('home', 'away'), ('away', 'home')]:
    x = h0[['game_id', 'season', f'{sd}_team', f'{sd}_score', 'spread_line', 'total_line']].copy(); x.columns = ['game_id', 'season', 'team', 'pf', 'sp', 'tl']; x['imp'] = x.tl / 2 + (x.sp / 2 if sd == 'home' else -x.sp / 2); rows.append(x)
rr_ = pd.concat(rows).merge(Q2, on=['game_id', 'season', 'team']); y = rr_[rr_.bk == 1]; t0 = rr_[rr_.bk == 0]
print('  puntos del equipo: suplente', y.pf.mean().round(1), 'titular', t0.pf.mean().round(1), 'n', len(y), '| vs mercado', tt((y.pf - y.imp).dropna()))
z_ = rr_[(rr_.imp <= 15)]; print('  equipos con ≤15 esperados: n', len(z_), 'media', z_.pf.mean().round(1), 'P(<14)', (z_.pf < 14).mean().round(3))
# ---------------- Premier: Chelsea–Aston Villa (lun 21, 14:00 CDMX). Tabla Sky/SNA 20 dic.
S_ = """Arsenal 11 4 1 28 14;Manchester City 9 4 3 32 21;Brighton 9 3 4 32 11;Liverpool 8 5 3 23 16;Leeds 7 6 3 22 12;Brentford 6 7 3 29 17;Newcastle 7 4 5 25 21;Hull 6 6 4 22 16;Chelsea 7 2 6 30 27;Bournemouth 6 5 5 22 22;Aston Villa 5 7 3 27 23;Tottenham 5 5 6 17 17;Forest 4 6 6 17 21;Everton 4 6 6 18 23;Coventry 5 1 10 17 34;Sunderland 3 5 8 14 25;Fulham 2 7 7 15 23;Palace 3 3 10 22 38;Ipswich 3 3 10 18 35;United 2 5 9 21 35"""
PL = {}
for r in S_.split(';'): *nm_, w, d_, l, f, c = r.split(); PL[' '.join(nm_)] = tuple(map(int, (w, d_, l, f, c)))
print('\nPL GF', sum(v[3] for v in PL.values()), 'GC', sum(v[4] for v in PL.values()), 'E', sum(v[1] for v in PL.values()), 'V', sum(v[0] for v in PL.values()), 'D', sum(v[2] for v in PL.values()))
pj = {t: sum(v[:3]) for t, v in PL.items()}; mu = sum(v[3] for v in PL.values()) / sum(pj.values()); pe = sum(v[1] for v in PL.values()) / sum(pj.values())
def rate(hm, aw, K_=6, H_=1.15, F=None):
    F = F or PL; at = lambda t: (F[t][3] + K_ * mu) / (pj[t] + K_) / mu; df = lambda t: (F[t][4] + K_ * mu) / (pj[t] + K_) / mu
    return mu * at(hm) * df(aw) * np.sqrt(H_), mu * at(aw) * df(hm) / np.sqrt(H_)
def grid(a, b): m = np.outer(poisson.pmf(np.arange(13), a), poisson.pmf(np.arange(13), b)); i, j = np.indices(m.shape); return m[i > j].sum(), m[i == j].sum(), m[i < j].sum(), m[i + j >= 3].sum(), m[(i > 0) & (j > 0)].sum(), m[i + j >= 4].sum()
a, b = rate('Chelsea', 'Aston Villa'); print('goles', round(a, 2), round(b, 2), 'L E V 3+ ambos 4+', np.round(grid(a, b), 3), 'liga goles/p', round(2 * mu, 2), 'empates', round(pe, 3))
R_ = []
for i in range(3000):
    F = dict(PL)
    for t in ['Chelsea', 'Aston Villa']: v = PL[t]; F[t] = (*v[:3], rng.poisson(v[3]), rng.poisson(v[4]))
    R_.append(grid(*rate('Chelsea', 'Aston Villa', F=F)))
print('  80%', np.percentile(R_, [10, 90], axis=0).round(3).tolist())
for k_, h_ in [(3, 1.15), (10, 1.15), (6, 1.0), (6, 1.3)]: print('  sens', k_, h_, np.round(grid(*rate('Chelsea', 'Aston Villa', k_, h_)), 3))
print('  Villa 7 E de 15: P(≥7)', binom.sf(6, 15, pe).round(3), '| Chelsea 2 E de 15: P(≤2)', binom.cdf(2, 15, pe).round(3))
for t in ['Chelsea', 'Aston Villa']: v = PL[t]; print(' ', t, v, 'goles totales/p', round((v[3] + v[4]) / pj[t], 2), 'P(≥ esos goles | media liga)', poisson.sf(v[3] + v[4] - 1, 2 * mu * pj[t]).round(3))
gt = sorted([((v[3] + v[4]) / pj[t], t) for t, v in PL.items()], reverse=True); print('  más goles por partido', [(round(x, 2), t) for x, t in gt[:5]])
X = np.array([(v[3] - v[4]) / pj[t] for t, v in PL.items()]); Y = np.array([(3 * v[0] + v[1]) / pj[t] for t, v in PL.items()]); b1, b0 = np.polyfit(X, Y, 1)
for t in ['Chelsea', 'Aston Villa']: v = PL[t]; print(' ', t, 'pts', 3 * v[0] + v[1], 'por DG', round((b0 + b1 * (v[3] - v[4]) / pj[t]) * pj[t], 1))
