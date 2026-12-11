"""NFL dom 13 dic 15:25 CDMX, Rams (7-5) en 49ers (11-1), Santa Clara. nflverse pbp 2026 hasta sem 14 y games.csv (CC-BY 4.0).
Modelo NFL v0: margen = 0.5×(EPA neta/jugada local − visitante)×61.6 + 1.5; P = Φ(margen/13.5). Ajuste por rival: ridge sobre EPA por partido.
Pruebas: récord vs puntos (pitagórica + binomial), partidos cerrados, Monte Carlo con incertidumbre de EPA (bootstrap por partido). OOS: v0 semanas 5–14 2026."""
import os,numpy as np,pandas as pd,numpy.linalg as la
from scipy.stats import norm,binom,binomtest
S=os.environ['SCR'];g=pd.read_csv(f'{S}/games.csv')
p=pd.read_csv(f'{S}/pbp26.csv.gz',usecols=['season_type','week','game_id','posteam','defteam','play_type','epa','pass','rush','success','sack','qb_hit','interception','fumble_lost'],low_memory=False)
p=p[(p.season_type=='REG')&p.epa.notna()&p.play_type.isin(['pass','run'])]
off=p.groupby('posteam').epa.mean();de=p.groupby('defteam').epa.mean();net=off-de
rk=lambda s,t,a=False:int(s.rank(ascending=a)[t])
ps,ru=p[p['pass']==1],p[p.rush==1]
M={'EPA ataque':off,'EPA defensa':de,'pase ataque':ps.groupby('posteam').epa.mean(),'pase defensa':ps.groupby('defteam').epa.mean(),'carrera ataque':ru.groupby('posteam').epa.mean(),'carrera defensa':ru.groupby('defteam').epa.mean(),
   'éxito ataque':p.groupby('posteam').success.mean(),'éxito defensa':p.groupby('defteam').success.mean(),'presión generada':ps.assign(x=((ps.sack==1)|(ps.qb_hit==1))).groupby('defteam').x.mean(),'presión permitida':ps.assign(x=((ps.sack==1)|(ps.qb_hit==1))).groupby('posteam').x.mean()}
for k,v in M.items():
    asc=('defensa' in k) or ('permitida' in k);print(f'{k:18s} LA {v["LA"]:.3f} ({rk(v,"LA",asc)}) SF {v["SF"]:.3f} ({rk(v,"SF",asc)})')
gm=p.groupby(['game_id','posteam','defteam']).epa.mean().reset_index();T=sorted(p.posteam.unique());ix={t:i for i,t in enumerate(T)}
X=np.zeros((len(gm),65));X[:,0]=1;X[np.arange(len(gm)),1+gm.posteam.map(ix)]=1;X[np.arange(len(gm)),33+gm.defteam.map(ix)]=1
P_=np.eye(65)*4;P_[0,0]=0;b=la.solve(X.T@X+P_,X.T@gm.epa.values);adj=pd.Series(b[1:33]-b[33:],index=T)
print('neta cruda LA',round(net['LA'],3),rk(net,'LA'),'SF',round(net['SF'],3),rk(net,'SF'),'| ajustada por rival LA',round(adj['LA'],3),rk(adj,'LA'),'SF',round(adj['SF'],3),rk(adj,'SF'))
m=0.5*(net['SF']-net['LA'])*61.6+1.5;ma=0.5*(adj['SF']-adj['LA'])*61.6+1.5;print('v0 margen SF',round(m,1),'P(SF)',round(norm.cdf(m/13.5),3),'| ajustado',round(ma,1),round(norm.cdf(ma/13.5),3))
# bootstrap por partido para intervalo
rng=np.random.default_rng(1211);gids=p.game_id.unique();pp=[]
G=p.groupby('game_id')
byg={k:v for k,v in G}
for _ in range(400):
    s=pd.concat([byg[x] for x in rng.choice(gids,len(gids))]);n_=s.groupby('posteam').epa.mean()-s.groupby('defteam').epa.mean();pp.append(norm.cdf((0.5*(n_['SF']-n_['LA'])*61.6+1.5)/13.5))
print('80% P(SF)',np.percentile(pp,[10,90]).round(3))
s=g[(g.season==2026)&(g.game_type=='REG')&g.result.notna()]
for t in ['SF','LA']:
    h,a=s[s.home_team==t],s[s.away_team==t];mm=pd.concat([h.result,-a.result]);pf=h.home_score.sum()+a.away_score.sum();pa=h.away_score.sum()+a.home_score.sum();pe=pf**2.37/(pf**2.37+pa**2.37)
    print(t,(mm>0).sum(),(mm<0).sum(),'PF',pf,'PA',pa,'dif/p',round(mm.mean(),2),'pitag V',round(pe*len(mm),1),'P(≥V)',round(binom.sf((mm>0).sum()-1,len(mm),pe),3),'cerrados ≤8 G-P',((mm.abs()<=8)&(mm>0)).sum(),((mm.abs()<=8)&(mm<0)).sum())
# cerrados: históricamente ~50/50 → prueba binomial SF
h,a=s[s.home_team=='SF'],s[s.away_team=='SF'];mm=pd.concat([h.result,-a.result]);c=mm[mm.abs()<=8];print('SF cerrados',(c>0).sum(),'de',len(c),'p (vs 50%)',round(binomtest((c>0).sum(),len(c),.5,alternative='greater').pvalue,3))
# historia: equipos 11-1 o mejor tras 12 juegos 2010–2025, récord restante vs pitagórica
H=g[(g.game_type=='REG')&g.result.notna()&(g.season.between(2010,2025))]
L=pd.concat([H[['season','week','home_team','result','home_score','away_score']].rename(columns={'home_team':'t','home_score':'f','away_score':'c'}),H.assign(result=-H.result)[['season','week','away_team','result','away_score','home_score']].rename(columns={'away_team':'t','away_score':'f','home_score':'c'})]).sort_values(['season','t','week'])
L['n']=L.groupby(['season','t']).cumcount()+1;out=[]
for (se,t),d in L.groupby(['season','t']):
    f=d[d.n<=12]
    if len(f)<12 or (f.result>0).sum()<10: continue
    r=d[d.n>12];pe=f.f.sum()**2.37/(f.f.sum()**2.37+f.c.sum()**2.37);out.append(((f.result>0).mean(),pe,(r.result>0).mean(),len(r)))
o=np.array(out);print('equipos ≥10-2 tras 12 (2010–25) n',len(o),'% 12 jgs',o[:,0].mean().round(3),'pitag',o[:,1].mean().round(3),'resto',np.average(o[:,2],weights=o[:,3]).round(3))
# OOS v0 2026 semanas 5-14
res=[]
for w in range(5,15):
    tr=p[p.week<w];n_=tr.groupby('posteam').epa.mean()-tr.groupby('defteam').epa.mean()
    for _,r in s[s.week==w].iterrows():
        q=norm.cdf((0.5*(n_[r.home_team]-n_[r.away_team])*61.6+1.5)/13.5);
        if r.result!=0: res.append((q,int(r.result>0)))
res=np.array(res);print('OOS sem 5–14 n',len(res),'aciertos',((res[:,0]>.5)==res[:,1]).mean().round(3),'Brier',((res[:,0]-res[:,1])**2).mean().round(3),'ref 50%',.25)
