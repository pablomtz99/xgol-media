"""xGol 27 dic. Resumen sáb 26 (probabilidades fijadas antes en portadas_1225: CIN 61% en IND, MIN 57% vs WAS, Newcastle–City 37.5/25.1/37.4,
Fulham–Brighton 19.4/21.7/59.0). Propuestas, no publicadas en Instagram. Sin xgol-data (repo privado no accesible).
Resultados: nflverse games.csv (CIN 41-23 IND; WAS 17-10 MIN); TUDN + theScore 98425 (Newcastle 1-2 Man City: Haaland 17', Murphy 41', Doku 44');
Sports Mole widget + tabla TUDN/ESPN/Legz cuadran (Fulham 0-4 Brighton: Hinshelwood 6' 50', Kostoulas 57', Ayari 90').
4 ideas: NFL domingo 27 (7 partidos sin SF@KC ni JAX@DAL, ya propuestos) probabilidad compuesta; NFL NYG@DET (lun 28);
Premier Everton–Man City y Tottenham–Brighton (mar 29). Tabla PL tras el 26: TUDN."""
import numpy as np, os, io, contextlib, importlib.util
import pandas as pd
from scipy.stats import norm, binom, poisson, pearsonr
rng = np.random.default_rng(1227)
ND = os.environ['NFL_DIR']; src20 = open('models/ideas_1220.py').read(); a_ = src20.index('ga = pd.read_csv('); b_ = src20.index('# ---- Idea 1: DEN @ LV')
exec(src20[a_:b_])
# ---------------- Resumen sábado 26
print('=== Resumen sáb 26')
B = [('Bengals 41-23 Colts', .61, 1), ('Commanders 17-10 Vikings', .57, 0), ('Brighton 4-0 en Fulham', .59, 1)]
p = np.array([b[1] for b in B]); h = np.array([b[2] for b in B]); d = np.array([1.])
for q in p: d = np.convolve(d, [1 - q, q])
print(' con favorito', h.sum(), 'de 3, esp', p.sum().round(2), 'P(k)', d.round(3), 'Brier binario', ((p - h) ** 2).mean().round(3))
for b in B: print('  ', b, round((b[1] - b[2]) ** 2, 3))
def b3(pv, r): o = np.zeros(3); o[r] = 1; return ((np.array(pv) - o) ** 2).sum()
bn = b3([.375, .251, .374], 2); bf = b3([.194, .217, .590], 2); print('  Brier 3 vías NEW–MCI', round(bn, 3), 'FUL–BHA', round(bf, 3), 'media', round((bn + bf) / 2, 3), '| reparto parejo', round(b3([1/3]*3, 2), 3))
print('  NFL Brier', round(((.61 - 1) ** 2 + .57 ** 2) / 2, 3), '| OOS acumulado 128+1 de 194+2 =', 129, 'de', 196, round(129 / 196, 3))
print('  NFL Brier acumulado ≈', round((0.224 * 194 + (.39 ** 2) + (.57 ** 2)) / 196, 3))
# estadísticas del partido WAS@MIN (pérdidas) y CIN@IND
pf_ = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['game_id', 'posteam', 'defteam', 'interception', 'fumble_lost', 'epa', 'play_type', 'passer_player_name', 'passing_yards', 'pass_touchdown', 'sack', 'week', 'season_type'])
for gid in ['2026_16_WAS_MIN', '2026_16_CIN_IND']:
    z = pf_[pf_.game_id == gid]
    for t in z.posteam.dropna().unique():
        zz = z[z.posteam == t]; ps = zz[zz.play_type.isin(['pass', 'run'])]
        print(' ', gid, t, 'pérdidas', int(zz.interception.fillna(0).sum() + zz.fumble_lost.fillna(0).sum()), 'EPA/j', round(ps.epa.mean(), 3), 'yd pase', int(zz.passing_yards.fillna(0).sum()),
              'QB', zz.passer_player_name.value_counts().head(2).to_dict())
# ---------------- Idea 1: domingo 27, 7 partidos (probabilidad compuesta)
print('\n=== Idea 1 domingo')
S = [('TB', 'ATL'), ('CLE', 'BAL'), ('LAC', 'MIA'), ('ARI', 'NO'), ('NE', 'NYJ'), ('CAR', 'PIT'), ('TEN', 'LV')]
P = []
with contextlib.redirect_stdout(io.StringIO()) as buf:
    for aw, hm in S: P.append(nfl(aw, hm))
print(buf.getvalue())
P = np.array(P); fav = np.maximum(P, 1 - P); d = np.array([1.])
for q in fav: d = np.convolve(d, [1 - q, q])
print(' favoritos', [(f'{aw}@{hm}', (hm if q >= .5 else aw), round(max(q, 1 - q), 3)) for (aw, hm), q in zip(S, P)])
print(' esperados', fav.sum().round(2), 'P(k)', d.round(3), 'P(los 7)', d[-1].round(4), '80% k', [int(np.searchsorted(np.cumsum(d), .1)), int(np.searchsorted(np.cumsum(d), .9))])
print(' moda', d.argmax(), 'P(≤4)', d[:5].sum().round(3))
for aw, hm in S:
    for t in [aw, hm]:
        m, f, c = margins(t); print('  ', t, f'{(m>0).sum()}-{(m<0).sum()}-{(m==0).sum()}', 'dif', int(m.sum()), 'net rk', rk(net, t))
# Prueba: ¿la localía pesa más en diciembre (semanas 15+)? 2010–2025
h0['hw'] = (h0.home_score > h0.away_score).astype(float) + .5 * (h0.home_score == h0.away_score); h0n = h0[h0.location == 'Home']
a = h0n[h0n.week >= 15].hw; b = h0n[h0n.week < 15].hw
z = (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))
print(' localía sem 15+', round(a.mean(), 3), 'n', len(a), '| sem 1–14', round(b.mean(), 3), 'n', len(b), 'z', round(z, 2), 'p', round(2 * norm.sf(abs(z)), 3))
ma = (h0n[h0n.week >= 15].home_score - h0n[h0n.week >= 15].away_score).mean(); mb = (h0n[h0n.week < 15].home_score - h0n[h0n.week < 15].away_score).mean(); print(' margen local', round(ma, 2), round(mb, 2))
# 2026 hasta ahora
g26 = g[g.location == 'Home']; print(' localía 2026', round(((g26.home_score > g26.away_score) + .5 * (g26.home_score == g26.away_score)).mean(), 3), 'n', len(g26), 'margen', round((g26.home_score - g26.away_score).mean(), 2))
# calibración NFL v0 2026 fuera de muestra (reconstrucción semana a semana)
rows = []
for w in range(3, 17):
    pbw = pb[pb.week < w]; o_ = pbw.groupby('posteam').epa.mean(); d_ = pbw.groupby('defteam').epa.mean(); n_ = o_ - d_
    for _, r in g[(g.week == w)].iterrows():
        if r.home_team not in n_ or r.away_team not in n_: continue
        ph = norm.cdf((0.5 * (n_[r.home_team] - n_[r.away_team]) * 61.6 + (1.5 if r.location == 'Home' else 0)) / 13.5)
        if r.home_score == r.away_score: continue
        rows.append((ph, int(r.home_score > r.away_score)))
C = pd.DataFrame(rows, columns=['p', 'h']); C['f'] = np.maximum(C.p, 1 - C.p); C['hit'] = ((C.p >= .5) == (C.h == 1)).astype(int)
print(' reconstrucción OOS sem 3–16', C.hit.sum(), 'de', len(C), 'Brier', round(((C.p - C.h) ** 2).mean(), 3))
for lo, hi in [(.5, .6), (.6, .7), (.7, 1)]:
    k = C[(C.f >= lo) & (C.f < hi)]; print('   tramo', lo, hi, 'n', len(k), 'dijimos', round(k.f.mean(), 3), 'pasó', round(k.hit.mean(), 3))
# ---------------- Idea 2: NYG @ DET
print('\n=== Idea 2 NYG@DET')
pd_ = nfl('NYG', 'DET')
sk = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['posteam', 'defteam', 'sack', 'pass', 'qb_dropback', 'season_type', 'interception', 'fumble_lost', 'drive', 'game_id', 'series_result', 'play_type'])
sk = sk[sk.season_type == 'REG']; db = sk[sk.qb_dropback == 1]
sr_def = db.groupby('defteam').sack.mean(); sr_off = db.groupby('posteam').sack.mean(); lg = db.sack.mean()
print('  DET capturas', int(db[db.defteam == 'DET'].sack.sum()), 'tasa def', round(sr_def['DET'], 3), 'rk', rk(sr_def, 'DET'), '| NYG permite', round(sr_off['NYG'], 3), 'rk (menos=1)', rk(sr_off, 'NYG', True), '| liga', round(lg, 3))
# tasa esperada en el duelo (log5)
def log5(a, b, l): return (a * b / l) / (a * b / l + (1 - a) * (1 - b) / (1 - l))
print('  tasa esperada duelo (log5)', round(log5(sr_def['DET'], sr_off['NYG'], lg), 3), 'por ~35 dropbacks', round(35 * log5(sr_def['DET'], sr_off['NYG'], lg), 2))
to = sk.copy(); to['to'] = to.interception.fillna(0) + to.fumble_lost.fillna(0)
for t in ['NYG', 'DET']:
    gv = to[to.posteam == t].to.sum(); tk = to[to.defteam == t].to.sum(); print(' ', t, 'pérdidas', int(gv), 'recuperadas', int(tk), 'margen', int(tk - gv))
for t in ['NYG', 'DET']:
    m, f, c = margins(t); cl = (np.abs(m) <= 8) & (m != 0); print(' ', t, 'pyth', round(pyth(f.sum(), c.sum(), len(m)), 1), 'V', (m > 0).sum(), 'E', (m == 0).sum(), 'dif', int(m.sum()), 'cerrados', (m[cl] > 0).sum(), '-', (m[cl] < 0).sum())
# Prueba: récord vs pitagórica 2010–2025 tras 14 partidos (como SF): equipos con ≥1.5 V sobre pitagórica
rows = []
for s in range(2010, 2026):
    gs = h0[h0.season == s]
    for t in set(gs.home_team):
        x = gs[(gs.home_team == t) | (gs.away_team == t)].sort_values('gameday')
        mm = np.where(x.home_team == t, x.home_score - x.away_score, x.away_score - x.home_score)
        ff = np.where(x.home_team == t, x.home_score, x.away_score); cc = np.where(x.home_team == t, x.away_score, x.home_score)
        a1, b1 = mm[:14], mm[14:]
        if len(b1) == 0: continue
        wa = (a1 > 0).sum() + .5 * (a1 == 0).sum(); py = pyth(ff[:14].sum(), cc[:14].sum(), 14)
        rows.append(dict(luck=wa - py, wb=((b1 > 0).sum() + .5 * (b1 == 0).sum()), nb=len(b1), py=py / 14, wa=wa / 14))
R = pd.DataFrame(rows); hi = R[R.luck >= 1.5]
xx = hi.wb.sum(); nn = hi.nb.sum(); exp_ = (hi.py * hi.nb).sum(); expr = (hi.wa * hi.nb).sum()
print('  ≥+1.5 sobre pitag en 14: equipos', len(hi), 'después', xx, 'de', nn, round(xx / nn, 3), '| esperado pitag', round(exp_ / nn, 3), 'récord', round(expr / nn, 3))
zz = (xx - expr) / np.sqrt((hi.wa * (1 - hi.wa) * hi.nb).sum()); print('  vs récord z', round(zz, 2), 'p', round(2 * norm.sf(abs(zz)), 4))
zz2 = (xx - exp_) / np.sqrt((hi.py * (1 - hi.py) * hi.nb).sum()); print('  vs pitag z', round(zz2, 2), 'p', round(2 * norm.sf(abs(zz2)), 3))
# ---------------- Premier (Europa v0) con tabla tras el 26 dic (TUDN)
spec = importlib.util.spec_from_file_location('e', 'models/europa_v0_1127.py')
with contextlib.redirect_stdout(io.StringIO()):
    e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
S_ = """Arsenal 16 11 4 1 28 14 37;Man City 17 10 4 3 34 22 34;Brighton 17 10 3 4 36 11 33;Liverpool 17 8 6 3 24 17 30;Aston Villa 17 7 7 3 31 23 28;
Leeds 17 7 6 4 22 14 27;Brentford 17 6 8 3 29 17 26;Hull 17 6 7 4 23 17 25;Newcastle 17 7 4 6 26 23 25;Chelsea 16 7 2 7 30 29 23;Tottenham 17 6 5 6 18 17 23;
Bournemouth 17 6 5 6 22 23 23;Nottingham Forest 16 4 6 6 17 21 18;Everton 17 4 6 7 18 25 18;Sunderland 17 4 5 8 16 25 17;Coventry 16 5 1 10 17 34 16;
Fulham 17 2 7 8 15 27 13;Ipswich 17 3 4 10 18 35 13;Crystal Palace 16 3 3 10 22 38 12;Man Utd 16 2 5 9 21 35 11"""
PL = {}
for r in S_.replace('\n', '').split(';'):
    *nm, P_, W, D, L, F, A, Pt = r.split(); PL[' '.join(nm)] = tuple(int(v) for v in (P_, W, D, L, F, A, Pt))
assert all(v[1] * 3 + v[2] == v[6] and sum(v[1:4]) == v[0] for v in PL.values()) and sum(v[4] for v in PL.values()) == sum(v[5] for v in PL.values())
M = e.mu(PL); print('\nPL goles/partido', round(M, 3), 'partidos', sum(v[0] for v in PL.values()) / 2)
print('\n=== Idea 3 Everton–Man City'); e.report(PL, 'Everton', 'Man City')
lh, la, pw, pd__, pl_, x, y = e.match(PL, 'Everton', 'Man City'); print('  goles esp', round(lh, 2), round(la, 2), 'MCI 2+', (y >= 2).mean().round(3), 'EVE anota', (x > 0).mean().round(3), '3+', (x + y >= 3).mean().round(3))
for t in ['Everton', 'Man City']: e.pts_vs_goals(PL, t)
r_ = np.random.default_rng(4); x2 = r_.poisson(lh, 400000); y2 = r_.poisson(la * .97, 400000); print('  sens MCI −3% (Kovačić):', (x2 > y2).mean().round(3), (x2 == y2).mean().round(3), (x2 < y2).mean().round(3))
# Everton 5 sin ganar (forma LDLLL theScore): P(0 V en 5 | sus goles)
v = PL['Everton']; r_ = np.random.default_rng(6); xa = r_.poisson(v[4] / v[0], (400000, 5)); ya = r_.poisson(v[5] / v[0], (400000, 5)); print('  EVE P(0 V en 5 | sus goles)', ((xa > ya).sum(1) == 0).mean().round(3))
# City visitante: goles por partido; Haaland 16 en 17 (theScore) vs goles City 34 → 47%
print('  Haaland 16 de 34 goles de City', round(16 / 34, 3))
print('\n=== Idea 4 Tottenham–Brighton'); e.report(PL, 'Tottenham', 'Brighton')
lh, la, pw, pd__, pl_, x, y = e.match(PL, 'Tottenham', 'Brighton'); print('  goles esp', round(lh, 2), round(la, 2), 'BHA portería a cero', (x == 0).mean().round(3), 'menos de 3', (x + y < 3).mean().round(3))
for t in ['Brighton', 'Tottenham']: e.pts_vs_goals(PL, t)
lam = M / 2 * 17; print('  BHA 11 GC en 17 vs media', round(lam, 1), 'P(≤11)', poisson.cdf(11, lam).round(5), '| con 20 equipos', round(1 - (1 - poisson.cdf(11, lam)) ** 20, 3))
print('  BHA DG +25 rk', sorted([v[4] - v[5] for v in PL.values()], reverse=True).index(25) + 1)
# Brighton sin Dunk: supuesto +8% goles recibidos
r_ = np.random.default_rng(7); x2 = r_.poisson(lh * 1.08, 400000); y2 = r_.poisson(la, 400000); print('  sens TOT +8% (sin Dunk):', (x2 > y2).mean().round(3), (x2 == y2).mean().round(3), (x2 < y2).mean().round(3))
# Spurs 18-17: goles a favor más bajos entre los de arriba
print('  TOT GF', PL['Tottenham'][4], 'rk GF', sorted([v[4] for v in PL.values()], reverse=True).index(18) + 1)
