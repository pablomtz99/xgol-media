"""Ideas NFL 7 dic. nflverse pbp 2023–2026 (GitHub releases, descargados 7 dic; 2026 hasta sem 13 dom) + schedules games.csv.
(2) Rompemitos: las pérdidas de balón no se repiten. Margen de pérdidas por partido, 1.ª mitad (sem 1–8) vs 2.ª (sem 9–18), equipos-temporada 2023–2025, vs EPA neta.
(4) Power ranking sem 13: EPA neta/jugada ajustada por rival (ridge), récord vs victorias esperadas, Monte Carlo del resto de temporada (sem 14–18)."""
import numpy as np, pandas as pd, os
from scipy.stats import pearsonr, norm, binom
SCR=os.environ['SCR']
cols=['season','week','season_type','game_id','posteam','defteam','home_team','away_team','play_type','epa','interception','fumble_lost','success']
P=pd.concat([pd.read_csv(f'{SCR}/{f}',usecols=cols,low_memory=False) for f in ['pbp2023.csv.gz','pbp2024.csv.gz','pbp2025.csv.gz','pbp26.csv.gz']])
P=P[P.season_type=='REG']
g=pd.read_csv(f'{SCR}/g2.csv');g=g[(g.game_type=='REG')]
# turnovers por equipo-partido (todas las jugadas con posteam)
q=P[P.posteam.notna()].copy();q['to']=q.interception.fillna(0)+q.fumble_lost.fillna(0)
tg=q.groupby(['season','week','game_id','posteam']).to.sum().reset_index()
opp=q.groupby(['season','week','game_id','defteam']).to.sum().reset_index().rename(columns={'defteam':'posteam','to':'take'})
tg=tg.merge(opp,on=['season','week','game_id','posteam']);tg['mg']=tg['take']-tg['to']
pl=P[P.play_type.isin(['pass','run'])&P.epa.notna()]
eo=pl.groupby(['season','week','game_id','posteam']).epa.mean().reset_index()
ed=pl.groupby(['season','week','game_id','defteam']).epa.mean().reset_index().rename(columns={'defteam':'posteam','epa':'epad'})
tg=tg.merge(eo,on=['season','week','game_id','posteam']).merge(ed,on=['season','week','game_id','posteam']);tg['net']=tg.epa-tg.epad
# puntos (margen) por equipo-partido
gg=g[g.result.notna()];m1=gg[['game_id','home_team','result']].rename(columns={'home_team':'posteam'});m2=gg[['game_id','away_team','result']].rename(columns={'away_team':'posteam'});m2['result']=-m2.result
tg=tg.merge(pd.concat([m1,m2]),on=['game_id','posteam'])
H=tg[tg.season<=2025];a=H[H.week<=8].groupby(['season','posteam'])[['mg','net','result']].mean();b=H[H.week>=9].groupby(['season','posteam'])[['mg','net','result']].mean();J=a.join(b,lsuffix='1',rsuffix='2')
print('n equipos-temporada',len(J))
for x,y,lab in [('mg1','mg2','pérdidas → pérdidas'),('net1','net2','EPA neta → EPA neta'),('mg1','result2','pérdidas 1.ª → margen 2.ª'),('net1','result2','EPA neta 1.ª → margen 2.ª'),('result1','result2','margen → margen')]:
    r,p=pearsonr(J[x],J[y]);print(f' {lab}: r {r:.2f} p {p:.4f}')
# regresión a la media: top 10 margen de pérdidas 1.ª mitad → 2.ª mitad
top=J.sort_values('mg1',ascending=False).head(10);print(' top10 margen pérdidas 1.ª mitad',top.mg1.mean().round(2),'→ 2.ª',top.mg2.mean().round(2))
k=J.mg1>=1.0;print(f' equipos con ≥+1.0/partido en 1.ª mitad: n {k.sum()} 1.ª {J.mg1[k].mean():.2f} → 2.ª {J.mg2[k].mean():.2f}; % que se mantiene ≥+0.5: {(J.mg2[k]>=.5).mean():.2f}')
# bootstrap IC de r pérdidas
rng=np.random.default_rng(1207);R=[];JJ=J.reset_index()
for _ in range(4000):
    s=JJ.sample(len(JJ),replace=True,random_state=rng.integers(1e9));R.append(pearsonr(s.mg1,s.mg2)[0])
print(' r pérdidas IC80',np.percentile(R,[10,90]).round(2))
# Mayor efecto: margen de pérdidas dentro del partido vs resultado (cuánto vale una pérdida)
import numpy.linalg as la
X=np.c_[np.ones(len(H)),H.mg];beta=la.lstsq(X,H.result,rcond=None)[0];print(' 1 pérdida de margen ≈',beta[1].round(2),'pts en ese partido')
# 2026
S=tg[tg.season==2026];T26=S.groupby('posteam').agg(mg=('mg','sum'),gp=('mg','size'),take=('take','sum'),to=('to','sum'),net=('net','mean'),res=('result','sum'))
T26['mgp']=T26.mg/T26.gp;T26=T26.sort_values('mg',ascending=False)
print(T26.head(6).round(2));print(T26.loc[['CHI','JAX','DEN','PIT','HOU','SEA','DAL']].round(2))
print(' CHI rk margen pérdidas',int(T26.mg.rank(ascending=False,method='min')['CHI']),'rk EPA neta',int(T26.net.rank(ascending=False,method='min')['CHI']))
# predicción para CHI resto: margen esperado de pérdidas 2.ª mitad = media + r*(desvío)
r=pearsonr(J.mg1,J.mg2)[0];mu=J.mg2.mean();print(' CHI margen por partido esperado resto',round(mu+r*(T26.loc['CHI','mgp']-J.mg1.mean()),2))
# ===== power ranking: ridge ajustado por rival con EPA neta por partido 2026 =====
S=pl[pl.season==2026];teams=sorted(S.posteam.dropna().unique());ix={t:i for i,t in enumerate(teams)};n=len(teams)
gm=S.groupby(['game_id','posteam','defteam']).epa.mean().reset_index()
rows=[];yv=[]
for r_ in gm.itertuples():
    v=np.zeros(2*n);v[ix[r_.posteam]]=1;v[n+ix[r_.defteam]]=1;rows.append(v);yv.append(r_.epa)
Xm=np.array(rows);yv=np.array(yv);lam=4.0;Xc=np.c_[np.ones(len(Xm)),Xm];pen=np.eye(2*n+1)*lam;pen[0,0]=0
co=la.solve(Xc.T@Xc+pen,Xc.T@yv);off=co[1:n+1];dfn=co[n+1:];adj=pd.Series(off-dfn,index=teams)  # def: menor EPA permitida = mejor → off − def
raw=S.groupby('posteam').epa.mean()-S.groupby('defteam').epa.mean()
s26=g[(g.season==2026)&g.result.notna()]
def rec(t):
    h=s26[s26.home_team==t];a_=s26[s26.away_team==t];mg=pd.concat([h.result,-a_.result]);return (mg>0).sum(),(mg<0).sum(),(mg==0).sum(),mg
tab=[]
for t in teams:
    w,l,ti,mg=rec(t);pe=norm.cdf(mg.mean()/13.5);tab.append((t,w,l,ti,mg.sum(),adj[t],raw[t],pe*len(mg)))
tab=pd.DataFrame(tab,columns=['team','w','l','t','dif','adj','raw','xw']).sort_values('adj',ascending=False).reset_index(drop=True);tab.index+=1
tab['luck']=tab.w+0.5*tab.t-tab.xw
print(tab.head(12).round(3));print(tab[tab.team.isin(['CHI','DEN','JAX','PIT','SEA','DAL','HOU','LA','KC','BUF','DET','PHI','NE','LAC','SF'])].round(3))
print(' corr rank ajustado vs récord',pearsonr(tab.adj,tab.w+0.5*tab.t)[0].round(2))
# OOS: ajustado vs crudo prediciendo margen sem 10–13 con sem 1–9 (2026) y 2025 (sem 1–9 → 10–18)
def fit_adj(Sx):
    gm_=Sx.groupby(['game_id','posteam','defteam']).epa.mean().reset_index();R_=[];Y_=[]
    for r_ in gm_.itertuples():
        v=np.zeros(2*n);v[ix[r_.posteam]]=1;v[n+ix[r_.defteam]]=1;R_.append(v);Y_.append(r_.epa)
    Xc_=np.c_[np.ones(len(R_)),np.array(R_)];c_=la.solve(Xc_.T@Xc_+pen,Xc_.T@np.array(Y_));return pd.Series(c_[1:n+1]-c_[n+1:],index=teams)
for yr,cut,end in [(2025,9,18),(2026,9,13)]:
    Sx=pl[(pl.season==yr)&(pl.week<=cut)];A_=fit_adj(Sx);R0=Sx.groupby('posteam').epa.mean()-Sx.groupby('defteam').epa.mean()
    G_=g[(g.season==yr)&(g.week>cut)&(g.week<=end)&g.result.notna()]
    pa=[(A_[r_.home_team]-A_[r_.away_team]) for r_ in G_.itertuples()];pr=[(R0[r_.home_team]-R0[r_.away_team]) for r_ in G_.itertuples()]
    print(f' OOS {yr} sem {cut+1}-{end} n {len(G_)}: r ajustado {pearsonr(pa,G_.result)[0]:.3f} | crudo {pearsonr(pr,G_.result)[0]:.3f} | aciertos ajust {np.mean((np.array(pa)>0)==(G_.result>0)):.3f}')
# Monte Carlo resto de temporada (sem 14–18) con v0 sobre EPA ajustada (0.5×dif×61.6 + 1.5)
rest=g[(g.season==2026)&(g.week>=14)];print(' juegos restantes',len(rest))
N=100000;W0=pd.Series({t:rec(t)[0]+0.5*rec(t)[2] for t in teams});sim=np.tile(W0.values,(N,1)).astype(float)
for r_ in rest.itertuples():
    m=0.5*(adj[r_.home_team]-adj[r_.away_team])*61.6+(0 if r_.location=='Neutral' else 1.5);p=norm.cdf(m/13.5);u=rng.random(N)<p
    sim[:,ix[r_.home_team]]+=u;sim[:,ix[r_.away_team]]+=~u
fw=pd.DataFrame(sim,columns=teams)
for t in ['CHI','DEN','JAX','LA','SEA','PIT','NE','BUF','KC','DET','PHI']:
    if t in fw: print(f' {t} victorias finales esperadas {fw[t].mean():.1f} 80% {np.percentile(fw[t],10):.0f}–{np.percentile(fw[t],90):.0f} P(≥12) {(fw[t]>=12).mean():.2f}')
