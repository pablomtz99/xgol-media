"""xGol 19 dic. 4 ideas (19–20 dic). Sin xgol-data (repo privado no adjuntado en esta corrida).
NBA: tabla de ideas_1218 + resultados 18 dic (Reuters vía WJOX). LAL@DEN sáb 19, 19:00 MST = 20:00 CDMX (NBA.com). Bajas: iHeart 19 dic, SportBusy.
NFL: nflverse games.csv + pbp 2026 (sem 1–15 jueves). LaLiga: tabla goal.com / 101greatgoals (18–19 dic)."""
import numpy as np, re, os
import pandas as pd
from scipy.stats import norm, binom, poisson
rng = np.random.default_rng(1219)
src = open('models/ideas_1218.py').read()
exec(src[src.index('# ---------------- Tabla NBA'):src.index("print('\\n2) Noche de 12")])
R18 = [('GSW',112,'TOR',115),('NYK',105,'WAS',108),('OKC',109,'CHA',121),('CLE',109,'DET',118),('ORL',101,'BKN',97),('UTA',129,'BOS',144),
       ('CHI',111,'SAS',107),('HOU',131,'MEM',104),('LAC',106,'MIA',117),('LAL',131,'MIN',116),('PHX',119,'MIL',113),('SAC',123,'NOP',112)]
for a, sa, hm, sh in R18:
    for t, m in [(hm, sh - sa), (a, sa - sh)]:
        n0 = T[t][0] + T[t][1]; T[t][2] = (n0 * T[t][2] + m) / (n0 + 1); T[t][0 if m > 0 else 1] += 1
assert tuple(T['LAL'][:2]) == (21, 6) and tuple(T['DEN'][:2]) == (14, 11)
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}
print('LAL', T['LAL'], 'Q', round(Q['LAL'], 2), 'W25', W25['LAL'], '| DEN', T['DEN'], 'Q', round(Q['DEN'], 2), 'W25', W25['DEN'])
B2B, ALT = 2.1, 0.0   # lab: back-to-back −2.1 al margen (p = 0.011); la localía de +2 ya incluye la altura promedio
for lab, adj, adjs in [('base (sin b2b)', 0, None), ('LAL b2b', B2B, None), ('LAL b2b + Dončić 50% duda (−5 si no juega)', B2B, mc(.5, 5)),
                       ('LAL b2b + DEN sin Jones Jr., Hachimura, Dunn (−2)', B2B - 2, None), ('LAL b2b + DEN −2 + Dončić duda', B2B - 2, mc(.5, 5))]:
    pr, i, sc = game('DEN', 'LAL', adj, adjs)
    print(f'  {lab}: P(DEN) {pr:.3f} 80% {i.round(3)} margen medio {np.mean(sc):.1f}  P(LAL) {1-pr:.3f}')
# récord vs calidad (regresión a la media): pitagórica NBA exp 14
for t in ['LAL', 'DEN']:
    w, l, d = T[t]; print(' ', t, 'dif/p', round(d, 2), 'victorias por dif (≈ 41 + 2.7·dif por 82 → %)', round((41 + 2.7 * d) / 82 * (w + l), 1), 'reales', w)
# ---------------- NFL
ND = os.environ.get('NFL_DIR', '.')
ga = pd.read_csv(f'{ND}/games.csv')
g = ga[(ga.season == 2026) & ga.home_score.notna() & (ga.game_type == 'REG')]
pb = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['game_id', 'week', 'posteam', 'defteam', 'epa', 'play_type', 'pass', 'rush', 'success', 'season_type'])
pb = pb[pb.play_type.isin(['pass', 'run']) & pb.epa.notna() & (pb.season_type == 'REG')]
off = pb.groupby('posteam').epa.mean(); de = pb.groupby('defteam').epa.mean(); net = off - de
rk = lambda s, t, asc=False: int((s < s[t]).sum() + 1) if asc else int((s > s[t]).sum() + 1)
def rec(t):
    gg = g[(g.home_team == t) | (g.away_team == t)]
    pf_ = np.where(gg.home_team == t, gg.home_score, gg.away_score); pa_ = np.where(gg.home_team == t, gg.away_score, gg.home_score); mg = pf_ - pa_
    return dict(W=int((mg > 0).sum()), L=int((mg < 0).sum()), PF=int(pf_.sum()), PA=int(pa_.sum()), n=len(gg),
                pyth=round((pf_.sum() ** 2.37) / (pf_.sum() ** 2.37 + pa_.sum() ** 2.37) * len(gg), 1))
def boot(t, B=3000):
    io = pb[pb.posteam == t].groupby('game_id').epa.agg(['sum', 'count']); idd = pb[pb.defteam == t].groupby('game_id').epa.agg(['sum', 'count'])
    gid = io.index.values; out = []
    for _ in range(B):
        s = rng.choice(gid, len(gid)); o = io.loc[s]; dd = idd.loc[s]
        out.append(o['sum'].sum() / o['count'].sum() - dd['sum'].sum() / dd['count'].sum())
    return np.array(out)
def nfl(aw, hm, extra=0.0):
    print(f'\n{aw}@{hm}')
    for t in [aw, hm]:
        r = rec(t); pp = pb[pb.posteam == t]; dp_ = pb[pb.defteam == t]
        print(' ', t, r, 'EPA of', round(off[t], 3), f'({rk(off, t)}.º)', 'def', round(de[t], 3), f'({rk(de, t, True)}.º)', 'net', round(net[t], 3), f'({rk(net, t)}.º)',
              '| pase of', round(pp[pp['pass'] == 1].epa.mean(), 3), 'carrera of', round(pp[pp.rush == 1].epa.mean(), 3),
              'pase def', round(dp_[dp_['pass'] == 1].epa.mean(), 3), 'carrera def', round(dp_[dp_.rush == 1].epa.mean(), 3), 'éxito', round(pp.success.mean(), 3))
    m0 = 0.5 * (net[hm] - net[aw]) * 61.6 + 1.5 + extra; ph = norm.cdf(m0 / 13.5)
    bh, ba = boot(hm), boot(aw); pbh = norm.cdf((0.5 * (bh - ba) * 61.6 + 1.5 + extra) / 13.5)
    print('  margen', hm, round(m0, 2), 'P(', hm, ')', round(ph, 3), '80%', np.percentile(pbh, [10, 90]).round(3))
    return ph
h0 = ga[(ga.season.between(2010, 2025)) & (ga.game_type == 'REG') & ga.spread_line.notna() & ga.home_score.notna()].copy()
h0['ph'] = norm.cdf(h0.spread_line / 13.5); h0['hw'] = (h0.home_score > h0.away_score).astype(float); h0.loc[h0.home_score == h0.away_score, 'hw'] = .5
h0['m'] = h0.home_score - h0.away_score; h0['rd'] = h0.home_rest - h0.away_rest
# 2) DAL (13 días) @ LA (7): ventaja de descanso del VISITANTE ≥ 5 días vs mercado y vs margen
p_la = nfl('DAL', 'LA')
for lab, k in [('visitante con ≥5 días más', h0.rd <= -5), ('visitante con 3–4 días más', h0.rd.between(-4, -3)), ('igual descanso', h0.rd == 0)]:
    x = h0[k]; res = x.m - x.spread_line
    print(' ', lab, 'n', len(x), 'local gana', x.hw.mean().round(3), 'esperado mercado', x.ph.mean().round(3),
          'margen real − esperado (local)', res.mean().round(2), 'ee', (res.std() / np.sqrt(len(x))).round(2), 'p', round(2 * norm.sf(abs(res.mean()) / (res.std() / np.sqrt(len(x)))), 3))
# visitante tras bye (rest ≥ 13) vs local con 7
x = h0[(h0.away_rest >= 13) & (h0.home_rest <= 8)]; res = x.m - x.spread_line
print('  visitante ≥13 días vs local ≤8: n', len(x), 'margen real−esperado', res.mean().round(2), 'p', round(2 * norm.sf(abs(res.mean()) / (res.std() / np.sqrt(len(x)))), 3),
      'visitante gana', (1 - x.hw).mean().round(3), 'esperado', (1 - x.ph).mean().round(3))
# regresión: margen real − línea ~ diferencia de descanso (todos)
xx = h0.rd.clip(-10, 10); res = h0.m - h0.spread_line; b = np.polyfit(xx, res, 1)[0]
se_b = res.std() / (xx.std() * np.sqrt(len(xx))); print('  pendiente por día de descanso (sobre mercado)', round(b, 3), 'ee', round(se_b, 3), 'p', round(2 * norm.sf(abs(b / se_b)), 3), 'n', len(xx))
# pendiente sin mercado: margen ~ rd (crudo)
b2 = np.polyfit(xx, h0.m, 1)[0]; se2 = h0.m.std() / (xx.std() * np.sqrt(len(xx))); print('  pendiente cruda margen ~ días', round(b2, 3), 'ee', round(se2, 3), 'p', round(2 * norm.sf(abs(b2 / se2)), 3))
# 4) MIA @ GB: favoritos de 13.5+ (2010–2025)
p_gb = nfl('MIA', 'GB')
fav = h0[h0.spread_line.abs() >= 13.5].copy(); fav['fw'] = np.where(fav.spread_line > 0, fav.hw, 1 - fav.hw); fav['pf'] = norm.cdf(fav.spread_line.abs() / 13.5)
fav['cub'] = np.where(fav.spread_line > 0, fav.m, -fav.m)
print('  favoritos ≥13.5 n', len(fav), 'ganan', fav.fw.mean().round(3), 'esperado Φ', fav.pf.mean().round(3), 'perdieron', int((fav.fw == 0).sum()),
      'margen medio', fav.cub.mean().round(1), 'vs esperado', fav.spread_line.abs().mean().round(1), '% ganan por <7', ((fav.cub > 0) & (fav.cub < 7)).mean().round(3))
z = (fav.fw.sum() - fav.pf.sum()) / np.sqrt((fav.pf * (1 - fav.pf)).sum()); print('  z', round(z, 2), 'p', round(2 * norm.sf(abs(z)), 3))
for lo, hi in [(13.5, 15.5), (15.5, 30)]:
    k = fav.spread_line.abs().between(lo, hi - .01); print('   ', lo, hi, 'n', k.sum(), 'ganan', fav[k].fw.mean().round(3), 'esp', fav[k].pf.mean().round(3))
# modelo v0 OOS: favoritos de ≥ 80% del modelo en 2026
res_ = []
for wk in range(5, 16):
    pw = pb[pb.week < wk]; o = pw.groupby('posteam').epa.mean(); dd = pw.groupby('defteam').epa.mean(); nt = o - dd
    for _, x in g[g.week == wk].iterrows():
        if x.home_score == x.away_score: continue
        mm = 0.5 * (nt[x.home_team] - nt[x.away_team]) * 61.6 + 1.5; res_.append((norm.cdf(mm / 13.5), int(x.home_score > x.away_score)))
res_ = np.array(res_); pf_ = np.maximum(res_[:, 0], 1 - res_[:, 0]); hit = np.where(res_[:, 0] > .5, res_[:, 1], 1 - res_[:, 1])
print('  v0 OOS n', len(res_), 'aciertos', hit.mean().round(3), 'Brier', ((res_[:, 0] - res_[:, 1]) ** 2).mean().round(3), '| ≥75%: n', (pf_ >= .75).sum(), 'ganan', hit[pf_ >= .75].mean().round(3), 'dijimos', pf_[pf_ >= .75].mean().round(3))
# ---------------- 3) LaLiga: Barcelona – Real Sociedad (sáb 19, 20:00 GMT = 14:00 CDMX). Europa v1: ataque/defensa con GF y GC.
LL = {'Barcelona':(17,16,0,1,68,18,48),'Real Madrid':(17,13,1,3,44,14,40),'Atlético':(17,11,2,4,37,22,35),'Betis':(16,9,4,3,28,23,31),
      'Sevilla':(16,7,5,4,28,23,26),'Real Sociedad':(17,8,1,8,28,34,25),'Athletic':(16,6,6,4,26,17,24),'Villarreal':(16,7,3,6,26,20,24),
      'Alavés':(16,5,6,5,25,24,21),'Racing':(16,6,3,7,25,36,21),'Deportivo':(16,4,7,5,20,24,19),'Osasuna':(16,5,4,7,16,29,19),
      'Espanyol':(16,4,6,6,17,17,18),'Rayo':(16,5,3,8,18,30,18),'Valencia':(16,4,5,7,15,23,17),'Celta':(16,2,8,6,14,19,14),
      'Levante':(16,2,7,7,22,30,13),'Getafe':(16,3,4,9,8,26,13),'Elche':(16,2,6,8,17,26,12),'Málaga':(16,0,5,11,13,40,5)}
assert all(v[1]*3+v[2]==v[6] and sum(v[1:4])==v[0] for v in LL.values()), 'tabla'
print('\nLaLiga suma GF', sum(v[4] for v in LL.values()), 'GC', sum(v[5] for v in LL.values()))
P = sum(v[0] for v in LL.values()); mu = sum(v[4] for v in LL.values()) / P   # goles por equipo por partido
def ll_match(h, a, Kk=6, HADV=1.15, NN=400000, jitter=False, rr=None):
    def att(t): v = LL[t]; return (v[4] + Kk * mu) / (v[0] + Kk) / mu
    def dfn(t): v = LL[t]; return (v[5] + Kk * mu) / (v[0] + Kk) / mu
    lh = mu * att(h) * dfn(a) * np.sqrt(HADV); la = mu * att(a) * dfn(h) / np.sqrt(HADV)
    return lh, la
lh, la = ll_match('Barcelona', 'Real Sociedad'); rr = np.random.default_rng(19)
x = rr.poisson(lh, 400000); y = rr.poisson(la, 400000)
print(f'Barcelona–Real Sociedad: goles {lh:.2f}-{la:.2f}  L {(x>y).mean():.3f} E {(x==y).mean():.3f} V {(x<y).mean():.3f}  Barça +2 o más {(x-y>=2).mean():.3f}  RS marca {(y>0).mean():.3f}')
for Kk, H_ in [(3, 1.15), (10, 1.15), (6, 1.0), (6, 1.3)]:
    a_, b_ = ll_match('Barcelona', 'Real Sociedad', Kk, H_); x2 = rr.poisson(a_, 200000); y2 = rr.poisson(b_, 200000); print('  sens K', Kk, 'loc', H_, 'L', (x2 > y2).mean().round(3))
WW = []
for i in range(3000):  # incertidumbre: GF/GC con error Poisson
    LLb = dict(LL)
    for t in ['Barcelona', 'Real Sociedad']:
        v = LL[t]; LLb[t] = (v[0], v[1], v[2], v[3], rr.poisson(v[4]), rr.poisson(v[5]), v[6])
    sv = LL.copy(); LL.update(LLb); a_, b_ = ll_match('Barcelona', 'Real Sociedad'); LL.update(sv)
    sk = np.subtract.outer(np.arange(12), np.arange(12)); pm = np.outer(poisson.pmf(np.arange(12), a_), poisson.pmf(np.arange(12), b_)); WW.append(pm[sk > 0].sum())
print('  80% L', np.percentile(WW, [10, 90]).round(3))
# Regresión a la media: puntos vs diferencia de goles (n = 20) y pitagórica de futbol (exp 1.35 → % de puntos)
X = np.array([(v[4]-v[5]) / v[0] for v in LL.values()]); Y = np.array([v[6] / v[0] for v in LL.values()])
bb, aa = np.polyfit(X, Y, 1); s_ = (Y - aa - bb * X).std(ddof=2)
for t in ['Barcelona', 'Real Sociedad', 'Real Madrid']:
    v = LL[t]; e = (aa + bb * (v[4]-v[5]) / v[0]) * v[0]; print(' ', t, 'pts', v[6], 'esperados por DG', round(e, 1), 'residuo', round(v[6] - e, 1), 'z', round((v[6] - e) / v[0] / s_, 2))
print('  r', round(np.corrcoef(X, Y)[0, 1], 3), 'ajuste', round(aa, 3), round(bb, 3))
# P(16-0-1 o mejor en 17 | fuerza de Barça) — Monte Carlo con su propia fuerza contra rivales promedio (local/visita mitad)
lh_, la_ = mu * ((68 + 6*mu)/(23)/mu) * 1, mu * ((18 + 6*mu)/(23)/mu)
pw = ((rr.poisson(lh_, 400000) > rr.poisson(la_, 400000))).mean(); pdw = ((rr.poisson(lh_, 400000) == rr.poisson(la_, 400000))).mean()
print('  P(gana un partido promedio)', round(pw, 3), 'P(≥16 de 17)', round(binom.sf(15, 17, pw), 3), 'P(0 empates en 17 | p empate)', round((1 - pdw) ** 17, 3), 'p emp', round(pdw, 3))
# Real Sociedad: 1 empate en 17 (raro): P(≤1 empate | p empate 0.25)
print('  RS ≤1 empate en 17 con p=.25:', round(binom.cdf(1, 17, .25), 4), '| liga % empates', round(sum(v[2] for v in LL.values()) / P, 3))
