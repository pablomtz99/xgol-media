"""Resumen lun 30 nov: 1 probabilidad fijada ANTES (portadas_1129 idea 1, nfl_car_tb_1129.py: TB 54.0%, margen esperado TB +1.4; no publicada: sin aprobación).
Resultado: Panthers 38-20 en Tampa (nflverse games.csv; AP vía ABC News; Sky Sports). Thunder 109-101 Nets: sin probabilidad fijada (portadas_1129 idea 3 solo proyectaba temporada).
Semana 12 (jue–lun): 12 pronósticos jue–sáb + 6 dom (resumen_1130) + 1 lun."""
import numpy as np, pandas as pd, os
from scipy.stats import norm
p=.540;y=0;m0=13.5*norm.ppf(p);real=-18
print('margen esperado TB',round(m0,2),'real',real,'error',round(real-m0,1),'z',round((real-m0)/13.5,2),'P(|error|≥)',round(2*norm.sf(abs(real-m0)/13.5),3),'P(CAR por ≥18 | modelo)',round(norm.cdf((real-m0)/13.5),3))
print('Brier',round((p-y)**2,3),'moneda 0.25')
pw=np.r_[[.561,.699,.512,.449,.394,.547,.68,.506,.805,.75,.854,.771],[.467,.485,.582,.602,.532,.998],[.54]]
hw=np.r_[[0,0,0,1,0,1,1,1,0,1,1,0],[0,0,0,1,0,1],[0]]
d=np.array([1.])
for q in pw:d=np.convolve(d,[1-q,q])
print('semana',int(hw.sum()),'de',len(pw),'esperados',pw.sum().round(2),'P(<=obs)',d[:int(hw.sum())+1].sum().round(3))
print('Spiegelhalter z',(((hw-pw)*(1-2*pw)).sum()/np.sqrt((((1-2*pw)**2)*pw*(1-pw)).sum())).round(2))
for lo,hi in [(0,.55),(.55,.7),(.7,1.01)]:
    mm=(pw>=lo)&(pw<hi);print(' banda',lo,hi,'n',mm.sum(),'dijimos',pw[mm].mean().round(3),'pasó',hw[mm].mean().round(3))
bb=(pw-hw)**2;print('Brier semana',bb.mean().round(3),'esperado',(pw*(1-pw)).mean().round(3))
rng=np.random.default_rng(1201);Y=rng.random((400000,len(pw)))<pw;B=((pw-Y)**2).mean(1);print('P(Brier sem ≥ obs)',(B>=bb.mean()-1e-12).mean().round(3))
mm=pw<.6;print('casi monedas (<60%): n',mm.sum(),'aciertos',hw[mm].sum(),'esperados',pw[mm].sum().round(2))
mm=pw>=.6;print('favoritos ≥60%: n',mm.sum(),'aciertos',hw[mm].sum(),'esperados',pw[mm].sum().round(2))
D=os.environ.get('SCR','.');q=pd.read_pickle(f'{D}/pbp26.pkl');g=q[(q.game_id=='2026_12_CAR_TB')]
gg=g[g.play_type.isin(['pass','run'])&g.epa.notna()]
print(gg.groupby('posteam').agg(epa=('epa','mean'),exito=('success','mean'),jugadas=('epa','size'),yardas=('yards_gained','sum'),capturas=('sack','sum'),inter=('interception','sum')).round(3))
print('EPA pase',gg[gg['pass']==1].groupby('posteam').epa.mean().round(3).to_dict(),'carrera',gg[gg.rush==1].groupby('posteam').epa.mean().round(3).to_dict())
print('yardas carrera',gg[gg.rush==1].groupby('posteam').yards_gained.sum().to_dict())
