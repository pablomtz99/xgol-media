"""NBA mié 2 dic 18:00 CDMX (NBA PDF; sport-flash), Grizzlies (15-7, +7.7) en Pistons (13-7, +5.8). Diferenciales: hoopsnightly 1 dic (cotejados con ESPN + marcadores 30 nov/1 dic).
2025-26: MEM 25-57, DET 60-22 (Statscrew; Eurohoops). Sin xgol-data → Modelo NBA v1 simplificado (como nba_min_por_1201.py): calidad=(n·dif+16·0.9·(V25−41)/2.7)/(n+16); local +2; σ 14.7.
MEM 2.ª noche de back-to-back (perdió 97-103 en PHI el 1 dic) → −2.1 (lab xGol, p = 0.011). Bajas (ESPN 2 dic): MEM Edey, Pippen Jr., Boozer, Grant, GG Jackson fuera;
DET Duren, Okorie fuera; Prince fuera (Covers); Cunningham, Reed, Huerter en duda (ESPN; Yahoo/MLive: Cunningham mejoró). MEM 10-2 de visita; DET 5-4 en casa (ESPN)."""
import numpy as np
from scipy.stats import norm, binom
W25={'Grizzlies':25,'Pistons':60};T={'Grizzlies':(15,7,7.7),'Pistons':(13,7,5.8)};K,H,SIG,B2B=16,2.0,14.7,2.1
q={t:((w+l)*d+K*0.9*(W25[t]-41)/2.7)/(w+l+K) for t,(w,l,d) in T.items()}
m=q['Pistons']-q['Grizzlies']+H;print('calidad',{k:round(v,2) for k,v in q.items()},'margen DET sin b2b',round(m,2),'P',round(norm.cdf(m/SIG),3))
m2=m+B2B;print('con b2b MEM: margen DET',round(m2,2),'P(DET)',round(norm.cdf(m2/SIG),3))
rng=np.random.default_rng(1202);N=200000;se={t:SIG/np.sqrt(w+l+K) for t,(w,l,d) in T.items()}
Q=rng.normal(q['Pistons'],se['Pistons'],N)-rng.normal(q['Grizzlies'],se['Grizzlies'],N)+H+B2B;print('80% P(DET)',np.percentile(norm.cdf(Q/SIG),[10,90]).round(3))
ms=T['Pistons'][2]-T['Grizzlies'][2]+H+B2B;print('solo 2026-27: margen DET',round(ms,1),'P',round(norm.cdf(ms/SIG),3))
for adj in [-3,-5]:print(' sens DET sin Cunningham',adj,'P(DET)',round(norm.cdf((m2+adj)/SIG),3))
for t,(w,l,d) in T.items():
    prev=(W25[t]-41)/2.7;z=(d-prev)/(12.5/np.sqrt(w+l));print(t,'nivel 25-26',round(prev,1),'hoy',d,'cambio',round(d-prev,1),'z',round(z,2),'p una cola',f'{norm.sf(abs(z)):.2g}')
    pe=min(max(0.5+0.0325*d,0.02),0.98);print('  victorias esperadas por dif',round(pe*(w+l),1),'real',w,'P(≥real)',round(binom.sf(w-1,w+l,pe),3))
# ¿Cuánto del salto de MEM se queda? lab: r=0.40 arranque→resto; prior pesa 16/(22+16)
print('peso del arranque en calidad MEM',round(22/(22+16),2),'| calidad MEM',round(q['Grizzlies'],2),'vs dif',7.7)
# visita: MEM 10-2 fuera vs 5-5 en casa: Fisher
from scipy.stats import fisher_exact;print('MEM casa 5-5 vs fuera 10-2 Fisher p',round(fisher_exact([[5,5],[10,2]])[1],3))
# proyección 82
for t,(w,l,d) in T.items():
    pr=norm.cdf(q[t]/SIG);sims=w+rng.binomial(82-w-l,np.clip(rng.normal(pr,0.06,N),0,1));print(t,'victorias proyectadas',round(sims.mean(),1),'80%',np.percentile(sims,[10,90]))
