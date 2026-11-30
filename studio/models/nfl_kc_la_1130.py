"""NFL sem 13, jue 3 dic 19:15 CDMX (SoFi): Chiefs (8-3) en Rams (7-4). Modelo NFL v0 (PLAYBOOK) con pbp 2026 hasta el domingo 29 (sem 12 sin el MNF).
Contexto (ESPN 30 nov): KC empatado arriba del AFC Oeste con DEN (8-2); Rams 5 victorias seguidas, 2.º del NFC Oeste tras SF (10-1).
Prueba: ¿las rachas de 5+ victorias predicen el siguiente partido más allá del nivel? (games.csv 2010-2025, regresión logística con prob. del mercado
sin margen como control NO se usa para no mostrar líneas; usamos el diferencial de puntos previo de ambos equipos.) Ejecutar con SCR=<carpeta con games.csv y pbp.csv.gz>."""
import pandas as pd,numpy as np,os
from scipy.stats import norm
def logit(y,X):
    b=np.zeros(X.shape[1])
    for _ in range(50):
        pr=1/(1+np.exp(-X@b));W=pr*(1-pr);H=X.T@(X*W[:,None]);b=b+np.linalg.solve(H,X.T@(y-pr))
    se=np.sqrt(np.diag(np.linalg.inv(H)));return b,se,2*norm.sf(abs(b/se))
D=os.environ.get('SCR','.')
p=pd.read_csv(f'{D}/pbp.csv.gz',low_memory=False,usecols=['game_id','week','posteam','defteam','play_type','epa','success','qb_dropback','sack','yards_gained'])
p=p[p.play_type.isin(['pass','run'])&p.epa.notna()]
nets=lambda q:q.groupby('posteam').epa.mean()-q.groupby('defteam').epa.mean();n=nets(p)
m0=0.5*(n['LA']-n['KC'])*61.6+1.5;print('v0 margen LA',round(m0,2),'P(LA)',round(norm.cdf(m0/13.5),3))
P=[]
for i in range(1500):
    bp=p.sample(frac=1,replace=True,random_state=i);nn=nets(bp);P.append(norm.cdf((0.5*(nn['LA']-nn['KC'])*61.6+1.5)/13.5))
print('80% P(LA)',np.percentile(P,[10,90]).round(3))
rk=lambda s,asc=False:s.rank(ascending=asc).astype(int)
off=p.groupby('posteam').epa.mean();de=p.groupby('defteam').epa.mean()
ofp=p[p.qb_dropback==1].groupby('posteam').epa.mean();ofr=p[p.play_type=='run'].groupby('posteam').epa.mean()
dep=p[p.qb_dropback==1].groupby('defteam').epa.mean();der=p[p.play_type=='run'].groupby('defteam').epa.mean()
suc=p.groupby('posteam').success.mean();sk=p[p.qb_dropback==1].groupby('defteam').sack.mean()
for t in ['KC','LA']:
    print(t,'of',round(off[t],3),f'({rk(off)[t]})','pase',round(ofp[t],3),f'({rk(ofp)[t]})','carrera',round(ofr[t],3),f'({rk(ofr)[t]})','éxito',round(suc[t],3),f'({rk(suc)[t]})',
          '| def',round(de[t],3),f'({rk(de,True)[t]})','vs pase',round(dep[t],3),f'({rk(dep,True)[t]})','vs carrera',round(der[t],3),f'({rk(der,True)[t]})','capturas/pase',round(sk[t],3),f'({rk(sk)[t]})','| neta',round(n[t],3),f'({rk(n)[t]})')
# últimas 5 semanas de cada uno
for t in ['KC','LA']:
    q=p[p.week>=8];print(t,'neta sem 8-12',round(q[q.posteam==t].epa.mean()-q[q.defteam==t].epa.mean(),3))
g=pd.read_csv(f'{D}/games.csv');s=g[(g.season==2026)&(g.game_type=='REG')&g.result.notna()]
for t in ['KC','LA']:
    x=s[(s.home_team==t)|(s.away_team==t)].sort_values('gameday');m=np.where(x.home_team==t,x.result,-x.result)
    print(t,'márgenes',m.tolist(),'dif/partido',round(m.mean(),1))
# Rachas: equipos con ≥5 victorias seguidas al llegar a un partido (sem ≥6), 2010-2025
G=g[(g.game_type=='REG')&g.result.notna()&(g.season.between(2010,2025))].sort_values(['season','gameday','gametime'])
rows=[]
for se,GS in G.groupby('season'):
    hist={}
    for r in GS.itertuples():
        feats={}
        for t,sg in [(r.home_team,1),(r.away_team,-1)]:
            h=hist.get(t,[]);st=0
            for v in reversed(h):
                if v>0: st+=1
                else: break
            feats[t]=(st,np.mean(h) if h else 0,len(h))
        (sh,mh,nh),(sa,ma,na)=feats[r.home_team],feats[r.away_team]
        if nh>=5 and na>=5: rows.append((sh,sa,mh,ma,float(r.result>0) if r.result!=0 else 0.5))
        hist.setdefault(r.home_team,[]).append(r.result);hist.setdefault(r.away_team,[]).append(-r.result)
R=pd.DataFrame(rows,columns=['sh','sa','mh','ma','y']);R=R[R.y!=0.5]
R['dm']=R.mh-R.ma;R['streak']=(R.sh>=5).astype(int)-(R.sa>=5).astype(int)
X=np.c_[np.ones(len(R)),R.dm,R.streak];b,se,pv=logit(R.y.values,X)
print('n',len(R),'partidos con racha ≥5 de un lado',int((R.streak!=0).sum()))
print('coef const/dm/racha',b.round(4),'p racha',round(pv[2],3),'p dm',f'{pv[1]:.2g}')
print('efecto racha en partido parejo: +',round(1/(1+np.exp(-(b[0]+b[2])))-1/(1+np.exp(-b[0])),3),'IC95 coef',(b[2]-1.96*se[2]).round(3),(b[2]+1.96*se[2]).round(3))
S=R[R.streak!=0];yy=np.where(S.streak==1,S.y,1-S.y);print('equipos en racha ganaron',yy.mean().round(3),'n',len(S))
