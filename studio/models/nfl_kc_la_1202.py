"""NFL jue 3 dic 19:15 CDMX (ESPN), Chiefs (8-3) en Rams (7-4), SoFi. Modelo NFL v0 (EPA neta ×0.5 ×61.6 + 1.5 local; σ 13.5). Datos: nflverse pbp 2026 (sem 1–12) y games.csv.
Ángulo: duelo pase KC vs defensa de pase LA, y qué se juega KC en el Oeste de la AFC (empatado con DEN 8-3): Monte Carlo 200k del resto con v0 + bootstrap de calidad.
Contexto (ESPN/therams.com 2 dic): Mahomes y Stafford practicaron completo; KC sin práctica: Royals (WR), T. Smith (G); LA: Shelton (C) fuera. Designaciones oficiales pendientes."""
import os, numpy as np, pandas as pd
from scipy.stats import norm, binomtest, ttest_ind
D=os.environ.get('SCR','.');g=pd.read_csv(f'{D}/games.csv');g=g[g.game_type=='REG']
p=pd.read_pickle(f'{D}/pbp26.pkl');p=p[p.play_type.isin(['pass','run'])&p.epa.notna()]
off=p.groupby('posteam').epa.mean();de=p.groupby('defteam').epa.mean();net=off-de
rk=lambda s,t,asc=False:int(s.rank(ascending=asc)[t])
for t in ['KC','LA']:
    print(t,'EPA of',round(off[t],3),'rk',rk(off,t),'| def',round(de[t],3),'rk',rk(de,t,True),'| neta',round(net[t],3),'rk',rk(net,t))
ps=p[p['pass']==1];ru=p[p.rush==1]
po=ps.groupby('posteam').epa.mean();pd_=ps.groupby('defteam').epa.mean();ro=ru.groupby('posteam').epa.mean();rd=ru.groupby('defteam').epa.mean()
so=p.groupby('posteam').success.mean();sd=p.groupby('defteam').success.mean()
sko=ps.groupby('posteam').sack.mean();skd=ps.groupby('defteam').sack.mean()
exo=(p.assign(x=p.yards_gained>=20)).groupby('posteam').x.mean();exd=(p.assign(x=p.yards_gained>=20)).groupby('defteam').x.mean()
tdd=ps.groupby('defteam').pass_touchdown.sum();
print('KC pase of',round(po['KC'],3),rk(po,'KC'),'vs LA def pase',round(pd_['LA'],3),rk(pd_,'LA',True))
print('LA pase of',round(po['LA'],3),rk(po,'LA'),'vs KC def pase',round(pd_['KC'],3),rk(pd_,'KC',True))
print('KC carrera',round(ro['KC'],3),rk(ro,'KC'),'vs LA def carrera',round(rd['LA'],3),rk(rd,'LA',True),'| LA carrera',round(ro['LA'],3),rk(ro,'LA'),'vs KC def',round(rd['KC'],3),rk(rd,'KC',True))
print('éxito of KC',round(so['KC'],3),'LA',round(so['LA'],3),'| def KC',round(sd['KC'],3),'LA',round(sd['LA'],3))
print('capturas por dropback of KC',round(sko['KC'],3),'LA',round(sko['LA'],3),'| def KC',round(skd['KC'],3),rk(skd,'KC'),'LA',round(skd['LA'],3),rk(skd,'LA'))
print('jugadas 20+ of KC',round(exo['KC'],3),'LA',round(exo['LA'],3),'| def KC',round(exd['KC'],3),'LA',round(exd['LA'],3))
print('TD de pase permitidos KC',int(tdd['KC']),'rk',rk(tdd,'KC',True),'LA',int(tdd['LA']),'| min liga',int(tdd.min()))
m=0.5*(net['LA']-net['KC'])*61.6+1.5;print('margen LA',round(m,2),'P(LA)',round(norm.cdf(m/13.5),3))
B=400;NB=[]
for b in range(B):
    bp=p.sample(frac=1,replace=True,random_state=b);NB.append(bp.groupby('posteam').epa.mean()-bp.groupby('defteam').epa.mean())
NN=pd.DataFrame(NB);PB=norm.cdf((0.5*(NN['LA']-NN['KC'])*61.6+1.5)/13.5);print('80% P(LA)',np.percentile(PB,[10,90]).round(3))
# Prueba: ¿la defensa de pase de KC es mejor que el promedio? t de EPA por jugada de pase permitida vs resto de la liga
a=ps[ps.defteam=='KC'].epa;b_=ps[ps.defteam!='KC'].epa;t=ttest_ind(a,b_,equal_var=False);print('KC def pase EPA',round(a.mean(),3),'liga',round(b_.mean(),3),'n',len(a),'p',f'{t.pvalue:.3g}','d',round((a.mean()-b_.mean())/ps.epa.std(),2))
a=ps[ps.defteam=='LA'].epa;t=ttest_ind(a,ps[ps.defteam!='LA'].epa,equal_var=False);print('LA def pase EPA',round(a.mean(),3),'n',len(a),'p',f'{t.pvalue:.3g}')
# TD permitidos: Poisson vs media de liga por dropback
from scipy.stats import poisson
lam=ps.pass_touchdown.mean()*(ps.defteam=='KC').sum();print('KC TD pase permitidos',int(tdd['KC']),'esperados liga',round(lam,1),'P(≤)',round(poisson.cdf(tdd['KC'],lam),4))
# Racha Rams 5: récord vs puntos
s=g[g.season==2026];done=s[s.home_score.notna()];rem=s[s.home_score.isna()]
def rec(t,G):
    h=G[G.home_team==t];a=G[G.away_team==t];w=(h.home_score>h.away_score).sum()+(a.away_score>a.home_score).sum();l=(h.home_score<h.away_score).sum()+(a.away_score<a.home_score).sum()
    pf=h.home_score.sum()+a.away_score.sum();pa=h.away_score.sum()+a.home_score.sum();return w,l,pf,pa
for t in ['KC','LA','DEN','LV','LAC']:
    w,l,pf,pa=rec(t,done);pe=pf**2.37/(pf**2.37+pa**2.37);print(t,f'{w}-{l}','PF',int(pf),'PA',int(pa),'dif',int(pf-pa),'Pitágoras',round(pe*(w+l),1))
# AFC Oeste Monte Carlo
DIVW=['KC','DEN','LV','LAC'];R=rem[(rem.home_team.isin(DIVW))|(rem.away_team.isin(DIVW))]
rng=np.random.default_rng(1202);N=200000;bix=rng.integers(0,B,N);base={t:rec(t,done)[0] for t in DIVW};wins=np.zeros((N,4))
for i,t in enumerate(DIVW):wins[:,i]=base[t]
kc_la=None
for _,r in R.iterrows():
    mm=0.5*(NN[r.home_team].values[bix]-NN[r.away_team].values[bix])*61.6+1.5;hw=rng.random(N)<norm.cdf(mm/13.5)
    if r.home_team=='LA' and r.away_team=='KC':kc_la=~hw
    if r.home_team in DIVW:wins[:,DIVW.index(r.home_team)]+=hw
    if r.away_team in DIVW:wins[:,DIVW.index(r.away_team)]+=~hw
sc=wins+rng.random((N,4))*0.9;ch=sc.argmax(1)  # desempate: moneda (simplificación)
for i,t in enumerate(DIVW):print(t,'división',round((ch==i).mean(),3),'victorias',round(wins[:,i].mean(),1))
kc=ch==0;print('KC división si gana jue',round(kc[kc_la].mean(),3),'si pierde',round(kc[~kc_la].mean(),3),'| P(KC gana jue)',round(kc_la.mean(),3))
pc=np.array([kc[bix==b].mean() for b in range(B)]);print('80% KC división',np.percentile(pc,[10,90]).round(3))
print(R[['week','away_team','home_team']].to_string(index=False))
from scipy.stats import binom
for t in ['DEN','KC']:
    w,l,pf,pa=rec(t,done);pe=pf**2.37/(pf**2.37+pa**2.37);print(t,'P(≥',w,'V | Pitágoras',round(pe,3),')',round(binom.sf(w-1,w+l,pe),4))
