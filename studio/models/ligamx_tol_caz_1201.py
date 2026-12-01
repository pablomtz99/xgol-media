"""Liga MX Apertura 2026, semifinal ida: Toluca (5.º, 27 pts) vs Cruz Azul (2.º, 32), mié 2 dic 20:00 CDMX, Nemesio Diez (Claro Sports, 30 nov). Vuelta sáb 5, 21:00, Banorte.
Global empatado → avanza Cruz Azul (mejor ubicado). Modelo xGol Liga MX v0 (ligamx_semis_1130.py): dif. de goles encogida (K=8), Poisson, localía +0.35. 400,000 series.
Pruebas: P(avanza | marcador de la ida) (Monte Carlo); valor de la regla del mejor ubicado; sensibilidad por altura (localía 0.35 → 0.60 en Toluca, supuesto, sin dato histórico propio verificado)."""
import numpy as np, io, contextlib, importlib.util, os
spec=importlib.util.spec_from_file_location('m',os.path.join(os.path.dirname(os.path.abspath(__file__)),'ligamx_j17_1119.py'))
with contextlib.redirect_stdout(io.StringIO()):
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
MU=m.MU;GF={'Cruz Azul':(37,27),'Toluca':(35,23)}
def sim(HA1=.35,HA2=.35,K=8,N=400000,seed=1201):
    rng=np.random.default_rng(seed);r={t:(GF[t][0]-GF[t][1])/(17+K) for t in GF};b=2/MU
    d=r['Toluca']-r['Cruz Azul']
    t1=rng.poisson(MU/2*np.exp(b*d/2+HA1/MU),N);c1=rng.poisson(MU/2*np.exp(-b*d/2-HA1/MU),N)
    c2=rng.poisson(MU/2*np.exp(-b*d/2+HA2/MU),N);t2=rng.poisson(MU/2*np.exp(b*d/2-HA2/MU),N)
    return t1,c1,t2,c2
t1,c1,t2,c2=sim();adv=(c1+c2)>=(t1+t2)
print('ida: TOL',(t1>c1).mean().round(3),'E',(t1==c1).mean().round(3),'CAZ',(t1<c1).mean().round(3),'| goles esp',t1.mean().round(2),c1.mean().round(2))
print('Cruz Azul avanza',adv.mean().round(3),'| Toluca gana global',((t1+t2)>(c1+c2)).mean().round(3),'empate global',((t1+t2)==(c1+c2)).mean().round(3))
dd=t1-c1
for k in [-2,-1,0,1,2,3]:
    msk=(dd==k) if abs(k)<3 else (dd>=3);print(f' ida dif TOL {k:+d}{"+" if k==3 else ""}: frecuencia {msk.mean():.3f} → Cruz Azul avanza {adv[msk].mean():.3f}')
tw=t1>c1;print('si Toluca gana la ida, CAZ avanza',adv[tw].mean().round(3),'| si empate',adv[t1==c1].mean().round(3),'| si CAZ gana',adv[t1<c1].mean().round(3))
# marcadores más probables de la ida
u,cnt=np.unique(np.stack([t1,c1],1),axis=0,return_counts=True);o=np.argsort(-cnt)[:6];print('marcadores ida',[(tuple(u[i]),round(cnt[i]/len(t1),3)) for i in o])
print('ida con 3+ goles',((t1+c1)>=3).mean().round(3))
for ha in [.6,.85]:
    a,b_,c,d_=sim(HA1=ha);ad=(b_+d_)>=(a+c);print('sens altura localía Toluca',ha,'ida TOL',(a>b_).mean().round(3),'E',(a==b_).mean().round(3),'CAZ',(a<b_).mean().round(3),'CAZ avanza',ad.mean().round(3))
for K in [0,16]:
    a,b_,c,d_=sim(K=K,N=100000);ad=(b_+d_)>=(a+c);print('sens K',K,'CAZ avanza',ad.mean().round(3),'ida TOL',(a>b_).mean().round(3))
# métricas por partido (temporada regular, 17 PJ)
for t in GF:print(t,'GF/p',round(GF[t][0]/17,2),'GC/p',round(GF[t][1]/17,2),'DG',GF[t][0]-GF[t][1])
print('liga goles/partido',round(MU,2),'(por equipo',round(MU/2,2),')')
# incertidumbre: remuestreo Poisson de GF/GC
rng=np.random.default_rng(4);A=[]
for i in range(1500):
    g0={t:(rng.poisson(GF[t][0]),rng.poisson(GF[t][1])) for t in GF};GF_=GF.copy();GF.update(g0);x=sim(N=20000,seed=i);GF.update(GF_)
    A.append(((x[3]+x[1])>=(x[0]+x[2])).mean())
print('80% CAZ avanza',np.percentile(A,[10,90]).round(3))
