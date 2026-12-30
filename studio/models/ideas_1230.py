"""xGol 30 dic. Resumen mar 29 (probabilidades fijadas ANTES: portadas_1228 idea 1 Hull–Leeds HUL 42 / E 25 / LEE 33, menos de 3 goles 47%;
portadas_1229 idea 1 MIL@OKC OKC 73% (80%: 64–81); propuestas, no publicadas). Sin xgol-data (repo privado no accesible en esta sesión).
Resultados: Hull 0-5 Leeds (footballwebpages 593093 + theScore 98438: Calvert-Lewin 5' pen, Justin 37', Elvedi 40', Stach 80' y 87'; xG 0.18–2.33; tiros 2–15).
OKC 116-104 MIL (ESPN recap 401910216 + AP/ABC: Gilgeous-Alexander 40 pts, 17 de 25, en su regreso; MIL 5-29, 11 derrotas seguidas; OKC 19-14, 4 seguidas).
NBA 29 dic (legz): LAL 131-113 HOU → Houston juega en GSW el 30 en back-to-back.
4 ideas: NBA HOU@GSW (mié 30, 21:00 CDMX; SportBusy/Surprise), Premier Coventry–Brentford (mié 30, 13:30 CDMX; Sports Mole 28 dic, brentfordfc.com),
NFL KC@LAC (sáb 2 ene, 19:00 CDMX; KCTV5 22 dic, Fox), NFL WAS@JAX (sáb 2 ene, 15:30 CDMX; ESPN 401873160, TeamRankings)."""
import numpy as np, os, io, contextlib, importlib.util
import pandas as pd
from scipy.stats import norm, binom, chi2, poisson, ttest_ind
os.environ.setdefault('NFL_DIR', '/tmp/nfl'); ND = os.environ['NFL_DIR']
rng = np.random.default_rng(1230)
def b3(pv, r): o = np.zeros(3); o[r] = 1; return ((np.array(pv) - o) ** 2).sum()

# ================= Resumen martes 29
print('=== Resumen mar 29')
print('  MIL@OKC: OKC .73 → ganó 116-104 ✓ Brier', round((1 - .73) ** 2, 3))
print('  Hull–Leeds 3 vías (.42,.25,.33) → Leeds ✗ Brier', round(b3([.42, .25, .33], 2), 3), '| reparto parejo', round(b3([1/3] * 3, 2), 3))
print('  menos de 3 goles 47% → 5 goles ✗ Brier', round(.47 ** 2, 3))
print('  P(5+ goles de Leeds | goles esperados) y P(diferencia ≥5) con el modelo:')
spec = importlib.util.spec_from_file_location('e', 'models/europa_v0_1127.py')
with contextlib.redirect_stdout(io.StringIO()):
    e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
src = open('models/ideas_1228.py').read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index('# Idea 1 Hull–Leeds')])
lh, la, pw, pd_, pl, x, y = e.match(PL, 'Hull', 'Leeds')
print('   goles esp', round(lh, 2), round(la, 2), 'P(LEE ≥5)', (y >= 5).mean().round(4), 'P(LEE gana por ≥5)', (y - x >= 5).mean().round(4), '≈ 1 en', round(1 / (y - x >= 5).mean()))
print('   Leeds GC tras 18:', 14, 'en', 18, '| media liga', round(M / 2 * 18, 1), 'P(≤14 | media)', poisson.cdf(14, M / 2 * 18).round(4), 'con 20 equipos', round(1 - (1 - poisson.cdf(14, M / 2 * 18)) ** 20, 3))
# NBA acumulado (resumen_1228_calc: 55 de 92) + OKC .73 ✓
src = open('models/resumen_1228_calc.py').read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[src.index('# NBA acumulado'):])
W6 = np.r_[W5, .73]; H6 = np.r_[H5, 1]; chi = 0
for lo, hi in [(0, .5), (.5, .6), (.6, .7), (.7, 1)]:
    k = (W6 >= lo) & (W6 < hi); chi += (H6[k].sum() - W6[k].sum()) ** 2 / (W6[k] * (1 - W6[k])).sum()
    print('   NBA tramo', lo, hi, 'n', k.sum(), 'dijimos', W6[k].mean().round(3), 'pasó', H6[k].mean().round(3))
print('  NBA acumulado', int(H6.sum()), 'de', len(W6), 'esp', W6.sum().round(1), 'Brier', ((W6 - H6) ** 2).mean().round(3), 'calibración p', round(chi2.sf(chi, 4), 2))
k = W6 >= .7; print('  NBA 70%+:', int(H6[k].sum()), 'de', k.sum())

# ================= Idea 1: NBA HOU @ GSW (mié 30, 21:00 CDMX). Houston en back-to-back (perdió 131-113 en LAL el 29).
print('\n=== Idea 1 HOU@GSW')
src = open('models/ideas_1226.py').read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index('# ---- Idea 1: OKC @ HOU')])
print('  tabla tras 25 dic: HOU', T['HOU'][:2], round(T['HOU'][2], 2), '| GSW', T['GSW'][:2], round(T['GSW'][2], 2))
# HOU: 27 dic OKC 119-102 en HOU (−17); 29 dic 113-131 en LAL (−18). GSW: récord a 16-17 (SportBusy) con marcadores del 26–29 no verificados → se imputa su margen medio (supuesto, se dice).
for t, m in [('HOU', -17), ('HOU', -18)]:
    n0 = T[t][0] + T[t][1]; T[t][2] = (n0 * T[t][2] + m) / (n0 + 1); T[t][0 if m > 0 else 1] += 1
while T['GSW'][0] + T['GSW'][1] < 33:
    m = T['GSW'][2]; n0 = T['GSW'][0] + T['GSW'][1]; T['GSW'][0 if T['GSW'][0] < 16 else 1] += 1
print('  ahora HOU', T['HOU'][:2], round(T['HOU'][2], 2), '| GSW', T['GSW'][:2], round(T['GSW'][2], 2), '(SportBusy: HOU +8.3 antes del 29, GSW −0.8)')
Q = {t: (n(t) * T[t][2] + K * .9 * (W25[t] - 41) / 2.7) / (n(t) + K) for t in T}; rkq = sorted(Q, key=Q.get, reverse=True)
for t in ['HOU', 'GSW']: print(' ', t, 'nivel', round(Q[t], 2), 'rk', rkq.index(t) + 1, 'W25', W25[t])
for lab, adj in [('base (HOU con back-to-back −2.1)', +2.1), ('sin back-to-back', 0), ('GSW sin Curry (supuesto −4)', +2.1 - 4)]:
    pr, i, sc = game('GSW', 'HOU', adj); print(f'  {lab}: GSW {pr:.3f} 80% {i.round(3)} margen {sc.mean():.1f} | HOU {1 - pr:.3f}')
# Mezcla 50/50 Curry (estatus contradictorio entre fuentes)
p1, i1, _ = game('GSW', 'HOU', 2.1); p2, i2, _ = game('GSW', 'HOU', 2.1 - 4); print('  mezcla Curry 50%: GSW', round((p1 + p2) / 2, 3), '| HOU', round(1 - (p1 + p2) / 2, 3))
# Racha: HOU perdió 2 seguidas por 17 y 18. ¿Es raro para un equipo de su nivel? P(perder 2 por ≥17) con su nivel previo (σ 14.7)
lv = Q['HOU']; pp = norm.cdf((-17 - (lv + 0)) / SIG) * norm.cdf((-18 - (lv - 2)) / SIG); print('  P(perder por 17+ en casa y 18+ fuera | nivel)', round(pp, 4), '≈ 1 en', round(1 / pp))
# Splits casa/fuera (SportBusy): HOU 14-3 casa, 8-6 fuera (antes del 29) → 8-7; GSW 11-4 casa, 5-13 fuera.
for t, (hw, hl), (aw, al) in [('HOU', (14, 3), (8, 7)), ('GSW', (11, 4), (5, 13))]:
    tab = np.array([[hw, hl], [aw, al]]); from scipy.stats import fisher_exact; o, p_ = fisher_exact(tab); print(' ', t, 'casa', hw, hl, 'fuera', aw, al, 'Fisher p', round(p_, 3), 'odds', round(o, 2))
# ¿La brecha de GSW (11-4 vs 5-13) sobrevive a 30 equipos? Benjamini–Hochberg con 2 pruebas aquí; se reporta p cruda y se dice "indicio".

# ================= NFL
src20 = open('models/ideas_1220.py').read(); a_ = src20.index('ga = pd.read_csv('); b_ = src20.index('# ---- Idea 1: DEN @ LV')
with contextlib.redirect_stdout(io.StringIO()):
    exec(src20[a_:b_])
pbx = pd.read_csv(f'{ND}/pbp.csv.gz', low_memory=False, usecols=['game_id', 'week', 'posteam', 'defteam', 'epa', 'play_type', 'season_type', 'sack', 'qb_dropback', 'interception', 'fumble_lost', 'posteam_score_post', 'drive', 'fixed_drive_result', 'yards_gained'])
pbx = pbx[pbx.season_type == 'REG']
def drives(t):
    d = pbx[pbx.posteam == t].drop_duplicates(['game_id', 'drive']); return d.fixed_drive_result.value_counts(normalize=True)
print('\n=== Idea 2 KC@LAC; semanas', pb.week.max())
p_lac = nfl('KC', 'LAC')
for t in ['KC', 'LAC']:
    m, f, c = margins(t); print(' ', t, 'PF/p', round(f.mean(), 1), 'PA/p', round(c.mean(), 1), 'TD por serie', round(drives(t).get('Touchdown', 0), 3), 'despeje', round(drives(t).get('Punt', 0), 3))
    s = pbx[(pbx.posteam == t) & (pbx.qb_dropback == 1)]; print('   capturas recibidas por intento', round(s.sack.mean(), 3), 'pérdidas/p', round((pbx[pbx.posteam == t].interception.sum() + pbx[pbx.posteam == t].fumble_lost.sum()) / len(m), 2))
# LAC: peor ataque. Bootstrap: P(LAC sea 32.º en rendimiento ofensivo) remuestreando partidos de todos
gid_off = pb.groupby(['posteam', 'game_id']).epa.agg(['sum', 'count']).reset_index()
cnt = 0; B = 2000
for b in range(B):
    vals = {}
    for t, gdf in gid_off.groupby('posteam'):
        s = gdf.sample(len(gdf), replace=True, random_state=b); vals[t] = s['sum'].sum() / s['count'].sum()
    cnt += min(vals, key=vals.get) == 'LAC'
print('  P(LAC es el peor ataque | bootstrap)', round(cnt / B, 3))
m, f, c = margins('LAC'); print('  LAC 3-12, pitagórica', round(pyth(f.sum(), c.sum(), 15), 1), '| cerrados', ((np.abs(m) <= 8) & (m > 0)).sum(), '-', ((np.abs(m) <= 8) & (m < 0)).sum())
m, f, c = margins('KC'); print('  KC cerrados', ((np.abs(m) <= 8) & (m > 0)).sum(), '-', ((np.abs(m) <= 8) & (m < 0)).sum())
x = ga[(ga.season == 2026) & (((ga.home_team == 'KC') & (ga.away_team == 'LAC')) | ((ga.home_team == 'LAC') & (ga.away_team == 'KC')))]; print(x[['week', 'away_team', 'away_score', 'home_team', 'home_score']].to_string())
# Histórico: favoritos de 70–80% en división, de visita, semanas 17–18 (2010–2025) — ¿se cumplen menos? prueba con el mercado no; con el resultado vs. nuestra fórmula no hay pbp histórico aquí → se usa margen pitagórico de temporada como proxy
h0 = ga[(ga.season.between(2010, 2025)) & (ga.game_type == 'REG') & ga.home_score.notna() & ga.div_game.eq(1)].copy()
h0['late'] = h0.week >= 17; h0['hw'] = (h0.home_score > h0.away_score).astype(int)
a1 = h0[h0.late].hw; a2 = h0[~h0.late].hw; print('  divisionales: local gana sem 17–18', round(a1.mean(), 3), len(a1), '| resto', round(a2.mean(), 3), len(a2), 'p', round(ttest_ind(a1, a2, equal_var=False).pvalue, 3))

print('\n=== Idea 3 WAS@JAX')
p_jax = nfl('WAS', 'JAX')
for t in ['WAS', 'JAX']:
    s = pbx[(pbx.posteam == t)]; d = pbx[pbx.defteam == t]
    print(' ', t, 'pérdidas forzadas', int(d.interception.sum() + d.fumble_lost.sum()), 'cometidas', int(s.interception.sum() + s.fumble_lost.sum()), 'capturas hechas', int(d.sack.sum()))
m, f, c = margins('JAX'); print('  JAX', f'{(m>0).sum()}-{(m<0).sum()}', 'pyth', round(pyth(f.sum(), c.sum(), 15), 1), 'casa', end=' ')
xh = g[g.home_team == 'JAX']; print(f'{(xh.home_score > xh.away_score).sum()}-{(xh.home_score < xh.away_score).sum()}')
# Diferencia de pérdidas: ¿cuánto del récord de JAX explica? regresión margen ~ diferencia de pérdidas por partido (2026, todos)
tg = pbx.groupby(['game_id', 'posteam']).agg(to=('interception', 'sum'), fl=('fumble_lost', 'sum')).reset_index(); tg['t'] = tg.to + tg.fl
rows = []
for gid, d in tg.groupby('game_id'):
    if len(d) != 2: continue
    r = g[g.game_id == gid]
    if r.empty: continue
    r = r.iloc[0]; th = d[d.posteam == r.home_team].t.sum(); ta = d[d.posteam == r.away_team].t.sum(); rows.append((ta - th, r.home_score - r.away_score))
R = np.array(rows); bcoef = np.polyfit(R[:, 0], R[:, 1], 1); print('  pts por pérdida de diferencia', round(bcoef[0], 2), 'n', len(R), 'r', round(np.corrcoef(R[:, 0], R[:, 1])[0, 1], 2))
s = pbx[pbx.posteam == 'JAX']; d = pbx[pbx.defteam == 'JAX']; tdiff = (d.interception.sum() + d.fumble_lost.sum()) - (s.interception.sum() + s.fumble_lost.sum())
print('  JAX diferencia de pérdidas', int(tdiff), '→ puntos', round(tdiff * bcoef[0], 1), 'de', int(f.sum() - c.sum()))
# Persistencia de pérdidas forzadas: correlación primera mitad vs segunda mitad 2026 (semanas 1–8 vs 9–16)
def tf(wk):
    d = pbx[pbx.week.isin(wk)]; return (d.groupby('defteam').interception.sum() + d.groupby('defteam').fumble_lost.sum()) / d.groupby('defteam').game_id.nunique()
a = tf(range(1, 9)); b = tf(range(9, 17)); from scipy.stats import pearsonr; r_, p_ = pearsonr(a, b.loc[a.index]); print('  persistencia de pérdidas forzadas por partido: r', round(r_, 2), 'p', round(p_, 3))
print('  Daniels por partido:', pb[pb.posteam == 'WAS'].groupby(['week', 'passer_player_name']).size().unstack().fillna(0).idxmax(axis=1).value_counts().to_dict())

# ================= Idea 4: Premier Coventry–Brentford (mié 30, 13:30 CDMX)
print('\n=== Idea 4 Coventry–Brentford')
src = open('models/ideas_1228.py').read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index('# Idea 1 Hull–Leeds')])
for t in ['Coventry', 'Brentford']: info(t)
e.report(PL, 'Coventry', 'Brentford')
lh, la, *_, x, y = e.match(PL, 'Coventry', 'Brentford'); print('  goles esp', round(lh, 2), round(la, 2), 'empate', (x == y).mean().round(3), '3+', (x + y >= 3).mean().round(3), 'BRE sin recibir', (x == 0).mean().round(3))
for t in ['Coventry', 'Brentford']: e.pts_vs_goals(PL, t)
p_cov = mc_count('Coventry', lambda x, y: ((x == y).sum(1) <= 1).mean()); print('  Coventry 1 empate: P(≤1 | sus goles)', round(p_cov, 3))
p_bre = mc_count('Brentford', lambda x, y: ((x == y).sum(1) >= 8).mean()); print('  Brentford 8 empates: P(≥8 | sus goles)', round(p_bre, 3))
dist = [v[2] for v in PL.values()]; print('  empates liga: media', round(np.mean(dist), 2), 'min', min(dist), 'max', max(dist))
# Coventry 5-1-11: ganó 5 de 6 cuando se adelantó y perdió 11 de 12 cuando fue abajo (brentfordfc.com) → partidos "todo o nada"
# Sensibilidad: Coventry sin Awoniyi, Wright (−10% ataque), Brentford sin Collins, Hickey, Wilson, Schuster, Henry (−5% ataque, +5% recibidos)
r_ = np.random.default_rng(4); x2 = r_.poisson(lh * .90 * 1.05, 400000); y2 = r_.poisson(la * .95, 400000); print('  sens bajas: COV', (x2 > y2).mean().round(3), 'E', (x2 == y2).mean().round(3), 'BRE', (x2 < y2).mean().round(3))
