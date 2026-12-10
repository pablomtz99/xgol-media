"""NBA jue 10 dic 18:00 CDMX (7:00 pm ET), Pistons (14-8, +5.0) en 76ers (18-6, +1.6), Filadelfia. Récords y diferencial de los 30: CBS Sports (copia 10 dic 03:10 UTC); DET y PHI confirmados en Hoops Nightly.
Sin xgol-data → Modelo NBA v1 simplificado (como nba_mem_det_1202.py): calidad=(n·dif+16·0.9·(V25−41)/2.7)/(n+16); local +2; σ 14.7. V25: nba_srs_1119.py / repo (DET 60; PHI abajo).
Bajas (Hoops Nightly, Sixers Wire/Yahoo): DET Cunningham (rodilla), Duren, Reed, Green, Prince fuera. PHI Jaylen Brown fuera (isquiotibial; Bettors Insider dice que entrenó completo el miércoles → en duda), Wade fuera. Embiid, Maxey, LeBron, proyectados titulares.
DET sin Cunningham 4-2 (Bettors Insider). Ninguno jugó el 9 dic (4 y 5 días de descanso). Serie 1-1: DET 106-93, PHI 112-106.
Prueba: récord vs diferencial en los 30 equipos (regresión propia), binomial y MC máximo de 30."""
import numpy as np,re
from scipy.stats import norm,binom,pearsonr
S='''PHI 18-6 1.6;BOS 16-8 8.6;MIA 14-8 0.1;DET 14-8 5.0;ATL 14-9 2.6;ORL 11-10 -1.5;NYK 12-11 3.0;CLE 10-13 -0.7;TOR 9-13 1.1;IND 9-14 -1.4;CHI 8-14 -6.5;WAS 8-15 -6.2;BKN 7-15 -6.0;CHA 5-16 -8.0;MIL 5-19 -9.5;SAS 20-5 10.6;HOU 18-5 9.3;LAL 18-5 5.6;MIN 18-6 9.3;POR 15-8 5.5;MEM 16-9 6.3;DEN 12-9 -0.4;DAL 12-10 -0.7;GSW 12-10 -0.8;OKC 11-12 1.7;PHX 10-12 -1.8;NOP 7-17 -6.4;UTA 6-18 -5.3;LAC 5-17 -5.6;SAC 2-20 -13.0'''
T={a:(int(b.split('-')[0]),int(b.split('-')[1]),float(c)) for a,b,c in (x.split() for x in S.split(';'))};assert len(T)==30
w=np.array([v[0] for v in T.values()]);n=np.array([v[0]+v[1] for v in T.values()]);d=np.array([v[2] for v in T.values()]);nm=list(T)
print('V',w.sum(),'D',(n-w).sum(),'suma dif·n',round((d*n).sum(),1))
pc=w/n;b=np.polyfit(d,pc,1);print('regresión pct = ',b.round(4),'r',round(pearsonr(d,pc)[0],3))
P=np.clip(.5+.0325*d,.02,.98);ex=P*n;z=(w-ex)/np.sqrt(n*P*(1-P));o=np.argsort(-(w-ex))
for k in list(o[:5])+list(o[-4:]):print(nm[k],f'{w[k]}-{n[k]-w[k]}',d[k],'esperadas',round(ex[k],1),'extra',round(w[k]-ex[k],1),'P(≥)',round(binom.sf(w[k]-1,n[k],P[k]),4))
i=nm.index('PHI');j=nm.index('DET');print('rank dif PHI',int((d>d[i]).sum()+1),'DET',int((d>d[j]).sum()+1),'rank récord PHI',int((pc>pc[i]).sum()+1))
rng=np.random.default_rng(1210);W=rng.binomial(n,P,(200000,30));mx=((W-ex)/np.sqrt(n*P*(1-P))).max(1);print('z PHI',z[i].round(2),'P(algún equipo de 30 ≥ z PHI)',(mx>=z[i]-1e-9).mean().round(3))
H,SIG,K=2.0,14.7,16
import sys
V={'PHI':int(sys.argv[1]),'DET':60}
q={t:((T[t][0]+T[t][1])*T[t][2]+K*.9*(V[t]-41)/2.7)/(T[t][0]+T[t][1]+K) for t in V};print('calidad',{k:round(v,2) for k,v in q.items()})
m=q['PHI']-q['DET']+H
for lab,a in [('plantel completo',0),('DET sin Cunningham/Duren −5',5),('DET −5 y PHI sin Brown −2',3),('DET −7, PHI −2',5),('DET −3, PHI −3',0)]:print(lab,'margen PHI',round(m+a,1),'P(PHI)',round(norm.cdf((m+a)/SIG),3))
adj=rng.uniform(1,5,200000);s=lambda t:SIG/np.sqrt(n[nm.index(t)]+K)
Q=m+adj+rng.normal(0,np.hypot(s('PHI'),s('DET')),200000);print('base (ajuste neto +3, 1–5): 80%',np.percentile(norm.cdf(Q/SIG),[10,90]).round(3),'sólo récord PHI (.0325 inversa)')
# si juzgamos por récord: margen implícito
f=lambda t:(T[t][0]/(T[t][0]+T[t][1])-.5)/.0325;mr=f('PHI')-f('DET')+H;print('margen implícito por récord',round(mr,1),'P',round(norm.cdf(mr/SIG),3),'| por puntos',round(T['PHI'][2]-T['DET'][2]+H,1),round(norm.cdf((T['PHI'][2]-T['DET'][2]+H)/SIG),3))
for t in V:
    pr=norm.cdf(q[t]/SIG);nn=sum(T[t][:2]);sm=T[t][0]+rng.binomial(82-nn,np.clip(rng.normal(pr,.06,200000),0,1));print(t,'proy 82',round(sm.mean(),1),np.percentile(sm,[10,90]))
