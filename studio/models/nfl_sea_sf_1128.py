"""NFL sem 12 dom 29 nov 15:25 CDMX: Seahawks (6-4) en 49ers (9-1). Purdy FUERA (tobillo); Mac Jones titular (49ers Webzone vía Yardbarker; CBS). Darnold vuelve por SEA.
SEA fuera: Lucas, Q. Nelson, J. Reed (Seahawks Wire vía Yahoo). Modelo NFL v0 (nfl_1128.py) + ajuste por QB: EPA por jugada de pase de Jones (2025 con SF) en lugar de la de Purdy 2026.
Ejecutar con SCR=<carpeta con pbp.csv.gz (2026) y pbp25.csv.gz>. Datos: nflverse."""
import pandas as pd,numpy as np,os
from scipy.stats import norm, ttest_ind
D=os.environ.get('SCR','.');rng=np.random.default_rng(1129)
cols=['game_id','week','posteam','defteam','play_type','epa','success','passer_player_name','qb_dropback','rusher_player_name']
p=pd.read_csv(f'{D}/pbp.csv.gz',low_memory=False,usecols=cols);p=p[p.play_type.isin(['pass','run'])&p.epa.notna()]
q=pd.read_csv(f'{D}/pbp25.csv.gz',low_memory=False,usecols=cols);q=q[q.play_type.isin(['pass','run'])&q.epa.notna()]
nets=lambda x:x.groupby('posteam').epa.mean()-x.groupby('defteam').epa.mean();n=nets(p)
off=p.groupby('posteam').epa.mean();de=p.groupby('defteam').epa.mean()
m0=0.5*(n['SF']-n['SEA'])*61.6+1.5;print('v0 margen SF',round(m0,1),'P(SF)',round(norm.cdf(m0/13.5),3))
sf=p[p.posteam=='SF'];db=sf[sf.qb_dropback==1];share=len(db)/len(sf)
pur26=db[db.passer_player_name=='B.Purdy'].epa;s25=q[(q.posteam=='SF')&(q.qb_dropback==1)]
jon25=s25[s25.passer_player_name=='M.Jones'].epa;pur25=s25[s25.passer_player_name=='B.Purdy'].epa
print('SF jugadas',len(sf),'pase',round(share,3),'| Purdy26',len(pur26),round(pur26.mean(),3),'| Purdy25',len(pur25),round(pur25.mean(),3),'| Jones25',len(jon25),round(jon25.mean(),3))
t=ttest_ind(pur25,jon25,equal_var=False);print('2025 Purdy vs Jones (mismo sistema): t',round(t.statistic,2),'p',round(t.pvalue,3),'d',round((pur25.mean()-jon25.mean())/np.sqrt((pur25.var()+jon25.var())/2),3))
t2=ttest_ind(pur26,pur25,equal_var=False);print('Purdy 2026 vs 2025: t',round(t2.statistic,2),'p',round(t2.pvalue,4))
# ajuste: ofensiva SF con Jones = SF ofensiva actual − share×(Purdy26 − Jones25)
drop=share*(pur26.mean()-jon25.mean());m1=m0-0.5*drop*61.6
print('caída EPA ofensiva/jugada',round(drop,3),'→ margen',round(m1,1),'P(SF)',round(norm.cdf(m1/13.5),3))
# alternativa: Jones encogido hacia promedio liga de QB suplentes (supuesto 0.0) con peso 300 jugadas
jsh=(len(jon25)*jon25.mean()+300*0.0)/(len(jon25)+300);m2=m0-0.5*share*(pur26.mean()-jsh)*61.6;print('Jones encogido',round(jsh,3),'P(SF)',round(norm.cdf(m2/13.5),3))
# incertidumbre bootstrap de todo (jugadas)
P=[]
for i in range(1500):
    bp=p.sample(frac=1,replace=True,random_state=i);nn=nets(bp);mm=0.5*(nn['SF']-nn['SEA'])*61.6+1.5
    j=jon25.sample(frac=1,replace=True,random_state=i).mean();pu=bp[(bp.posteam=='SF')&(bp.passer_player_name=='B.Purdy')&(bp.qb_dropback==1)].epa.mean()
    P.append(norm.cdf((mm-0.5*share*(pu-j)*61.6)/13.5))
print('80% P(SF) con Jones',np.percentile(P,[10,90]).round(3))
for t_ in ['SF','SEA']:
    a=p[p.posteam==t_];b=p[p.defteam==t_]
    print(t_,'EPA of',round(a.epa.mean(),3),'pase',round(a[a.qb_dropback==1].epa.mean(),3),'carrera',round(a[a.play_type=='run'].epa.mean(),3),'éxito',round(a.success.mean(),3),
          '| EPA def',round(b.epa.mean(),3),'vs pase',round(b[b.qb_dropback==1].epa.mean(),3),'vs carrera',round(b[b.play_type=='run'].epa.mean(),3))
dar=p[(p.posteam=='SEA')&(p.passer_player_name=='S.Darnold')&(p.qb_dropback==1)].epa;print('Darnold26',len(dar),round(dar.mean(),3))
g=pd.read_csv(f'{D}/games.csv');s=g[(g.season==2026)&(g.game_type=='REG')&g.result.notna()]
for t_ in ['SF','SEA']:
    r=[(x.result if x.home_team==t_ else -x.result) for x in s.itertuples() if t_ in (x.home_team,x.away_team)];r=np.array(r)
    print(t_,'dif',r.sum(),'por ≤8 pts',f'{(r>0)[abs(r)<=8].sum()}-{(r<0)[abs(r)<=8].sum()}')
    pf=sum(max(0,0) for _ in r)
w=s[((s.home_team=='SF')&(s.away_team=='SEA'))|((s.home_team=='SEA')&(s.away_team=='SF'))];print(w[['week','away_team','home_team','away_score','home_score']])
