"""xGol 28 dic. 4 ideas Premier J18 (29–30 dic). Tabla tras el 27 dic = tabla TUDN tras el 26 (ideas_1227) + 27 dic:
Man Utd 2-0 Forest, Coventry 1-3 Chelsea (AP/KSAT), Palace 1-1 Arsenal (theScore, ESPN, NBC, SLN). Todos con 17 PJ.
Bajas: footballdream (FPL, 28 dic 04:14 UK). Sin xgol-data. Sin NBA (no se pudieron verificar resultados del 26–27 de LAL/HOU para actualizar el modelo)."""
import numpy as np, io, contextlib, importlib.util
from scipy.stats import poisson
spec = importlib.util.spec_from_file_location('e', 'models/europa_v0_1127.py')
with contextlib.redirect_stdout(io.StringIO()):
    e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
S_ = """Arsenal 17 11 5 1 29 15 38;Man City 17 10 4 3 34 22 34;Brighton 17 10 3 4 36 11 33;Liverpool 17 8 6 3 24 17 30;Aston Villa 17 7 7 3 31 23 28;
Leeds 17 7 6 4 22 14 27;Chelsea 17 8 2 7 33 30 26;Brentford 17 6 8 3 29 17 26;Hull 17 6 7 4 23 17 25;Newcastle 17 7 4 6 26 23 25;Tottenham 17 6 5 6 18 17 23;
Bournemouth 17 6 5 6 22 23 23;Nottingham Forest 17 4 6 7 17 23 18;Everton 17 4 6 7 18 25 18;Sunderland 17 4 5 8 16 25 17;Coventry 17 5 1 11 18 37 16;
Man Utd 17 3 5 9 23 35 14;Fulham 17 2 7 8 15 27 13;Ipswich 17 3 4 10 18 35 13;Crystal Palace 17 3 4 10 23 39 13"""
PL = {}
for r in S_.replace('\n', '').split(';'):
    *nm, P_, W, D, L, F, A, Pt = r.split(); PL[' '.join(nm)] = tuple(int(v) for v in (P_, W, D, L, F, A, Pt))
assert len(PL) == 20 and all(v[1] * 3 + v[2] == v[6] and sum(v[1:4]) == v[0] == 17 for v in PL.values()) and sum(v[4] for v in PL.values()) == sum(v[5] for v in PL.values())
M = e.mu(PL); print('PL goles/partido', round(M, 3))
rk = lambda i, t, rev=True: sorted([v[i] for v in PL.values()], reverse=rev).index(PL[t][i]) + 1
def info(t): v = PL[t]; print(f'  {t}: {v[1]}-{v[2]}-{v[3]} pts {v[6]} (pos {sorted(PL, key=lambda k: (-PL[k][6], -(PL[k][4]-PL[k][5]), -PL[k][4])).index(t)+1}) GF {v[4]} (rk {rk(4,t)}) GC {v[5]} (rk {rk(5,t,False)}) DG {v[4]-v[5]:+d} empates {v[2]}')
def mc_count(t, cond, N=400000, seed=8):
    v = PL[t]; r = np.random.default_rng(seed); x = r.poisson(v[4] / 17, (N, 17)); y = r.poisson(v[5] / 17, (N, 17)); return cond(x, y)
# Idea 1 Hull–Leeds (mar 29)
print('\n=== 1 Hull–Leeds'); [info(t) for t in ['Hull', 'Leeds']]; e.report(PL, 'Hull', 'Leeds')
lh, la, *_ , x, y = e.match(PL, 'Hull', 'Leeds'); print('  goles esp', round(lh, 2), round(la, 2), 'menos de 3', (x + y < 3).mean().round(3), 'empate 0-0', ((x == 0) & (y == 0)).mean().round(3))
for t in ['Hull', 'Leeds']: e.pts_vs_goals(PL, t)
print('  Leeds GC 14 vs media', round(M / 2 * 17, 1), 'P(≤14)', poisson.cdf(14, M / 2 * 17).round(4))
# Idea 2 Aston Villa–Liverpool (mié 30)
print('\n=== 2 Villa–Liverpool'); [info(t) for t in ['Aston Villa', 'Liverpool']]; e.report(PL, 'Aston Villa', 'Liverpool')
lh, la, *_ , x, y = e.match(PL, 'Aston Villa', 'Liverpool'); print('  goles esp', round(lh, 2), round(la, 2), '3+', (x + y >= 3).mean().round(3), 'ambos anotan', ((x > 0) & (y > 0)).mean().round(3))
r_ = np.random.default_rng(4); x2 = r_.poisson(lh * 1.05, 400000); y2 = r_.poisson(la * .90, 400000); print('  sens LIV −10% ataque/+5% recibidos (Ekitiké, Gravenberch, Bradley, Kerkez; VVD 25%):', (x2 > y2).mean().round(3), (x2 == y2).mean().round(3), (x2 < y2).mean().round(3))
p = mc_count('Aston Villa', lambda x, y: ((x == y).sum(1) >= 7).mean()); print('  Villa 7 empates: P(≥7 | sus goles)', round(p, 3))
for t in ['Aston Villa', 'Liverpool']: e.pts_vs_goals(PL, t)
# Idea 3 Fulham–Arsenal (mié 30)
print('\n=== 3 Fulham–Arsenal'); [info(t) for t in ['Fulham', 'Arsenal']]; e.report(PL, 'Fulham', 'Arsenal')
lh, la, *_ , x, y = e.match(PL, 'Fulham', 'Arsenal'); print('  goles esp', round(lh, 2), round(la, 2), 'ARS sin recibir', (x == 0).mean().round(3), 'FUL anota', (x > 0).mean().round(3))
for t in ['Fulham', 'Arsenal']: e.pts_vs_goals(PL, t)
p = mc_count('Fulham', lambda x, y: ((x > y).sum(1) <= 2).mean()); print('  Fulham 2 victorias: P(≤2 | sus goles)', round(p, 3))
p = mc_count('Fulham', lambda x, y: ((x == y).sum(1) >= 7).mean()); print('  Fulham 7 empates: P(≥7 | sus goles)', round(p, 3))
# Idea 4 carrera por el título J18: Fulham–Arsenal, Everton–City, Tottenham–Brighton, Villa–Liverpool
print('\n=== 4 Carrera J18')
G = {}
for h, a in [('Fulham', 'Arsenal'), ('Everton', 'Man City'), ('Tottenham', 'Brighton'), ('Aston Villa', 'Liverpool')]:
    lh, la, pw, pd_, pl, x, y = e.match(PL, h, a, N=400000, seed=len(h) * 31 + len(a)); G[a] = np.where(x < y, 3, np.where(x == y, 1, 0)); print(f'  {h}–{a}: {a} gana {pl:.3f} empata {pd_:.3f}')
ars = 38 + G['Arsenal']; mci = 34 + G['Man City']; bha = 33 + G['Brighton']; liv = 30 + G['Liverpool']
lead = ars - np.maximum(mci, bha)
print('  ventaja de Arsenal tras J18: media', lead.mean().round(2), 'P(≥4)', (lead >= 4).mean().round(3), 'P(≥6)', (lead >= 6).mean().round(3), 'P(≤2)', (lead <= 2).mean().round(3), 'P(≤1)', (lead <= 1).mean().round(3))
print('  P(Arsenal sigue líder)', (lead > 0).mean().round(3), 'dist', {k: round((lead == k).mean(), 3) for k in range(0, 10)})
print('  P(los 3 de arriba ganan)', ((G['Arsenal'] == 3) & (G['Man City'] == 3) & (G['Brighton'] == 3)).mean().round(3), 'P(ninguno gana)', ((G['Arsenal'] < 3) & (G['Man City'] < 3) & (G['Brighton'] < 3)).mean().round(3))
for t in ['Arsenal', 'Man City', 'Brighton']: e.pts_vs_goals(PL, t)
v = PL['Brighton']; r_ = np.random.default_rng(5); xb = r_.poisson(v[4] / 17, (400000, 17)); yb = r_.poisson(v[5] / 17, (400000, 17)); pb_ = (3 * (xb > yb) + (xb == yb)).sum(1)
print('  Brighton P(≤33 | sus goles)', (pb_ <= 33).mean().round(3), '| con 20 equipos', round(1 - (1 - (pb_ <= 33).mean()) ** 20, 3))
fr = {k: (v[4] - v[5]) / (v[0] + 8) for k, v in PL.items()}; print('  ranking fuerza', sorted(fr, key=fr.get, reverse=True)[:5])
# ritmo: puntos por partido y proyección a 38 (simple)
for t, pt in [('Arsenal', 38), ('Man City', 34), ('Brighton', 33)]: print('  ', t, 'ritmo a 38:', round(pt / 17 * 38, 1))
