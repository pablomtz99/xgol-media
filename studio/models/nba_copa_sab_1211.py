"""NBA vie 11 dic: Final Copa NBA, Spurs (20-5, +10.6) vs Celtics (16-8, +8.6), 19:00 CDMX, Indianápolis (neutral; ESPN, Bleacher Report).
Sáb 12 dic: 8 partidos (teamcalendar, Sports Media Watch). Récords y diferencial: tabla ESPN (antes de jugarse el 10 dic); DET y PHI actualizados con 110-93.
Modelo NBA v1 simplificado (como nba_det_phi_1210.py): calidad=(n·dif+16·0.9·(V25−41)/2.7)/(n+16); local +2; σ 14.7. V25 de nba_srs_1119.py.
Bajas = SUPUESTO en puntos (fuente secundaria; confirmar con reporte oficial): MIN sin Edwards −4; ORL sin Banchero −3; GSW sin Butler −3; ATL sin McCollum −2; POR sin Holiday/Lillard −2; MIL sin Turner −1.5; MIA Antetokounmpo duda −1.5; SAS Wembanyama duda (escenarios)."""
import numpy as np
from scipy.stats import norm,binom,pearsonr
W25={"ATL":46,"BOS":56,"BKN":20,"CHA":44,"CHI":31,"CLE":52,"DAL":26,"DEN":54,"DET":60,"GSW":37,"HOU":52,"IND":19,"LAC":42,"LAL":53,"MEM":25,"MIA":43,"MIL":32,"MIN":49,"NOP":26,"NYK":53,"OKC":64,"ORL":45,"PHI":45,"PHX":45,"POR":45,"SAC":30,"SAS":62,"TOR":45,"UTA":17,"WAS":18}
import re
src=open('studio/models/nba_srs_1119.py').read();w=eval(re.search(r'W25=(\{.*?\})',src,re.S).group(1))
nm={"Hawks":"ATL","Celtics":"BOS","Nets":"BKN","Hornets":"CHA","Bulls":"CHI","Cavaliers":"CLE","Mavericks":"DAL","Nuggets":"DEN","Pistons":"DET","Warriors":"GSW","Rockets":"HOU","Pacers":"IND","Clippers":"LAC","Lakers":"LAL","Grizzlies":"MEM","Heat":"MIA","Bucks":"MIL","Timberwolves":"MIN","Pelicans":"NOP","Knicks":"NYK","Thunder":"OKC","Magic":"ORL","76ers":"PHI","Suns":"PHX","Trail Blazers":"POR","Kings":"SAC","Spurs":"SAS","Raptors":"TOR","Jazz":"UTA","Wizards":"WAS"}
W25={nm[k]:v for k,v in w.items()};assert len(W25)==30
S='''SAS 20-5 10.6;MIN 18-6 9.3;HOU 18-5 9.3;BOS 16-8 8.6;MEM 16-9 6.3;LAL 18-5 5.6;POR 15-8 5.5;DET 15-8 5.52;NYK 12-11 3.0;ATL 14-9 2.6;OKC 11-12 1.7;PHI 18-7 0.86;TOR 9-13 1.1;MIA 14-8 0.1;DEN 12-9 -0.4;CLE 10-13 -0.7;DAL 12-10 -0.7;GSW 12-10 -0.8;IND 9-14 -1.4;ORL 11-10 -1.5;PHX 10-12 -1.8;UTA 6-18 -5.3;LAC 5-17 -5.6;BKN 7-15 -6.0;WAS 8-15 -6.2;NOP 7-17 -6.4;CHI 8-14 -6.5;CHA 5-16 -8.0;MIL 5-19 -9.5;SAC 2-20 -13.0'''
T={a:(int(b.split('-')[0]),int(b.split('-')[1]),float(c)) for a,b,c in (x.split() for x in S.split(';'))};assert len(T)==30
K,H,SIG=16,2.0,14.7
n=lambda t:T[t][0]+T[t][1]
Q={t:(n(t)*T[t][2]+K*.9*(W25[t]-41)/2.7)/(n(t)+K) for t in T}
se=lambda t:SIG/np.sqrt(n(t)+K)
rng=np.random.default_rng(1211)
def game(h,a,adj=0,home=True,N=200000):
    m=Q[h]-Q[a]+(H if home else 0)+adj;q=m+rng.normal(0,np.hypot(se(h),se(a)),N);return norm.cdf(m/SIG),m,np.percentile(norm.cdf(q/SIG),[10,90])
print('calidad SAS',round(Q['SAS'],2),'BOS',round(Q['BOS'],2),'V25',W25['SAS'],W25['BOS'])
for lab,a in [('completos',0),('SAS sin Wemby −5',-5),('Wemby limitado −2',-2)]:
    p,m,i=game('SAS','BOS',a,home=False);print('Final Copa',lab,'P(SAS)',round(p,3),'margen',round(m,1),'80%',i.round(3))
# Monte Carlo Wemby 50/50 (duda)
N=200000;wemb=rng.random(N)<.5;m=Q['SAS']-Q['BOS']-np.where(wemb,0,5)+rng.normal(0,np.hypot(se('SAS'),se('BOS')),N);sc=m+rng.normal(0,SIG,N)
print('MC Wemby 50%: P(SAS)',(sc>0).mean().round(3),'P(margen ≤5)',(abs(sc)<=5).mean().round(3),'P(SAS por 10+)',(sc>=10).mean().round(3),'P(BOS por 10+)',(sc<=-10).mean().round(3))
# récord vs puntos: victorias esperadas por diferencial
for t in ['SAS','BOS','PHI','MIN','MIA']:
    pg=np.clip(.5+.0325*T[t][2],.02,.98);print(t,T[t][:2],'esperadas por dif',round(pg*n(t),1),'P(≥V)',round(binom.sf(T[t][0]-1,n(t),pg),3))
# ranking: top-2 por calidad?
R=sorted(Q,key=Q.get,reverse=True);print('top calidad',[(t,round(Q[t],2)) for t in R[:6]])
G=[('MEM','MIL',+1.5,'16:00'),('WAS','CHA',0,'18:00'),('PHI','ORL',+3,'18:30'),('CLE','GSW',+3,'19:00'),('MIA','NYK',-1.5,'19:30'),('PHX','MIN',+4,'20:00'),('UTA','DEN',0,'20:30'),('POR','ATL',-2+2,'21:00')]
pf=[];rows=[]
for h,a,adj,hr in G:
    p,m,i=game(h,a,adj);fav=h if p>=.5 else a;pp=max(p,1-p);pf.append(pp);rows.append((hr,a,h,round(p,3),round(m,1),i.round(2)));print(hr,a,'@',h,'P(local)',round(p,3),'margen',round(m,1),'80%',i.round(2),'sin bajas',round(norm.cdf((Q[h]-Q[a]+H)/SIG),3))
pf=np.array(pf);d=np.array([1.])
for q in pf:d=np.convolve(d,[1-q,q])
print('favoritos esperados',pf.sum().round(2),'dist',d.round(3),'P(8/8)',d[-1].round(4),'P(≤5)',d[:6].sum().round(3),'80%',np.searchsorted(d.cumsum(),[.1,.9]))
r=pearsonr([T[t][0]/n(t) for t in T],[T[t][2] for t in T]);print('r récord-dif',round(r[0],3),'p',f'{r[1]:.1e}')
