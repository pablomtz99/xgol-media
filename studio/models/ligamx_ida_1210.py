"""Liga MX final ida jue 10 dic 20:00 CDMX, Cruz Azul–Chivas, Estadio Banorte (Azteca); vuelta dom 13 dic 20:07, Akron (Publimetro, El Imparcial). Sin gol de visitante; empate global → tiempos extra y penales (El Imparcial, Cinemedios).
Ángulo: cuánto vale la ida. Mismo modelo que ligamx_final_1207.py (Chivas campeón 53.4%), condicionado al resultado de la ida.
Chivas de visita (liguilla incluida): 3-6-1; Cruz Azul en casa 6-2-2 (ClaroSports). Último duelo J17: Chivas 1-0. Últimos 10: Cruz Azul 7-2-1 (ClaroSports, citado por Cinemedios).
Bajas: Cruz Azul Morales y Jiménez fuera (rodilla), A. García en duda; Chivas B. González y Ledezma en duda (Crónica, El Imparcial)."""
import numpy as np,io,contextlib
from scipy.stats import poisson,binom
src=open('studio/models/ligamx_final_1207.py').read().split("R=final()")[0]
with contextlib.redirect_stdout(io.StringIO()):exec(src)
def sim(N,seed,G_=GF,f=1.):
    rng=np.random.default_rng(seed);r={t:(G_[t][0]-G_[t][1])/(17+KK) for t in (top,low)};b=2/MU;d=r[top]-r[low];e=np.exp
    l1,t1,t2,l2=MU/2*e(-b*d/2+HA/MU),MU/2*e(b*d/2-HA/MU),MU/2*e(b*d/2+HA/MU),MU/2*e(-b*d/2-HA/MU)
    a1,c1,c2,a2=[rng.poisson(x,N) for x in (l1,t1,t2,l2)];D=c1+c2-a1-a2;x=rng.poisson(t2/3,N)-rng.poisson(l2/3,N);pen=rng.random(N)<.5
    return a1-c1,a1+c1,(D>0)|((D==0)&((x>0)|((x==0)&pen))),a1,c1
m,tt,w,a1,c1=sim(2000000,1210);print('Chivas campeón',w.mean().round(3),'ida CAZ/E/CHV',(m>0).mean().round(3),(m==0).mean().round(3),(m<0).mean().round(3),'P(≤2 goles)',(tt<=2).mean().round(3))
rng=np.random.default_rng(5);B={k:[] for k in (-2,-1,0,1,2)};I=[]
for i in range(400):
    g0={t:(rng.poisson(GF[t][0]),rng.poisson(GF[t][1])) for t in GF};mm_,_,ww,_,_=sim(40000,i,g0);I.append([(mm_>0).mean(),(mm_==0).mean(),(mm_<0).mean()])
    for k in B:B[k].append(1-ww[mm_==k].mean())
for k in (2,1,0,-1,-2):print('ida dif CAZ',k,'P',(m==k).mean().round(3),'→ Cruz Azul campeón',(1-w[m==k].mean()).round(3),'80%',np.percentile(B[k],[10,90]).round(2))
print('CAZ gana ida → campeón',(1-w[m>0].mean()).round(3),'| 80% ida',np.percentile(I,[10,90],axis=0).round(2).tolist())
print('Chivas ≥6 empates en 10 visitas a 25%',round(binom.sf(5,10,.25),3),'a 28%',round(binom.sf(5,10,.28),3),'| ≤1 derrota en 10 con P(derrota) 0.44',round(binom.cdf(1,10,.44),3),'con 0.35',round(binom.cdf(1,10,.35),3))
k=max(((i,j) for i in range(5) for j in range(5)),key=lambda q:((a1==q[0])&(c1==q[1])).mean());print('marcador más probable CAZ-CHV',k,((a1==k[0])&(c1==k[1])).mean().round(3))
print('Cruz Azul ≥7 de 10 vs Chivas a 50%',round(binom.sf(6,10,.5),3),'a 40%',round(binom.sf(6,10,.4),3))
print('Cruz Azul campeón si NO gana la ida',(1-w[m<=0].mean()).round(3))
