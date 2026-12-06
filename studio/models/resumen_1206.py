"""Resumen sáb 5 dic: 4 probabilidades fijadas ANTES (portadas_1204 ideas 2, 3 y 4; ideas_1204.py; portadas_1203 idea 4, ligamx_vuelta_tol_caz_1203.py):
Liga MX semifinal vuelta Cruz Azul–Toluca (ida 2-1 TOL): Toluca avanza 56.0% con plantel titular (CAZ 44.0%; 80% CAZ 32–57); vuelta CAZ 44.0 / E 23.9 / TOL 32.1; CAZ por 2+ 22.8%.
Resultado: Cruz Azul 2-0 Toluca, global 3-2 (ESPN, El Financiero, La Razón): G. Fernández 56', Paradela 67'/68'. Ninguna fuente reporta plantel dividido de Toluca (Pereira baja en calentamiento). Final jue 10 y dom 13 dic vs Chivas/Monterrey.
Copa NBA cuartos BOS@DET: DET 53.7% (80%: 42–65; sin Cunningham 40–46%). MEM@POR: POR 60.5% (80%: 49–71; sin Lillard 50–55%).
Premier J14 Chelsea–Liverpool: CHE 34.2 / E 25.4 / LIV 40.4.
Resultados: Celtics 117-103 Pistons (NBA.com live blog; Field Level Media): DET 59-51 al medio; BOS 89-82 tras 3; 2.ª mitad 66-44; máx BOS +16;
Tatum 27-6-6, Pritchard 23, A. Thompson 18-13-10, Jenkins 22; Cunningham fuera (6.º seguido, rodilla), Duren fuera. Semifinal BOS en ATL mar 8 dic 19:00 ET.
Grizzlies 102-88 Trail Blazers (AP vía ClickOnDetroit; NBA.com): POR 23-19 tras 1; MEM 51-42 al medio, 74-60 tras 3; racha 17-0 en 2.º; Spencer 24 (5 triples);
POR 36.2% de tiro; rebotes 59-48. Lillard: sin dato. Semifinal SAS en MEM mar 8 dic 21:30 ET.
Chelsea 3-0 Liverpool (Fox Sports): Caicedo 17', Emegha 82', Estêvão 87'; Barcola expulsado 60' (2.ª amarilla); remates 22-10, a puerta 10-2, xG 2.28-0.57, posesión 53-47."""
import numpy as np
from scipy.stats import norm
for p,real,lab in [(.537,-14,'DET'),(.605,-14,'POR')]:
    m=14.7*norm.ppf(p);print(lab,'margen esperado',round(m,1),'real',real,'z',round((real-m)/14.7,2),'P(perder por ≥14)',round(norm.cdf((-13.5-m)/14.7),3))
m=14.7*norm.ppf(.43);print('DET sin Cunningham (43%) margen',round(m,1),'z',round((-14-m)/14.7,2))
P=np.array([.537,.605,.404,.56]);Y=np.array([0,0,0,0]);print('noche',Y.sum(),'de 4 esp',P.sum().round(2),'P(0 de 4)',np.prod(1-P).round(3))
b2=((P[:2]-Y[:2])**2);pc=np.array([.342,.254,.404]);b3=((pc-np.array([1,0,0]))**2).sum()
print('Brier NBA',b2.round(3),'media',b2.mean().round(3),'| CHE-LIV 3 vías',b3.round(3),'azar .667','| binario fav',(.404)**2)
print('Brier noche (binario fav)',((P-Y)**2).mean().round(3),'esperado',(P*(1-P)).mean().round(3))
print('CHE ganaba: le dimos',pc[0],'= 1 de cada',round(1/pc[0],1))
W=np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741,.537,.605,.404,.56]);H=np.array([0,0,1,1,1,1,0,0,1,0,1,1,0,0,0,0]);d=np.array([1.])
for q in W:d=np.convolve(d,[1-q,q])
print('semana lun-sáb',H.sum(),'de',len(W),'esp',W.sum().round(2),'P(≤7)',d[:8].sum().round(3),'Brier',((W-H)**2).mean().round(3),'esperado',(W*(1-W)).mean().round(3))
rng=np.random.default_rng(1206);S=rng.random((400000,len(W)))<W;obs=((W-H)**2).mean()
print('MC P(Brier ≥ obs | calibrado)',(((W-S)**2).mean(1)>=obs-1e-12).mean().round(3))
for lo,hi in [(0,.5),(.5,.6),(.6,1)]:
    k=(W>=lo)&(W<hi);print(f' tramo {lo}-{hi}: n {k.sum()} prob media {W[k].mean():.3f} aciertos {H[k].sum()} de {k.sum()} ({H[k].mean():.3f})')
