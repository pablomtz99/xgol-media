"""Resumen sáb 28 nov: 5 probabilidades fijadas ANTES (no publicadas):
Libertadores final: Palmeiras campeón 50.6% (portadas_1128 idea 3, libertadores_final_1128.py). Final: Palmeiras 1-0 Estudiantes (Ramón Sosa 52'; Prensa Libre, Telemundo, C5N).
NBA OKC@MIL: OKC 80.5% (portadas_1128 idea 2). Final: MIL 119-111 (ESPN, News9).
NBA PHI@HOU: HOU 75% (portadas_1127 idea 4). Final: HOU 131-93 (ESPN, AP vía ABC News).
Liga MX vuelta Atlas–Toluca: Toluca avanza 85.4% (ligamx_campeon_1128.py; 85% en portadas_1126). Final: Atlas 2-2 Toluca, global 4-2 (Reuters vía Yahoo; El Imparcial).
Liga MX vuelta América–Monterrey: América avanza 77.1%. Final: América 0-2 Monterrey, global 0-2 (Reuters vía Yahoo; La Jornada San Luis)."""
import numpy as np
p=np.array([.506,.805,.75,.854,.771]);y=np.array([1,0,1,1,0.])
hit=(p>.5)==(y==1);print('aciertos',hit.sum(),'de 5; esperados',p.sum().round(2))
d=np.array([1.])
for q in p:d=np.convolve(d,[1-q,q])
print('P(<=3 de 5)',d[:4].sum().round(3),'P(3 exactos)',d[3].round(3))
b=(p-y)**2;print('Brier',b.round(3),b.mean().round(3))
rng=np.random.default_rng(1129);Y=(rng.random((400000,5))<p);B=((p-Y)**2).mean(1);print('Brier esperado',B.mean().round(3),'P(>=obs)',(B>=b.mean()-1e-12).mean().round(3))
# P(fallan ambos favoritos fuertes OKC y AME) = 0.195*0.229
print('P(fallan OKC y América)',round(.195*.229,3),'1 en',round(1/(.195*.229)))
# semana jue-sáb: 3 de 7 + 3 de 5 = 6 de 12
pw=np.array([.561,.699,.512,.449,.394,.547,.68,.506,.805,.75,.854,.771]);d=np.array([1.])
for q in pw:d=np.convolve(d,[1-q,q])
print('semana 6 de 12, esperados',pw.sum().round(2),'P(<=6)',d[:7].sum().round(3))
# (pw = probabilidad del pronóstico acertado; en futbol 1X2 es la del resultado elegido, por eso hay valores < 0.5)
# Liga MX: tras idas, P(los 2 avanzan) = .854*.771
print('P(Toluca y América)',round(.854*.771,3))
