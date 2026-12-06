"""Ideas 6 dic (para dom 6 / lun 7 / mar 8 dic). Sin xgol-data (repo privado no accesible en esta corrida). nflverse vía GitHub releases (games.csv, pbp 2026 sem 1–13 parcial).
1) NFL MNF lun 7 dic 19:15 CDMX (20:15 ET), Cowboys (5-7) en Seahawks (6-5), Lumen Field (SI 2 dic). Descanso: DAL 11 días, SEA 8 (nflverse).
   Bajas (Seahawks.com, reporte final sáb 5 dic): SEA fuera Bradford, Lucas, J. Price, J. Reed; Kupp sin designación; Q. Nelson regresa. DAL fuera Bass, Ferguson, Mingo, Overton, Turpin; Booker y M. Lawrence duda.
   SEA no ha anotado más de 21 en 6 seguidos (SI). DAL ganó sus últimos 8 de lunes por la noche de visita (DallasCowboys.com, 4 dic). Mercado: SEA favorito (SI).
2) NFL SNF dom 6 dic 19:20 CDMX (20:20 ET), Texans (5-6) en Steelers (7-4), Pittsburgh (RotoWire; ClutchPoints 4 dic). PIT liberó a Rodgers; abre Rudolph (ClutchPoints, RotoWire).
   Bajas (Steelers.com 4 dic): PIT fuera Sawyer, Echols; duda Pittman Jr., Freiermuth, Dunker. HOU fuera Boutte, Hansen, Hunter, Remigio, Hummel; Dell y Harrison Jr. duda (RotoWire 6 dic: se espera que jueguen).
   Mercado: HOU favorito ligero (ClutchPoints 4 dic).
3) Copa NBA semifinales mar 8 dic: BOS en ATL 19:00 ET (18:00 CDMX), SAS en MEM 21:30 ET (20:30 CDMX); final vie 11 dic Hinkle Fieldhouse, Indianápolis (neutral) (SI, ESPN 6 dic).
   Récords/dif (ESPN standings 5 dic 20:23 UTC, antes de los cuartos del sáb): ATL 14-8 +3.4, BOS 14-8 +8.0, SAS 19-5 +10.4, MEM 15-8 +7.0. Se suman los cuartos del sáb: BOS +14, MEM +14.
   Duda: si ATL y SAS ya incluyen sus cuartos del vie (+9 y +7); efecto < 0.4 pts en la calidad → se reporta como sensibilidad. Dort (ATL) salió con lesión de hombro el 4 dic (ESPN); sin estatus.
4) Copa NBA semifinal SAS en MEM (previa): MEM 11-3 de visita vs 5-5 en casa (ESPN + victoria en POR)."""
import numpy as np, pandas as pd, os
from scipy.stats import norm, binom, ttest_ind, fisher_exact, ttest_1samp
SCR=os.environ.get('SCR','.')
g=pd.read_csv(f'{SCR}/g2.csv');p=pd.read_pickle(f'{SCR}/pbp26.pkl');p=p[p.play_type.isin(['pass','run'])&p.epa.notna()]
off=p.groupby('posteam').epa.mean();de=p.groupby('defteam').epa.mean();net=off-de
rk=lambda s,t,asc=False:int(s.rank(ascending=asc,method='min')[t])
ps=p[p['pass']==1];ru=p[p.rush==1]
po=ps.groupby('posteam').epa.mean();pdf=ps.groupby('defteam').epa.mean();ro=ru.groupby('posteam').epa.mean();rd=ru.groupby('defteam').epa.mean()
so=p.groupby('posteam').success.mean();sd=p.groupby('defteam').success.mean();sko=ps.groupby('posteam').sack.mean();skd=ps.groupby('defteam').sack.mean()
gids=p.game_id.unique();grp={k:v for k,v in p.groupby('game_id')}
def v0(a,h,B=300,seed=0):
    m=0.5*(net[h]-net[a])*61.6+1.5;P=norm.cdf(m/13.5);rng=np.random.default_rng(seed);bs=[]
    for b in range(B):
        s=rng.choice(gids,len(gids));q=pd.concat([grp[k] for k in s]);n2=q.groupby('posteam').epa.mean()-q.groupby('defteam').epa.mean();bs.append(norm.cdf((0.5*(n2[h]-n2[a])*61.6+1.5)/13.5))
    return m,P,np.percentile(bs,[10,90])
def line(t):print(f'{t}: EPA of {off[t]:.3f} ({rk(off,t)}) def {de[t]:.3f} ({rk(de,t,True)}) neta {net[t]:.3f} ({rk(net,t)}) | pase of {po[t]:.3f} ({rk(po,t)}) def pase {pdf[t]:.3f} ({rk(pdf,t,True)}) | carrera of {ro[t]:.3f} ({rk(ro,t)}) def {rd[t]:.3f} ({rk(rd,t,True)}) | éxito of {so[t]:.3f} ({rk(so,t)}) def {sd[t]:.3f} ({rk(sd,t,True)}) | capt permitidas {sko[t]:.3f} ({rk(sko,t,True)}) capt def {skd[t]:.3f} ({rk(skd,t)})')
s=g[(g.season==2026)&(g.game_type=='REG')&g.result.notna()]
def rec(t):
    h=s[s.home_team==t];a=s[s.away_team==t];mg=pd.concat([h.result,-a.result]);ptsf=pd.concat([h.home_score,a.away_score]);ptsa=pd.concat([h.away_score,a.home_score])
    return (mg>0).sum(),(mg<0).sum(),(mg==0).sum(),mg,ptsf,ptsa
def recline(t):
    w,l,tt,mg,pf,pa=rec(t);n=len(mg);pe=norm.cdf(mg.mean()/13.5);cl=mg[mg.abs()<=8]
    print(f'{t}: {w}-{l}-{tt} PF {pf.sum():.0f} PC {pa.sum():.0f} dif {mg.sum():+.0f} ({mg.mean():+.1f}/p) | vict esperadas {pe*n:.1f} P(≤{w}) {binom.cdf(w,n,pe):.3f} P(≥{w}) {binom.sf(w-1,n,pe):.3f} | cerrados {(cl>0).sum()}-{(cl<0).sum()} | pts/p {pf.mean():.1f} recib {pa.mean():.1f}')
# OOS v0 2026
G=g[(g.season==2026)&(g.game_type=='REG')];pr=[];o=[]
for w in range(4,14):
    q=p[p.week<w];n2=q.groupby('posteam').epa.mean()-q.groupby('defteam').epa.mean()
    for r in G[(G.week==w)&G.result.notna()&(G.result!=0)].itertuples():
        pr.append(norm.cdf((0.5*(n2[r.home_team]-n2[r.away_team])*61.6+(0 if r.location=='Neutral' else 1.5))/13.5));o.append(float(r.result>0))
pr=np.array(pr);o=np.array(o);print('OOS v0 2026 sem4-13 n',len(o),'aciertos',int(((pr>.5)==(o==1)).sum()),f'({((pr>.5)==(o==1)).mean():.3f})','Brier',((pr-o)**2).mean().round(3),'base 0.25')
for lo,hi in [(0,.4),(.4,.6),(.6,1)]:
    k=(pr>=lo)&(pr<hi);print(f'  calib {lo}-{hi}: n {k.sum()} prob {pr[k].mean():.3f} local gana {o[k].mean():.3f}')
qb=p[p.qb_dropback==1]
def qbt(team,a,b):
    x=qb[(qb.posteam==team)&(qb.passer_player_name==a)].epa;y=qb[(qb.posteam==team)&(qb.passer_player_name==b)].epa;t=ttest_ind(x,y,equal_var=False)
    sp=np.sqrt((x.var()+y.var())/2);print(f' {team} {a} n {len(x)} EPA/dropback {x.mean():.3f} vs {b} n {len(y)} {y.mean():.3f} | dif {x.mean()-y.mean():.3f} Welch p {t.pvalue:.3f} d {(x.mean()-y.mean())/sp:.2f}')
print('===== 1) DAL @ SEA =====')
line('DAL');line('SEA');recline('DAL');recline('SEA')
m,P,ci=v0('DAL','SEA',seed=1206);print('v0 margen SEA',round(m,2),'P(SEA)',round(P,3),'80%',ci.round(3),'P(DAL)',round(1-P,3))
qbt('SEA','D.Lock','S.Darnold')
print(' DAL pase of vs SEA def pase: rk',rk(po,'DAL'),rk(pdf,'SEA',True),'| SEA pase of vs DAL def pase',rk(po,'SEA'),rk(pdf,'DAL',True))
# SEA ≤21 en 6 seguidos
w,l,tt,mg,pf,pa=rec('SEA');print(' SEA puntos por semana', list(pf.sort_index().values))
# Prueba: ventaja de descanso ≥3 días (2010–2025), margen real vs margen esperado por el mercado
H=g[(g.game_type=='REG')&g.season.between(2010,2025)&g.result.notna()&g.spread_line.notna()].copy()
H['rd']=H.home_rest-H.away_rest;H['res']=H.result-H.spread_line
A=H[H.rd>=3];B=H[H.rd<=-3];N=H[H.rd.abs()<=1]
r_adv=np.r_[A.res.values,-B.res.values]
t=ttest_1samp(r_adv,0);print(f' descanso +3 días o más: n {len(r_adv)} margen real − esperado por mercado {r_adv.mean():+.2f} pts (EE {r_adv.std()/np.sqrt(len(r_adv)):.2f}) p {t.pvalue:.3f}')
# en crudo: margen promedio del equipo descansado vs resto (sin ajustar)
raw=np.r_[A.result.values,-B.result.values];print(f'  crudo: margen medio equipo con más descanso {raw.mean():+.2f} | gana {(raw>0).mean():.3f} | esperado mercado {np.r_[A.spread_line.values,-B.spread_line.values].mean():+.2f}')
D=H[(H.away_rest>=10)&(H.home_rest<=8)];t2=ttest_1samp(-D.res,0);print(f'  visitante con 10+ días vs local ≤8: n {len(D)} real−esperado (visit) {(-D.res).mean():+.2f} p {t2.pvalue:.3f} | visit gana {(D.result<0).mean():.3f}')
# Dak 8-0 en lunes de visita: P si 50% c/u
print(' 8 de 8 a 50%',round(.5**8,4),'| a 40%',round(.4**8,5))
print('===== 2) HOU @ PIT =====')
line('HOU');line('PIT');recline('HOU');recline('PIT')
m,P,ci=v0('HOU','PIT',seed=1207);print('v0 margen PIT',round(m,2),'P(PIT)',round(P,3),'80%',ci.round(3),'P(HOU)',round(1-P,3))
qbt('PIT','M.Rudolph','A.Rodgers')
x=qb[(qb.posteam=='PIT')&(qb.passer_player_name=='M.Rudolph')].epa;y=qb[(qb.posteam=='PIT')&(qb.passer_player_name=='A.Rodgers')].epa
# poder: con n=20, ¿qué diferencia sería detectable? EE
se=np.sqrt(x.var()/len(x)+y.var()/len(y));print(f'  EE dif {se:.3f} → diferencia mínima detectable (80% poder, 5%) ≈ {2.8*se:.2f} EPA/dropback; 80% IC dif {x.mean()-y.mean()-1.28*se:.2f} a {x.mean()-y.mean()+1.28*se:.2f}')
# Escenario: PIT pase con −0.10 EPA/jugada (peor) → sensibilidad
for adj in [-0.03,-0.06]:
    m2=0.5*((net['PIT']+adj)-net['HOU'])*61.6+1.5;print(f'  escenario PIT neta {adj:+.2f}: P(PIT) {norm.cdf(m2/13.5):.3f}')
print('===== 3/4) Copa NBA semifinales y final =====')
K,HH,SIG=16,2.0,14.7
W25={'Hawks':46,'Celtics':56,'Spurs':62,'Grizzlies':25}
def build(atl_inc=True,sas_inc=True):
    T={'Hawks':(14,8,3.4),'Celtics':(15,8,(8.0*22+14)/23),'Spurs':(19,5,10.4),'Grizzlies':(16,8,(7.0*23+14)/24)}
    if not atl_inc:T['Hawks']=(15,8,(3.4*22+9)/23)
    if not sas_inc:T['Spurs']=(20,5,(10.4*24+7)/25)
    return T,{t:((w+l)*d+K*.9*(W25[t]-41)/2.7)/(w+l+K) for t,(w,l,d) in T.items()}
T,q=build()
print('calidad',{k:round(v,2) for k,v in q.items()})
def pgame(a,h,neutral=False):return norm.cdf((q[h]-q[a]+(0 if neutral else HH))/SIG)
def cup(T,q,N=400000,seed=1206):
    rng=np.random.default_rng(seed)
    Q={t:rng.normal(q[t],SIG/np.sqrt(sum(T[t][:2])+K),N) for t in q}   # incertidumbre de la calidad
    def win(h,a,ha):return rng.random(N)<norm.cdf((Q[h]-Q[a]+ha)/SIG)
    e=win('Hawks','Celtics',HH);w=win('Grizzlies','Spurs',HH)
    E=np.where(e,'Hawks','Celtics');Wt=np.where(w,'Grizzlies','Spurs')
    champ=np.empty(N,dtype=object)
    for ea in ['Hawks','Celtics']:
        for we in ['Grizzlies','Spurs']:
            m=(E==ea)&(Wt==we);f=rng.random(m.sum())<norm.cdf((Q[ea][m]-Q[we][m])/SIG);champ[m]=np.where(f,ea,we)
    return e.mean(),w.mean(),{t:(champ==t).mean() for t in q},E,Wt,champ
pe,pw,ch,E,Wt,champ=cup(T,q)
print('semis: ATL',round(pe,3),'| MEM',round(pw,3))
print('directo (sin incertidumbre): ATL',round(pgame('Celtics','Hawks'),3),'MEM',round(pgame('Spurs','Grizzlies'),3))
print('campeón',{k:round(v,3) for k,v in ch.items()})
for ea in ['Hawks','Celtics']:
    for we in ['Grizzlies','Spurs']:print(f' final {ea}-{we}: frec {((E==ea)&(Wt==we)).mean():.3f} P({ea}) {norm.cdf((q[ea]-q[we])/SIG):.3f}')
# rango 80% de P(campeón) por bootstrap de la calidad (re-muestreo del diferencial con su error)
rng=np.random.default_rng(7);R={t:[] for t in q}
for b in range(300):
    qb_={t:rng.normal(q[t],SIG/np.sqrt(sum(T[t][:2])+K)) for t in q};_,_,c,_,_,_=cup(T,qb_,N=20000,seed=b)
    for t in q:R[t].append(c[t])
print('80% campeón',{t:np.percentile(R[t],[10,90]).round(3) for t in q})
T2,q2=build(False,False);_,_,c2,_,_,_=cup(T2,q2,N=200000);print('sens (ATL y SAS sin cuartos en standings): campeón',{k:round(v,3) for k,v in c2.items()})
# Memphis casa vs visita: 5-5 vs 11-3
print(' MEM casa 5-5 vs visita 11-3 Fisher p',round(fisher_exact([[5,5],[11,3]])[1],3))
# Spurs: 19-5 con +10.4 → victorias esperadas
print(' SAS vict esperadas por dif',round(norm.cdf(10.4/SIG)*24,1),'| ATL 14-8 con +3.4',round(norm.cdf(3.4/SIG)*22,1),'P(≥14)',round(binom.sf(13,22,norm.cdf(3.4/SIG)),3))
print(' MEM 2025-26 W25=25 → calidad prior',round(.9*(25-41)/2.7,1),'vs dif actual',round(T['Grizzlies'][2],1))
print('===== Liga MX final (jue 10 / dom 13 dic) =====')
import importlib.util, io, contextlib
spec=importlib.util.spec_from_file_location('m',os.path.join(os.path.dirname(os.path.abspath(__file__)),'ligamx_j17_1119.py'))
with contextlib.redirect_stdout(io.StringIO()):
    mm=importlib.util.module_from_spec(spec); spec.loader.exec_module(mm)
MU=mm.MU;GF={'Chivas':(27,15),'Cruz Azul':(37,27),'Monterrey':(29,25),'Toluca':(35,23)};KK=8;HA=.35
def final(top,low,N=400000,seed=1213,GFx=None):
    G_=GFx or GF;rng=np.random.default_rng(seed);r={t:(G_[t][0]-G_[t][1])/(17+KK) for t in (top,low)};b=2/MU;d=r[top]-r[low]
    l1=rng.poisson(MU/2*np.exp(-b*d/2+HA/MU),N);t1=rng.poisson(MU/2*np.exp(b*d/2-HA/MU),N)   # ida en casa del peor ubicado
    t2=rng.poisson(MU/2*np.exp(b*d/2+HA/MU),N);l2=rng.poisson(MU/2*np.exp(-b*d/2-HA/MU),N)
    T_=t1+t2;L_=l1+l2;tie=T_==L_;pen=rng.random(N)<.5
    return ((T_>L_)|(tie&pen)).mean(),(T_>L_).mean(),tie.mean(),(l1>t1).mean(),(l1==t1).mean(),(l1<t1).mean(),l1.mean(),t1.mean()
for top,low in [('Chivas','Cruz Azul'),('Cruz Azul','Monterrey')]:
    pt,wt,tie,a,e_,c_,gl,gt=final(top,low);print(f'{top} (vuelta en casa) vs {low}: {top} campeón {pt:.3f} | global {top} {wt:.3f} empate {tie:.3f} | ida (en {low}) {low} {a:.3f} E {e_:.3f} {top} {c_:.3f} goles {gl:.2f}-{gt:.2f}')
    rng=np.random.default_rng(3);A=[]
    for i in range(400):
        g0={t:(rng.poisson(GF[t][0]),rng.poisson(GF[t][1])) for t in GF};A.append(final(top,low,N=20000,seed=i,GFx=g0)[0])
    print('  80%',np.percentile(A,[10,90]).round(3))
# Chivas avanza esta noche: 75.7% (fijado 4 dic). P(Cruz Azul campeón) total
pc1=final('Chivas','Cruz Azul')[0];pc2=final('Cruz Azul','Monterrey')[0]
print('P(CAZ campeón) antes de Chivas–MTY',round(.757*(1-pc1)+.243*pc2,3))
# Regresión a la media: Chivas GC 15 vs esperado; Cruz Azul GF 37 (máximo) vs promedio liga
for t in ['Chivas','Cruz Azul','Monterrey']:print(t,'GF/p',round(GF[t][0]/17,2),'GC/p',round(GF[t][1]/17,2),'dif',GF[t][0]-GF[t][1])
print('MU',round(MU,3),'goles/equipo/partido',round(MU/2,2))
