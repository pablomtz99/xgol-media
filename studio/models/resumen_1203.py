"""Resumen mié 2 dic: 2 probabilidades fijadas ANTES (portadas_1202): NBA MEM@DET DET 70.5% (nba_mem_det_1202.py; sin Cunningham 58–63%);
Premier Man City–Leeds: City 44.3 / empate 24.8 / Leeds 30.9 (epl_mci_lee_1202.py). KC@LA y Monterrey–Chivas se juegan el jue 3 dic (no entran).
Resultados: Pistons 97-89 Grizzlies (ESPN/AP recap 401910076; Yahoo/Roundtable; SI). Cuartos MEM 23-21-21-24, DET 23-15-29-30. DET 41.3% TC, 8/36 triples; MEM 40.3%, 31.4% de 3.
Pérdidas MEM 23 (14 en 2.ª mitad), DET 13; puntos tras pérdida DET 24, MEM 4. Rebotes MEM 52-33; ofensivos 15-7. Cunningham y Duren fuera (SI, Roundtable). Jenkins 17 seguidos en el 4.º (ESPN; Roundtable).
Man City 2-0 Leeds (Sky Sports; Yahoo/City Xtra): Enzo Fernández 28', Haaland 40'. Fin de 5 partidos sin ganar. (Hito de Haaland y xG de Leeds: solo en resumen parcial de Sky, no verificados → no se usan.)"""
import numpy as np
from scipy.stats import norm
SIG=14.7
p=.705;m0=SIG*norm.ppf(p);print('DET margen esperado',round(m0,1),'real +8 error',round(8-m0,1),'z',round((8-m0)/SIG,2),'Brier',round((1-p)**2,3))
for q in [.58,.63]:print(' sin Cunningham',q,'margen',round(SIG*norm.ppf(q),1),'Brier',round((1-q)**2,3))
pc=np.array([.443,.248,.309]);y=np.array([1,0,0]);print('City Brier binario',round((1-.443)**2,3),'3 vías',round(((pc-y)**2).sum(),3),'uniforme 3 vías',round(((np.ones(3)/3-y)**2).sum(),3))
pw=np.array([.705,.443]);print('noche: aciertos 2 esperados',pw.sum().round(2),'P(2 de 2)',round(pw.prod(),3),'Brier',round(((1-pw)**2).mean(),3),'esperado',round((pw*(1-pw)).mean(),3))
W=np.array([.54,.585,.705,.443]);H=np.array([0,0,1,1]);d=np.array([1.])
for q in W:d=np.convolve(d,[1-q,q])
print('lun-mié',H.sum(),'de',len(W),'esperados',W.sum().round(2),'distribución',d.round(3),'Brier',((W-H)**2).mean().round(3),'esperado',(W*(1-W)).mean().round(3))
print('pérdidas MEM 23 vs DET 13: dif puntos tras pérdida',24-4,'| rebotes MEM +19, ofensivos +8, segundas oportunidades 19-10')
print('DET 2.ª mitad 59-45 = +14; 1.ª mitad MEM +6')
# pérdidas: MEM promedio? no verificado → no se usa
# --- Ampliado: también cuentan probabilidades fijadas antes para partidos del mié 2 dic en portadas_1130 y portadas_1201 ---
# TOL–CAZ ida: TOL 47.6/23.4/28.8 (ligamx_tol_caz_1201) → Toluca 2-1 (Excélsior, ClaroSports). P(CAZ avanza | TOL +1) = 44% (fijado).
# NEW–MUN: NEW 57.5/22.4/20.2 (epl_new_mun_1201) → Newcastle 2-1 (Al Jazeera). BRE–ARS: BRE 47.8/24.6/27.6 (epl_bre_ars_1130) → 1-1 (ESPN).
print('--- miércoles completo (5) ---')
P=np.array([.705,.443,.476,.575,.478]);Y=np.array([1,1,1,1,0]);d=np.array([1.])
for q in P:d=np.convolve(d,[1-q,q])
print('aciertos',Y.sum(),'esperados',P.sum().round(2),'P(≥4)',d[4:].sum().round(3),'P(5)',d[5].round(3),'dist',d.round(3))
b=(P-Y)**2;print('Brier binario por partido',b.round(3),'noche',b.mean().round(3),'esperado',(P*(1-P)).mean().round(3))
rng=np.random.default_rng(1203);S=rng.random((400000,5))<P;print('P(Brier ≤ obs | calibrado)',(((P-S)**2).mean(1)<=b.mean()+1e-12).mean().round(3))
three={'MCI':([.443,.248,.309],0),'TOL':([.476,.234,.288],0),'NEW':([.575,.224,.202],0),'BRE':([.478,.246,.276],1)}
r=[((np.array(p)-np.eye(3)[k])**2).sum() for p,k in three.values()];print('futbol 3 vías',np.round(r,3),'media',np.mean(r).round(3),'azar 0.667')
print('BRE empate tenía',.246,'| favorito <50%: 3 de 4 ganaron (MCI, TOL, BRE no) — favoritos futbol esperados',sum([.443,.476,.575,.478]),'reales 3')
