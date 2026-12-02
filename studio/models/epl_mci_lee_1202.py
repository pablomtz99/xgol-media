"""Premier J13, mié 2 dic 13:30 CDMX (legz + sport-flash), Man City (2.º, 23; 24-16) vs Leeds (7.º, 20; 17-9). Etihad.
Tabla tras J12: goal.com + NBC Sports 1 dic (Coventry/Ipswich sin el 2-0 del 1 dic). Modelo xGol Europa v0 (europa_v0_1127.py): fuerza = DG/(PJ+8), Poisson, localía +0.30.
City: 5 partidos de liga sin ganar (ESPN 29 nov). Bajas: City Semenyo en duda; Leeds Bogle suspendido (5.ª amarilla), Rodon vuelve (Sports Mole 30 nov; The False 9 1 dic).
Pruebas: puntos vs goles (Monte Carlo), defensa de Leeds vs liga (Poisson), racha de 5 sin ganar con su nivel (probabilidad compuesta), BH."""
import numpy as np, io, contextlib, importlib.util, os
from scipy.stats import poisson
spec=importlib.util.spec_from_file_location('e',os.path.join(os.path.dirname(os.path.abspath(__file__)),'europa_v0_1127.py'))
with contextlib.redirect_stdout(io.StringIO()):
    e=importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
PL={'Arsenal':(12,9,2,1,19,9,29),'Man City':(12,7,2,3,24,16,23),'Brighton':(12,7,1,4,26,10,22),'Liverpool':(12,6,4,2,19,11,22),'Bournemouth':(12,6,3,3,20,15,21),
'Brentford':(12,5,5,2,24,11,20),'Leeds':(12,5,5,2,17,9,20),'Tottenham':(12,5,3,4,14,11,18),'Hull':(12,4,5,3,16,13,17),'Everton':(12,4,5,3,13,15,17),
'Chelsea':(12,5,1,6,22,23,16),'Newcastle':(12,4,4,4,16,18,16),'Aston Villa':(12,3,6,3,16,19,15),'Coventry':(12,4,0,8,13,24,12),'Nottingham Forest':(12,3,3,6,12,17,12),
'Ipswich':(12,3,3,6,17,24,12),'Fulham':(12,2,5,5,12,15,11),'Sunderland':(12,2,3,7,8,19,9),'Man Utd':(12,1,5,6,14,27,8),'Crystal Palace':(12,2,1,9,14,30,7)}
assert all(v[1]*3+v[2]==v[6] and sum(v[1:4])==v[0] for v in PL.values()); assert sum(v[4] for v in PL.values())==sum(v[5] for v in PL.values())
M=e.mu(PL);print('goles/partido',round(M,3))
e.report(PL,'Man City','Leeds')
print('Puntos vs goles:');p1=e.pts_vs_goals(PL,'Man City');p2=e.pts_vs_goals(PL,'Leeds')
lam=M/2*12;pl=poisson.cdf(9,lam);print('Leeds GC 9 en 12 vs liga',round(lam,1),'P(≤9)',round(pl,4),'| City GF 24 P(≥24)',round(poisson.sf(23,lam),4))
# racha City: 5 sin ganar. Con su nivel (fuerza vs rival promedio, mitad casa), P(ganar) ~; P(5 seguidos sin ganar) y P(alguna racha así en 12)
r=(24-16)/(12+8);b=2/M;pw=[]
for H in [.3,-.3]:
    rng=np.random.default_rng(1);x=rng.poisson(M/2*np.exp(b*r/2+H/M),400000);y=rng.poisson(M/2*np.exp(-b*r/2-H/M),400000);pw.append((x>y).mean())
pwin=np.mean(pw);print('City P(ganar vs rival promedio)',round(pwin,3),'P(5 seguidos sin ganar)',round((1-pwin)**5,4))
rng=np.random.default_rng(2);S=rng.random((200000,12))>pwin;run=np.zeros(200000);cur=np.zeros(200000)
for j in range(12):cur=np.where(S[:,j],cur+1,0);run=np.maximum(run,cur)
print('P(alguna racha ≥5 sin ganar en 12)',round((run>=5).mean(),3))
lh,la,pw_,pd_,pl_,x,y=e.match(PL,'Man City','Leeds');print('City 2+',(x>=2).mean().round(3),'Leeds anota',(y>=1).mean().round(3),'menos de 3 goles',((x+y)<3).mean().round(3))
r2={k:(v[4]-v[5])/(v[0]+8) for k,v in PL.items()};R=sorted(r2,key=r2.get,reverse=True);print('rango fuerza City',R.index('Man City')+1,'Leeds',R.index('Leeds')+1,[(t,round(r2[t],2)) for t in R[:8]])
ps=sorted([('City pts',p1),('Leeds pts',p2),('Leeds GC',pl)],key=lambda z:z[1])
for i,(t,p) in enumerate(ps,1):print(' BH',t,f'{p:.3g}','umbral',round(.05*i/3,4))
