"""Resumen mar 1 dic: 1 probabilidad fijada ANTES (portadas_1201 idea 3, nba_min_por_1201.py): POR 58.5% con Edwards fuera (titular de portada); 47.7% con plantel completo.
Resultado: Timberwolves 113-104 en Portland (GMA/Reuters-Field Level Media 2 dic; SI 2 dic; Yahoo 2 dic). Edwards: no titular (Vavel, quinteto inicial) y sin mención en crónicas → no verificado del todo; se reporta así.
Triples: MIN 15/33, POR 8/38 (GMA, Yahoo). TC: MIN 43%, POR 42.4% (GMA). Cuartos: POR 29-21, MIN 38-30, 3.º MIN 87-86 (GMA), 4.º MIN 26-18 (Yahoo)."""
import numpy as np
from scipy.stats import norm, binom
SIG=14.7
for lab,p in [('sin Edwards (portada)',.585),('plantel completo',.477)]:
    m0=SIG*norm.ppf(p);real=-9;print(lab,'P(POR)',p,'margen esp POR',round(m0,1),'error',round(real-m0,1),'z',round((real-m0)/SIG,2),'P(MIN por ≥9)',round(norm.cdf((real-m0)/SIG),3),'Brier',round((p-0)**2,3))
# lunes + martes (dos pronósticos fijados): CAR-TB TB 54% (falló), MIN-POR POR 58.5% (falló)
pw=np.array([.54,.585]);print('P(0 de 2)',round(np.prod(1-pw),3),'Brier 2 días',round((pw**2).mean(),3),'esperado',round((pw*(1-pw)).mean(),3))
# triples: diferencia de puntos
print('puntos de triple MIN',15*3,'POR',8*3,'dif',45-24,'| sin triples POR ganaba por',(104-24)-(113-45))
for q in [.33,.35]:print(' P(≤8 de 38 | tirador de',q,')',round(binom.cdf(8,38,q),3),'esperados',round(38*q,1))
# P(MIN ≥15 de 33 | 36%)
print(' P(MIN ≥15 de 33 | 0.36)',round(binom.sf(14,33,.36),3))
# remontada: POR +8 tras 1.º → MIN gana 2.º-4.º por 17
print('parciales MIN 2.º-4.º',38+28+26 if False else (113-21),'vs',(104-29),'→ +',(113-21)-(104-29))
