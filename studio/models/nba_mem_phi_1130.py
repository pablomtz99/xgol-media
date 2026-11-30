"""NBA mar 1 dic 18:00 CDMX: Grizzlies (15-5, dif +9.2) en 76ers (16-5, dif +1.2). Récords y diferencial: ESPN (tabla 2026-27, 30 nov).
Sin xgol-data ni SOS de Basketball-Reference en esta corrida → Modelo NBA v1 en versión simplificada: calidad = (n·diferencial + 16·0.9·nivel 2025-26)/(n+16),
nivel 2025-26 = (V−41)/2.7 (W25 de nba_srs_1119.py); local +2.0; σ = 14.7. Límite: diferencial sin ajustar por rival (se dice en el método).
Bajas (ESPN, 30 nov): PHI LeBron James, Embiid, J. Brown day-to-day (regreso estimado 1 dic; Brown «se pierde 2 partidos»); MEM sin J. Grant, Pippen Jr., Boozer, GG Jackson; Edey dudoso.
Prueba: récord vs diferencial (victorias esperadas por diferencial: 0.5 + 0.0325·dif por partido; regla aproximada) y binomial; regresión: lab xGol r = 0.40."""
import numpy as np
from scipy.stats import norm, binom
W25={'Grizzlies':25,'76ers':45}
T={'Grizzlies':(15,5,9.2),'76ers':(16,5,1.2)}
K,H,SIG=16,2.0,14.7
q={t:((w+l)*d+K*0.9*(W25[t]-41)/2.7)/(w+l+K) for t,(w,l,d) in T.items()}
m=q['76ers']-q['Grizzlies']+H;print('calidad',{k:round(v,2) for k,v in q.items()},'margen PHI',round(m,2),'P(PHI)',round(norm.cdf(m/SIG),3))
rng=np.random.default_rng(1201);N=200000
se={t:SIG/np.sqrt(w+l+K) for t,(w,l,d) in T.items()}
Q=rng.normal(q['76ers'],se['76ers'],N)-rng.normal(q['Grizzlies'],se['Grizzlies'],N)+H;P=norm.cdf(Q/SIG)
print('80% P(PHI)',np.percentile(P,[10,90]).round(3))
# solo 2026-27 (sin prior)
m2=T['76ers'][2]-T['Grizzlies'][2]+H;print('solo 2026-27: margen PHI',round(m2,1),'P',round(norm.cdf(m2/SIG),3))
# sensibilidad a bajas: PHI sin sus 3 estrellas, supuesto −4 pts; MEM −1.5 por sus bajas largas ya reflejadas parcialmente
for adj in [-2,-4,-6]:print(' sens PHI',adj,'P(PHI)',round(norm.cdf((m+adj)/SIG),3))
for t,(w,l,d) in T.items():
    pe=min(max(0.5+0.0325*d,0.02),0.98);n=w+l
    print(t,'victorias esperadas por diferencial',round(pe*n,1),'real',w,'P(≥real | dif)',round(binom.sf(w-1,n,pe),4),'P(≤real)',round(binom.cdf(w,n,pe),3))
# Proyección: % victorias resto según calidad (vs rival promedio)
for t in T:print(t,'P(gana a rival promedio, neutral)',round(norm.cdf(q[t]/SIG),3))
# Monte Carlo resto de temporada (62/61 partidos), rival promedio
for t,(w,l,d) in T.items():
    rem=82-w-l;Qt=rng.normal(q[t],se[t],N);wins=w+rng.binomial(rem,norm.cdf(Qt/SIG));print(t,'victorias finales',round(wins.mean(),1),'80%',np.percentile(wins,[10,90]))
