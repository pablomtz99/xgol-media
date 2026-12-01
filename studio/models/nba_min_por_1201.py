"""NBA mar 1 dic 22:00 CDMX (23:00 ET, gsmglobalnews; Moda Center): Timberwolves (15-6, dif +10.1) en Trail Blazers (14-6, +7.0).
Récords y diferencial: ESPN tabla 2026-27 (1 dic; récords confirmados por iHeart). Sin xgol-data → Modelo NBA v1 simplificado (como nba_mem_phi_1130.py):
calidad = (n·dif + 16·0.9·nivel 2025-26)/(n+16), nivel = (V−41)/2.7; W25 de nba_srs_1119.py (MIN 49, POR 42); local +2.0; σ 14.7. Diferencial sin ajustar por rival.
Bajas (iHeart, Heavy 1 dic): MIN Edwards fuera (rodilla), DiVincenzo fuera, J. Clark fuera, LaMelo Ball día a día. POR Lillard fuera/día a día (pantorrilla), Sharpe y Krejci fuera,
Avdija y R. Williams dudosos; Morant (llegó de Memphis en junio) volvió el domingo. Ninguno jugó el lunes 30 (POR: Wikipedia; MIN: no confirmado).
Pruebas: récord vs diferencial (binomial); sensibilidad por Edwards; regresión: lab xGol r = 0.40 (arranque → resto)."""
import numpy as np
from scipy.stats import norm, binom
W25={'Timberwolves':49,'Trail Blazers':42}
T={'Timberwolves':(15,6,10.1),'Trail Blazers':(14,6,7.0)}
K,H,SIG=16,2.0,14.7
q={t:((w+l)*d+K*0.9*(W25[t]-41)/2.7)/(w+l+K) for t,(w,l,d) in T.items()}
m=q['Trail Blazers']-q['Timberwolves']+H;print('calidad',{k:round(v,2) for k,v in q.items()},'margen POR',round(m,2),'P(POR)',round(norm.cdf(m/SIG),3))
rng=np.random.default_rng(1201);N=200000
se={t:SIG/np.sqrt(w+l+K) for t,(w,l,d) in T.items()}
Q=rng.normal(q['Trail Blazers'],se['Trail Blazers'],N)-rng.normal(q['Timberwolves'],se['Timberwolves'],N)+H;P=norm.cdf(Q/SIG)
print('80% P(POR)',np.percentile(P,[10,90]).round(3))
m2=T['Trail Blazers'][2]-T['Timberwolves'][2]+H;print('solo 2026-27: margen POR',round(m2,1),'P',round(norm.cdf(m2/SIG),3))
for adj in [2,4,6]:print(' sens MIN sin Edwards −',adj,'P(POR)',round(norm.cdf((m+adj)/SIG),3))
for adj in [2,4,6]:print(' sens MIN −4 y POR sin Lillard −',adj,'P(POR)',round(norm.cdf((m+4-adj)/SIG),3))
for t,(w,l,d) in T.items():
    pe=min(max(0.5+0.0325*d,0.02),0.98);n=w+l
    print(t,'victorias esperadas por dif',round(pe*n,1),'real',w,'P(≥real)',round(binom.sf(w-1,n,pe),3))
# Portland: nivel 2025-26 42 V (≈+0.4) → hoy +7.0. ¿Cambio real? z del diferencial vs nivel previo, error típico 14.7/sqrt(n) ~ pero diferencial por partido tiene sd ≈ 12.5
for t,(w,l,d) in T.items():
    prev=(W25[t]-41)/2.7;z=(d-prev)/(12.5/np.sqrt(w+l));print(t,'nivel 25-26',round(prev,1),'hoy',d,'z',round(z,2),'p (una cola)',round(norm.sf(z),4))
# proyección resto: victorias 82 partidos
for t,(w,l,d) in T.items():
    pr=norm.cdf(q[t]/SIG);rem=82-w-l;sims=rng.binomial(rem,np.clip(rng.normal(pr,0.06,N),0,1));tot=w+sims
    print(t,'P(gana a rival promedio)',round(pr,3),'victorias proyectadas',round(tot.mean(),1),'80%',np.percentile(tot,[10,90]))
