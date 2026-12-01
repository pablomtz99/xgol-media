"""NFL: Panthers (6-5) lideran la NFC Sur por 3 juegos tras ganar 38-20 en Tampa (lun 30). Próximo: dom 6 dic 15:25 CDMX en Minnesota (8-3).
Datos: nflverse games.csv + play_by_play_2026 (semanas 1–12 completas). Modelo NFL v0 (EPA neta ×0.5 ×61.6 + 1.5 local, σ 13.5) para los 6 juegos restantes de cada equipo;
Monte Carlo 200,000 temporadas, con incertidumbre de calidad (bootstrap de jugadas, 300). Desempates: % de victorias, luego enfrentamientos directos, luego moneda (simplificación).
Prueba histórica (2010-25): líderes de división por ≥3 juegos con 6 por jugar → % que gana la división. Pitágoras de CAR (exponente 2.37).
Contraste: ESPN Analytics 79% (AP vía ABC; Sky Sports). Ejecutar con SCR=<carpeta con games.csv y pbp26.pkl>."""
import os, numpy as np, pandas as pd
from scipy.stats import norm, binom
D=os.environ.get('SCR','.');g=pd.read_csv(f'{D}/games.csv');g=g[g.game_type=='REG']
DIV={'NFCS':['CAR','TB','ATL','NO'],'NFCN':['MIN','GB','CHI','DET'],'NFCE':['DAL','PHI','NYG','WAS'],'NFCW':['SF','SEA','LA','ARI','STL'],
'AFCS':['HOU','IND','JAX','TEN'],'AFCN':['BAL','CIN','CLE','PIT'],'AFCE':['BUF','MIA','NE','NYJ'],'AFCW':['KC','DEN','LV','OAK','LAC','SD']}
d_of={t:k for k,v in DIV.items() for t in v}
s=g[g.season==2026];done=s[s.home_score.notna()];rem=s[s.home_score.isna()]
def rec(t,G):
    h=G[G.home_team==t];a=G[G.away_team==t];w=(h.home_score>h.away_score).sum()+(a.away_score>a.home_score).sum();l=(h.home_score<h.away_score).sum()+(a.away_score<a.home_score).sum()
    tt=(h.home_score==h.away_score).sum()+(a.away_score==a.home_score).sum();pf=h.home_score.sum()+a.away_score.sum();pa=h.away_score.sum()+a.home_score.sum();return w,l,tt,pf,pa
for t in DIV['NFCS']+['MIN']:
    w,l,tt,pf,pa=rec(t,done);pe=pf**2.37/(pf**2.37+pa**2.37);n=w+l+tt;print(t,f'{w}-{l}-{tt}','PF',int(pf),'PA',int(pa),'dif',int(pf-pa),'Pitágoras',round(pe*n,1),'de',n)
w,l,tt,pf,pa=rec('CAR',done);pe=pf**2.37/(pf**2.37+pa**2.37);print('CAR P(≥6 V | Pitágoras)',round(binom.sf(5,11,pe),3))
p=pd.read_pickle(f'{D}/pbp26.pkl');p=p[p.play_type.isin(['pass','run'])&p.epa.notna()]
def net(pp):return pp.groupby('posteam').epa.mean()-pp.groupby('defteam').epa.mean()
n0=net(p);print('neta',{t:round(n0[t],3) for t in DIV['NFCS']},'rango CAR',int(n0.rank(ascending=False)['CAR']))
R=rem[(rem.home_team.isin(DIV['NFCS']))|(rem.away_team.isin(DIV['NFCS']))][['week','away_team','home_team']]
print(R.to_string(index=False))
base={t:rec(t,done)[:2] for t in DIV['NFCS']}
# H2H ya jugados dentro de la división
def h2h(G):
    out={}
    for _,r in G.iterrows():
        if r.home_team in DIV['NFCS'] and r.away_team in DIV['NFCS']:
            wnr=r.home_team if r.home_score>r.away_score else r.away_team;out[(r.home_team,r.away_team)]=wnr
    return out
H=h2h(done);print('h2h jugados',H)
rng=np.random.default_rng(1201);N=200000;B=300;teams=DIV['NFCS'];wins=np.zeros((N,4))
for i,t in enumerate(teams):wins[:,i]=base[t][0]
nets=[]
for b in range(B):
    bp=p.sample(frac=1,replace=True,random_state=b);nets.append(net(bp))
bix=rng.integers(0,B,N);h2hw=np.zeros((N,4,4))
for (hh,aa),wnr in H.items():
    lo=aa if wnr==hh else hh;h2hw[:,teams.index(wnr),teams.index(lo)]+=1
NN=pd.DataFrame(nets)
for _,r in R.iterrows():
    m=0.5*(NN[r.home_team].values[bix]-NN[r.away_team].values[bix])*61.6+1.5;ph=norm.cdf(m/13.5);hw=rng.random(N)<ph
    if r.home_team in teams:wins[:,teams.index(r.home_team)]+=hw
    if r.away_team in teams:wins[:,teams.index(r.away_team)]+=~hw
    if r.home_team in teams and r.away_team in teams:
        hi,ai=teams.index(r.home_team),teams.index(r.away_team);h2hw[hw,hi,ai]+=1;h2hw[~hw,ai,hi]+=1
# campeón: más victorias; empate → h2h entre empatados (suma), luego moneda
score=wins*100+rng.random((N,4))
mx=wins.max(1,keepdims=True);tied=wins==mx
hs=np.einsum('nij,nj->ni',h2hw,tied.astype(float))
score=np.where(tied,wins*100+hs+rng.random((N,4))*0.5,-1);champ=score.argmax(1)
for i,t in enumerate(teams):print(t,'gana división',round((champ==i).mean(),3),'victorias',round(wins[:,i].mean(),1),np.percentile(wins[:,i],[10,90]))
pc=np.array([(champ==0)[bix==b].mean() for b in range(B)]);print('CAR 80% por incertidumbre de calidad',np.percentile(pc,[10,90]).round(3))
# Próximo juego CAR @ MIN
m=0.5*(n0['MIN']-n0['CAR'])*61.6+1.5;print('CAR@MIN P(CAR)',round(1-norm.cdf(m/13.5),3))
Pm=[1-norm.cdf((0.5*(NN['MIN'].values[b]-NN['CAR'].values[b])*61.6+1.5)/13.5) for b in range(B)];print(' 80%',np.percentile(Pm,[10,90]).round(3))
# Histórico: líder por ≥3 juegos con 6 restantes (tras 11 juegos del líder)
H_=[]
for yr in range(2010,2026):
    G=g[g.season==yr].sort_values(['week']);
    for dv,ts in DIV.items():
        ts=[t for t in ts if t in set(G.home_team)|set(G.away_team)]
        def wk(t,k):
            x=G[(G.home_team==t)|(G.away_team==t)].iloc[:k];return ((x.home_team==t)&(x.home_score>x.away_score)).sum()+((x.away_team==t)&(x.away_score>x.home_score)).sum()+0.5*(x.home_score==x.away_score).sum()
        w11={t:wk(t,11) for t in ts};fin={t:wk(t,17 if yr>=2021 else 16) for t in ts}
        srt=sorted(w11,key=w11.get,reverse=True);lead=w11[srt[0]]-w11[srt[1]]
        if lead>=3:
            # ganador real = más victorias al final (aprox. sin desempates)
            win=max(fin,key=fin.get);H_.append((yr,dv,srt[0],w11[srt[0]],lead,win==srt[0]))
h=pd.DataFrame(H_,columns=['yr','div','lider','w11','ventaja','gano']);print('histórico n',len(h),'ganaron',h.gano.sum(),round(h.gano.mean(),3))
from scipy.stats import binomtest;print(' IC95',[round(x,3) for x in binomtest(int(h.gano.sum()),len(h)).proportion_ci()])
hl=h[h.w11<=7];print(' líderes con ≤7 victorias tras 11:',len(hl),'ganaron',hl.gano.sum());print(h[~h.gano].to_string(index=False))
