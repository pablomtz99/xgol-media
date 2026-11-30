"""Resumen dom 29 nov: 6 probabilidades fijadas ANTES (no publicadas por falta de aprobación):
Premier: Arsenal–Man City 46.7/24.7/28.6 (portadas_1127 idea 1, europa_v0_1127.py). Final 2-2 (ESPN report 401878753; NBC Sports).
Bundesliga: Dortmund–Leverkusen 48.5/21.9/29.6 (portadas_1127 idea 2). Final 1-2 (Bundesliga.com; ESPN).
NFL: Patriots en Chargers, NE 41.8% con suplentes (portadas_1129 idea 2, nfl_ne_lac_1129.py). Final NE 35-10 (nflverse games.csv).
NFL: Seahawks en 49ers, SF 60.2% con Mac Jones (portadas_1128 idea 1, nfl_sea_sf_1128.py). Final SF 20-17 (nflverse games.csv).
Liga MX: Chivas–Pachuca (ida 1-2), Chivas avanza 46.8% (portadas_1127 idea 3; ligamx_semis_1129.py: 0.468). Final Chivas 4-1, global 5-3 (SI, Claro Sports).
Liga MX: Cruz Azul–León (ida 4-0), Cruz Azul avanza 99.8% (ligamx_semis_1129.py). Final 2-2, global 6-2 (La Razón, Excélsior)."""
import numpy as np
from scipy.stats import norm
# Futbol 1X2: (pL, pE, pV, idx resultado)
F=np.array([[.467,.247,.286],[.485,.219,.296]]);r=np.array([1,2]);O=np.eye(3)[r]
# Binarios: probabilidad del lado que dimos como favorito y si pasó
pb=np.array([.582,.602,.532,.998]);yb=np.array([0,1,0,1.])  # LAC, SF, Pachuca avanza, Cruz Azul avanza
hf=(F.argmax(1)==r);pf=F.max(1);allp=np.r_[pf,pb];hits=np.r_[hf,yb]
print('aciertos',int(hits.sum()),'de 6; esperados',allp.sum().round(2))
d=np.array([1.])
for q in allp:d=np.convolve(d,[1-q,q])
print('P(k)',d.round(3),'P(<=2)',d[:3].sum().round(3))
bf=((F-O)**2).sum(1);bb=(pb-yb)**2
print('Brier futbol',bf.round(3),bf.mean().round(3),'(uniforme 0.667) | binario',bb.round(3),bb.mean().round(3),'(moneda 0.25)')
rng=np.random.default_rng(1130);N=400000
Yb=rng.random((N,4))<pb;Bb=((pb-Yb)**2).mean(1);print('Brier binario esperado',Bb.mean().round(3),'P(>=obs)',(Bb>=bb.mean()-1e-12).mean().round(3))
print('prob dada al resultado real: futbol',F[np.arange(2),r].round(3),'binarios',np.where(yb==1,pb,1-pb).round(3))
# Semana jue-dom: jue-sáb 12 pronósticos (resumen_1129) + dom 6
pw=np.r_[[.561,.699,.512,.449,.394,.547,.68,.506,.805,.75,.854,.771],allp];hw=6+int(hits.sum())
d=np.array([1.])
for q in pw:d=np.convolve(d,[1-q,q])
print('semana',hw,'de',len(pw),'esperados',pw.sum().round(2),'P(<=obs)',d[:hw+1].sum().round(3))
# Calibración por bandas en la semana (18)
hitw=np.r_[[0,0,0,1,0,1,1,1,0,1,1,0],hits]  # jue 1 de 5, vie 2 de 2, sáb 3 de 5
for lo,hi in [(0,.55),(.55,.7),(.7,1.01)]:
    m=(pw>=lo)&(pw<hi);print(' banda',lo,hi,'n',m.sum(),'dijimos',pw[m].mean().round(3),'pasó',hitw[m].mean().round(3))
print('Spiegelhalter semana z',(((hitw-pw)*(1-2*pw)).sum()/np.sqrt((((1-2*pw)**2)*pw*(1-pw)).sum())).round(2))
