"""Capturas esperadas de Minnesota sobre DeVito (jue 10 dic). Calibración fuera de muestra: logística de captura por dropback con (QB previo, defensa previa en la temporada), entrenada 2024–2025, probada 2026.
QB: tasa encogida con todos sus dropbacks 2023+ anteriores al partido (K=150); defensa: tasa de la temporada antes del partido (K=250). nflverse (CC-BY 4.0)."""
import os,numpy as np,pandas as pd
from scipy.stats import poisson
from scipy.optimize import minimize
S=os.environ['SCR'];c=['season','week','season_type','game_id','posteam','defteam','passer_player_name','passer_player_id','qb_dropback','sack']
A=pd.concat([pd.read_csv(f'{S}/{f}',usecols=c,low_memory=False) for f in ['pbp2023.csv.gz','pbp2024.csv.gz','pbp2025.csv.gz','pbp26.csv.gz']])
A=A[(A.season_type=='REG')&(A.qb_dropback==1)&A.passer_player_id.notna()];L=A.sack.mean();A['t']=A.season*100+A.week
q=A.groupby(['passer_player_id','passer_player_name','game_id','defteam','season','week','t']).sack.agg(['sum','size']).reset_index().sort_values('t')
Kq,Kd=150,250;gq=q.groupby('passer_player_id')
q['qr']=(gq['sum'].cumsum()-q['sum']+Kq*L)/(gq['size'].cumsum()-q['size']+Kq);q['qn']=gq['size'].cumsum()-q['size']
d=q.groupby(['defteam','season','week'])[['sum','size']].sum().reset_index().sort_values(['season','week']);gd=d.groupby(['defteam','season'])
d['dr']=(gd['sum'].cumsum()-d['sum']+Kd*L)/(gd['size'].cumsum()-d['size']+Kd);q=q.merge(d[['defteam','season','week','dr']],on=['defteam','season','week'])
lo=lambda p:np.log(p/(1-p));U=q[(q['size']>=15)&(q.week>=5)&(q.season>=2024)]
def des(u):return np.c_[np.ones(len(u)),lo(u.qr)-lo(L),lo(u.dr)-lo(L)]
def ll(b,u):
    p=1/(1+np.exp(-(des(u)@b)));return -(u['sum']*np.log(p)+(u['size']-u['sum'])*np.log(1-p)).sum()
tr,te=U[U.season<2026],U[U.season==2026];b=minimize(ll,[lo(L),.5,.5],args=(tr,)).x;print('coef',b.round(3),'(log5 = 1,1)','n',len(tr),len(te))
mu=te['size']/(1+np.exp(-des(te)@b));mae=lambda m:np.abs(te['sum']-m).mean();dev=lambda m:-poisson.logpmf(te['sum'],m).mean()
print('2026 fuera de muestra: log-pérdida modelo',dev(mu).round(4),'promedio de liga',dev(te['size']*L).round(4),'r',np.corrcoef(mu/te['size'],te['sum']/te['size'])[0,1].round(3),'esperadas',mu.sum().round(0),'reales',te['sum'].sum())
D=(poisson.logpmf(te['sum'],mu)-poisson.logpmf(te['sum'],te['size']*L));D=np.array(D);rng=np.random.default_rng(1210);print('P(mejora)',np.mean([D[rng.integers(0,len(D),len(D))].mean()>0 for _ in range(5000)]).round(3))
top=np.argsort(-(mu/te['size']).values)[:30];print('top 30 predichos: esperadas',mu.values[top].sum().round(0),'reales',te['sum'].values[top].sum())
f=b+0;x=A[A.passer_player_name=='T.DeVito'].sack;y=A[(A.defteam=='MIN')&(A.season==2026)].sack
qr=(x.sum()+Kq*L)/(len(x)+Kq);dr=(y.sum()+Kd*L)/(len(y)+Kd)
B=[]
for _ in range(200):
    s=tr.iloc[rng.integers(0,len(tr),len(tr))];B.append(minimize(ll,b,args=(s,)).x)
B=np.array(B);z=np.array([1,lo(qr)-lo(L),lo(dr)-lo(L)]);p=1/(1+np.exp(-z@b));print('DeVito encogido',round(qr,3),'MIN encogida',round(dr,3),'→ prob captura',round(p,3),'liga',round(L,3))
P=1/(1+np.exp(-(B@z)));P=np.repeat(P,1000);n=rng.poisson(35,len(P));k=rng.binomial(n,P);print('capturas',k.mean().round(2),'80%',np.percentile(k,[10,90]),'P(≥4)',(k>=4).mean().round(3),'P(≥3)',(k>=3).mean().round(3));n2=rng.binomial(n,L);print('equipo promedio P(≥4)',(n2>=4).mean().round(3),'media',n2.mean().round(2))
print('MIN rango capturas/dropback 2026:',A[A.season==2026].groupby('defteam').sack.mean().sort_values(ascending=False).head(3).round(3).to_dict(),'DeVito',int(x.sum()),'de',len(x))
