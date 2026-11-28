"""Final Copa Libertadores sáb 28 nov 14:00 CDMX, Estadio Centenario (Montevideo, neutral): Palmeiras vs Estudiantes. 90' → 30' de tiempo extra → penales (Reglamento art. 2.4.4, vía Wikipedia).
Campaña 2026 (Wikipedia fase de grupos y final; C5N para la semifinal de Estudiantes): Estudiantes 12 PJ 4-7-1, 12 GF 7 GC (semis 0-0 global, 3-2 en penales vs Flamengo).
Palmeiras 10 PJ con marcador verificado 5-3-2, 15 GF 9 GC (semifinal vs Fluminense: marcadores no verificados → excluida; avanzó en penales; cuartos vs LDU 3-3 global, 4-3 en penales).
Modelo xGol Copa v0 (supuesto): ataque/defensa = goles por partido de la campaña encogidos con K=8 partidos hacia 1.25 goles por equipo (supuesto); Poisson; campo neutral."""
import numpy as np
from scipy.stats import binomtest, poisson
MU=1.25;K=8;T={'Palmeiras':(10,15,9),'Estudiantes':(12,12,7)}
def rates(T,K=K,MU=MU):
    a={t:(gf+K*MU)/(n+K)/MU for t,(n,gf,ga) in T.items()};d={t:(ga+K*MU)/(n+K)/MU for t,(n,gf,ga) in T.items()};return a,d
def sim(T,K=K,MU=MU,N=400000,seed=1128):
    a,d=rates(T,K,MU);lp=MU*a['Palmeiras']*d['Estudiantes'];le=MU*a['Estudiantes']*d['Palmeiras'];rng=np.random.default_rng(seed)
    x=rng.poisson(lp,N);y=rng.poisson(le,N);x2=x+rng.poisson(lp/3,N);y2=y+rng.poisson(le/3,N);pen=(x2==y2);pw=rng.random(N)<.5
    champ=(x2>y2)|(pen&pw);return dict(lp=lp,le=le,w90=(x>y).mean(),d90=(x==y).mean(),l90=(x<y).mean(),et=(x==y).mean(),pen=pen.mean(),champP=champ.mean(),u25=((x+y)<=2).mean(),zero=((x==0)&(y==0)).mean())
r=sim(T);print({k:round(v,3) for k,v in r.items()})
for K_,M_ in [(4,1.25),(16,1.25),(8,1.1),(8,1.4)]:
    s=sim(T,K_,M_,N=100000,seed=3);print(' sens K',K_,'MU',M_,'Palmeiras campeón',round(s['champP'],3),'penales',round(s['pen'],3))
# incertidumbre: remuestreo Poisson de GF/GC de la campaña
rng=np.random.default_rng(9);C=[];PEN=[]
for i in range(3000):
    T2={t:(n,rng.poisson(gf),rng.poisson(ga)) for t,(n,gf,ga) in T.items()};s=sim(T2,N=20000,seed=i);C.append(s['champP']);PEN.append(s['pen'])
print('80% Palmeiras campeón',np.percentile(C,[10,90]).round(3),'penales',np.percentile(PEN,[10,90]).round(3))
# Estudiantes: 7 empates en 12 (90') vs su propio modelo de empate (~d90) → binomial
print('Estudiantes empates 7/12 vs',round(r['d90'],3),'p =',round(binomtest(7,12,r['d90']).pvalue,4))
# Goles: Estudiantes 19 goles totales en 12 (1.58/p) vs Palmeiras 24 en 10 (2.4/p)
print('goles por partido Est',round(19/12,2),'Pal',round(24/10,2))
# Penales: ganador de tanda ~50% (supuesto); P(Palmeiras gana 2 tandas seguidas) = 0.25
print('Estudiantes: 4 series ganadas; 1 en penales | Palmeiras: 4 series, 2 en penales')
