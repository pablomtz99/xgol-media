"""NFL sem 12 dom 29 nov 15:05 CDMX (SoFi): Patriots (5-5) en Chargers (1-9). Sin los dos QB titulares: Maye (peroné, fuera) → Tommy DeVito; Herbert (conmoción) → DJ Uiagalelei,
primer inicio NFL (Boston Globe, Goal, CBS). Modelo NFL v0 (nfl_1128.py) + ajuste por QB: EPA por jugada de pase del suplente (encogido hacia el nivel de suplentes 2025, peso 300).
Ejecutar con SCR=<carpeta con pbp.csv.gz (2026) y pbp25.csv.gz>. Datos: nflverse."""
import pandas as pd,numpy as np,os
from scipy.stats import norm
D=os.environ.get('SCR','.')
cols=['game_id','week','posteam','defteam','play_type','epa','success','passer_player_name','qb_dropback','sack','interception']
p=pd.read_csv(f'{D}/pbp.csv.gz',low_memory=False,usecols=cols);p=p[p.play_type.isin(['pass','run'])&p.epa.notna()]
q=pd.read_csv(f'{D}/pbp25.csv.gz',low_memory=False,usecols=cols);q=q[q.play_type.isin(['pass','run'])&q.epa.notna()]
nets=lambda x:x.groupby('posteam').epa.mean()-x.groupby('defteam').epa.mean();n=nets(p)
m0=0.5*(n['LAC']-n['NE'])*61.6+1.5;print('v0 margen LAC',round(m0,1),'P(NE)',round(1-norm.cdf(m0/13.5),3))
qb=q[q.qb_dropback==1].groupby('passer_player_name').epa.agg(['count','mean']);bk=qb[(qb['count']>=20)&(qb['count']<=200)]
REP=np.average(bk['mean'],weights=bk['count']);print('nivel suplentes 2025 (20-200 jugadas de pase): n QB',len(bk),'EPA',round(REP,3))
both=pd.concat([p,q]);db=both[both.qb_dropback==1]
def shr(name,w=300):
    x=db[db.passer_player_name==name].epa;return len(x),x.mean(),(len(x)*(x.mean() if len(x) else 0)+w*REP)/(len(x)+w)
res={}
for t,st,bu in [('NE','D.Maye','T.DeVito'),('LAC','J.Herbert','D.Uiagalelei')]:
    tm=p[p.posteam==t];share=(tm.qb_dropback==1).mean();s=p[(p.posteam==t)&(p.qb_dropback==1)&(p.passer_player_name==st)].epa
    nb,mb,sb=shr(bu);drop=share*(s.mean()-sb);res[t]=drop
    print(t,'titular',st,len(s),round(s.mean(),3),'| suplente',bu,'jugadas 2025-26',nb,round(mb,3) if nb else None,'encogido',round(sb,3),'| pase',round(share,3),'cambio EPA/jugada',round(-drop,3))
m1=m0-0.5*res['LAC']*61.6+0.5*res['NE']*61.6;print('margen LAC con suplentes',round(m1,1),'P(NE)',round(1-norm.cdf(m1/13.5),3))
P=[];rng=np.random.default_rng(1129)
for i in range(1500):
    bp=p.sample(frac=1,replace=True,random_state=i);nn=nets(bp);mm=0.5*(nn['LAC']-nn['NE'])*61.6+1.5
    adj=0
    for t,st,bu,sg in [('NE','D.Maye','T.DeVito',1),('LAC','J.Herbert','D.Uiagalelei',-1)]:
        tm=bp[bp.posteam==t];share=(tm.qb_dropback==1).mean();s=tm[(tm.qb_dropback==1)&(tm.passer_player_name==st)].epa.mean()
        x=db[db.passer_player_name==bu].epa;xb=x.sample(frac=1,replace=True,random_state=i) if len(x) else x
        rep=REP+rng.normal(0,0.05);sb=(len(xb)*(xb.mean() if len(xb) else 0)+300*rep)/(len(xb)+300)
        adj+=sg*0.5*share*(s-sb)*61.6
    P.append(1-norm.cdf((mm+adj)/13.5))
print('80% P(NE)',np.percentile(P,[10,90]).round(3))
for t in ['NE','LAC']:
    a=p[p.posteam==t];b=p[p.defteam==t]
    print(t,'EPA of',round(a.epa.mean(),3),'pase',round(a[a.qb_dropback==1].epa.mean(),3),'carrera',round(a[a.play_type=='run'].epa.mean(),3),'éxito',round(a.success.mean(),3),'sacks/jugada pase',round(a[a.qb_dropback==1].sack.mean(),3),
          '| def',round(b.epa.mean(),3),'vs pase',round(b[b.qb_dropback==1].epa.mean(),3),'vs carrera',round(b[b.play_type=='run'].epa.mean(),3),'sacks',round(b[b.qb_dropback==1].sack.mean(),3))
h=p[(p.passer_player_name=='J.Herbert')&(p.qb_dropback==1)];print('Herbert sacks',int(h.sack.sum()),'INT',int(h.interception.sum()),'jugadas',len(h))
from scipy.stats import ttest_ind
bkp=q[(q.qb_dropback==1)&q.passer_player_name.isin(bk.index)].epa
for st in ['J.Herbert','D.Maye']:
    s=p[(p.passer_player_name==st)&(p.qb_dropback==1)].epa;t=ttest_ind(s,bkp,equal_var=False)
    print(st,'vs suplentes 2025: dif',round(s.mean()-bkp.mean(),3),'t',round(t.statistic,2),'p',f'{t.pvalue:.2g}','d',round((s.mean()-bkp.mean())/np.sqrt((s.var()+bkp.var())/2),3))
