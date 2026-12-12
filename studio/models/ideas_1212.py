"""xGol 12 dic. Resumen 11 dic + 4 ideas (12–13 dic). Sin xgol-data ni nflverse (no accesibles en esta corrida).
Resumen: Final Copa NBA vie 11 dic: Celtics 94-84 Spurs (TPR/Reuters, Hoops Rumors, Nacionale). Le dimos SAS 55.5% (portadas_1211). No cuenta en el récord.
NFL: tabla champsorchumps.us (al 7 dic, 12 partidos por equipo; PF/PA = ppg × 12). Modelo NFL por puntos (versión simple del v0):
  margen = 0.5×(dif/partido local − dif/partido visitante) + 1.5; P = Φ(margen/13.5). Intervalo: MC con error de la dif/partido (σ_juego 13.5/√12).
NBA: tabla y modelo de nba_copa_sab_1211.py (récords al 10 dic; la final de Copa no cuenta).
LaLiga: tabla VAVEL (11 dic, 16 de 38 jornadas)."""
import numpy as np, re
from scipy.stats import norm, binom, binomtest, poisson
rng=np.random.default_rng(1212)
# ---------- Resumen 11 dic
p=.555;h=0;print('RESUMEN Brier',round((p-h)**2,3),'esperado',round(p*(1-p),3))
W=np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741,.537,.605,.404,.56,.589,.381,.565,.661,.516,.757,.577,.525,.636,.44,.555])
H=np.array([0,0,1,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,1,1,1,1,0,1,1,0])
d=np.array([1.])
for q in W:d=np.convolve(d,[1-q,q])
print('acum',H.sum(),'de',len(W),'esp',W.sum().round(1),'80%',np.searchsorted(d.cumsum(),[.1,.9]),'P(≤obs)',d[:H.sum()+1].sum().round(3),'Brier',((W-H)**2).mean().round(3),'esp',(W*(1-W)).mean().round(3))
for lo,hi in [(0,.5),(.5,.6),(.6,1)]:
    k=(W>=lo)&(W<hi);print(' ',lo,hi,'n',k.sum(),'dijimos',W[k].mean().round(3),'pasó',H[k].mean().round(3))
# MC de la final (de nba_copa_sab_1211): margen SAS media ~ +1.6? se recalcula abajo con Q
# ---------- NBA
exec(open('studio/models/nba_copa_sab_1211.py').read().split("print('calidad")[0])
m=Q['SAS']-Q['BOS'];print('Final: margen esperado SAS',round(m,1),'P(BOS por 10+)',round(norm.cdf((-10-m)/SIG),3))
pg=lambda t:np.clip(.5+.0325*T[t][2],.02,.98)
for t in ['LAC','SAS']:print(t,T[t],'calidad',round(Q[t],2),'V25',W25[t],'esperadas por puntos',round(pg(t)*n(t),1),'P(≤V)',round(binom.cdf(T[t][0],n(t),pg(t)),3))
for lab,a in [('completos',0),('sin Fox −3',-3),('sin Fox ni K.Johnson −4.5',-4.5),('y Wemby limitado −6.5',-6.5)]:
    p_,mm,i=game('SAS','LAC',a);print('LAC@SAS',lab,'P(SAS)',round(p_,3),'margen',round(mm,1),'80%',i.round(3))
N=200000;fox=rng.random(N)<.5;mm=Q['SAS']-Q['LAC']+2-1.5-np.where(fox,3,0)+rng.normal(0,np.hypot(se('SAS'),se('LAC')),N);sc=mm+rng.normal(0,SIG,N)
print('MC Fox 50% (K.Johnson fuera −1.5): P(SAS)',(sc>0).mean().round(3),'P(SAS por 10+)',(sc>=10).mean().round(3),'P(≤5)',(abs(sc)<=5).mean().round(3))
# cuántos equipos con peor récord que sus puntos: LAC brecha
gap={t:T[t][0]-pg(t)*n(t) for t in T};print('LAC brecha',round(gap['LAC'],1),'rank más negativa',sorted(gap,key=gap.get).index('LAC')+1)
# ---------- NFL
S='''SF 11 1 369 246;BUF 10 2 350 244;CHI 10 2 328 241;KC 9 3 298 186;DET 9 3 343 271;MIN 9 3 244 192;DEN 9 3 282 247;JAX 8 4 333 214;CIN 8 4 327 251;PIT 8 4 254 216;NYG 7.5 4.5 283 277;SEA 7 5 276 205;LA 7 5 284 217;NE 7 5 282 276;GB 7 5 272 267;CLE 7 5 228 246;CAR 6 6 309 319;WAS 5.5 6.5 265 287;HOU 5 7 295 258;LV 5 7 290 339;TB 4 8 263 259;NYJ 4 8 244 290;BAL 4 8 265 320;PHI 4 8 244 314;NO 3 9 244 309;ATL 3 9 227 306;IND 3 9 241 331;TEN 2 10 244 347;LAC 1 11 190 321;MIA 1 11 179 314'''
F={a:tuple(map(float,r)) for a,*r in (x.split() for x in S.split(';'))}
def nfl(h,a,N=200000):
    dh=(F[h][2]-F[h][3])/12;da=(F[a][2]-F[a][3])/12;m=.5*(dh-da)+1.5
    q=m+.5*rng.normal(0,13.5/np.sqrt(12)*np.sqrt(2),N);sc=q+rng.normal(0,13.5,N)
    return norm.cdf(m/13.5),m,np.percentile(norm.cdf(q/13.5),[10,90]),sc
for h,a in [('GB','BUF'),('CIN','KC')]:
    p_,m,i,sc=nfl(h,a);print(a,'@',h,'P(local)',round(p_,3),'margen local',round(m,1),'80%',i.round(3),'P(≤8 pts)',(abs(sc)<=8).mean().round(3),'P(visita por 10+)',(sc<=-10).mean().round(3))
for t in ['BUF','GB','KC','CIN']:
    pf,pa=F[t][2],F[t][3];pe=pf**2.37/(pf**2.37+pa**2.37);print(t,F[t][:2],'ppg',round(pf/12,1),'pa',round(pa/12,1),'pitag V',round(pe*12,1),'P(≥V)',round(binom.sf(F[t][0]-1,12,pe),3))
# correlación récord vs dif
from scipy.stats import pearsonr
r=pearsonr([F[t][0] for t in F],[F[t][2]-F[t][3] for t in F]);print('r V vs dif',round(r[0],3))
# KC defensa: 15.5 vs liga
pa_l=np.mean([F[t][3]/12 for t in F]);sd=np.std([F[t][3]/12 for t in F],ddof=1);print('liga PA/p',round(pa_l,1),'sd',round(sd,2),'z KC',round((F['KC'][3]/12-pa_l)/sd,2))
# Bills: Cook vs defensa GB (29ª), pase GB vs secundaria BUF — solo contexto
# ---------- LaLiga: Barça ritmo de récord (100 pts: R. Madrid 2011-12, Barça 2012-13)
L='''BAR 16 15 0 1 62 18;RMA 16 12 1 3 39 14;ATM 16 11 1 4 35 20;BET 15 9 3 3 27 22;SEV 16 7 5 4 28 23;ATH 15 6 5 4 25 16;RSO 16 7 1 8 26 34;VIL 15 6 3 6 24 20;ALA 15 5 5 5 22 21;RAC 15 6 2 7 24 35;OSA 15 5 4 6 16 24;DEP 15 4 6 5 19 23;RAY 15 5 3 7 18 28;ESP 15 4 5 6 16 16;VAL 15 4 4 7 13 21;CEL 15 2 7 6 13 18;GET 15 3 4 8 8 24;LEV 15 2 6 7 19 27;ELC 16 2 6 8 17 26;MAL 15 0 5 10 13 34'''
Lg={a:tuple(map(int,r)) for a,*r in (x.split() for x in L.split(';'))}
GF=sum(v[4] for v in Lg.values());GP=sum(v[0] for v in Lg.values());mu=GF/GP;print('goles por equipo-partido',round(mu,3),'partidos jugados',GP//2)
K=10 # regresión: 10 partidos de liga promedio
att={t:(v[4]+K*mu)/(v[0]+K)/mu for t,v in Lg.items()};de={t:(v[5]+K*mu)/(v[0]+K)/mu for t,v in Lg.items()}
print('Barça ataque',round(att['BAR'],2),'defensa',round(de['BAR'],2),'(crudo',round(62/16/mu,2),round(18/16/mu,2),')')
rivals=[t for t in Lg if t!='BAR'] # quedan 22: ~1 vez cada rival (19) + 3 extra; supuesto: rival promedio de la liga, mitad local
def sim(N=100000,ha=1.12):
    pts=np.zeros(N);rest=[r for r in rivals]+['RMA','ATM','MAL'] # 22 partidos: 19 rivales + 3 (supuesto)
    for j,r in enumerate(rest):
        home=(j%2==0);hf=ha if home else 1/ha
        lb=mu*att['BAR']*de[r]*hf;lr=mu*att[r]*de['BAR']/hf
        a=rng.poisson(lb,N);b=rng.poisson(lr,N);pts+=3*(a>b)+(a==b)
    return pts
P=45+sim();print('Barça puntos finales media',P.mean().round(1),'80%',np.percentile(P,[10,90]),'P(≥100)',(P>=100).mean().round(3),'P(≥90)',(P>=90).mean().round(3),'P(campeón por puntos > RMA ritmo 87)?')
lb=mu*att['BAR']*de['MAL']/1.12;lr=mu*att['MAL']*de['BAR']*1.12;M=np.outer(poisson.pmf(range(12),lb),poisson.pmf(range(12),lr))
print('Málaga–Barça: P(BAR)',np.tril(M,-1).sum().round(3),'E',np.trace(M).round(3),'MAL',np.triu(M,1).sum().round(3),'λ',round(lb,2),round(lr,2))
# ritmo necesario: 55 pts en 22 = 2.5 pts/partido; ritmo actual 2.81
print('necesita',100-45,'en 22 =',round(55/22,2),'ppp; ritmo actual',round(45/16,2))
# regresión a la media: goles por partido 3.88 vs esperado con regresión
print('goles/p crudo',round(62/16,2),'esperado resto',round(mu*att['BAR'],2))
# extra: partido por 3 o menos (normal aproximada; en NFL el 3 es frecuente → subestima)
for h,a in [('GB','BUF'),('CIN','KC')]:
    _,_,_,sc=nfl(h,a);print(a,'@',h,'P(|margen|≤3.5)',(abs(sc)<=3.5).mean().round(3))
from scipy.stats import norm as _n
print('KC defensa: p una cola z',round(_n.cdf(-1.86),3))
