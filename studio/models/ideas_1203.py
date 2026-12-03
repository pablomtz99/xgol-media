"""Ideas 3 dic. Sin xgol-data (repo no adjunto). NBA: Modelo NBA v1 simplificado (como nba_mem_det_1202.py): calidad=(n·dif+16·0.9·(V25−41)/2.7)/(n+16); local +2; σ 14.7.
Récords y puntos a favor/en contra: Standings Today (3 dic, 8:00 ET); cotejado con HoopLife (2 dic) y ESPN (SAS +11.2 dif, #1). V25 de nba_okc_mil_1128.py.
Contexto (Sportsmole 3 dic; Hoops Nightly; iHeart; SI): PHI–ATL Copa NBA cuartos vie 4 dic 19:00 ET (18:00 CDMX), ambos 1 día de descanso. SAS–DAL vie 4 dic 21:30 ET (20:30 CDMX), 1 día de descanso ambos.
CLE–CHI jue 3 dic 20:00 ET (19:00 CDMX): CLE 4 derrotas seguidas, CHI 4 victorias; Mobley fuera, Harden duda (enfermedad); CHI sin Powell ni Wilson. Descanso: fuentes no coinciden → igual para ambos (supuesto).
Liga MX vuelta sáb 5 dic 21:00 CDMX, Estadio Banorte: Toluca 2-1 en la ida; empate global → Cruz Azul (mejor ubicado). Toluca dividirá plantel por Copa Intercontinental (Mohamed, 30 nov; Infobae/Medrano: 11 viajan)."""
import numpy as np, io, contextlib, importlib.util, os
from scipy.stats import norm, binom, fisher_exact
D=os.path.dirname(os.path.abspath(__file__))
V25={'76ers':45,'Hawks':46,'Spurs':62,'Mavericks':26,'Cavaliers':52,'Bulls':31}
S={'76ers':(18,5,2612,2564,10,3,8,2),'Hawks':(13,8,2422,2357,5,4,8,4),'Spurs':(18,5,2698,2456,10,3,8,2),'Mavericks':(12,9,2341,2351,7,4,5,5),
   'Cavaliers':(9,12,2456,2471,7,5,2,7),'Bulls':(8,12,2326,2430,4,6,4,6)}
K,H,SIG=16,2.0,14.7
def info(t):
    w,l,pf,pa,*_=S[t];n=w+l;d=(pf-pa)/n;prev=0.9*(V25[t]-41)/2.7;q=(n*d+K*prev)/(n+K);return n,d,prev,q
rng=np.random.default_rng(1203)
def game(away,home,adj=0.0,lab=''):
    na,da,pa_,qa=info(away);nh,dh,ph,qh=info(home);m=qh-qa+H+adj;p=norm.cdf(m/SIG)
    Q=rng.normal(qh,SIG/np.sqrt(nh+K),200000)-rng.normal(qa,SIG/np.sqrt(na+K),200000)+H+adj
    lo,hi=np.percentile(norm.cdf(Q/SIG),[10,90]);print(f'{away}@{home} {lab}: calidad {away} {qa:.2f} {home} {qh:.2f} margen local {m:.1f} P(local) {p:.3f} 80% {lo:.2f}–{hi:.2f}')
    return p
print('=== diferencial y regresión ===')
for t in S:
    w,l,pf,pa,hw,hl,aw,al=S[t];n,d,prev,q=info(t);pe=min(max(0.5+0.0325*d,.02),.98)
    z=(d-prev/0.9*1)/(12.5/np.sqrt(n))
    print(f'{t}: {w}-{l} dif {d:+.2f} pf {pf/n:.1f} pa {pa/n:.1f} | nivel 25-26 {(V25[t]-41)/2.7:+.1f} | calidad {q:+.2f} | vict esperadas por dif {pe*n:.1f} P(≥{w}) {binom.sf(w-1,n,pe):.4f} P(≤{w}) {binom.cdf(w,n,pe):.3f} | cambio vs 25-26 z {(d-(V25[t]-41)/2.7)/(12.5/np.sqrt(n)):.2f}')
print('=== partidos ===')
p1=game('76ers','Hawks');game('76ers','Hawks',adj=0,lab='(solo 2026-27)')
na,da,_,_=info('76ers');nh,dh,_,_=info('Hawks');print(' solo 2026-27 margen ATL',round(dh-da+H,1),'P',round(norm.cdf((dh-da+H)/SIG),3))
for a in [-2,2]:print(' sens PHI sin Embiid/LeBron? ajuste ATL',a,'P(ATL)',round(norm.cdf((info('Hawks')[3]-info('76ers')[3]+H+a)/SIG),3))
p2=game('Spurs','Mavericks');print(' P(SAS)',round(1-p2,3))
for a in [2,4]:print(' sens Castle fuera +',a,'a DAL: P(SAS)',round(1-norm.cdf((info('Mavericks')[3]-info('Spurs')[3]+H+a)/SIG),3))
p3=game('Cavaliers','Bulls');print(' P(CLE)',round(1-p3,3))
for a in [2,4]:print(' sens CLE sin Mobley/Harden: +',a,'a CHI P(CLE)',round(1-norm.cdf((info('Bulls')[3]-info('Cavaliers')[3]+H+a)/SIG),3))
# rachas: CHI 4 seguidas / CLE 4 derrotas: lab xGol NBA arranque r=0.40; prueba: racha de 4 dada calidad
for t,win in [('Bulls',True),('Cavaliers',False)]:
    q=info(t)[3];pg=norm.cdf(q/SIG);pr=pg if win else 1-pg;print(f' {t} P(4 seguidas {"ganadas" if win else "perdidas"} | calidad) {pr**4:.3f}')
    Sx=rng.random((200000,S[t][0]+S[t][1]))<pr;run=np.zeros(200000);cur=np.zeros(200000)
    for j in range(Sx.shape[1]):cur=np.where(Sx[:,j],cur+1,0);run=np.maximum(run,cur)
    print(f'   P(alguna racha ≥4 en {Sx.shape[1]}) {(run>=4).mean():.3f}')
print(' CLE casa 7-5 vs fuera 2-7 Fisher p',round(fisher_exact([[7,5],[2,7]])[1],3))
print(' PHI 18-5 vs esperado; ATL vs PHI cerrados?')
