"""xGol 2 ene 2027. Sin resumen (no hubo probabilidades fijadas para el vie 1). 4 ideas (3 ene): PHI@SF, NYG@DAL, LA@TB, Chelsea–Newcastle.
Sin xgol-data → sin NBA. NFL: nflverse games.csv + pbp 2026 (semanas 1–17; solo jue 31 de la 17)."""
import numpy as np, os, io, contextlib, importlib.util
import pandas as pd
from scipy.stats import norm, binom, ttest_ind, poisson
os.environ.setdefault('NFL_DIR', '/tmp/nfl'); ND = os.environ['NFL_DIR']
rng = np.random.default_rng(102)
src20 = open('models/ideas_1220.py').read(); a_ = src20.index('ga = pd.read_csv('); b_ = src20.index('# ---- Idea 1: DEN @ LV')
with contextlib.redirect_stdout(io.StringIO()):
    exec(src20[a_:b_])
pbx = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['game_id', 'week', 'posteam', 'defteam', 'sack', 'qb_dropback', 'interception', 'fumble_lost', 'season_type', 'third_down_converted', 'third_down_failed', 'epa', 'pass', 'rush', 'passer_player_name', 'receiver_player_name'])
pbx = pbx[pbx.season_type == 'REG']
def extra(t):
    s = pbx[pbx.posteam == t]; d = pbx[pbx.defteam == t]; ng = s.game_id.nunique()
    t3 = s.third_down_converted.sum() / (s.third_down_converted.sum() + s.third_down_failed.sum())
    print(f'   {t}: capturas rec/int {s[s.qb_dropback == 1].sack.mean():.3f} hechas/p {d.sack.sum() / ng:.2f} | pérd com {int(s.interception.sum() + s.fumble_lost.sum())} forz {int(d.interception.sum() + d.fumble_lost.sum())} | 3.ª {t3:.3f} | pase of {s[s["pass"]==1].epa.mean():+.3f} carrera of {s[s.rush==1].epa.mean():+.3f} pase def {d[d["pass"]==1].epa.mean():+.3f} carrera def {d[d.rush==1].epa.mean():+.3f}')
def rec(t):
    m, f, c = margins(t); cl = (np.abs(m) <= 8) & (m != 0); k = cl.sum(); w = (m[cl] > 0).sum()
    print(f'  {t}: {(m>0).sum()}-{(m<0).sum()}-{(m==0).sum()} pitag {pyth(f.sum(), c.sum(), len(m)):.1f} PF {f.sum():.0f} PC {c.sum():.0f} dif {m.sum():+.0f} | cerrados {w}-{k-w} P(≥{w}|50%) {binom.sf(w-1, k, .5):.4f} | off {off[t]:+.3f}({rk(off,t)}) def {de[t]:+.3f}({rk(de,t,False) if "rev" in rk.__code__.co_varnames else ""}) net {net[t]:+.3f}({rk(net,t)})')
    return m, f, c
def qbsplit(t, qb):
    s = pbx[pbx.posteam == t]; st = s[s.qb_dropback == 1].groupby(['week', 'passer_player_name']).size().unstack().fillna(0).idxmax(axis=1)
    ep = s.groupby('week').epa.mean(); a = ep[st == qb]; b = ep[st != qb]; tt, pv = ttest_ind(a, b, equal_var=False)
    print(f'  {t} EPA/j con {qb} {a.mean():+.3f} (n {len(a)}) sin {b.mean():+.3f} (n {len(b)}) Welch p {pv:.4f}; titulares sin él: {dict(st[st != qb].value_counts())}'); return a, b, st

# ===== Idea 1 PHI @ SF (dom 3 ene 15:25 CDMX)
print('=== PHI@SF'); P1 = nfl('PHI', 'SF'); mp, _, _ = rec('PHI'); ms, _, _ = rec('SF'); extra('PHI'); extra('SF')
a, b, st = qbsplit('PHI', 'J.Hurts'); print('  PHI titulares por semana', dict(st))
m0 = 0.5 * (net['SF'] - net['PHI']) * 61.6 + 1.5
for s_ in [-3, -6]: print(f'  sens SF descansa titulares (supuesto {s_}): P(SF) {norm.cdf((m0 + s_) / 13.5):.3f}')
# PHI sin Hurts: net usando solo partidos sin Hurts en ataque
pp = pbx[(pbx.posteam == 'PHI') & (pbx.week.isin(b.index))].epa.mean(); nh = pp - de['PHI']; mh = 0.5 * (net['SF'] - nh) * 61.6 + 1.5
print(f'  PHI net sin Hurts {nh:+.3f} → margen SF {mh:.2f} P(SF) {norm.cdf(mh/13.5):.3f}; con descanso −6: {norm.cdf((mh-6)/13.5):.3f}')
print('  P(SF gana por 14+)', round(norm.sf((14 - m0) / 13.5), 3), 'margen', round(m0, 2))
# histórico: favoritos ya clasificados en última/penúltima semana? usar spread no (no mostrar). Históricamente: equipos con ≥12 V tras 15 en sem 17-18, ganan %
ga2 = ga[(ga.season.between(2010, 2025)) & (ga.game_type == 'REG') & ga.home_score.notna()].copy(); rows = []
for s_, d0 in ga2.groupby('season'):
    W = d0.week.max()
    for _, r in d0[d0.week == W].iterrows():
        for t, o, sgn in [(r.home_team, r.away_team, 1), (r.away_team, r.home_team, -1)]:
            prev = d0[(d0.week < W) & ((d0.home_team == t) | (d0.away_team == t))]
            w = ((prev.home_team == t) & (prev.home_score > prev.away_score)).sum() + ((prev.away_team == t) & (prev.away_score > prev.home_score)).sum()
            po = d0[(d0.week < W) & ((d0.home_team == o) | (d0.away_team == o))]
            wo = ((po.home_team == o) & (po.home_score > po.away_score)).sum() + ((po.away_team == o) & (po.away_score > po.home_score)).sum()
            rows.append((s_, t, w / len(prev), wo / len(po), sgn * (r.home_score - r.away_score) > 0))
R_ = pd.DataFrame(rows, columns=['s', 't', 'wp', 'wpo', 'win'])
top = R_[(R_.wp >= .75) & (R_.wpo <= .35)]; print('  hist última semana: equipo ≥75% vs rival ≤35%: n', len(top), 'gana', round(top.win.mean(), 3))
top2 = R_[(R_.wp >= .75) & (R_.wpo <= .35) & (R_.s >= 2021)]
allg = ga2.copy(); allg['wk_last'] = allg.groupby('season').week.transform('max')
rows2 = []
for s_, d0 in ga2.groupby('season'):
    W = d0.week.max()
    for wk in sorted(d0.week.unique()):
        if wk < 6 or wk == W: continue
        for _, r in d0[d0.week == wk].iterrows():
            for t, o, sgn in [(r.home_team, r.away_team, 1), (r.away_team, r.home_team, -1)]:
                prev = d0[(d0.week < wk) & ((d0.home_team == t) | (d0.away_team == t))]; po = d0[(d0.week < wk) & ((d0.home_team == o) | (d0.away_team == o))]
                w = ((prev.home_team == t) & (prev.home_score > prev.away_score)).sum() + ((prev.away_team == t) & (prev.away_score > prev.home_score)).sum()
                wo = ((po.home_team == o) & (po.home_score > po.away_score)).sum() + ((po.away_team == o) & (po.away_score > po.home_score)).sum()
                if w / len(prev) >= .75 and wo / len(po) <= .35: rows2.append(sgn * (r.home_score - r.away_score) > 0)
ww = np.array(rows2); print('  mismas condiciones semanas 6..penúltima: n', len(ww), 'gana', round(ww.mean(), 3))
x1, n1, x2, n2 = top.win.sum(), len(top), ww.sum(), len(ww); pp_ = (x1 + x2) / (n1 + n2); z = (x1/n1 - x2/n2) / np.sqrt(pp_*(1-pp_)*(1/n1+1/n2)); print('  z dos proporciones', round(z, 2), 'p', round(2*norm.sf(abs(z)), 4))

# ===== Idea 2 NYG @ DAL (dom 12:00)
print('\n=== NYG@DAL'); P2 = nfl('NYG', 'DAL'); mg, fg, cg = rec('NYG'); md, fd, cd = rec('DAL'); extra('NYG'); extra('DAL')
for t, m in [('NYG', mg), ('DAL', md)]:
    sims = (rng.normal(m.mean(), 13.5, (200000, 15)) > 0).sum(1); print(f'  {t} MC con margen medio {m.mean():+.2f}: V media {sims.mean():.2f} P(≥{(m>0).sum()}) {(sims >= (m>0).sum()).mean():.3f} P(≤{(m>0).sum()}) {(sims <= (m>0).sum()).mean():.3f}')
print('  márgenes NYG', list(mg.astype(int))); print('  márgenes DAL', list(md.astype(int)))
print('  primer duelo', ga[(ga.season == 2026) & (((ga.home_team == 'NYG') & (ga.away_team == 'DAL')) | ((ga.home_team == 'DAL') & (ga.away_team == 'NYG')))][['week', 'away_team', 'away_score', 'home_team', 'home_score']].to_string())
print('  P(una posesión)', round(norm.cdf((8 - (m2 := 0.5*(net['DAL']-net['NYG'])*61.6+1.5)) / 13.5) - norm.cdf((-8 - m2) / 13.5), 3))

# ===== Idea 3 LA @ TB (dom 12:00)
print('\n=== LA@TB'); P3 = nfl('LA', 'TB'); rec('LA'); rec('TB'); extra('LA'); extra('TB')
s = pbx[(pbx.posteam == 'LA')]
tg = s[s['pass'] == 1].groupby('week').receiver_player_name.apply(lambda x: (x == 'P.Nacua').sum()); tA = s[s['pass'] == 1].groupby('week').receiver_player_name.apply(lambda x: (x == 'D.Adams').sum())
print('  LA objetivos Nacua por semana', dict(tg)); print('  Adams', dict(tA))
pe = s[s['pass'] == 1].groupby('week').epa.mean(); both = pe[(tg > 0) & (tA > 0)]; none_ = pe[(tg == 0) & (tA == 0)]; tt, pv = ttest_ind(both, none_, equal_var=False)
print(f'  LA EPA pase con Nacua y Adams {both.mean():+.3f} (n {len(both)}) vs sin ambos {none_.mean():+.3f} (n {len(none_)}) Welch p {pv:.4f}')
eo = s.groupby('week').epa.mean(); print(f'  LA EPA/j total con ambos {eo[both.index].mean():+.3f} sin ambos {eo[none_.index].mean():+.3f}')
nh = eo[none_.index].mean() - de['LA']; mm = 0.5 * (net['TB'] - nh) * 61.6 + 1.5; print(f'  LA net sin ambos {nh:+.3f} → P(TB) {norm.cdf(mm/13.5):.3f}')
mm0 = 0.5 * (net['TB'] - net['LA']) * 61.6 + 1.5; print('  TB sin Irving/Barton (supuesto −1):', round(norm.cdf((mm0 - 1) / 13.5), 3))
print('  partidos LA', ga[(ga.season == 2026) & ((ga.home_team == 'LA') | (ga.away_team == 'LA')) & ga.home_score.notna()][['week', 'away_team', 'away_score', 'home_team', 'home_score']].to_string())

# ===== Idea 4 Chelsea–Newcastle (dom 3 ene 08:00 CDMX) — tabla tras J18 (ideas_1231)
spec = importlib.util.spec_from_file_location('e', 'models/europa_v0_1127.py')
with contextlib.redirect_stdout(io.StringIO()):
    e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
src31 = open('models/ideas_1231.py').read(); S_ = src31[src31.index('S_ = """') + 8: src31.index('"""', src31.index('S_ = """') + 8)]
PL = {}
for r in S_.replace('\n', '').split(';'):
    *nm, P_, W, D, L_, F, A, Pt = r.split(); PL[' '.join(nm)] = tuple(int(v) for v in (P_, W, D, L_, F, A, Pt))
print('\n=== Chelsea–Newcastle', PL['Chelsea'], PL['Newcastle']); e.report(PL, 'Chelsea', 'Newcastle')
lh, la, pw, pd_, pl, x, y = e.match(PL, 'Chelsea', 'Newcastle'); T = x + y
print('  goles esp', round(lh, 2), round(la, 2), 'total', round(lh+la, 2), 'P(3+)', (T >= 3).mean().round(3), 'ambos anotan', ((x >= 1) & (y >= 1)).mean().round(3), 'P(0-0)', ((x==0)&(y==0)).mean().round(3))
M = e.mu(PL); print('  liga goles/p', round(M, 3))
for t in ['Chelsea', 'Newcastle']:
    v = PL[t]; gp = (v[4] + v[5]) / v[0]; print(f'  {t} goles en sus partidos/p {gp:.2f}'); e.pts_vs_goals(PL, t)
# Chelsea 2 empates en 18: P(≤2) con tasa de empate de la liga
dr = sum(v[2] for v in PL.values()) / sum(v[0] for v in PL.values()); print('  tasa empate liga', round(dr, 3), 'P(Chelsea ≤2 de 18)', round(binom.cdf(2, 18, dr), 4))
# tasa de empate esperada para Chelsea por su modelo: simular sus 18 rivales aprox con fuerza media
print('  Chelsea total goles 67 en 18 = 3.72/p; P(≥67 | liga Poisson 18×', round(M,2), ')', round(poisson.sf(66, 18 * M), 5))
