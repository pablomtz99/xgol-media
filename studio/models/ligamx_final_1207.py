"""Liga MX final Apertura 2026: ida jue 10 dic en casa de Cruz Azul (Infobae: Estadio Banorte; La Razón: Azteca), vuelta dom 13 dic Estadio Akron. Horarios: pendientes (Infobae: Liga MX los anuncia el 7 dic).
Fase regular (Infobae 7 dic): Chivas 1.º 33 pts (9-6-2), Cruz Azul 2.º 32 (10-2-5). GF/GC: Chivas 27-15, Cruz Azul 37-27 (Publimetro/ClaroSports + J17 Chivas 1-0 Cruz Azul, Publimetro 23 nov).
Modelo xGol Liga MX v0 (ligamx_j17_1119.py): diferencia de goles encogida (K=8), Poisson, localía +0.35. Empate global → tiempo extra y penales (50/50, supuesto). Ejecutar desde la raíz."""
import numpy as np, io, contextlib, importlib.util
from scipy.stats import poisson, binom
spec=importlib.util.spec_from_file_location('m','studio/models/ligamx_j17_1119.py')
with contextlib.redirect_stdout(io.StringIO()):
    mm=importlib.util.module_from_spec(spec); spec.loader.exec_module(mm)
MU=mm.MU;GF={'Chivas':(27,15),'Cruz Azul':(37,27)};KK=8;HA=.35;top,low='Chivas','Cruz Azul'
def final(N=400000,seed=1213,G_=GF,et=True):
    rng=np.random.default_rng(seed);r={t:(G_[t][0]-G_[t][1])/(17+KK) for t in (top,low)};b=2/MU;d=r[top]-r[low]
    l1=MU/2*np.exp(-b*d/2+HA/MU);t1=MU/2*np.exp(b*d/2-HA/MU);t2=MU/2*np.exp(b*d/2+HA/MU);l2=MU/2*np.exp(-b*d/2-HA/MU)
    a1=rng.poisson(l1,N);c1=rng.poisson(t1,N);c2=rng.poisson(t2,N);a2=rng.poisson(l2,N)
    T=c1+c2;L=a1+a2;tie=T==L
    # tiempo extra: 30 min = 1/3 de partido en casa de Chivas
    e1=rng.poisson(t2/3,N);e2=rng.poisson(l2/3,N);pen=rng.random(N)<.5
    win=(T>L)|(tie&(e1>e2))|(tie&(e1==e2)&pen)
    return dict(champ=win.mean(),reg=(T>L).mean(),tie=tie.mean(),pens=(tie&(e1==e2)).mean(),ida=((a1>c1).mean(),(a1==c1).mean(),(a1<c1).mean()),lam=(l1,t1,t2,l2))
R=final();print({k:(np.round(v,3) if not isinstance(v,tuple) else np.round(v,3)) for k,v in R.items()})
rng=np.random.default_rng(3);A=[]
for i in range(400):
    g0={t:(rng.poisson(GF[t][0]),rng.poisson(GF[t][1])) for t in GF};A.append(final(N=20000,seed=i,G_=g0)['champ'])
print('80% Chivas campeón',np.percentile(A,[10,90]).round(3))
print('MU',round(MU,3),'goles por equipo',round(MU/2,2))
for t in GF:print(t,'GF/p',round(GF[t][0]/17,2),'GC/p',round(GF[t][1]/17,2),'dif',GF[t][0]-GF[t][1],'calidad encogida',round((GF[t][0]-GF[t][1])/(17+KK),3))
# Regresión a la media: GC de Chivas. Si su defensa fuera promedio (MU/2 por partido), P(≤15 en 17)
print('Chivas ≤15 GC con defensa promedio',round(poisson.cdf(15,17*MU/2),4),'| Cruz Azul ≥37 GF con ataque promedio',round(poisson.sf(36,17*MU/2),4))
# Ataque CAZ vs defensa CHV: goles esperados de CAZ en cada partido
print('goles esperados ida CAZ',round(R['lam'][0],2),'CHV',round(R['lam'][1],2),'| vuelta CHV',round(R['lam'][2],2),'CAZ',round(R['lam'][3],2))
# sensibilidad: sin encoger (K=0)
KK=0;print('sens K=0 Chivas campeón',round(final()['champ'],3));KK=16;print('sens K=16',round(final()['champ'],3));KK=8
