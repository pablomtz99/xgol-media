"""Premier League J13, mié 2 dic 14:15 CDMX (20:15 GMT; Sports Mole 30 nov, Sky Sports): Newcastle (12.º, 16) vs Man Utd (19.º, 8).
Modelo xGol Europa v0 (europa_v0_1127.py). Tabla J11 de europa_v0_1127 + J12: Brighton 0-1 Newcastle, Man Utd 0-4 Brentford (Sports Mole; epl_bre_ars_1130).
Sports Mole confirma Newcastle 4-4-4 (16) y Man Utd 19.º con 8. Bajas MUN: Baleba, Ugarte, Sesko; Maguire suspendido; Rashford, Mazraoui dudosos. NEW: Joelinton, Jaouen.
Pruebas: puntos vs goles (Monte Carlo); goles en contra MUN vs liga (Poisson); racha local NEW 4-0 vs MUN (binomial con prob. del modelo); regresión."""
import numpy as np, io, contextlib, importlib.util, os
from scipy.stats import poisson, binom
spec=importlib.util.spec_from_file_location('e',os.path.join(os.path.dirname(os.path.abspath(__file__)),'europa_v0_1127.py'))
with contextlib.redirect_stdout(io.StringIO()):
    e=importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
PL=dict(e.PL);M11=e.mu(PL)
PL['Newcastle']=(12,4,4,4,16,18,16);PL['Man Utd']=(12,1,5,6,14,27,8)
e.mu=lambda T:M11
print('promedio goles liga (J11)',round(M11,3))
e.report(PL,'Newcastle','Man Utd')
print('Puntos vs goles:');p1=e.pts_vs_goals(PL,'Man Utd');p2=e.pts_vs_goals(PL,'Newcastle')
lam=M11/2*12;print('MUN GC 27 en 12; esperado liga',round(lam,1),'P(≥27 | media liga)',f'{poisson.sf(26,lam):.2g}', 'por partido',round(27/12,2),'liga',round(M11/2,2))
print('MUN GF 14 en 12 (1.17/p) vs liga',round(M11/2,2),'P(≤14)',round(poisson.cdf(14,lam),3))
r={k:(v[4]-v[5])/(v[0]+8) for k,v in PL.items()};R=sorted(r,key=r.get,reverse=True);print('ranking fuerza',[(t,round(r[t],2)) for t in R]); print('MUN rango fuerza',R.index('Man Utd')+1,'NEW',R.index('Newcastle')+1)
# Pochettino: dos 0-4 seguidos. ¿Señal? GC últimos 2 = 8 vs 19 en 10 previos (1.9/p): Poisson P(≥8 en 2 | 1.9/p)
print('P(≥8 GC en 2 | 1.9/p)',round(poisson.sf(7,3.8),3))
lh,la,pw,pd_,pl,x,y=e.match(PL,'Newcastle','Man Utd');print('NEW 2+ goles',(x>=2).mean().round(3),'MUN anota',(y>=1).mean().round(3),'ambos anotan',((x>0)&(y>0)).mean().round(3))
print('racha 4 victorias locales seguidas con P=',round(pw,3),': P(4 de 4)=',round(pw**4,3))
ps=sorted([('MUN pts',p1),('NEW pts',p2),('MUN GC',poisson.sf(26,lam))],key=lambda z:z[1])
for i,(t,p) in enumerate(ps,1):print(' BH',t,f'{p:.3g}','umbral',round(.05*i/3,4))
