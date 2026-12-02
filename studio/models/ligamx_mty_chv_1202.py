"""Liga MX Apertura 2026, semifinal ida: Monterrey (6.º, 27 pts, 29-25) vs Chivas (1.º, 33 pts, 27-15), jue 3 dic 21:00 CDMX, Estadio BBVA (Publimetro 1 dic; ClaroSports 30 nov).
Vuelta dom 6 20:07 Akron. Global empatado → avanza Chivas. Modelo xGol Liga MX v0 (dif. de goles encogida K=8, Poisson, localía +0.35). 400,000 series.
Bajas MTY (Excélsior 30 nov; Publimetro 1 dic): Andrada, Guzmán, Pineda, Cuypers, E. Aguirre fuera; Orellano, Ocampos, Rossi en duda. Chivas: completo salvo B. González en duda.
Chivas: menos goles recibidos (15), invicto de visita 3-5-0 (futdados; El Futbolero). Duelo J14: Chivas 1-0 en el BBVA. Cuartos: MTY 0-0 y 2-0 a América; Chivas 1-2 y 4-1 a Pachuca.
Sensibilidad bajas MTY: ataque −15% (supuesto, sin dato propio)."""
import numpy as np, io, contextlib, importlib.util, os
from scipy.stats import poisson
spec=importlib.util.spec_from_file_location('m',os.path.join(os.path.dirname(os.path.abspath(__file__)),'ligamx_j17_1119.py'))
with contextlib.redirect_stdout(io.StringIO()):
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
MU=m.MU;GF={'Chivas':(27,15),'Monterrey':(29,25)}
def sim(HA=.35,K=8,N=400000,seed=1202,mty_att=1.0):
    rng=np.random.default_rng(seed);r={t:(GF[t][0]-GF[t][1])/(17+K) for t in GF};b=2/MU;d=r['Monterrey']-r['Chivas']
    m1=rng.poisson(MU/2*np.exp(b*d/2+HA/MU)*mty_att,N);c1=rng.poisson(MU/2*np.exp(-b*d/2-HA/MU),N)
    c2=rng.poisson(MU/2*np.exp(-b*d/2+HA/MU),N);m2=rng.poisson(MU/2*np.exp(b*d/2-HA/MU)*mty_att,N);return m1,c1,m2,c2
m1,c1,m2,c2=sim();adv=(c1+c2)>=(m1+m2)
print('ida MTY',(m1>c1).mean().round(3),'E',(m1==c1).mean().round(3),'CHV',(m1<c1).mean().round(3),'goles esp',m1.mean().round(2),c1.mean().round(2))
print('Chivas avanza',adv.mean().round(3),'| global: CHV gana',((c1+c2)>(m1+m2)).mean().round(3),'empate',((c1+c2)==(m1+m2)).mean().round(3),'MTY',((c1+c2)<(m1+m2)).mean().round(3))
dd=m1-c1
for k in [-1,0,1,2]:
    msk=(dd==k) if k<2 else (dd>=2);print(f' ida MTY {k:+d}{"+" if k==2 else ""}: frec {msk.mean():.3f} → Chivas avanza {adv[msk].mean():.3f}')
print('ida 0-0',((m1==0)&(c1==0)).mean().round(3),'| ida menos de 3 goles',((m1+c1)<3).mean().round(3),'| Chivas no recibe en ida',(m1==0).mean().round(3))
a,b_,c,d_=sim(mty_att=.85);ad=(b_+d_)>=(a+c);print('sens bajas MTY −15% ataque: ida MTY',(a>b_).mean().round(3),'E',(a==b_).mean().round(3),'CHV',(a<b_).mean().round(3),'CHV avanza',ad.mean().round(3))
for K in [0,16]:
    a,b_,c,d_=sim(K=K,N=100000);print('sens K',K,'CHV avanza',((b_+d_)>=(a+c)).mean().round(3))
for HA in [0,.6]:
    a,b_,c,d_=sim(HA=HA,N=100000);print('sens localía',HA,'CHV avanza',((b_+d_)>=(a+c)).mean().round(3),'ida MTY',(a>b_).mean().round(3))
rng=np.random.default_rng(4);A=[];I=[]
for i in range(1500):
    g0={t:(rng.poisson(GF[t][0]),rng.poisson(GF[t][1])) for t in GF};old=GF.copy();GF.update(g0);x=sim(N=20000,seed=i);GF.update(old)
    A.append(((x[1]+x[3])>=(x[0]+x[2])).mean());I.append((x[0]>x[1]).mean())
print('80% CHV avanza',np.percentile(A,[10,90]).round(3),'| 80% MTY gana ida',np.percentile(I,[10,90]).round(3))
lam=MU/2*17;print('Chivas GC 15 en 17 vs liga',round(lam,1),'P(≤15)',round(poisson.cdf(15,lam),4),'| por partido',round(15/17,2),'liga',round(MU/2,2))
print('MTY GC 25 en 17 P(≤25)',round(poisson.cdf(25,lam),3),'| MTY GF 29 P(≥29)',round(poisson.sf(28,lam),3))
# invicto de visita: 8 partidos fuera sin perder; con su nivel vs rival promedio fuera
r=(27-15)/(17+8);b=2/MU;lh=MU/2*np.exp(-b*r/2+.35/MU);la=MU/2*np.exp(b*r/2-.35/MU);rr=np.random.default_rng(8);x=rr.poisson(lh,(400000,8));y=rr.poisson(la,(400000,8))
print('P(Chivas no pierde en 8 visitas | su nivel)',(((x>y).sum(1))==0).mean().round(3),'| P(no pierde 1 visita)',(x<=y).mean().round(3))
print('liga goles/partido',round(MU,2))
