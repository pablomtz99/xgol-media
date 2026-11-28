"""Cálculos 28 nov (NFL tras jue/vie de semana 12). Ejecutar con SCR=<carpeta con games.csv y pbp.csv.gz de nflverse>.
(a) Acumulado fuera de muestra Modelo NFL v0 sem 4-12; (b) DEN@PIT por jugada; (c) probabilidades domingo 29 (sem 12) con datos hasta hoy."""
import pandas as pd,numpy as np,os
from scipy.stats import norm
D=os.environ.get('SCR','.');rng=np.random.default_rng(1128)
p=pd.read_csv(f'{D}/pbp.csv.gz',low_memory=False,usecols=['game_id','week','posteam','defteam','play_type','epa','success','yards_gained','pass_oe','air_epa','qb_epa'])
p=p[p.play_type.isin(['pass','run'])&p.epa.notna()]
g=pd.read_csv(f'{D}/games.csv');G=g[(g.season==2026)&(g.game_type=='REG')]
nets=lambda q:q.groupby('posteam').epa.mean()-q.groupby('defteam').epa.mean()
marg=lambda h,a,n,neu=False:0.5*(n[h]-n[a])*61.6+(0 if neu else 1.5)
prob=lambda h,a,n,neu=False:norm.cdf(marg(h,a,n,neu)/13.5)
pr=[];o=[]
for w in range(4,13):
    n=nets(p[p.week<w])
    for r in G[(G.week==w)&G.result.notna()].itertuples():
        if r.result==0: continue
        pr.append(prob(r.home_team,r.away_team,n,r.location=='Neutral'));o.append(float(r.result>0))
pr=np.array(pr);o=np.array(o);fav=np.maximum(pr,1-pr);hit=((pr>.5)==(o==1));br=(pr-o)**2
z=((o-pr)*(1-2*pr)).sum()/np.sqrt((((1-2*pr)**2)*pr*(1-pr)).sum())
bb=[br[rng.integers(0,len(br),len(br))].mean() for _ in range(4000)]
print('OOS sem4-12 n',len(o),'aciertos',hit.sum(),'esperados',fav.sum().round(1),'Brier',br.mean().round(3),'80%',np.percentile(bb,[10,90]).round(3),'Spiegelhalter p',(2*norm.sf(abs(z))).round(2))
for lo,hi in [(.5,.6),(.6,.7),(.7,1)]:
    m=(fav>=lo)&(fav<hi);print(' banda',lo,hi,m.sum(),'dijimos',fav[m].mean().round(3),'pasó',hit[m].mean().round(3))
q=p[p.game_id=='2026_12_DEN_PIT']
for t in ['DEN','PIT']:
    a=q[q.posteam==t];print(t,'jugadas',len(a),'EPA/j',a.epa.mean().round(3),'éxito',a.success.mean().round(3),'yardas',a.yards_gained.sum())
n=nets(p)
print('\nDomingo 29 (sem 12), datos hasta hoy:')
rows=[]
for r in G[(G.week==12)&G.result.isna()].itertuples():
    m=marg(r.home_team,r.away_team,n,r.location=='Neutral');rows.append((r.away_team,r.home_team,r.gameday,r.gametime,round(m,1),round(norm.cdf(m/13.5),3)))
for x in rows:print(' ',x)
