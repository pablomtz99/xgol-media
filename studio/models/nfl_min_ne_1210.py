"""NFL jue 10 dic 19:15 CDMX, Vikings (9-3) en Patriots (7-5), Gillette. Modelo NFL v0 (EPA neta ×0.5 ×61.6 + 1.5 local; σ 13.5). nflverse pbp 2023–2026 (2026 hasta sem 13) y games.csv.
Maye fuera (peroné; NFL.com), DeVito titular. Ajuste por QB: EPA por dropback de DeVito encogida (K=200) hacia nivel de suplente vs Maye, × dropbacks.
Pruebas: MIN def vs liga (t de Welch por jugada), DeVito vs Maye, récord vs puntos, jueves: ventaja del local 2010–2025."""
import os,numpy as np,pandas as pd
from scipy.stats import norm,ttest_ind,binom,binomtest
S=os.environ['SCR'];g=pd.read_csv(f'{S}/g2.csv')
c=['season','week','season_type','game_id','posteam','defteam','play_type','epa','success','pass','rush','sack','interception','fumble_lost','passer_player_name','qb_dropback','yards_gained','qb_hit','pass_touchdown']
A=pd.concat([pd.read_csv(f'{S}/{f}',usecols=c,low_memory=False) for f in ['pbp2023.csv.gz','pbp2024.csv.gz','pbp2025.csv.gz','pbp26.csv.gz']]);A=A[(A.season_type=='REG')&A.epa.notna()&A.play_type.isin(['pass','run'])]
p=A[A.season==2026];print('semanas',p.week.max(),'juegos',p.game_id.nunique())
rk=lambda s,t,a=False:int(s.rank(ascending=a)[t])
def rates(p):
    return p.groupby('posteam').epa.mean()-p.groupby('defteam').epa.mean()
off=p.groupby('posteam').epa.mean();de=p.groupby('defteam').epa.mean();net=off-de
ps=p[p['pass']==1];ru=p[p.rush==1]
po,pd_,ro,rd=ps.groupby('posteam').epa.mean(),ps.groupby('defteam').epa.mean(),ru.groupby('posteam').epa.mean(),ru.groupby('defteam').epa.mean()
so,sd=p.groupby('posteam').success.mean(),p.groupby('defteam').success.mean()
pr=ps.assign(pr=((ps.sack==1)|(ps.qb_hit==1)).astype(float));pro,prd=pr.groupby('posteam').pr.mean(),pr.groupby('defteam').pr.mean();sko,skd=ps.groupby('posteam').sack.mean(),ps.groupby('defteam').sack.mean()
for t in ['MIN','NE']:
    print(t,'of',round(off[t],3),rk(off,t),'def',round(de[t],3),rk(de,t,True),'neta',round(net[t],3),rk(net,t),'| pase',round(po[t],3),rk(po,t),'carrera',round(ro[t],3),rk(ro,t),'| def pase',round(pd_[t],3),rk(pd_,t,True),'def carr',round(rd[t],3),rk(rd,t,True),'| éxito',round(so[t],3),round(sd[t],3),rk(sd,t,True),'| golpe QB perm/gen',round(pro[t],3),rk(pro,t,True),round(prd[t],3),rk(prd,t),'sack',round(sko[t],3),round(skd[t],3),rk(skd,t))
s=g[(g.season==2026)&(g.game_type=='REG')&g.result.notna()]
for t in ['MIN','NE']:
    h,a=s[s.home_team==t],s[s.away_team==t];m=pd.concat([h.result,-a.result]);pf=h.home_score.sum()+a.away_score.sum();pa=h.away_score.sum()+a.home_score.sum();pe=pf**2.37/(pf**2.37+pa**2.37)
    print(t,(m>0).sum(),(m<0).sum(),'PF',pf,'PA',pa,'dif/p',round(m.mean(),2),'pitag',round(pe*len(m),1),'P(≥V)',round(binom.sf((m>0).sum()-1,len(m),pe),3),'cerrados ≤7',((m.abs()<=7)&(m>0)).sum(),((m.abs()<=7)&(m<0)).sum())
    q=pd.concat([h[['week','away_team','result','home_qb_name']].rename(columns={'away_team':'riv','home_qb_name':'qb'}),a.assign(result=-a.result)[['week','home_team','result','away_qb_name']].rename(columns={'home_team':'riv','away_qb_name':'qb'})]).sort_values('week');print(q.to_string(index=False))
db=p[(p.qb_dropback==1)];lg=db.epa.mean()
Q={}
for q_,t in [('T.DeVito','NE'),('D.Maye','NE'),('K.Cousins','MIN'),('K.Murray','MIN')]:
    for lab,D in [('2026',db[db.posteam==t]),('2023-26',A[A.qb_dropback==1])]:
        x=D[D.passer_player_name==q_].epa;Q[q_,lab]=x;print(q_,lab,'dropbacks',len(x),'EPA/db',round(x.mean(),3) if len(x) else None,'sack',round(D[D.passer_player_name==q_].sack.mean(),3) if len(x) else None)
print('liga EPA/dropback',round(lg,3))
ne=db[db.posteam=='NE'];print('NE dropbacks por QB',ne.passer_player_name.value_counts().to_dict(),'por juego',round(len(ne)/ne.game_id.nunique(),1));mn=db[db.posteam=='MIN'];print('MIN',mn.passer_player_name.value_counts().to_dict())
t=ttest_ind(Q['T.DeVito','2026'],Q['D.Maye','2026'],equal_var=False);print('DeVito vs Maye 2026 p',round(t.pvalue,3))
x=p[p.defteam=='MIN'].epa;y=p[p.defteam!='MIN'].epa;t=ttest_ind(x,y,equal_var=False);print('def MIN vs liga',round(x.mean(),3),round(y.mean(),3),'n',len(x),'p',f'{t.pvalue:.2g}','d',round((x.mean()-y.mean())/p.epa.std(),3))
# ajuste por rival
import numpy.linalg as la
T=sorted(p.posteam.unique());ix={t:i for i,t in enumerate(T)};n=32
gm=p.groupby(['game_id','posteam','defteam']).epa.mean().reset_index()
def ridge(gm,lam=4.):
    X=np.zeros((len(gm),65));X[:,0]=1;X[np.arange(len(gm)),1+gm.posteam.map(ix)]=1;X[np.arange(len(gm)),33+gm.defteam.map(ix)]=1
    P=np.eye(65)*lam;P[0,0]=0;b=la.solve(X.T@X+P,X.T@gm.epa.values);return pd.Series(b[1:33]-b[33:],index=T),pd.Series(b[33:],index=T),pd.Series(b[1:33],index=T)
adj,dadj,oadj=ridge(gm)
print('neta ajustada',{t:(round(adj[t],3),rk(adj,t)) for t in ['MIN','NE']},'def ajust',{t:(round(dadj[t],3),rk(dadj,t,True)) for t in ['MIN','NE']},'of',{t:(round(oadj[t],3),rk(oadj,t)) for t in ['MIN','NE']})
# margen
sh=lambda x,K=200,pri=lg-0.10:(x.sum()+K*pri)/(len(x)+K)
dv=sh(Q['T.DeVito','2023-26']);may=sh(Q['D.Maye','2026'],pri=lg);frM=(ne.passer_player_name=='D.Maye').mean();dvs=(ne.passer_player_name=='T.DeVito').mean()
base_qb=frM*may+dvs*dv;dbg=len(ne)/ne.game_id.nunique();dq=0.5*(dv-base_qb)*dbg*1.0
cz=sh(Q['K.Cousins','2026'],pri=lg-.05);mu=sh(Q['K.Murray','2026'],pri=lg);fc=(mn.passer_player_name=='K.Cousins').mean()
print('encogidos DeVito',round(dv,3),'Maye',round(may,3),'ajuste NE pts (×0.5)',round(dq,2),'completo',round(2*dq,2),'| Cousins',round(cz,3),'Murray',round(mu,3))
m0=.5*(net['NE']-net['MIN'])*61.6+1.5;print('v0 margen NE',round(m0,2),'P(MIN)',round(norm.cdf(-m0/13.5),3))
ma=.5*(adj['NE']-adj['MIN'])*61.6+1.5;print('ajustado rival margen NE',round(ma,2),'P(MIN)',round(norm.cdf(-ma/13.5),3))
m=m0+2*dq;print('v0 + QB margen NE',round(m,2),'P(MIN)',round(norm.cdf(-m/13.5),3))
rng=np.random.default_rng(1210);gi=p.game_id.unique();R=[]
by={k:v for k,v in p[(p.posteam.isin(['MIN','NE']))|(p.defteam.isin(['MIN','NE']))].groupby('game_id')}
gs={t:[k for k,v in by.items() if t in k.split('_')] for t in ['MIN','NE']}
for _ in range(1000):
    v={}
    for t in gs:
        z=pd.concat([by[k] for k in rng.choice(gs[t],len(gs[t]))]);v[t]=z[z.posteam==t].epa.mean()-z[z.defteam==t].epa.mean()
    R.append(.5*(v['NE']-v['MIN'])*61.6+1.5+2*dq)
print('80% P(MIN) bootstrap por juego',np.percentile(norm.cdf(-np.array(R)/13.5),[10,90]).round(3))
# jueves 2010-2025
h=g[(g.season.between(2010,2025))&(g.game_type=='REG')&g.result.notna()&(g.location=='Home')];th=h[(h.weekday=='Thursday')&(h.home_rest==4)&(h.away_rest==4)];ot=h[~h.index.isin(th.index)]
print('jueves semana corta n',len(th),'local gana',round((th.result>0).mean(),3),'resto',round((ot.result>0).mean(),3),'margen',round(th.result.mean(),2),round(ot.result.mean(),2),'p',round(ttest_ind(th.result,ot.result,equal_var=False).pvalue,3))
hd=h[(h.spread_line<=-3)];t2=hd[hd.index.isin(th.index)];print('local no favorito ≥3 en jueves corto n',len(t2),'gana',round((t2.result>0).mean(),3),'otros días',round((hd[~hd.index.isin(th.index)].result>0).mean(),3),'n',len(hd)-len(t2),'p',round(binomtest(int((t2.result>0).sum()),len(t2),(hd[~hd.index.isin(th.index)].result>0).mean()).pvalue,3))
# OOS v0 2025 + 2026: usar semanas previas
P_=[];Y_=[]
for yr in (2025,2026):
    for w in range(7,19):
        tr=A[(A.season==yr)&(A.week<w)];G=g[(g.season==yr)&(g.week==w)&(g.game_type=='REG')&g.result.notna()]
        if len(G)==0: continue
        N=rates(tr)
        for r in G.itertuples():
            P_.append(norm.cdf((.5*(N[r.home_team]-N[r.away_team])*61.6+(0 if r.location=='Neutral' else 1.5))/13.5));Y_.append(1 if r.result>0 else 0)
P_=np.array(P_);Y_=np.array(Y_);br=((P_-Y_)**2);print('OOS v0 sem 7+ 2025–26 n',len(P_),'aciertos',round(((P_>.5)==Y_).mean(),3),'Brier',round(br.mean(),3),'base',round(((Y_.mean()-Y_)**2).mean(),3));k=(np.maximum(P_,1-P_)>=.6);print(' favoritos ≥60%: n',k.sum(),'aciertos',round(((P_>.5)==Y_)[k].mean(),3),'prob media',round(np.maximum(P_,1-P_)[k].mean(),3))
# ===== ajuste simétrico: ambos equipos con su QB de hoy =====
shr=mn.passer_player_name.value_counts(normalize=True);wz=sh(mn[mn.passer_player_name=='C.Wentz'].epa,pri=lg-.10)
bm=(shr['K.Murray']*mu+shr['K.Cousins']*cz+shr['C.Wentz']*wz)/(shr['K.Murray']+shr['K.Cousins']+shr['C.Wentz']);dm=(cz-bm)*len(mn)/mn.game_id.nunique()
ms=m0+2*dq-dm;print('ajuste Cousins pts',round(dm,2),'| FINAL margen NE',round(ms,2),'P(MIN)',round(norm.cdf(-ms/13.5),3))
R=np.array(R)-dm;print('80% final',np.percentile(norm.cdf(-R/13.5),[10,90]).round(3))
for K in (100,400):
    d1=(sh(Q['T.DeVito','2023-26'],K)-(frM*sh(Q['D.Maye','2026'],K,lg)+dvs*sh(Q['T.DeVito','2023-26'],K)))*dbg;print(' sens K',K,'P(MIN)',round(norm.cdf(-(m0+d1-dm)/13.5),3))
# presión: capturas esperadas de DeVito (log5 con tasa liga), dropbacks ~35
L=db.sack.mean();dvk=A[(A.qb_dropback==1)&(A.passer_player_name=='T.DeVito')].sack;a=dvk.mean();b=db[db.defteam=='MIN'].sack.mean();od=lambda x:x/(1-x);o=od(a)*od(b)/od(L);ps_=o/(1+o)
print('sack liga',round(L,3),'DeVito carrera',round(a,3),'n',len(dvk),'def MIN',round(b,3),'rk',rk(db.groupby('defteam').sack.mean(),'MIN'),'→ log5',round(ps_,3))
sim=[]
for _ in range(200000//1000):
    aa=rng.beta(dvk.sum()+L*100,len(dvk)-dvk.sum()+(1-L)*100);k=db[db.defteam=='MIN'].sack;bb=rng.beta(k.sum()+L*100,len(k)-k.sum()+(1-L)*100);o=od(aa)*od(bb)/od(L);sim.append(rng.binomial(rng.poisson(35,1000),o/(1+o)))
sim=np.concatenate(sim);print('capturas de MIN esperadas',sim.mean().round(2),'80%',np.percentile(sim,[10,90]),'P(≥4)',(sim>=4).mean().round(3),'P(≥5)',(sim>=5).mean().round(3),'| promedio liga por juego',round(db.groupby(['game_id','defteam']).sack.sum().mean(),2))
k=db[db.defteam=='MIN'].sack;print('MIN capturas',int(k.sum()),'de',len(k),'esperadas liga',round(L*len(k),1),'P(≥)',f'{binom.sf(k.sum()-1,len(k),L):.2g}')
# hipótesis: equipos con más capturas (tasa) ganan vs QB suplente? capturas ≥5 → % victoria 2023–26
gk=A[A.qb_dropback==1].groupby(['season','game_id','defteam']).sack.sum().reset_index().merge(g[['game_id','home_team','result']],on='game_id');gk['win']=np.where(gk.defteam==gk.home_team,gk.result>0,gk.result<0)
for lo,hi in [(0,1),(2,3),(4,4),(5,20)]:
    z=gk[gk.sack.between(lo,hi)];print(f' capturas {lo}-{hi}: n {len(z)} gana {z.win.mean():.3f}')
wz_=gk[gk.sack>=4];print(' ≥4 n',len(wz_),'gana',round(wz_.win.mean(),3),'p vs 0.5',f'{binomtest(int(wz_.win.sum()),len(wz_),.5).pvalue:.2g}')
