"""NFL MNF sem 12, lun 30 nov 19:15 CDMX: Panthers (5-5) en Buccaneers (3-7). TB +14 de diferencial y 1-6 en partidos por ≤8; CAR −15 y 3-3.
Regresión a la media al revés (nflverse games.csv 2010-2025): equipos con ≥2 victorias DEBAJO de Pitágoras tras 10 juegos. Modelo NFL v0 (nfl_1128.py): TB 54.0%.
Contexto: Mayfield (pie/pulgar) y Bryce Young (pie) con práctica completa (Heavy, ClutchPoints vía Yahoo); CAR lidera la NFC Sur por 2 (Buccaneers.com).
Ejecutar con SCR=<carpeta con games.csv y pbp.csv.gz>. Datos: nflverse."""
import pandas as pd,numpy as np,os
from scipy.stats import norm, ttest_1samp, binom
D=os.environ.get('SCR','.');g=pd.read_csv(f'{D}/games.csv');g=g[g.game_type=='REG'];rng=np.random.default_rng(1130)
rows=[]
for se in range(2010,2026):
    G=g[(g.season==se)&g.result.notna()].sort_values(['gameday','gametime'])
    for t in pd.unique(G[['home_team','away_team']].values.ravel()):
        x=G[(G.home_team==t)|(G.away_team==t)]
        m=np.where(x.home_team==t,x.result,-x.result);pf=np.where(x.home_team==t,x.home_score,x.away_score);pa=np.where(x.home_team==t,x.away_score,x.home_score)
        if len(m)<14:continue
        f=slice(0,10);w=(m[f]>0).sum()+0.5*(m[f]==0).sum();pe=pf[f].sum()**2.37/(pf[f].sum()**2.37+pa[f].sum()**2.37)
        cl=m[f][abs(m[f])<=8];rest=m[10:]
        rows.append((se,t,w,10*pe,w-10*pe,((rest>0).sum()+0.5*(rest==0).sum())/len(rest),(cl>0).mean() if len(cl) else np.nan,len(cl)))
R=pd.DataFrame(rows,columns=['se','t','w10','pyt10','luck','rest','close','ncl'])
U=R[R.luck<=-2]
print('n equipos ≥2 debajo de Pitágoras tras 10:',len(U),'gan% antes',(U.w10/10).mean().round(3),'después',U.rest.mean().round(3),'pitag% antes',(U.pyt10/10).mean().round(3))
t=ttest_1samp(U.rest-(U.w10/10),0);print(' subida antes→después',(U.rest-U.w10/10).mean().round(3),'t',round(t.statistic,2),'p',f'{t.pvalue:.2g}')
t2=ttest_1samp(U.rest-(U.pyt10/10),0);print(' después vs Pitágoras: dif',(U.rest-U.pyt10/10).mean().round(3),'p',round(t2.pvalue,3))
# partidos cerrados: ¿persisten? correlación % en cerrados primeros 10 vs gan% después
C=R[R.ncl>=4];print('corr % cerrados (≥4) vs gan% después',np.corrcoef(C.close,C.rest)[0,1].round(3),'n',len(C),'| corr pitag vs después',np.corrcoef(R.pyt10,R.rest)[0,1].round(3))
# TB actual
s=g[(g.season==2026)&g.result.notna()]
def rec(t):
    x=s[(s.home_team==t)|(s.away_team==t)];m=np.where(x.home_team==t,x.result,-x.result)
    pf=np.where(x.home_team==t,x.home_score,x.away_score).sum();pa=np.where(x.home_team==t,x.away_score,x.home_score).sum();pe=pf**2.37/(pf**2.37+pa**2.37)
    return m,pf,pa,pe
for t in ['TB','CAR']:
    m,pf,pa,pe=rec(t);cl=m[abs(m)<=8];print(t,'márgenes',m.tolist(),'PF',pf,'PA',pa,'pitag',round(10*pe,1),'P(≤ récord | pitag)',round(binom.cdf((m>0).sum(),len(m),pe),3) if t=='TB' else round(binom.sf((m>0).sum()-1,len(m),pe),3),'cerrados',f'{(cl>0).sum()}-{(cl<0).sum()}')
print('P(1-6 o peor en 7 cerrados | 50%)',round(binom.cdf(1,7,.5),3))
# modelo v0 + matchup
p=pd.read_csv(f'{D}/pbp.csv.gz',low_memory=False,usecols=['posteam','defteam','play_type','epa','success','qb_dropback','yards_gained'])
p=p[p.play_type.isin(['pass','run'])&p.epa.notna()]
n=p.groupby('posteam').epa.mean()-p.groupby('defteam').epa.mean();m0=0.5*(n['TB']-n['CAR'])*61.6+1.5;print('v0 margen TB',round(m0,1),'P(TB)',round(norm.cdf(m0/13.5),3))
P=[]
for i in range(1500):
    bp=p.sample(frac=1,replace=True,random_state=i);nn=bp.groupby('posteam').epa.mean()-bp.groupby('defteam').epa.mean();P.append(norm.cdf((0.5*(nn['TB']-nn['CAR'])*61.6+1.5)/13.5))
print('80% P(TB)',np.percentile(P,[10,90]).round(3))
rk=lambda ser,asc=False:ser.rank(ascending=asc).astype(int)
off=p.groupby('posteam').epa.mean();de=p.groupby('defteam').epa.mean()
ofp=p[p.qb_dropback==1].groupby('posteam').epa.mean();ofr=p[p.play_type=='run'].groupby('posteam').epa.mean()
dep=p[p.qb_dropback==1].groupby('defteam').epa.mean();der=p[p.play_type=='run'].groupby('defteam').epa.mean();suc=p.groupby('posteam').success.mean()
for t in ['TB','CAR']:
    print(t,'of',round(off[t],3),f'({rk(off)[t]}°)','pase',round(ofp[t],3),f'({rk(ofp)[t]}°)','carrera',round(ofr[t],3),f'({rk(ofr)[t]}°)','éxito',round(suc[t],3),
          '| def',round(de[t],3),f'({rk(de,True)[t]}°)','vs pase',round(dep[t],3),f'({rk(dep,True)[t]}°)','vs carrera',round(der[t],3),f'({rk(der,True)[t]}°)','neta',round(n[t],3),f'({rk(n)[t]}°)')
# sensibilidad del umbral (muestra pequeña con ≥2)
for th in [-1.5,-1.0]:
    V=R[R.luck<=th];tt=ttest_1samp(V.rest-V.w10/10,0);print('umbral',th,'n',len(V),'antes',(V.w10/10).mean().round(3),'después',V.rest.mean().round(3),'pitag',(V.pyt10/10).mean().round(3),'p',f'{tt.pvalue:.2g}')
# CAR: récord = Pitágoras (5 vs 4.7) → sin señal
