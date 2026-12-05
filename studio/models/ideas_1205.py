"""Ideas 5 dic (para sáb 5 / dom 6 dic). Sin xgol-data (repo privado no accesible desde esta sesión).
1) NFL sem 13 dom 6 dic 12:00 CDMX (13:00 ET nflverse; Bear Goggles 12:00 CT), Jaguars (8-3) en Bears (9-2), Soldier Field. Modelo NFL v0 con nflverse pbp 2026 (sem 1–13).
   Contexto: Caleb Williams full toda la semana (dedo; SI 3 dic, Bear Goggles 5 dic); CHI: Loveland (TE) fuera; Gordon, Wright, Large en duda (Bears Wire 4 dic).
   JAX: Strange (TE) conmoción, Meyers (WR) tobillo; Little (OT) y J. Jones fuera de temporada (Bear Goggles 2 dic). Pronóstico: lluvia, viento 12–30 mph (Bear Goggles).
   Bears favoritos para el mercado (SI); spread_line nflverse 3.0 a favor de CHI.
2) Premier J14 dom 6 dic 10:30 CDMX (16:30 GMT; ESPN), Tottenham vs Arsenal, Tottenham Hotspur Stadium. Árbitro Oliver. Arsenal 4 empates seguidos; ganó los últimos 5 derbis (ESPN 4 dic).
   TOT fuera: Tel, Simons, Mudryk, Sávio, Odobert; ARS: Zubimendi duda, Saka ya entrena (ESPN). Spurs jugaron jue (1-1 Fulham), Arsenal mié (1-1 Brentford) (worldinsport).
   Tabla: ideas_1204 (VAVEL/fpldave 3 dic) + 1-1 TOT–FUL del jue → TOT 13 pj 19 pts (= worldinsport 4 dic).
3) LaLiga J15 dom 6 dic 14:00 CDMX (20:00 GMT; sportnewsafrica, starting11), Atlético vs Betis, Metropolitano. Tabla myfootballfacts 4 dic 22:09 UK (W+D+L=P; Pts=3W+D verificados).
   Bajas (solo starting11, sin 2.ª fuente → no se publican como hecho): ATM Romero, Sørloth, Lookman; BET Lo Celso, Morante, Ceballos; Ezzalzouli duda. H2H 29: ATM 20, E 5, BET 4.
4) NFL rompemitos: récord en partidos cerrados (≤8 pts) hasta la sem 12 vs resto de temporada, 2010–2025 (nflverse games.csv). CHI, MIN y otros 2026."""
import numpy as np, pandas as pd, io, contextlib, importlib.util, os
from scipy.stats import norm, binom, poisson, pearsonr, linregress, ttest_ind
D=os.path.dirname(os.path.abspath(__file__));SCR=os.environ.get('SCR','.')
def load(f):
    spec=importlib.util.spec_from_file_location(f,os.path.join(D,f+'.py'))
    with contextlib.redirect_stdout(io.StringIO()):
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
print('===== 1) JAX @ CHI =====')
g=pd.read_csv(f'{SCR}/games.csv');p=pd.read_pickle(f'{SCR}/pbp26.pkl');p=p[p.play_type.isin(['pass','run'])&p.epa.notna()]
off=p.groupby('posteam').epa.mean();de=p.groupby('defteam').epa.mean();net=off-de
rk=lambda s,t,asc=False:int(s.rank(ascending=asc,method='min')[t])
ps=p[p['pass']==1];ru=p[p.rush==1]
po=ps.groupby('posteam').epa.mean();pdf=ps.groupby('defteam').epa.mean();ro=ru.groupby('posteam').epa.mean();rd=ru.groupby('defteam').epa.mean()
so=p.groupby('posteam').success.mean();sd=p.groupby('defteam').success.mean()
sko=ps.groupby('posteam').sack.mean();skd=ps.groupby('defteam').sack.mean()
for t in ['JAX','CHI']:
    print(f'{t}: EPA of {off[t]:.3f} ({rk(off,t)}) def {de[t]:.3f} ({rk(de,t,True)}) neta {net[t]:.3f} ({rk(net,t)}) | pase of {po[t]:.3f} ({rk(po,t)}) def pase {pdf[t]:.3f} ({rk(pdf,t,True)}) | carrera of {ro[t]:.3f} ({rk(ro,t)}) def {rd[t]:.3f} ({rk(rd,t,True)}) | éxito of {so[t]:.3f} def {sd[t]:.3f} | capt of {sko[t]:.3f} def {skd[t]:.3f}')
m=0.5*(net['CHI']-net['JAX'])*61.6+1.5;P=norm.cdf(m/13.5);print('margen CHI',round(m,2),'P(CHI)',round(P,3),'P(JAX)',round(1-P,3))
gids=p.game_id.unique();grp={k:v for k,v in p.groupby('game_id')};rng=np.random.default_rng(1205);B=[]
for b in range(300):
    s=rng.choice(gids,len(gids));q=pd.concat([grp[k] for k in s]);n2=q.groupby('posteam').epa.mean()-q.groupby('defteam').epa.mean();B.append(norm.cdf((0.5*(n2['CHI']-n2['JAX'])*61.6+1.5)/13.5))
print('80% P(JAX)',(1-np.percentile(B,[90,10])).round(3))
s=g[(g.season==2026)&(g.game_type=='REG')&g.result.notna()]
def rec(t,G=s):
    h=G[G.home_team==t];a=G[G.away_team==t];mg=pd.concat([h.result,-a.result])
    return (mg>0).sum(),(mg<0).sum(),(mg==0).sum(),mg
for t in ['CHI','JAX','MIN','SF','BUF','DEN']:
    w,l,tt,mg=rec(t);n=len(mg);pe=norm.cdf(mg.mean()/13.5) # prob por partido según diferencial medio
    cl=mg[mg.abs()<=8];print(f'{t}: {w}-{l}-{tt} dif {mg.sum():+.0f} ({mg.mean():+.1f}/p) | vict esperadas por dif {pe*n:.1f} P(≥{w}) {binom.sf(w-1,n,pe):.3f} | cerrados ≤8: {(cl>0).sum()}-{(cl<0).sum()} | EPA neta rk {rk(net,t)}')
# OOS v0 2026 sem 4–13
G=g[(g.season==2026)&(g.game_type=='REG')];pr=[];o=[]
for w in range(4,14):
    q=p[p.week<w];n2=q.groupby('posteam').epa.mean()-q.groupby('defteam').epa.mean()
    for r in G[(G.week==w)&G.result.notna()&(G.result!=0)].itertuples():
        pr.append(norm.cdf((0.5*(n2[r.home_team]-n2[r.away_team])*61.6+(0 if r.location=='Neutral' else 1.5))/13.5));o.append(float(r.result>0))
pr=np.array(pr);o=np.array(o);print('OOS v0 2026 sem4-13 n',len(o),'aciertos',((pr>.5)==(o==1)).sum(),f'({((pr>.5)==(o==1)).mean():.3f})','Brier',((pr-o)**2).mean().round(3),'base 0.25')
print('===== 4) partidos cerrados 2010–2025 =====')
H=g[(g.game_type=='REG')&(g.season.between(2010,2025))&g.result.notna()]
rows=[]
for (se),S in H.groupby('season'):
    for t in pd.unique(pd.concat([S.home_team,S.away_team])):
        h=S[S.home_team==t][['week','result']].assign(m=lambda x:x.result);a=S[S.away_team==t][['week','result']].assign(m=lambda x:-x.result);T=pd.concat([h,a])
        A=T[T.week<=12];Bq=T[T.week>12];ca=A[A.m.abs()<=8];cb=Bq[Bq.m.abs()<=8]
        if len(ca)>=3 and len(cb)>=2: rows.append(dict(se=se,t=t,na=len(ca),wa=(ca.m>0).mean(),nb=len(cb),wb=(cb.m>0).mean(),da=A.m.mean(),winA=(A.m>0).mean(),winB=(Bq.m>0).mean()))
R=pd.DataFrame(rows);r,pv=pearsonr(R.wa,R.wb);print('equipos-temporada',len(R),'r cerrados antes vs después',round(r,3),'p',round(pv,3))
top=R[(R.wa>=.75)&(R.na>=4)];print('top (≥75% en ≥4 cerrados):',len(top),'antes',round(top.wa.mean(),3),'después',round(top.wb.mean(),3),'partidos cerrados después',int(top.nb.sum()),'gana',int((top.wb*top.nb).sum()))
k=int(round((top.wb*top.nb).sum()));n=int(top.nb.sum());from scipy.stats import binomtest;bt=binomtest(k,n,.5);print(' binomial vs 50%: p',round(bt.pvalue,3),'IC95',np.round(bt.proportion_ci(),3))
# ¿qué predice mejor el % de victorias después: récord en cerrados o diferencial?
lm=pd.DataFrame({'y':R.winB,'c':R.wa,'d':R.da});import numpy.linalg as la
X=np.c_[np.ones(len(lm)),lm.c,lm.d];bta=la.lstsq(X,lm.y,rcond=None)[0];res=lm.y-X@bta;s2=(res**2).sum()/(len(lm)-3);se=np.sqrt(np.diag(s2*la.inv(X.T@X)));
print(' regresión %vict después ~ %cerrados antes + dif/p antes: coef',bta.round(4),'t',(bta/se).round(2))
print(' r(%cerrados, %vict después)',round(pearsonr(R.wa,R.winB)[0],3),'r(dif/p, %vict después)',round(pearsonr(R.da,R.winB)[0],3))
for t in ['CHI','MIN','JAX']:
    w,l,tt,mg=rec(t);cl=mg[mg.abs()<=8];print(f' 2026 {t}: cerrados {(cl>0).sum()}-{(cl<0).sum()} de {len(cl)} | P(≥ si 50%) {binom.sf((cl>0).sum()-1,len(cl),.5):.3f}')
allt=pd.unique(pd.concat([s.home_team,s.away_team]));cc=[]
for t in allt:
    w,l,tt,mg=rec(t);cl=mg[mg.abs()<=8];cc.append((t,(cl>0).sum(),(cl<0).sum(),w,l,round(mg.mean(),1)))
cc=sorted(cc,key=lambda x:-(x[1]-x[2]));print(' 2026 cerrados top',cc[:6],'| bottom',cc[-4:])
print('===== 2) Tottenham–Arsenal =====')
e=load('europa_v0_1127');m4=load('ideas_1204');PL=dict(m4.PL)
PL['Tottenham']=(13,5,4,4,15,12,19);PL['Fulham']=(13,2,6,5,13,16,12)
assert all(v[1]*3+v[2]==v[6] and sum(v[1:4])==v[0] for v in PL.values());print('GF',sum(v[4] for v in PL.values()),'GC',sum(v[5] for v in PL.values()))
e.report(PL,'Tottenham','Arsenal');lh,la,pw,pd_,pl,x,y=e.match(PL,'Tottenham','Arsenal')
print('ambos anotan',((x>0)&(y>0)).mean().round(3),'ARS sin recibir',(x==0).mean().round(3),'menos de 3 goles',(x+y<3).mean().round(3))
print('Arsenal puntos vs goles');e.pts_vs_goals(PL,'Arsenal');print('Tottenham');e.pts_vs_goals(PL,'Tottenham')
# 4 empates seguidos de Arsenal: con su P(empate) por partido según modelo (~ vs equipo medio)
v=PL['Arsenal'];M=e.mu(PL);r_=(v[4]-v[5])/(v[0]+8);b=2/M
for loc,h in [('casa',.3/M),('fuera',-.3/M)]:
    lh=M/2*np.exp(b*r_/2+h);la=M/2*np.exp(-b*r_/2-h);X=poisson.pmf(np.arange(12),lh);Y=poisson.pmf(np.arange(12),la);print(' ARS vs equipo medio',loc,'P(empate)',round((X*Y).sum(),3))
pdraw=.22;print(' P(4 empates en 4 | 0.22)',round(pdraw**4,4))
# P(alguna racha ≥4 empates en 13 partidos) por simulación
rng=np.random.default_rng(4);S=rng.random((400000,13))<pdraw
def maxrun(a):
    best=cur=np.zeros(a.shape[0],int)
    best=np.zeros(a.shape[0],int);cur=np.zeros(a.shape[0],int)
    for j in range(a.shape[1]):cur=np.where(a[:,j],cur+1,0);best=np.maximum(best,cur)
    return best
print(' P(racha ≥4 empates en 13 | 0.22)',(maxrun(S)>=4).mean().round(3))
# en 20 equipos (alguien en la liga) con su prob empate media 0.25
S2=rng.random((20000,20,13))<.25;mr=np.stack([maxrun(S2[:,i,:]) for i in range(20)],1);print(' P(algún equipo PL con racha ≥4 empates en 13 | 0.25)',(mr.max(1)>=4).mean().round(3))
print(' empates en liga',sum(v[2] for v in PL.values())/2,'de',sum(v[0] for v in PL.values())/2,'partidos')
# Arsenal 5 derbis seguidos: con P(ARS gana) hoy
print(' P(ARS gana 5 seguidos | P hoy)',round(pl**5,3))
r2=np.random.default_rng(5);A=[]
print('===== 3) Atlético–Betis =====')
LL={'Barcelona':(15,14,0,1,58,17,42),'Real Madrid':(15,12,0,3,38,13,36),'Atlético':(15,11,1,3,30,14,34),'Betis':(14,8,3,3,21,17,27),'Sevilla':(14,6,4,4,22,22,22),
'Real Sociedad':(15,7,1,7,25,31,22),'Alavés':(15,5,5,5,22,21,20),'Racing':(14,6,2,6,23,33,20),'Athletic':(13,5,4,4,19,15,19),'Villarreal':(14,5,3,6,21,19,18),
'Espanyol':(15,4,5,6,16,16,17),'Osasuna':(14,4,4,6,14,24,16),'Deportivo':(14,3,6,5,17,22,15),'Rayo':(13,4,3,6,16,22,15),'Celta':(14,2,7,5,12,14,13),
'Valencia':(14,3,4,7,10,21,13),'Getafe':(14,3,4,7,8,21,13),'Levante':(14,2,6,6,18,25,12),'Elche':(14,2,5,7,17,24,11),'Málaga':(14,0,5,9,12,28,5)}
assert all(v[1]*3+v[2]==v[6] and sum(v[1:4])==v[0] for v in LL.values());print('GF',sum(v[4] for v in LL.values()),'GC',sum(v[5] for v in LL.values()),'mu',round(e.mu(LL),3))
e.report(LL,'Atlético','Betis');lh,la,pw,pd_,pl,x,y=e.match(LL,'Atlético','Betis')
print('ATM sin recibir',(y==0).mean().round(3),'ambos anotan',((x>0)&(y>0)).mean().round(3))
print('Betis pts vs goles');pb=e.pts_vs_goals(LL,'Betis');print('Atlético');e.pts_vs_goals(LL,'Atlético')
r={k:(v[4]-v[5])/(v[0]+8) for k,v in LL.items()};Rr=sorted(r,key=r.get,reverse=True);print('rango fuerza',{t:Rr.index(t)+1 for t in ['Atlético','Betis','Athletic','Sevilla','Villarreal']})
print('GC/p ATM',round(14/15,2),'BET',round(17/14,2),'liga',round(e.mu(LL)/2,2),'| GF/p ATM',round(30/15,2),'BET',round(21/14,2))
# Betis: P(≥27 pts) con sus goles; y 2 empates entre los 3 de arriba: barça y madrid 0 empates en 30
dr=sum(v[2] for v in LL.values())/2/(sum(v[0] for v in LL.values())/2);print(' tasa empates liga',round(dr,3))
print('===== 4b) MIA @ DEN =====')
m=0.5*(net['DEN']-net['MIA'])*61.6+1.5;print('margen DEN',round(m,2),'P(DEN)',round(norm.cdf(m/13.5),3))
B2=[]
rng=np.random.default_rng(6)
for b in range(300):
    s_=rng.choice(gids,len(gids));q=pd.concat([grp[k] for k in s_]);n2=q.groupby('posteam').epa.mean()-q.groupby('defteam').epa.mean();B2.append(norm.cdf((0.5*(n2['DEN']-n2['MIA'])*61.6+1.5)/13.5))
print('80% P(DEN)',np.percentile(B2,[10,90]).round(3))
for t in ['DEN','MIA']:print(t,'EPA of',round(off[t],3),rk(off,t),'def',round(de[t],3),rk(de,t,True),'pase of',round(po[t],3),'def pase',round(pdf[t],3),rk(pdf,t,True))
# DEN 6-0 en cerrados si 50%: P
print('DEN 6-0 cerrados | 50%',round(.5**6,4),'| ¿algún equipo de 32 con ≥6-0? aprox',round(1-(1-.5**6)**32,3))
