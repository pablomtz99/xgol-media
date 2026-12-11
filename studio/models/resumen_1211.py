"""Resumen jue 10 dic. Probabilidades fijadas ANTES (portadas_1210, commit del 10 dic):
 NBA DET@PHI: PHI 52.5% (80%: 40–65). Final: Pistons 110-93 (Inquirer; ESPN). PHI 3/20 triples, 17 pérdidas (Inquirer).
 NFL MIN@NE: MIN 63.6% (80%: 52–75); capturas esperadas 4.5 (80%: 2–7), P(≥4)=0.65. Final: Vikings 10-9; 3 capturas, 24 yd (theScore). DeVito 16/33, 163 yd, 2 INT.
 Liga MX ida CAZ–CHV: CAZ 44 / E 24 / CHV 32; marcador más probable 1-1 (11%). Final: Cruz Azul 2-1 (Castillo 11'; G. Fernández 55'; Ibáñez 81'). xG 1.76–0.82, tiros 21–6, posesión 61–39 (Cinemedios con FotMob/Opta). Govea expulsado.
 Acumulado 30 nov–8 dic de resumen_1210.py (23)."""
import numpy as np
from scipy.stats import poisson
P=np.array([.525,.636,.44]);H=np.array([0,1,1])
print('aciertos',H.sum(),'de 3 esp',P.sum().round(2),'Brier noche',((P-H)**2).round(3),((P-H)**2).mean().round(3),'esp',(P*(1-P)).mean().round(3))
o=np.array([1,0,0]);p3=np.array([.44,.239,.321]);print('Brier 3 vías ida',((p3-o)**2).sum().round(3),'uniforme',((1/3-o)**2).sum().round(3))
x,y=1.76,.82;M=np.outer(poisson.pmf(range(12),x),poisson.pmf(range(12),y));print('con xG ida: CAZ',np.tril(M,-1).sum().round(3),'E',np.trace(M).round(3),'CHV',np.triu(M,1).sum().round(3))
print('capturas: P(3) con media 4.5 Poisson',poisson.pmf(3,4.5).round(3),'P(≤3)',poisson.cdf(3,4.5).round(3))
W=np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741,.537,.605,.404,.56,.589,.381,.565,.661,.516,.757,.577]+list(P))
Hh=np.array([0,0,1,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,1,1,1,1]+list(H))
d=np.array([1.])
for q in W:d=np.convolve(d,[1-q,q])
print('30 nov–10 dic',Hh.sum(),'de',len(W),'esp',W.sum().round(1),'P(≤obs)',d[:Hh.sum()+1].sum().round(3),'80%',np.searchsorted(d.cumsum(),[.1,.9]),'Brier',((W-Hh)**2).mean().round(3),'esp',(W*(1-W)).mean().round(3),'moneda .25')
for lo,hi in [(0,.5),(.5,.6),(.6,1)]:
    k=(W>=lo)&(W<hi);print(lo,hi,'n',k.sum(),'dijimos',W[k].mean().round(3),'real',Hh[k].sum(),Hh[k].mean().round(3))
