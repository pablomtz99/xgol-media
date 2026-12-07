"""Resumen dom 6 dic: 6 probabilidades fijadas ANTES (portadas_1205 ideas 1–4, ideas_1205.py; portadas_1206 idea 2, ideas_1206.py; portadas_1204 idea 1, ligamx_mty_chv_1202.py).
NFL JAX@CHI: JAX 58.9% (80%: 49–68). Resultado Bears 27-9 (Jaguars.com game report): JAX 9-0 en el 2.º cuarto; CHI 10-9 al medio; Lawrence 3 INT, JAX 4 pérdidas y 0 recuperadas; Odunze 5-129-2.
Premier TOT–ARS: TOT 36.3 / E 25.5 / ARS 38.1. Resultado 1-1 (VAVEL, Khelnow): Kudus 37', Gabriel 74'.
LaLiga ATM–BET: ATM 56.5 / E 21.9 / BET 21.6. Resultado Atlético 5-6 Betis (Fox Sports box score; titular de ESPN Deportes "6-5 ... en la última jugada"): 2-1 al medio; Ezzalzouli 90+9'.
NFL MIA@DEN: DEN 66.1% (80%: 59–73). Resultado Broncos 41-10 (theScore): 20-3 al medio; yardas 397-177; Nix 23/27, 258, 3 TD.
NFL HOU@PIT: PIT 51.6% (80%: 41–63). Resultado Steelers 13-10 (Fox Sports): FG ganador de Boswell; yardas 350-287; Rudolph 20/29, 286, 1 TD, 1 INT.
Liga MX semifinal vuelta CHV–MTY (ida 0-0): Chivas avanza 75.7% (80%: 65–84). Resultado 1-1, global 1-1, avanza Chivas por posición (La Jornada Zacatecas, El Financiero). Final vs Cruz Azul."""
import numpy as np
from scipy.stats import norm
for lab,p,real in [('JAX',.589,-18),('DEN',.661,31),('PIT',.516,3)]:
    m=13.5*norm.ppf(p);print(lab,'margen esperado',round(m,1),'real',real,'z',round((real-m)/13.5,2),'P(≥|real| en esa dirección)',round(norm.sf(abs(real-m)/13.5),3))
P=np.array([.589,.381,.565,.661,.516,.757]);Y=np.array([0,0,0,1,1,1])
print('noche',Y.sum(),'de 6 esp',P.sum().round(2));d=np.array([1.])
for q in P:d=np.convolve(d,[1-q,q])
print('dist',d.round(3),'P(≤3)',d[:4].sum().round(3),'P(=3)',d[3].round(3))
print('Brier noche (binario fav)',((P-Y)**2).mean().round(3),'esperado',(P*(1-P)).mean().round(3))
# futbol 3 vías
for lab,pc,o in [('TOT-ARS',[.363,.255,.381],[0,1,0]),('ATM-BET',[.565,.219,.216],[0,0,1])]:
    print(lab,'Brier 3 vías',round(((np.array(pc)-np.array(o))**2).sum(),3),'reparto parejo .667')
print('Betis ganaba: 1 de cada',round(1/.216,1),'| empate TOT-ARS 1 de cada',round(1/.255,1))
W=np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741,.537,.605,.404,.56]);H=np.array([0,0,1,1,1,1,0,0,1,0,1,1,0,0,0,0])
W=np.r_[W,P];H=np.r_[H,Y];d=np.array([1.])
for q in W:d=np.convolve(d,[1-q,q])
print('semana lun–dom',H.sum(),'de',len(W),'esp',W.sum().round(2),'P(≤obs)',d[:H.sum()+1].sum().round(3),'Brier',((W-H)**2).mean().round(3),'esperado',(W*(1-W)).mean().round(3))
rng=np.random.default_rng(1207);S=rng.random((400000,len(W)))<W;obs=((W-H)**2).mean()
print('MC P(Brier ≥ obs | calibrado)',(((W-S)**2).mean(1)>=obs-1e-12).mean().round(3))
for lo,hi in [(0,.5),(.5,.6),(.6,1)]:
    k=(W>=lo)&(W<hi);print(f' tramo {lo}-{hi}: n {k.sum()} prob media {W[k].mean():.3f} aciertos {H[k].sum()} de {k.sum()} ({H[k].mean():.3f})')
