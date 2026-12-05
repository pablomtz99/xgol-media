"""Resumen vie 4 dic: 2 probabilidades fijadas ANTES (portadas_1203 ideas 2 y 3; ideas_1203.py):
Copa NBA cuartos PHI@ATL: ATL 57.3% (80%: 46–68). SAS@DAL: SAS 74.1% (80%: 64–83); Castle en duda → 65–70%.
Resultados (NBA.com live blog cuartos 4 dic; Particle; Yahoo Sports): Hawks 107-98 76ers (PHI ganaba 59-51 al medio y 82-77 tras 3; 4.º 30-16; PHI llegó a ganar por 13;
J. Johnson 23-9-6, Alexander-Walker 21, Wiggins 18 todos en el 4.º, Daniels 17-10; LeBron 28; PHI 11/39 en 2.ª mitad, Maxey 5/21; rebotes 49-32).
Spurs 129-122 Mavericks (34-33, 63-48, 100-87; DAL perdió por hasta 17; Wembanyama 40, Harper 31, Fox 19-10-13; Flagg 38-7-8, Gafford 32-11). Castle jugó.
Semifinales: Hawks vs BOS/DET (mar 8 dic); Spurs vs MEM/POR."""
import numpy as np
from scipy.stats import norm
for p,real,lab in [(.573,9,'ATL'),(.741,7,'SAS')]:
    m=14.7*norm.ppf(p);print(lab,'margen esperado',round(m,1),'real',real,'z',round((real-m)/14.7,2))
P=np.array([.573,.741]);Y=np.array([1,1]);b=(P-Y)**2
print('noche',Y.sum(),'de 2 esperados',P.sum().round(2),'P(2 de 2)',P.prod().round(3),'Brier',b.mean().round(3),'esperado',(P*(1-P)).mean().round(3))
W=np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741]);H=np.array([0,0,1,1,1,1,0,0,1,0,1,1]);d=np.array([1.])
for q in W:d=np.convolve(d,[1-q,q])
print('semana lun-vie',H.sum(),'de',len(W),'esperados',W.sum().round(2),'P(≥7)',d[7:].sum().round(3),'P(≤7)',d[:8].sum().round(3),'Brier',((W-H)**2).mean().round(3),'esperado',(W*(1-W)).mean().round(3))
rng=np.random.default_rng(1205);S=rng.random((400000,len(W)))<W;obs=((W-H)**2).mean()
print('MC P(Brier ≥ obs | calibrado)',(((W-S)**2).mean(1)>=obs-1e-12).mean().round(3))
for lo,hi in [(0,.5),(.5,.6),(.6,1)]:
    k=(W>=lo)&(W<hi);print(f' tramo {lo}-{hi}: n {k.sum()} prob media {W[k].mean():.3f} aciertos {H[k].mean():.3f}')
# PHI remontada: 76ers ganaban por 5 tras 3 cuartos. Con nuestro margen esperado ATL +2.7 en el partido, el 4.º cuarto (1/4 del partido): media +0.68, sd 14.7/2
m4=14.7*norm.ppf(.573)/4;sd4=14.7/2;print('P(ATL gana 4.º por ≥6 | modelo)',round(norm.sf((5.5-m4)/sd4),3),'4.º real +14 z',round((14-m4)/sd4,2))
