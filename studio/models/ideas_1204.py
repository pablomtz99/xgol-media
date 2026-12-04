"""Ideas 4 dic. Sin xgol-data (repo no adjunto a la sesión).
NBA: Modelo NBA v1 simplificado: calidad=(n·dif+16·0.9·(W25−41)/2.7)/(n+16); local +2; σ 14.7. W25 de nba_srs_1119.py (BOS 56, DET 60, MEM 25, POR 42).
 BOS 14-8 PPG 111.0/103.0 (+8.0), DET 14-7 111.5/105.6 (+5.9) (hoopsnightly, act. 3 dic). Copa NBA cuartos sáb 5 dic 19:30 ET (18:30 CDMX), Detroit. 2 días de descanso ambos.
 DET: Cunningham fuera 5 seguidos, con meta de volver el sábado (LWOS; casino.org); Duren, Okorie, Prince fuera. BOS sin bajas listadas. H2H: DET ganó 4 de 5 (hoopsnightly).
 MEM 15-8 (nba-grid hasta 2 dic; 5-5 casa, 10-3 fuera) dif +7.0 = (+7.7·22 − 8)/23 (hoopsnightly 1 dic + 89-97 en DET). POR 15-7 +6.4 (tracker 4 dic). Sáb 5 dic 22:00 ET (21:00 CDMX), Portland.
 POR: Lillard (pantorrilla) en duda/fuera, Sharpe fuera; MEM: Grant, Pippen Jr., GG Jackson, Boozer fuera; Edey regresando (LWOS; casino.org).
Premier J14 sáb 5 dic 12:30 GMT (6:30 CDMX), Stamford Bridge: Chelsea (8.º, 6-1-6, 24-24, 19) vs Liverpool (3.º, 7-4-2, 21-12, 25). Tabla VAVEL 3 dic (= fpldave). Liverpool sin ganar en sus últimas 5 visitas de liga a Stamford Bridge (Sports Mole).
Liga MX vuelta dom 6 dic 20:00 CDMX, Akron: Chivas vs Monterrey, ida 0-0. Empate global → Chivas (mejor ubicado)."""
import numpy as np, io, contextlib, importlib.util, os
from scipy.stats import norm, binom, fisher_exact, poisson
D=os.path.dirname(os.path.abspath(__file__))
def load(f):
    spec=importlib.util.spec_from_file_location(f,os.path.join(D,f+'.py'))
    with contextlib.redirect_stdout(io.StringIO()):
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
K,H,SIG=16,2.0,14.7
W25={'Celtics':56,'Pistons':60,'Grizzlies':25,'Trail Blazers':42}
T={'Celtics':(14,8,8.0),'Pistons':(14,7,5.9),'Grizzlies':(15,8,7.0),'Trail Blazers':(15,7,6.4)}
q={t:((w+l)*d+K*.9*(W25[t]-41)/2.7)/(w+l+K) for t,(w,l,d) in T.items()}
rng=np.random.default_rng(1204)
def game(a,h,adj=0):
    m=q[h]-q[a]+H+adj;p=norm.cdf(m/SIG);n1,n2=sum(T[h][:2]),sum(T[a][:2])
    Q=rng.normal(q[h],SIG/np.sqrt(n1+K),200000)-rng.normal(q[a],SIG/np.sqrt(n2+K),200000)+H+adj
    return m,p,np.percentile(norm.cdf(Q/SIG),[10,90])
print('calidad',{k:round(v,2) for k,v in q.items()})
for a,h in [('Celtics','Pistons'),('Grizzlies','Trail Blazers')]:
    m,p,ci=game(a,h);print(f'{a}@{h}: margen local {m:.1f} P(local) {p:.3f} 80% {ci.round(3)}')
    ms=T[h][2]-T[a][2]+H;print('  solo 2026-27 margen',round(ms,1),'P',round(norm.cdf(ms/SIG),3))
for adj in [-3,-5]:print(' DET sin Cunningham',adj,'P(DET)',round(norm.cdf((q['Pistons']-q['Celtics']+H+adj)/SIG),3))
for adj in [-2,-4]:print(' POR sin Lillard',adj,'P(POR)',round(norm.cdf((q['Trail Blazers']-q['Grizzlies']+H+adj)/SIG),3))
for t,(w,l,d) in T.items():
    n=w+l;pe=min(max(.5+.0325*d,.02),.98);print(f'{t}: {w}-{l} dif {d:+.1f} vict esperadas {pe*n:.1f} P(≤{w}) {binom.cdf(w,n,pe):.3f} P(≥{w}) {binom.sf(w-1,n,pe):.3f} | nivel 25-26 {(W25[t]-41)/2.7:+.1f} z cambio {(d-(W25[t]-41)/2.7)/(12.5/np.sqrt(n)):.2f}')
print('MEM casa 5-5 vs fuera 10-3 Fisher p',round(fisher_exact([[5,5],[10,3]])[1],3))
# BOS defensa: 103.0 permitidos, 1.º. Ataque 111.0 (20.º). DET 4 de 5 vs BOS: con P~0.5 cada uno
print('P(≥4 de 5 | 50%)',round(binom.sf(3,5,.5),3),'| con P(DET) 0.55',round(binom.sf(3,5,.55),3))
# Premier
e=load('europa_v0_1127')
PL={'Arsenal':(13,9,3,1,20,10,30),'Man City':(13,8,2,3,26,16,26),'Liverpool':(13,7,4,2,21,12,25),'Brighton':(13,7,2,4,26,10,23),'Bournemouth':(13,6,4,3,20,15,22),
'Brentford':(13,5,6,2,25,12,21),'Leeds':(13,5,5,3,17,11,20),'Chelsea':(13,6,1,6,24,24,19),'Newcastle':(13,5,4,4,18,19,19),'Hull':(13,4,6,3,17,14,18),
'Tottenham':(12,5,3,4,14,11,18),'Aston Villa':(13,4,6,3,18,20,18),'Everton':(13,4,5,4,14,17,17),'Coventry':(13,5,0,8,15,24,15),'Nottingham Forest':(13,3,4,6,13,18,13),
'Ipswich':(13,3,3,7,17,26,12),'Fulham':(12,2,5,5,12,15,11),'Sunderland':(13,2,3,8,9,21,9),'Man Utd':(13,1,5,7,15,29,8),'Crystal Palace':(13,2,1,10,15,32,7)}
assert all(v[1]*3+v[2]==v[6] and sum(v[1:4])==v[0] for v in PL.values());print('GF',sum(v[4] for v in PL.values()),'GC',sum(v[5] for v in PL.values()))
print('mu',round(e.mu(PL),3));e.report(PL,'Chelsea','Liverpool')
lh,la,pw,pd_,pl,x,y=e.match(PL,'Chelsea','Liverpool')
print('ambos anotan',((x>0)&(y>0)).mean().round(3),'LIV no gana',1-pl.round(3),'P(LIV 0 de 5 visitas | P hoy)',round((1-pl)**5,3))
# incertidumbre: remuestreo Poisson de GF/GC
A=[]
r2=np.random.default_rng(5)
for i in range(1500):
    P2=dict(PL)
    for t in ['Chelsea','Liverpool']:v=PL[t];P2[t]=(v[0],v[1],v[2],v[3],r2.poisson(v[4]),r2.poisson(v[5]),v[6])
    A.append(e.match(P2,'Chelsea','Liverpool',N=20000,seed=i)[4])
print('80% P(LIV)',np.percentile(A,[10,90]).round(3))
print('Chelsea puntos vs goles');e.pts_vs_goals(PL,'Chelsea');print('Liverpool');e.pts_vs_goals(PL,'Liverpool')
r={k:(v[4]-v[5])/(v[0]+8) for k,v in PL.items()};R=sorted(r,key=r.get,reverse=True);print('rango fuerza CHE',R.index('Chelsea')+1,'LIV',R.index('Liverpool')+1)
# Liga MX vuelta
mm=load('ligamx_j17_1119');MU=mm.MU;GF={'Chivas':(27,15),'Monterrey':(29,25)};K2=8;rr={t:(GF[t][0]-GF[t][1])/(17+K2) for t in GF};b=2/MU
def vuelta(mty_adj=1.0,N=400000,seed=1206,HA=.35):
    g=np.random.default_rng(seed);d=rr['Chivas']-rr['Monterrey']
    c=g.poisson(MU/2*np.exp(b*d/2+HA/MU),N);m=g.poisson(MU/2*np.exp(-b*d/2-HA/MU)*mty_adj,N);return c,m
c,m=vuelta();adv=c>=m;print(f'Chivas–MTY vuelta: CHV gana {(c>m).mean():.3f} empate {(c==m).mean():.3f} MTY {(c<m).mean():.3f} | Chivas avanza {adv.mean():.3f} | goles esp {c.mean():.2f}-{m.mean():.2f} | MTY necesita ganar; 0-0 vuelta {((c==0)&(m==0)).mean():.3f}')
c2,m2=vuelta(.85);print(' con bajas MTY (−15% ataque):',(c2>=m2).mean().round(3))
A=[]
for i in range(1500):
    g=r2;gg={t:(g.poisson(GF[t][0]),g.poisson(GF[t][1])) for t in GF};x={t:(gg[t][0]-gg[t][1])/(17+K2) for t in gg};d=x['Chivas']-x['Monterrey']
    cc=g.poisson(MU/2*np.exp(b*d/2+.35/MU),20000);mmm=g.poisson(MU/2*np.exp(-b*d/2-.35/MU),20000);A.append((cc>=mmm).mean())
print(' 80% Chivas avanza',np.percentile(A,[10,90]).round(3),'| antes de la ida 0.681')
print(' Chivas recibe 0 en vuelta',(m==0).mean().round(3),'| Chivas GC 15 en 17 (0.88/p) vs liga',round(MU/2,2),'| invicto visita; en casa?')
