"""Resumen vie 27 nov: 2 partidos con probabilidad fijada ANTES (no publicadas):
NFL DEN@PIT: portadas_1125 idea 1 (nfl_1125.py) PIT 54.7% (80% 45-64), fijada 25 nov, antes del corte de Rodgers. Final PIT 27-5 (AP vía ABC News; ESPN).
NBA Cup LAL@SAS: portadas_1126 idea 3 (nba_lal_sas_1126.py) SAS 68% (56-79) con Wembanyama; jugó. Final SAS 99-96 (NY Post vía Yahoo Sports)."""
import numpy as np
from scipy.stats import binom
p=np.array([.547,.68]);y=np.array([1,1.])
print('aciertos 2 de 2; esperados',p.sum().round(2),'P(2 de 2)',p.prod().round(3))
b=(p-y)**2;print('Brier',b.round(3),b.mean().round(3),'vs moneda 0.25')
rng=np.random.default_rng(1128);Y=(rng.random((400000,2))<p);B=((p-Y)**2).mean(1);print('Brier esperado',B.mean().round(3),'P(<=obs)',(B<=b.mean()+1e-12).mean().round(3))
# Lakers: Pitágoras 10.9 de 18 antes (nba_lal_sas_1126); ahora 15-4
# Semana: jue+vie 7 partidos fijados (resumen_1127: 1 de 5) + hoy 2 de 2 → 3 de 7
pw=np.array([.561,.699,.512,.449,.394,.547,.68]);d=np.array([1.])
for q in pw:d=np.convolve(d,[1-q,q])
print('jue+vie: 3 de 7, esperados',pw.sum().round(2),'P(<=3)',d[:4].sum().round(3))
