"""xGol 1 ene 2027. Resumen jue 31 (BAL@CIN) + 4 ideas (2–4 ene). Sin xgol-data (repo privado no dado a esta sesión) → sin NBA.
NFL: nflverse games.csv + pbp 2026 (semanas 1–17)."""
import numpy as np, os, io, contextlib, importlib.util
import pandas as pd
from scipy.stats import norm, binom, pearsonr, poisson, ttest_ind
os.environ.setdefault('NFL_DIR', '/tmp/nfl'); ND = os.environ['NFL_DIR']
rng = np.random.default_rng(101)
src20 = open('models/ideas_1220.py').read(); a_ = src20.index('ga = pd.read_csv('); b_ = src20.index('# ---- Idea 1: DEN @ LV')
with contextlib.redirect_stdout(io.StringIO()):
    exec(src20[a_:b_])
print('NFL semanas', pb.week.max(), 'partidos', len(g))
pbx = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['game_id', 'posteam', 'defteam', 'sack', 'qb_dropback', 'interception', 'fumble_lost', 'season_type', 'down', 'third_down_converted', 'third_down_failed', 'yardline_100', 'drive', 'fixed_drive_result', 'epa'])
pbx = pbx[pbx.season_type == 'REG']
def extra(t):
    s = pbx[pbx.posteam == t]; d = pbx[pbx.defteam == t]; ng = s.game_id.nunique()
    t3 = s.third_down_converted.sum() / (s.third_down_converted.sum() + s.third_down_failed.sum())
    rz = s[s.yardline_100 <= 20].drop_duplicates(['game_id', 'drive']); rzt = (rz.fixed_drive_result == 'Touchdown').mean()
    print(f'   {t}: capturas recibidas/intento {s[s.qb_dropback == 1].sack.mean():.3f} hechas/p {d.sack.sum() / ng:.2f} | pérdidas cometidas {int(s.interception.sum() + s.fumble_lost.sum())} forzadas {int(d.interception.sum() + d.fumble_lost.sum())} | 3.ª conv {t3:.3f} | TD en zona roja {rzt:.3f}')

import sys
games = [('WAS','JAX'),('KC','LAC'),('NO','ATL'),('SEA','CAR'),('IND','CLE'),('NYG','DAL'),('BUF','MIA'),('MIN','NYJ'),('LA','TB'),('PIT','TEN'),('LV','ARI'),('DET','CHI'),('PHI','SF'),('DEN','NE'),('HOU','GB')]
for aw, hm in games:
    m0 = 0.5 * (net[hm] - net[aw]) * 61.6 + 1.5
    ma, *_ = margins(aw); mh, *_ = margins(hm)
    print(f'{aw}@{hm}: P({hm}) {norm.cdf(m0/13.5):.3f}  rec {aw} {(ma>0).sum()}-{(ma<0).sum()}-{(ma==0).sum()} net {net[aw]:+.3f}({rk(net,aw)}) | {hm} {(mh>0).sum()}-{(mh<0).sum()}-{(mh==0).sum()} net {net[hm]:+.3f}({rk(net,hm)})')

# ============ Resumen jue 31: BAL@CIN (portadas_1229 idea 2: CIN 64%, 80%: 56–71)
print('\n=== Resumen BAL@CIN')
print('Brier', round((1 - .64) ** 2, 4))
b_ = pb[pb.posteam == 'BAL']; st = b_.groupby(['week', 'passer_player_name']).size().unstack().fillna(0).idxmax(axis=1); ep = b_.groupby('week').epa.mean()
nj = ep[st != 'L.Jackson']; prev = nj.iloc[:-1]; z = (nj.iloc[-1] - prev.mean()) / prev.std(ddof=1)
print('BAL sin Jackson previo', round(prev.mean(), 3), 'sd', round(prev.std(ddof=1), 3), 'n', len(prev), 'sem17', round(nj.iloc[-1], 3), 'z', round(z, 2), 'P(≥ | normal)', round(norm.sf(z), 3))
x = pb[pb.game_id == '2026_17_BAL_CIN']
for t in ['BAL', 'CIN']: print(' ', t, 'EPA/j', round(x[x.posteam == t].epa.mean(), 3), 'éxito', round(x[x.posteam == t].success.mean(), 3), 'jugadas', len(x[x.posteam == t]))
print('  CIN prob mínima de ganar', round(x.home_wp.min(), 3) if 'home_wp' in x else 'n/a')

# ============ Idea 1: MIN @ NYJ (récord vs realidad)
print('\n=== Idea 1 MIN@NYJ')
p_nyj = nfl('MIN', 'NYJ')
for t in ['MIN', 'NYJ']:
    m, f, c = margins(t); cl = (np.abs(m) <= 8) & (m != 0); k = cl.sum(); w = (m[cl] > 0).sum()
    print(f'  {t}: V {(m>0).sum()} pitagórica {pyth(f.sum(), c.sum(), len(m)):.1f} PF {f.sum()} PA {c.sum()} dif {int(m.sum())} | cerrados {w}-{k-w} P(≥{w} de {k}|50%) {binom.sf(w-1, k, .5):.3f}')
m, f, c = margins('MIN'); sims = (rng.normal(m.mean(), 13.5, (200000, 15)) > 0).sum(1); print('  MIN MC V con su margen medio', round(m.mean(), 2), 'media', sims.mean().round(2), 'P(≥10)', (sims >= 10).mean().round(3))
# histórico: ≥2 V sobre pitagórica tras 15 → resto
ga2 = ga[(ga.season.between(2010, 2025)) & (ga.game_type == 'REG') & ga.home_score.notna()].copy(); rows = []
for s_, d0 in ga2.groupby('season'):
    for t in set(d0.home_team) | set(d0.away_team):
        xx = d0[(d0.home_team == t) | (d0.away_team == t)].sort_values('gameday')
        mm = np.where(xx.home_team == t, xx.home_score - xx.away_score, xx.away_score - xx.home_score)
        ff = np.where(xx.home_team == t, xx.home_score, xx.away_score); cc = np.where(xx.home_team == t, xx.away_score, xx.home_score)
        if len(mm) < 16: continue
        k = 15; w = (mm[:k] > 0).sum() + .5 * (mm[:k] == 0).sum(); py = pyth(ff[:k].sum(), cc[:k].sum(), k)
        rows.append((w - py, (mm[k:] > 0).sum(), len(mm) - k, py / k))
H = pd.DataFrame(rows, columns=['luck', 'rw', 'rn', 'pyp']); L = H[H.luck >= 2]
print('  hist ≥2 V sobre pitagórica tras 15: n', len(L), 'resto gana', round(L.rw.sum() / L.rn.sum(), 3), 'pitag media', round(L.pyp.mean(), 3))
r_, p_ = pearsonr(H.luck, H.rw / H.rn - H.pyp); print('  r(suerte, resto−pitag)', round(r_, 3), 'p', round(p_, 3), 'n', len(H))
extra('MIN'); extra('NYJ')
ms = 0.5 * (net['NYJ'] - net['MIN']) * 61.6 + 1.5
print('  sens NYJ sin Smith (supuesto −3):', round(norm.cdf((ms - 3) / 13.5), 3))

# ============ Idea 2: BUF @ MIA
print('\n=== Idea 2 BUF@MIA')
p_mia = nfl('BUF', 'MIA')
for t in ['BUF', 'MIA']:
    m, f, c = margins(t); cl = (np.abs(m) <= 8) & (m != 0); k = cl.sum(); w = (m[cl] > 0).sum()
    print(f'  {t}: V {(m>0).sum()} pitagórica {pyth(f.sum(), c.sum(), len(m)):.1f} PF {f.sum()} PA {c.sum()} dif {int(m.sum())} | cerrados {w}-{k-w} P(≤{w} de {k}|50%) {binom.cdf(w, k, .5):.4f}')
m, f, c = margins('MIA'); pk = pyth(f.sum(), c.sum(), len(m)) / len(m); print('  MIA P(≤1 V de 15 | pitagórica', round(pk, 3), ')', round(binom.cdf(1, 15, pk), 4))
sims = (rng.normal(m.mean(), 13.5, (200000, 15)) > 0).sum(1); print('  MIA MC con margen medio', round(m.mean(), 2), 'V media', sims.mean().round(2), 'P(≤1)', (sims <= 1).mean().round(4))
extra('BUF'); extra('MIA')
print('  primer duelo', ga[(ga.season == 2026) & (((ga.home_team == 'BUF') & (ga.away_team == 'MIA')) | ((ga.home_team == 'MIA') & (ga.away_team == 'BUF')))][['week', 'away_team', 'away_score', 'home_team', 'home_score']].to_string())
print('  MIA margen en cerrados', sorted(m[np.abs(m) <= 8]))
mb = 0.5 * (net['MIA'] - net['BUF']) * 61.6 + 1.5; print('  sens BUF sin Moore/Knox/Kincaid (supuesto −1.5):', round(norm.cdf((mb + 1.5) / 13.5), 3))

# ============ Idea 3: SEA @ CAR
print('\n=== Idea 3 SEA@CAR')
p_car = nfl('SEA', 'CAR'); extra('SEA'); extra('CAR')
for t in ['SEA', 'CAR']:
    m, f, c = margins(t); print(f'  {t}: V {(m>0).sum()} pitag {pyth(f.sum(), c.sum(), len(m)):.1f} últimos 5 márgenes {list(m[-5:])}')
    pp = pb[pb.posteam == t]; w1 = pp[pp.week <= 8].epa.mean(); w2 = pp[pp.week >= 9].epa.mean(); print(f'    EPA of sem 1–8 {w1:.3f} vs 9–17 {w2:.3f}')
# net por tramo SEA (racha): semanas 13–17 vs resto, t de Welch por partido
for t in ['SEA', 'CAR']:
    o = pb[pb.posteam == t].groupby('week').epa.mean(); d = pb[pb.defteam == t].groupby('week').epa.mean(); nt = (o - d).dropna()
    a, b = nt[nt.index >= 13], nt[nt.index < 13]; tt, pv = ttest_ind(a, b, equal_var=False); print(f'  {t} neto/partido últimas {len(a)}: {a.mean():+.3f} vs antes {b.mean():+.3f}  Welch p {pv:.3f}')
mm = 0.5 * (net['CAR'] - net['SEA']) * 61.6 + 1.5; print('  margen CAR', round(mm, 2), 'P(una posesión)', round(norm.cdf((8 - mm) / 13.5) - norm.cdf((-8 - mm) / 13.5), 3))
mh = ga[(ga.season == 2026) & (ga.home_team == 'CAR') & ga.home_score.notna()]; print('  CAR en casa', (mh.home_score > mh.away_score).sum(), '-', (mh.home_score < mh.away_score).sum())
ma = ga[(ga.season == 2026) & (ga.away_team == 'SEA') & ga.home_score.notna()]; print('  SEA fuera', (ma.away_score > ma.home_score).sum(), '-', (ma.away_score < ma.home_score).sum())
print('  sens SEA sin Lawrence, Nelson, Jobe (supuesto −1.5 a SEA):', round(norm.cdf((mm + 1.5) / 13.5), 3))

# extras
tk = {t: int(pbx[pbx.defteam == t].interception.sum() + pbx[pbx.defteam == t].fumble_lost.sum()) for t in pbx.defteam.dropna().unique()}
print('\nTakeaways top', sorted(tk.items(), key=lambda z: -z[1])[:4])
print('NYJ P(≤2 de 8 cerrados | 50%)', round(binom.cdf(2, 8, .5), 3))
L3 = H[H.luck >= 2.5]; print('hist ≥2.5 sobre pitag: n', len(L3), 'resto', round(L3.rw.sum() / L3.rn.sum(), 3), 'pitag', round(L3.pyp.mean(), 3))
print('BUF P(≥8 de 10 cerrados | 50%)', round(binom.sf(7, 10, .5), 4))

# ============ Idea 4: Liverpool–Coventry (sáb 2 ene 09:00 CDMX) — tabla tras J18 (ideas_1231)
spec = importlib.util.spec_from_file_location('e', 'models/europa_v0_1127.py')
with contextlib.redirect_stdout(io.StringIO()):
    e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
src31 = open('models/ideas_1231.py').read(); S_ = src31[src31.index('S_ = """') + 8: src31.index('"""', src31.index('S_ = """') + 8)]
PL = {}
for r in S_.replace('\n', '').split(';'):
    *nm, P_, W, D, L_, F, A, Pt = r.split(); PL[' '.join(nm)] = tuple(int(v) for v in (P_, W, D, L_, F, A, Pt))
print('\n=== Idea 4 Liverpool–Coventry', PL['Liverpool'], PL['Coventry'])
e.report(PL, 'Liverpool', 'Coventry')
lh, la, pw, pd_, pl, x, y = e.match(PL, 'Liverpool', 'Coventry'); print('  goles esp', round(lh, 2), round(la, 2), 'LIV 3+', (x >= 3).mean().round(3), 'COV anota', (y >= 1).mean().round(3), 'total 3+', (x + y >= 3).mean().round(3))
# Anfield: 12 GF en 9 casa vs 17 en 9 fuera (The False 9). Prueba condicional binomial: de 29 goles, P(≤12 en casa | p = e^{0.3}/(1+e^{0.3}) ajustada por localía) y p=0.5
from scipy.stats import binomtest
ph = np.exp(.30 / 2) / (np.exp(.30 / 2) + np.exp(-.30 / 2))  # localía +0.30 goles sobre media ~1.4 → cociente aprox
ratio = (PL['Liverpool'][4] / 18 + .15) / (PL['Liverpool'][4] / 18 - .15); ph2 = ratio / (1 + ratio)
print('  P(casa) supuesto', round(ph2, 3), 'binom P(≤12 de 29)', round(binom.cdf(12, 29, ph2), 3), '| con 0.5', round(binom.cdf(12, 29, .5), 3))
# Coventry fuera 17 GC en 8 (2.1/p)
print('  COV GC fuera/p', round(17 / 8, 2), 'casa/p', round((40 - 17) / 10, 2))
# sensibilidad: Liverpool sin Van Dijk, Gravenberch, Ekitike (supuesto −10% ataque, +10% goles en contra)
r_ = np.random.default_rng(4); x2 = r_.poisson(lh * .9, 400000); y2 = r_.poisson(la * 1.1, 400000); print('  sens bajas LIV: L', (x2 > y2).mean().round(3), 'E', (x2 == y2).mean().round(3), 'V', (x2 < y2).mean().round(3))
e.pts_vs_goals(PL, 'Liverpool'); e.pts_vs_goals(PL, 'Coventry')
