"""xGol 31 dic. 4 ideas (2–3 ene). Sin xgol-data (repo privado no accesible en esta sesión) → sin NBA (récords y márgenes de BOS/UTA contradictorios entre fuentes).
NFL: nflverse games.csv + pbp 2026 (semanas 1–16). Contexto: patriots.com (escenarios sem 17, previa), SI/A to Z/Sun-Times (Lions–Bears), denverbroncos.com.
Premier: tabla tras J18 footballwebpages (30 dic 22:18) = sport.sky.de (ARS 41, MCI 35, BHA 34, LIV 33). Bajas: footballdream (26 dic), Squawka (30 dic).
1) NFL DET@CHI dom 3 ene 15:25 CDMX (gana = campeón NFC Norte). 2) NFL DEN@NE dom 3 ene 19:20 CDMX. 3) Premier Man City–Tottenham dom 3 ene 10:30 CDMX.
4) Premier Brighton–Man Utd sáb 2 ene 06:30 CDMX."""
import numpy as np, os, io, contextlib, importlib.util
import pandas as pd
from scipy.stats import norm, binom, pearsonr, poisson
os.environ.setdefault('NFL_DIR', '/tmp/nfl'); ND = os.environ['NFL_DIR']
rng = np.random.default_rng(1231)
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
# Histórico 2010–2025: equipos que tras 15 partidos superan su pitagórica por ≥2 V. ¿Cómo les va en las semanas finales vs su pitagórica?
ga2 = ga[(ga.season.between(2010, 2025)) & (ga.game_type == 'REG') & ga.home_score.notna()].copy()
rows = []
for (s_), d0 in ga2.groupby('season'):
    for t in set(d0.home_team) | set(d0.away_team):
        x = d0[(d0.home_team == t) | (d0.away_team == t)].sort_values('gameday')
        m = np.where(x.home_team == t, x.home_score - x.away_score, x.away_score - x.home_score)
        f = np.where(x.home_team == t, x.home_score, x.away_score); c = np.where(x.home_team == t, x.away_score, x.home_score)
        if len(m) < 16: continue
        k = 15; w = (m[:k] > 0).sum() + .5 * (m[:k] == 0).sum(); py = pyth(f[:k].sum(), c[:k].sum(), k)
        cl = (np.abs(m[:k]) <= 8) & (m[:k] != 0)
        rows.append((s_, t, w, py, w - py, (m[k:] > 0).mean(), py / k, (m[:k][cl] > 0).sum(), cl.sum(), (m[k:] > 0).sum(), len(m) - k))
H = pd.DataFrame(rows, columns=['s', 't', 'w', 'py', 'luck', 'rest', 'pyp', 'clw', 'cln', 'rw', 'rn'])
lucky = H[H.luck >= 2]; print('\nHistórico: ≥2 V sobre pitagórica tras 15 (n', len(lucky), '): resto ganan', round(lucky.rw.sum() / lucky.rn.sum(), 3),
                             '| % pitagórico', round(lucky.pyp.mean(), 3), '| % real tras 15', round((lucky.w / 15).mean(), 3))
r_, p_ = pearsonr(H.luck, H.rest - H.pyp); print('  r(suerte, resto − pitagórica)', round(r_, 3), 'p', round(p_, 3), 'n', len(H))
# Persistencia de cerrados: % en partidos de una posesión (≤8) primeras 8 vs semanas 9+ (equipos con ≥3 cerrados en cada mitad)
pp = []
for (s_), d0 in ga2.groupby('season'):
    for t in set(d0.home_team):
        x = d0[(d0.home_team == t) | (d0.away_team == t)].sort_values('gameday'); m = np.where(x.home_team == t, x.home_score - x.away_score, x.away_score - x.home_score)
        a1 = m[:8]; a2 = m[8:]; c1 = (np.abs(a1) <= 8) & (a1 != 0); c2 = (np.abs(a2) <= 8) & (a2 != 0)
        if c1.sum() >= 3 and c2.sum() >= 3: pp.append(((a1[c1] > 0).mean(), (a2[c2] > 0).mean()))
pp = np.array(pp); r2, p2 = pearsonr(pp[:, 0], pp[:, 1]); print('  persistencia en cerrados (mitad 1 vs 2): r', round(r2, 3), 'p', round(p2, 3), 'n', len(pp))

# ================= Idea 1: DET @ CHI
print('\n=== Idea 1 DET@CHI')
p1 = nfl('DET', 'CHI'); extra('DET'); extra('CHI')
for t in ['DET', 'CHI']:
    m, f, c = margins(t); cl = (np.abs(m) <= 8) & (m != 0); k = cl.sum(); w = (m[cl] > 0).sum()
    print(f'  {t}: cerrados {w}-{k - w}  P(≥{w} de {k} | 50%) = {binom.sf(w - 1, k, .5):.3f} | V {int((m > 0).sum())} vs pitagórica {pyth(f.sum(), c.sum(), len(m)):.1f}')
mm = 0.5 * (net['CHI'] - net['DET']) * 61.6 + 1.5
print('  margen CHI', round(mm, 2), 'P(una posesión |m|≤8)', round(norm.cdf((8 - mm) / 13.5) - norm.cdf((-8 - mm) / 13.5), 3))
for lab, adj in [('DET sin Sewell, Miller, Hutchinson, Campbell, Branch (supuesto −2)', 2), ('DET descanso corto (lunes→domingo) −1 adicional', 3)]:
    print(f'  {lab}: CHI {norm.cdf((mm + adj) / 13.5):.3f}')
x = ga[(ga.season == 2026) & (((ga.home_team == 'DET') & (ga.away_team == 'CHI')) | ((ga.home_team == 'CHI') & (ga.away_team == 'DET')))]
print(x[['week', 'away_team', 'away_score', 'home_team', 'home_score']].to_string())
xh = g[g.home_team == 'CHI']; print('  CHI en casa', (xh.home_score > xh.away_score).sum(), '-', (xh.home_score < xh.away_score).sum())

# ================= Idea 2: DEN @ NE
print('\n=== Idea 2 DEN@NE')
p2_ = nfl('DEN', 'NE'); extra('DEN'); extra('NE')
m, f, c = margins('DEN'); cl = (np.abs(m) <= 8) & (m != 0); k = cl.sum(); w = (m[cl] > 0).sum()
print(f'  DEN cerrados {w}-{k - w}: P(≥{w} de {k} | 50%) = {binom.sf(w - 1, k, .5):.4f}; margen total {int(m.sum())} ({m.sum() / len(m):.1f}/p); pitagórica {pyth(f.sum(), c.sum(), len(m)):.1f}')
# Probabilidad compuesta: con su nivel (pitagórica 8.4/15 = 56%), P(≥11 de 15)
pk = pyth(f.sum(), c.sum(), len(m)) / len(m); print('  P(≥11 de 15 | 56% por partido)', round(binom.sf(10, 15, pk), 3))
# Monte Carlo del récord de DEN dado su margen por partido (σ 13.5)
sims = (rng.normal(m.mean(), 13.5, (200000, 15)) > 0).sum(1); print('  MC V con su margen medio: media', sims.mean().round(1), 'P(≥11)', (sims >= 11).mean().round(3))
dh = lucky; print('  histórico ≥2 sobre pitagórica: n', len(dh), 'semanas 16–18 ganan', round(dh.rw.sum() / dh.rn.sum(), 3))
xh = g[g.home_team == 'NE']; print('  NE en casa', (xh.home_score > xh.away_score).sum(), '-', (xh.home_score < xh.away_score).sum())
print('  NE último: NE 0-34 NYJ (sem 16)')

# ================= Premier tras J18
spec = importlib.util.spec_from_file_location('e', 'models/europa_v0_1127.py')
with contextlib.redirect_stdout(io.StringIO()):
    e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
S_ = """Arsenal 18 12 5 1 31 16 41;Man City 18 10 5 3 34 22 35;Brighton 18 10 4 4 37 12 34;Liverpool 18 9 6 3 29 19 33;Leeds 18 8 6 4 27 14 30;
Brentford 18 7 8 3 32 18 29;Chelsea 18 9 2 7 37 30 29;Aston Villa 18 7 7 4 33 28 28;Newcastle 18 7 5 6 28 25 26;Bournemouth 18 7 5 6 24 23 26;Hull 18 6 7 5 23 22 25;
Tottenham 18 6 6 6 19 18 24;Nottingham Forest 18 4 7 7 19 25 19;Everton 18 4 7 7 18 25 19;Man Utd 18 4 5 9 25 35 17;Sunderland 18 4 5 9 16 27 17;
Coventry 18 5 1 12 19 40 16;Fulham 18 2 7 9 16 29 13;Crystal Palace 18 3 4 11 23 41 13;Ipswich 18 3 4 11 18 39 13"""
PL = {}
for r in S_.replace('\n', '').split(';'):
    *nm, P_, W, D, L, F, A, Pt = r.split(); PL[' '.join(nm)] = tuple(int(v) for v in (P_, W, D, L, F, A, Pt))
assert len(PL) == 20 and all(v[1] * 3 + v[2] == v[6] and sum(v[1:4]) == v[0] == 18 for v in PL.values()) and sum(v[4] for v in PL.values()) == sum(v[5] for v in PL.values())
M = e.mu(PL); print('\nPL goles/partido', round(M, 3))
order = sorted(PL, key=lambda k: (-PL[k][6], -(PL[k][4] - PL[k][5]), -PL[k][4]))
rk = lambda i, t, rev=True: sorted([v[i] for v in PL.values()], reverse=rev).index(PL[t][i]) + 1
def info(t): v = PL[t]; print(f'  {t}: {v[1]}-{v[2]}-{v[3]} pts {v[6]} (pos {order.index(t) + 1}) GF {v[4]} (rk {rk(4, t)}) GC {v[5]} (rk {rk(5, t, False)}) DG {v[4] - v[5]:+d}')

# ---- Idea 3: Man City–Tottenham + carrera por el título (Monte Carlo de las 20 fechas restantes)
print('\n=== Idea 3 Man City–Tottenham')
for t in ['Man City', 'Tottenham']: info(t)
e.report(PL, 'Man City', 'Tottenham')
lh, la, pw, pdd, pl, x, y = e.match(PL, 'Man City', 'Tottenham'); print('  goles esp', round(lh, 2), round(la, 2), 'Haaland: City anota 2+', (x >= 2).mean().round(3), 'Spurs sin anotar', (y == 0).mean().round(3))
for t in ['Man City', 'Tottenham']: e.pts_vs_goals(PL, t)
# Temporada: cada equipo juega 20 partidos más contra rivales al azar de los 19 (10 local, 10 visita) — supuesto: calendario restante no verificado
teams = list(PL); Kf = 8; rr = {k: (v[4] - v[5]) / (v[0] + Kf) for k, v in PL.items()}; b = 2 / M; hh = .30 / M
def season(N=20000, seed=31, fix=None):
    r0 = np.random.default_rng(seed); pts = np.array([PL[t][6] for t in teams], float)[None, :].repeat(N, 0)
    # doble vuelta completa restante aproximada: cada par juega una vez más en promedio (190 partidos ≈ 20 por equipo)
    pairs = [(i, j) for i in range(20) for j in range(i + 1, 20)]
    for (i, j) in pairs:
        hi, ai = (i, j) if r0.random() < .5 else (j, i)
        if fix and {teams[hi], teams[ai]} == set(fix[:2]): hi, ai = teams.index(fix[0]), teams.index(fix[1])
        d = rr[teams[hi]] - rr[teams[ai]]; l1 = M / 2 * np.exp(b * d / 2 + hh); l2 = M / 2 * np.exp(-b * d / 2 - hh)
        gx = r0.poisson(l1, N); gy = r0.poisson(l2, N)
        if fix and {teams[hi], teams[ai]} == set(fix[:2]) and fix[2] is not None:
            gx = np.full(N, fix[2][0]); gy = np.full(N, fix[2][1])
        pts[:, hi] += 3 * (gx > gy) + (gx == gy); pts[:, ai] += 3 * (gx < gy) + (gx == gy)
    tie = r0.random(pts.shape) * 1e-3; win = np.argmax(pts + tie, 1)
    return {t: (win == i).mean() for i, t in enumerate(teams)}
base = season(); print('  P(campeón) base', {k: round(v, 3) for k, v in sorted(base.items(), key=lambda z: -z[1])[:5]})
for lab, sc in [('City gana 2-0', (2, 0)), ('empate 1-1', (1, 1)), ('Spurs gana 0-1', (0, 1))]:
    s = season(fix=('Man City', 'Tottenham', sc)); print(f'  si {lab}: ARS {s["Arsenal"]:.3f} MCI {s["Man City"]:.3f}')
# Sensibilidad Spurs sin Simons, Odobert, Sávio, Mudryk (supuesto −8% ataque)
r_ = np.random.default_rng(3); x2 = r_.poisson(lh, 400000); y2 = r_.poisson(la * .92, 400000); print('  sens bajas Spurs: MCI', (x2 > y2).mean().round(3), 'E', (x2 == y2).mean().round(3), 'TOT', (x2 < y2).mean().round(3))
# Empates de City: 5 en 18, 3 en sus últimos 5 (Squawka) — ¿raro? P(≥3 empates en 5 | su tasa por goles)
v = PL['Man City']; r_ = np.random.default_rng(5); xx = r_.poisson(v[4] / 18, (400000, 5)); yy = r_.poisson(v[5] / 18, (400000, 5)); print('  City P(≥3 empates en 5 | sus goles)', ((xx == yy).sum(1) >= 3).mean().round(3))

# ---- Idea 4: Brighton–Man Utd
print('\n=== Idea 4 Brighton–Man Utd')
for t in ['Brighton', 'Man Utd']: info(t)
e.report(PL, 'Brighton', 'Man Utd')
lh, la, *_, x, y = e.match(PL, 'Brighton', 'Man Utd'); print('  goles esp', round(lh, 2), round(la, 2), 'BHA sin recibir', (y == 0).mean().round(3), '3+', (x + y >= 3).mean().round(3))
pb_ = {t: e.pts_vs_goals(PL, t) for t in ['Brighton', 'Man Utd', 'Arsenal', 'Leeds']}
# ¿Cuántos puntos "le faltan" a Brighton? Ranking por diferencia de goles vs tabla
rkdg = sorted(PL, key=lambda k: -(PL[k][4] - PL[k][5])); print('  ranking por DG', rkdg[:5], '| Brighton pos tabla', order.index('Brighton') + 1)
# BH sobre 20 equipos para Brighton (prueba de 1 de 20)
print('  Brighton con 20 equipos: 1 − (1 − p)^20 =', round(1 - (1 - (1 - pb_['Brighton'])) ** 1, 3))
