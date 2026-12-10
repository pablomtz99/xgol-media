"""UCL tras J6 (8–9 dic). Resultados J6: UEFA.com, Ahram, ParisFans (coinciden los 18). Tabla de control: ESPN (puntos y diferencia). Calendario J7 (19–20 ene) y J8 (27 ene): UEFA.com.
(a) Resumen: Barcelona–Man City, probabilidad fijada el 7 dic (portadas_1207): BAR 57.7 / E 18.3 / MCI 24.0, goles 2.60–1.68.
(b) J6 completa con el ajuste J1–J5: SOLO Barça–City se fijó antes; las otras 17 se calculan hoy con datos hasta la J5 (fuera de muestra, pero no fijadas en público).
(c) Monte Carlo J7+J8 con modelo xGol UCL v0.1 reajustado (108 partidos) + bootstrap de parámetros. Desempate: diferencia, goles a favor, azar. Ejecutar desde la raíz."""
import numpy as np, io, contextlib
from scipy.stats import poisson, binom
src=open("studio/models/ucl_j6_1207.py").read().split("# fuera de muestra: J4")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
J6=[("Viking",3,2,"Feyenoord"),("Villarreal",4,2,"Sabah"),("Aston Villa",1,1,"PSG"),("Barcelona",2,1,"Man City"),("Bayern",3,5,"Slavia Praha"),("Man Utd",1,1,"Leipzig"),
("Napoli",2,1,"Club Brugge"),("Roma",0,0,"Sporting CP"),("AEK Athens",3,3,"Galatasaray"),("Real Betis",0,0,"Como"),("Slovan Bratislava",0,3,"Shakhtar"),("Arsenal",2,4,"Real Madrid"),
("Liverpool",1,2,"Porto"),("Dortmund",2,1,"Inter"),("PSV",1,1,"Atlético"),("Stuttgart",0,1,"Lille"),("LASK",2,2,"Fenerbahçe"),("Lens",4,0,"Bodø/Glimt")]
full5=fit(np.arange(90));B6=[];U6=[];hit=0;pf=[];eg=0
for g in J6:
    l=lam_(full5,g[0],g[3]);pr=p3(*l);o=o_(g);B6.append(((pr-o)**2).sum());U6.append(((1/3-o)**2).sum());hit+=pr.argmax()==o.argmax();pf.append(pr.max());eg+=sum(l)
    print(f' {g[0]} {g[1]}-{g[2]} {g[3]}: {pr.round(2)} Brier {B6[-1]:.2f}')
print('J6 n18 Brier',np.mean(B6).round(3),'uniforme',np.mean(U6).round(3),'aciertos',hit,'esp',np.sum(pf).round(1),'goles esp',round(eg,1),'reales',sum(g[1]+g[2] for g in J6))
l=lam_(full5,'Barcelona','Man City');print('BAR-MCI',p3(*l).round(3),'P(2-1 exacto)',round(poisson.pmf(2,l[0])*poisson.pmf(1,l[1]),3),'P(total≤3)',round(poisson.cdf(3,sum(l)),3),'Brier3',round(((p3(*l)-[1,0,0])**2).sum(),3),'Brier bin',round((1-p3(*l)[0])**2,3))
print('P(BAR ≤2 goles)',round(poisson.cdf(2,l[0]),3),'P(MCI≤1)',round(poisson.cdf(1,l[1]),3))
G=G+J6;n108=len(G);assert n108==108
H=np.array([ix[g[0]] for g in G]);A=np.array([ix[g[3]] for g in G]);X=np.array([g[1] for g in G]);Y=np.array([g[2] for g in G])
br=[];bu=[];ht=0;pp_=[]
for lo,hi in [(54,72),(72,90),(90,108)]:
    q=fit(np.arange(lo))
    for g in G[lo:hi]:
        pr=p3(*lam_(q,g[0],g[3]));o=o_(g);br.append(((pr-o)**2).sum());bu.append(((1/3-o)**2).sum());ht+=pr.argmax()==o.argmax();pp_.append(pr.max())
br=np.array(br);bu=np.array(bu);rng=np.random.default_rng(1210);bs=[(br-bu)[rng.integers(0,54,54)].mean() for _ in range(10000)]
print('OOS J4–J6 n54 Brier',br.mean().round(3),'uniforme',bu.mean().round(3),'aciertos',ht,'esp',np.sum(pp_).round(1),'P(mejora)',np.mean(np.array(bs)<0).round(3))
N_=len(T);pts=np.zeros(N_);gd=np.zeros(N_);gf=np.zeros(N_)
for h_,x,y,a_ in G:
    i,j=ix[h_],ix[a_];gd[i]+=x-y;gd[j]+=y-x;gf[i]+=x;gf[j]+=y;pts[i]+=3*(x>y)+(x==y);pts[j]+=3*(y>x)+(x==y)
ESPN={'Real Madrid':(18,12),'Barcelona':(15,12),'PSG':(14,15),'Como':(13,14),'Real Betis':(13,4),'Dortmund':(13,3),'Liverpool':(12,6),'Sporting CP':(11,4),'Arsenal':(11,3),'Aston Villa':(10,5),'Man City':(10,4),'Galatasaray':(10,0),'Inter':(9,3),'Porto':(9,1),'Club Brugge':(9,0),'Villarreal':(9,-3),'Fenerbahçe':(9,-4),'Bayern':(8,4),'Atlético':(8,1),'Man Utd':(8,0),'Shakhtar':(7,2),'LASK':(7,0),'Stuttgart':(7,0),'Viking':(7,-2),'Napoli':(7,-4),'Leipzig':(7,-4),'Lille':(7,-4),'Bodø/Glimt':(7,-8),'Roma':(6,2),'Lens':(6,-10),'PSV':(5,-5),'Slavia Praha':(4,-3),'AEK Athens':(4,-7),'Feyenoord':(3,-9),'Sabah':(3,-11),'Slovan Bratislava':(0,-21)}
assert len(ESPN)==36
for t,v in ESPN.items():
    if (pts[ix[t]],gd[ix[t]])!=v: print('  OJO no cuadra',t,pts[ix[t]],gd[ix[t]],'ESPN',v)
F=[("AEK Athens","Roma"),("Aston Villa","Dortmund"),("Bodø/Glimt","Atlético"),("Galatasaray","Feyenoord"),("Inter","Liverpool"),("Lille","Slovan Bratislava"),("Porto","Slavia Praha"),("Real Madrid","LASK"),("Stuttgart","Club Brugge"),
("Real Betis","Arsenal"),("Como","PSG"),("Fenerbahçe","Villarreal"),("Leipzig","Shakhtar"),("Lens","Man City"),("Man Utd","Bayern"),("Sabah","Napoli"),("Sporting CP","Barcelona"),("Viking","PSV"),
("Arsenal","Sabah"),("Atlético","Fenerbahçe"),("Barcelona","Como"),("Bayern","Real Betis"),("Club Brugge","Bodø/Glimt"),("Feyenoord","Leipzig"),("Liverpool","Lens"),("Man City","Sporting CP"),("Napoli","Viking"),("PSG","Galatasaray"),("PSV","Stuttgart"),("Shakhtar","Real Madrid"),("Roma","Lille"),("Slovan Bratislava","Inter"),("LASK","Porto"),("Villarreal","Man Utd"),("Slavia Praha","Aston Villa"),("Dortmund","AEK Athens")]
assert len(F)==36 and all(sum(t in f for f in F)==2 for t in T)
full=fit(np.arange(108))
def sim(pp,N,rng):
    P=np.tile(pts,(N,1));D=np.tile(gd,(N,1));S=np.tile(gf,(N,1));W={}
    for h_,a_ in F:
        l1,l2=lam_(pp,h_,a_);x=rng.poisson(l1,N);y=rng.poisson(l2,N);i,j=ix[h_],ix[a_]
        P[:,i]+=3*(x>y)+(x==y);P[:,j]+=3*(y>x)+(x==y);D[:,i]+=x-y;D[:,j]+=y-x;S[:,i]+=x;S[:,j]+=y
    k=P*1e6+D*1e3+S+rng.random(P.shape)*.5;return (-k).argsort(1).argsort(1)+1,P
R=[];PP=[];per=[]
for b in range(300):
    pp=fit(rng.integers(0,108,108));r,P=sim(pp,1000,rng);R.append(r);PP.append(P);per.append([(r<=8).mean(0),(r<=24).mean(0)])
R=np.vstack(R);PP=np.vstack(PP);per=np.array(per);r0,_=sim(full,200000,rng)
sh=lambda t:(t,int(pts[ix[t]]),int(gd[ix[t]]),'top8',round((r0[:,ix[t]]<=8).mean(),3),'con incert.',round((R[:,ix[t]]<=8).mean(),3),'80%',np.percentile(per[:,0,ix[t]],[10,90]).round(2),'top24',round((r0[:,ix[t]]<=24).mean(),3))
for t in sorted(T,key=lambda t:-(r0[:,ix[t]]<=8).mean())[:22]: print(sh(t))
for p_ in range(13,19):
    m=PP==p_;print('puntos',p_,'→ P(top8)',round((R[m]<=8).mean(),3),'n',m.sum())
for t in ['Arsenal','Man City','Bayern','Barcelona','Liverpool']:
    i=ix[t];m=PP[:,i]==pts[i]+6;print(t,'si gana los 2: P(top8)',round((R[m,i]<=8).mean(),3),'P(gana los 2)',round(m.mean(),3))
    print('   rivales',[(h_,a_,p3(*lam_(full,h_,a_)).round(2)) for h_,a_ in F if t in (h_,a_)])
