"""Resumen jue 3 dic: 3 probabilidades fijadas ANTES (portadas_1202 y portadas_1203):
NFL KC@LA: LA 51.2% (80%: 42–61) (nfl_kc_la_1202.py). Liga MX semifinal ida MTY–CHV: 38.5/24.2/37.3; Chivas avanza 68.1% (ligamx_mty_chv_1202.py).
NBA CLE@CHI: CLE 59.5% (80%: 48–71); sin Mobley / Harden en duda: 49–54% (ideas_1203.py).
Resultados: Chiefs 17-10 Rams (ESPN; therams.com): Mahomes 28/43 315 yd 2 INT, 0 capturas; Stafford 14/22 126 yd 1 TD, 2 capturas; Corum 107 yd en 19; Rams 3.ª 5/12.
KC 9-3 1.º Oeste AFC; LA 7-5, fin de racha de 5. Cavaliers 116-104 Bulls (AP/CBS Chicago): CHI 20 pérdidas (13 en 2.ª mitad) vs CLE 12; 4.º cuarto 21-9; Harden 19 y 9 ast (jugó);
Mobley fuera (10.º partido); Allen 22-12, Mitchell 22. Monterrey 0-0 Chivas (El Financiero, 24 Horas, SDP, 88.9 Noticias). Vuelta dom 6 dic 20:00 CDMX, Akron."""
import numpy as np, io, contextlib, importlib.util, os
from scipy.stats import norm
SIG_NFL=13.5
p=.512;m=SIG_NFL*norm.ppf(p);print('LA margen esperado',round(m,1),'real -7 error',round(-7-m,1),'z',round((-7-m)/SIG_NFL,2),'P(KC gana por 7+)',round(norm.cdf((-7-m)/SIG_NFL),3))
m=14.7*norm.ppf(.595);print('CLE margen esperado',round(m,1),'real +12 z',round((12-m)/14.7,2))
for q in [.49,.54]:print(' CLE sin Mobley',q,'margen',round(14.7*norm.ppf(q),1))
print('MTY-CHV empate tenía 0.242; 0-0 exacto?')
spec=importlib.util.spec_from_file_location('m',os.path.join(os.path.dirname(os.path.abspath(__file__)),'ligamx_j17_1119.py'))
with contextlib.redirect_stdout(io.StringIO()):
    mm=importlib.util.module_from_spec(spec); spec.loader.exec_module(mm)
MU=mm.MU;GF={'Chivas':(27,15),'Monterrey':(29,25)};K=8;r={t:(GF[t][0]-GF[t][1])/(17+K) for t in GF};b=2/MU
rng=np.random.default_rng(1202);N=400000;d=r['Monterrey']-r['Chivas']
m1=rng.poisson(MU/2*np.exp(b*d/2+.35/MU),N);c1=rng.poisson(MU/2*np.exp(-b*d/2-.35/MU),N);print('P(0-0 ida)',((m1==0)&(c1==0)).mean().round(3))
P=np.array([.512,.595,.385]);Y=np.array([0,1,0]);b_=(P-Y)**2;print('noche aciertos',Y.sum(),'esperados',P.sum().round(2),'Brier',b_.mean().round(3),'por partido',b_.round(3),'esperado',(P*(1-P)).mean().round(3))
pm=np.array([.385,.242,.373]);print('MTY 3 vías',((pm-np.array([0,1,0]))**2).sum().round(3),'azar 0.667')
d1=np.array([1.])
for q in P:d1=np.convolve(d1,[1-q,q])
print('dist noche',d1.round(3),'P(≤1)',d1[:2].sum().round(3))
W=np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385]);H=np.array([0,0,1,1,1,1,0,0,1,0]);d2=np.array([1.])
for q in W:d2=np.convolve(d2,[1-q,q])
print('semana lun-jue',H.sum(),'de',len(W),'esperados',W.sum().round(2),'P(≤5)',d2[:6].sum().round(3),'P(≥5)',d2[5:].sum().round(3),'Brier',((W-H)**2).mean().round(3),'esperado',(W*(1-W)).mean().round(3))
rng=np.random.default_rng(1204);S=rng.random((400000,len(W)))<W;print('P(Brier semana ≥ obs | calibrado)',(((W-S)**2).mean(1)>=((W-H)**2).mean()-1e-12).mean().round(3))
# calibración por tramos
for lo,hi in [(0,.5),(.5,.6),(.6,1)]:
    k=(W>=lo)&(W<hi);print(f' tramo {lo}-{hi}: n {k.sum()} prob media {W[k].mean():.3f} aciertos {H[k].mean():.3f}')
