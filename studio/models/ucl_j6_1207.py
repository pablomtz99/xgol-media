"""UCL J6 mar 8 dic 14:00 CDMX (20:00 GMT, Sports Mole/Khel Now): Barcelona–Man City, Spotify Camp Nou. Modelo xGol UCL v0.1 (ucl_model_v01_1104.py) ajustado con J1–J5 (90 partidos).
J5 martes (ParisFans 2026-12-06; Como 1-0 AEK según okgbest y ParisFans tabla — ParisFans resultados dice 1-1; se usa 1-0, cuadra con GF/GC de la tabla). J5 miércoles: resumen_1126.py (Yahoo, Sporting Tribune).
Tabla tras J5: okgbest + Goal.com (BAR 4.º 4-0-1 18-7, MCI 8.º 3-1-1 14-9). Bajas BAR: Yamal, De Jong, Christensen, Bardghji, Espart; Pedri duda (Goal). MCI sin bajas (Khel Now).
Forma: BAR 5 victorias seguidas; MCI 1 victoria en 5 (4 empates). Ejecutar desde la raíz."""
import numpy as np, io, contextlib
from scipy.stats import poisson, binom
src=open("studio/models/ucl_j5_1123.py").read().split("W=[(\"Arsenal\"")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
J5=[("Bodø/Glimt",1,0,"LASK"),("Galatasaray",1,0,"Aston Villa"),("Arsenal",1,1,"Dortmund"),("Como",1,0,"AEK Athens"),("Feyenoord",0,1,"Porto"),
    ("Man City",2,2,"Napoli"),("Leipzig",3,1,"Lens"),("Real Madrid",5,1,"PSV"),("Slovan Bratislava",0,2,"Real Betis"),
    ("Sabah",1,4,"Barcelona"),("Slavia Praha",0,1,"Villarreal"),("Atlético",2,0,"Viking"),("Club Brugge",0,3,"Liverpool"),("Inter",2,0,"Stuttgart"),
    ("Lille",2,1,"Bayern"),("PSG",2,2,"Roma"),("Shakhtar",0,1,"Fenerbahçe"),("Sporting CP",2,2,"Man Utd")]
for g in J5: assert g[0] in ix and g[3] in ix, g
G=G+J5;assert len(G)==90
H=np.array([ix[g[0]] for g in G]); A=np.array([ix[g[3]] for g in G]); X=np.array([g[1] for g in G]); Y=np.array([g[2] for g in G])
def gfga(t,GG):
    return sum(g[1] for g in GG if g[0]==t)+sum(g[2] for g in GG if g[3]==t), sum(g[2] for g in GG if g[0]==t)+sum(g[1] for g in GG if g[3]==t)
print('check GF-GC BAR',gfga('Barcelona',G),'MCI',gfga('Man City',G),'(tabla 18-7, 14-9)')
# fuera de muestra: J4 con J1–J3 y J5 con J1–J4
br=[];bu=[];hit=0;nn=0;P5=[];O5=[]
for lo,hi in [(54,72),(72,90)]:
    pp=fit(np.arange(lo))
    for g in G[lo:hi]:
        pr=p3(*lam_(pp,g[0],g[3]));o=o_(g);br.append(((pr-o)**2).sum());bu.append(((np.ones(3)/3-o)**2).sum());hit+=pr.argmax()==o.argmax();nn+=1;P5.append(pr.max());O5.append(pr.argmax()==o.argmax())
br=np.array(br);bu=np.array(bu);print("OOS J4+J5 n",nn,'Brier',br.mean().round(3),'uniforme',bu.mean().round(3),'aciertos',hit,'esperados',np.sum(P5).round(1))
rng=np.random.default_rng(1207);d=br-bu;bs=[d[rng.integers(0,nn,nn)].mean() for _ in range(5000)];print(' P(mejora vs uniforme)',(np.array(bs)<0).mean().round(3))
full=fit(np.arange(90));a,d_,c,h,ba,bd=unpack(full);att=ba*z+a;de=bd*z+d_
rkA=sorted(T,key=lambda t:-att[ix[t]]);rkD=sorted(T,key=lambda t:-de[ix[t]])
x,y='Barcelona','Man City';l=lam_(full,x,y);pt=p3(*l)
B=[];LL=[]
for b in range(400):
    idx=rng.integers(0,90,90);pp=fit(idx);B.append(p3(*lam_(pp,x,y)));LL.append(lam_(pp,x,y))
B=np.array(B);lo=np.percentile(B,10,0);hi=np.percentile(B,90,0)
print(f'{x}-{y} L/E/V {pt.round(3)} goles {np.round(l,2)} total {sum(l):.2f} | 80% L {lo[0]:.2f}-{hi[0]:.2f} E {lo[1]:.2f}-{hi[1]:.2f} V {lo[2]:.2f}-{hi[2]:.2f}')
print(' rk ataque',rkA.index(x)+1,rkA.index(y)+1,'rk defensa',rkD.index(x)+1,rkD.index(y)+1,'| ataque',att[ix[x]].round(2),att[ix[y]].round(2),'defensa',de[ix[x]].round(2),de[ix[y]].round(2))
# Monte Carlo marcador
N=400000;gx=rng.poisson(l[0],N);gy=rng.poisson(l[1],N);tot=gx+gy
print(' P(3+ goles)',(tot>=3).mean().round(3),'P(ambos anotan)',((gx>0)&(gy>0)).mean().round(3),'marcador más probable',max(((i,j) for i in range(6) for j in range(6)),key=lambda ij:poisson.pmf(ij[0],l[0])*poisson.pmf(ij[1],l[1])))
# goles por partido UCL de cada uno vs esperado por el modelo (ajustado por rival): real − esperado
for t in [x,y]:
    e=0;r=0
    for g in G:
        if g[0]==t: e+=lam_(full,g[0],g[3])[0];r+=g[1]
        if g[3]==t: e+=lam_(full,g[0],g[3])[1];r+=g[2]
    print(t,'GF real',r,'GF esperado (ajustado por rival, mismo ajuste)',round(e,1))
# Prueba: Man City 4 empates en 5 (todas comps) — si P(empate) ~ 0.25 por partido
print(' MCI ≥4 empates en 5 a p=0.25:',round(binom.sf(3,5,.25),4),'| a p=0.27',round(binom.sf(3,5,.27),4))
# Racha BAR 5 seguidas: no entra al modelo (solo UCL); sensibilidad: BAR sin Yamal y De Jong → ataque −10%
for k in [0.9,0.8]:
    l2=(l[0]*k,l[1]);print(f' sensibilidad ataque BAR ×{k}: L/E/V',p3(*l2).round(3))
