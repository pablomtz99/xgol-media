"""Resumen mar 8 dic (el mié 9 no había ninguna probabilidad fijada). 1 probabilidad fijada ANTES (portadas_1207 idea 1, commit del 7 dic): Barcelona 57.7 / E 18.3 / City 24.0.
Resultado: Barcelona 2-1 Man City (ESPN, UEFA). Fermín López 34', Haaland 73', Raphinha 78'. xG 1.34–0.82, tiros 16–8, a puerta 6–6, posesión 58–42, córners 5–4 (ESPN, Football Hours).
J6 completa (18): calculada después con datos hasta la J5 (ucl_top8_1210.py), no fijada antes → se reporta así."""
import numpy as np
from scipy.stats import poisson
x,y=1.34,.82;px,py=poisson.pmf(range(12),x),poisson.pmf(range(12),y);M=np.outer(px,py)
print('con xG del partido: BAR',np.tril(M,-1).sum().round(3),'E',np.trace(M).round(3),'MCI',np.triu(M,1).sum().round(3))
l=2.60+1.68;print('goles esperados',l,'P(≤3)',poisson.cdf(3,l).round(3),'P(3+)',poisson.sf(2,l).round(3),'| xG total',x+y,'P(xG... 3+ goles con 2.16)',poisson.sf(2,x+y).round(3))
W=np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741,.537,.605,.404,.56,.589,.381,.565,.661,.516,.757,.577]);H=np.array([0,0,1,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,1,1,1,1])
d=np.array([1.])
for q in W:d=np.convolve(d,[1-q,q])
print('30 nov–8 dic',H.sum(),'de',len(W),'esp',W.sum().round(1),'P(≤obs)',d[:H.sum()+1].sum().round(3),'Brier',((W-H)**2).mean().round(3),'esp',(W*(1-W)).mean().round(3),'80% aciertos',np.searchsorted(d.cumsum(),[.1,.9]))
for lo,hi in [(0,.5),(.5,.6),(.6,1)]:
    k=(W>=lo)&(W<hi);print(lo,hi,'n',k.sum(),'media',W[k].mean().round(3),'real',H[k].sum(),H[k].mean().round(3))
F=[.54,.85,.48,.58,.81,.57,.43,.54,.47,.60,.51,.43,.65,.41,.38,.40,.40,.59];d=np.array([1.])
for q in F:d=np.convolve(d,[1-q,q])
print('J6: esp',round(sum(F),1),'P(≤5)',d[:6].sum().round(3));print('Brier Barça bin',round((1-.577)**2,3))
