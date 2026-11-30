"""Liga MX Apertura 2026 semifinales (definidas dom 29): Monterrey–Chivas y Toluca–Cruz Azul. Vueltas en casa del mejor ubicado (Chivas 1.º, Cruz Azul 2.º);
global empatado → avanza el mejor ubicado. Fechas probables (juanfutbol, Publimetro; no oficiales al 30 nov): ida Toluca–Cruz Azul mié 2 dic 21:00; Monterrey–Chivas jue 3 dic 21:00;
vueltas sáb 5 (Cruz Azul–Toluca 21:00) y dom 6 (Chivas–Monterrey 19:07). Mismo modelo que ligamx_semis_1129.py (Modelo xGol Liga MX v0; final con tiempo extra y penales 50/50).
Resultados cuartos: Chivas 4-1 Pachuca (global 5-3), Cruz Azul 2-2 León (6-2) (SI; La Razón)."""
import numpy as np, io, contextlib, importlib.util, os
spec=importlib.util.spec_from_file_location('m',os.path.join(os.path.dirname(os.path.abspath(__file__)),'ligamx_j17_1119.py'))
with contextlib.redirect_stdout(io.StringIO()):
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
MU=m.MU
SEED=['Chivas','Cruz Azul','Toluca','Monterrey'];POS={'Chivas':1,'Cruz Azul':2,'Toluca':5,'Monterrey':6}
GF={'Chivas':(27,15),'Cruz Azul':(37,27),'Toluca':(35,23),'Monterrey':(29,25)}
def run(K=8,HADV=0.35,N=400000,seed=1130):
    rng=np.random.default_rng(seed);r={t:(GF[t][0]-GF[t][1])/(17+K) for t in SEED};b=2/MU;h=HADV/MU
    def leg(H,A):
        d=r[H]-r[A];return rng.poisson(MU/2*np.exp(b*d/2+h),N),rng.poisson(MU/2*np.exp(-b*d/2-h),N)
    def tie(hi,lo):  # hi = mejor ubicado (cierra en casa)
        a1,b1=leg(lo,hi);b2,a2=leg(hi,lo);gh=b1+b2;gl=a1+a2;return gh>=gl,gh,gl,b1,a1
    w1,_,_,i1h,i1l=tie('Chivas','Monterrey');w2,_,_,i2h,i2l=tie('Cruz Azul','Toluca')
    f1=np.where(w1,0,3);f2=np.where(w2,1,2)
    # final: mejor ubicado cierra en casa; tiempo extra + penales
    hi=np.minimum(f1,f2);lo=np.maximum(f1,f2);rv=np.array([r[t] for t in SEED]);d=rv[hi]-rv[lo]
    l1h=rng.poisson(MU/2*np.exp(b*d/2-h));l1l=rng.poisson(MU/2*np.exp(-b*d/2+h))  # ida en casa del peor ubicado (lo local)
    l2h=rng.poisson(MU/2*np.exp(b*d/2+h));l2l=rng.poisson(MU/2*np.exp(-b*d/2-h))
    gh=l1h+l2h;gl=l1l+l2l;e1=rng.poisson(MU/6*np.exp(b*d/2+h));e2=rng.poisson(MU/6*np.exp(-b*d/2-h))
    win=(gh>gl)|((gh==gl)&((e1>e2)|((e1==e2)&(rng.random(N)<.5))));ch=np.where(win,hi,lo)
    return w1,w2,f1,f2,ch,(i1h,i1l,i2h,i2l)
w1,w2,f1,f2,ch,ida=run()
print('Chivas avanza',w1.mean().round(3),'| Cruz Azul avanza',w2.mean().round(3))
for i,t in enumerate(SEED):print(f'{t:10s} final {((f1==i)|(f2==i)).mean():.3f} campeón {(ch==i).mean():.3f}')
u,c=np.unique(np.stack([f1,f2],1),axis=0,return_counts=True)
for x,cc in sorted(zip(map(tuple,u),c),key=lambda z:-z[1]):print(' final',SEED[x[0]],'vs',SEED[x[1]],round(cc/len(ch),3))
# ida: probabilidad de ganar la ida el visitante de vuelta? (local de ida = peor ubicado)
i1h,i1l,i2h,i2l=ida
print('ida MTY–CHV: MTY gana',(i1l>i1h).mean().round(3),'emp',(i1l==i1h).mean().round(3),'CHV gana',(i1h>i1l).mean().round(3))
print('ida TOL–CAZ: TOL gana',(i2l>i2h).mean().round(3),'emp',(i2l==i2h).mean().round(3),'CAZ gana',(i2h>i2l).mean().round(3))
for K,HA in [(0,.35),(16,.35),(8,0),(8,.6)]:
    a,b_,_,_,c_,_=run(K,HA,N=100000,seed=7);print('sens',K,HA,'CHV av',a.mean().round(3),'CAZ av',b_.mean().round(3),{t:round((c_==i).mean(),3) for i,t in enumerate(SEED)})
# Ventaja de posición: cuánto vale el «empate global avanza» para Chivas y Cruz Azul (sin esa regla, empate → 50/50)
rng=np.random.default_rng(3)
p=(ch==0).mean();print('MC se campeón Chivas',round(np.sqrt(p*(1-p)/len(ch)),4))
# Superlíder: Chivas 1.º. Histórico (ligamx_liguilla_1123): superlíder campeón 13 de 59 torneos largos = 22%
from scipy.stats import binomtest
print('superlíder campeón 13/59',round(13/59,3),'IC95',[round(x,3) for x in binomtest(13,59).proportion_ci()])
# Cuánto pesa la regla del mejor ubicado: P(global empatado)
rng=np.random.default_rng(5);N=400000;r={t:(GF[t][0]-GF[t][1])/(17+8) for t in SEED};b=2/MU;h=.35/MU
def leg2(H,A):
    d=r[H]-r[A];return rng.poisson(MU/2*np.exp(b*d/2+h),N),rng.poisson(MU/2*np.exp(-b*d/2-h),N)
for hi,lo in [('Chivas','Monterrey'),('Cruz Azul','Toluca')]:
    a1,b1=leg2(lo,hi);b2,a2=leg2(hi,lo);gh=b1+b2;gl=a1+a2
    print(hi,'gana global',(gh>gl).mean().round(3),'empate global',(gh==gl).mean().round(3),'pierde',(gh<gl).mean().round(3))
print('fuerza (dif. goles encogida)',{t:round(v,3) for t,v in r.items()},'MU',round(MU,3))
