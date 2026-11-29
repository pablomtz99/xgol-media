"""NBA: el Thunder (campeón de 64 victorias en 2025-26) está 10-10 tras perder 111-119 en Milwaukee (28 nov; ESPN, News9). 4 derrotas seguidas, 8 de las últimas 10.
Siete bajas (Heavy, informe oficial 28 nov): J. Williams, Holmgren, Wallace, Mara, Jaylin Williams, Sorber, Topic. Regresos estimados (Hoops Nightly): Holmgren 2 ene; J. Williams y Wallace 2 mar.
Puntos: 113.0/110.4 en 19 (Hoops Nightly) + 111-119 → 112.9/110.8 en 20. Próximo: lun 30 en Brooklyn (Hoops Nightly, Wikipedia).
Modelo NBA v1 (versión SRS, nba_srs_1119.py). Proyección Monte Carlo de las 62 restantes (rival promedio, localía neutra en promedio)."""
import numpy as np, io, contextlib, importlib.util
from scipy.stats import norm, binom
spec=importlib.util.spec_from_file_location('m','studio/models/nba_srs_1119.py')
with contextlib.redirect_stdout(io.StringIO()):
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
W,L,PF,PA=10,10,112.9,110.83;n=W+L;K,SIG=16,14.7;mov=PF-PA;sos=m.S['Thunder'][3]
prior=(64-41)/2.7;srs=mov+sos
def qual(pw):return (n*srs+K*pw*prior)/(n+K)
py=PF**14/(PF**14+PA**14);print('Pitágoras',round(py*n,1),'de 20; P(≤10 | Pitágoras)',round(binom.cdf(10,20,py),3))
print('H0 nivel 2025-26 (78%): P(≤10 de 20) =',round(binom.cdf(10,20,64/82),4))
# victoria esperada por partido según calidad q vs rival promedio: Φ(q/σ)
rng=np.random.default_rng(1129);N=200000
for lab,pw in [('modelo v1 (90% de 2025-26)',0.9),('solo 2026-27',0.0)]:
    q=qual(pw);se=SIG/np.sqrt(n+K);Q=rng.normal(q,se,N);pg=norm.cdf(Q/SIG*1.0)
    # calibración: p de ganar a rival promedio = Φ(q/σ_juego) con σ=14.7? usar ~12 para margen->victoria anual: verificamos con Pitágoras
    w=W+rng.binomial(62,pg);print(lab,'calidad',round(q,2),'P(gana a rival promedio)',round(norm.cdf(q/SIG),3),'victorias finales',round(w.mean(),1),'80%',np.percentile(w,[10,90]),'P(≥50)',round((w>=50).mean(),3),'P(≥42)',round((w>=42).mean(),3),'P(≥60)',round((w>=60).mean(),4))
print('MOV',round(mov,2),'SOS',sos,'SRS',round(srs,2),'prior',round(prior,1),'caída',round(prior-srs,1))
print('últimos 10: 2-8 (News9: 8 derrotas en 10)')
