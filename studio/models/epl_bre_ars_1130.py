"""Premier League J13, mié 2 dic 14:15 CDMX (20:15 GMT; sportnewsafrica, no contrastado con premierleague.com): Brentford (6.º, 20 pts) vs Arsenal (1.º, 29).
Modelo xGol Europa v0 (europa_v0_1127.py). Tabla: J11 de europa_v0_1127 + J12 de los dos equipos: Arsenal 2-2 Man City (ESPN), Man Utd 0-4 Brentford (ESPN; brentfordfc.com).
Promedio de goles de la liga: tabla J11 (no se actualizan los otros 18 equipos; efecto despreciable en el promedio).
Arsenal–City xG 1.90–0.84 (ESPN, min. 86). Pruebas: puntos vs goles (Monte Carlo) para ambos; Arsenal goles en contra vs liga (Poisson)."""
import numpy as np, io, contextlib, importlib.util, os
from scipy.stats import poisson
spec=importlib.util.spec_from_file_location('e',os.path.join(os.path.dirname(os.path.abspath(__file__)),'europa_v0_1127.py'))
with contextlib.redirect_stdout(io.StringIO()):
    e=importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
PL=dict(e.PL);M11=e.mu(PL)
PL['Arsenal']=(12,9,2,1,19,9,29);PL['Brentford']=(12,5,5,2,24,11,20)
e.mu=lambda T:M11
print('promedio goles liga (J11)',round(M11,3))
e.report(PL,'Brentford','Arsenal')
print('Puntos vs goles:');pa=e.pts_vs_goals(PL,'Arsenal');pb=e.pts_vs_goals(PL,'Brentford')
# Defensa Arsenal: 9 GC en 12 vs media de la liga por equipo
lam=M11/2*12;print('ARS GC 9 en 12; esperado liga',round(lam,1),'P(≤9 | media liga)',round(poisson.cdf(9,lam),4))
# Brentford en casa vs fuera: no verificado → no se usa
# BH sobre 3 pruebas
ps=sorted([('ARS pts',pa),('BRE pts',pb),('ARS defensa',poisson.cdf(9,lam))],key=lambda z:z[1])
for i,(t,p) in enumerate(ps,1):print(' BH',t,round(p,4),'umbral',round(.05*i/3,4))
# Arsenal: 6 pts de ventaja tras 12 sobre City (23). Ventaja en goles esperados el domingo: 1.90 vs 0.84 → P(Arsenal gana | xG Poisson)
rng=np.random.default_rng(2);x=rng.poisson(1.90,400000);y=rng.poisson(0.84,400000)
print('domingo: con esas ocasiones, Arsenal gana',(x>y).mean().round(3),'empate',(x==y).mean().round(3),'City',(x<y).mean().round(3))
