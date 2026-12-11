"""Liga MX final vuelta dom 13 dic 20:07 CDMX, Estadio Akron: Chivas–Cruz Azul. Ida: Cruz Azul 2-1 (Cinemedios, ClaroSports, ESPN Deportes).
Sin gol de visitante; empate global → tiempos extra y penales (Cinemedios). Govea (CHV) expulsado en la ida → baja (supuesto de reglamento: suspensión 1 partido).
Modelo xGol Liga MX v0 (ligamx_final_1207.py), vuelta en casa de Chivas. Incertidumbre: bootstrap Poisson de GF/GC (400). Sensibilidad: con la ida añadida a la muestra."""
import numpy as np,io,contextlib
from scipy.stats import poisson
src=open('studio/models/ligamx_final_1207.py').read().split("R=final()")[0]
with contextlib.redirect_stdout(io.StringIO()):exec(src)
def vuelta(G_=GF,N=400000,seed=1213,lead=1):
    rng=np.random.default_rng(seed);r={t:(G_[t][0]-G_[t][1])/(17+KK) for t in (top,low)};b=2/MU;d=r[top]-r[low]
    t2=MU/2*np.exp(b*d/2+HA/MU);l2=MU/2*np.exp(-b*d/2-HA/MU)
    c=rng.poisson(t2,N);a=rng.poisson(l2,N);D=c-a-lead;e1=rng.poisson(t2/3,N);e2=rng.poisson(l2/3,N);pen=rng.random(N)<.5
    chv=(D>0)|((D==0)&((e1>e2)|((e1==e2)&pen)))
    return dict(caz=1-chv.mean(),chv_reg=(D>0).mean(),et=(D==0).mean(),pens=((D==0)&(e1==e2)).mean(),v_chv=(c>a).mean(),v_e=(c==a).mean(),v_caz=(c<a).mean(),lam=(t2,l2),c=c,a=a)
R=vuelta();print({k:round(v,3) for k,v in R.items() if not isinstance(v,(tuple,np.ndarray))},'λ CHV,CAZ',np.round(R['lam'],2))
c,a=R['c'],R['a'];k=max(((i,j) for i in range(5) for j in range(5)),key=lambda q:((c==q[0])&(a==q[1])).mean());print('marcador vuelta más probable CHV-CAZ',k,((c==k[0])&(a==k[1])).mean().round(3))
print('P(Chivas gana por 2+)',(c-a>=2).mean().round(3),'P(Chivas por 1)',(c-a==1).mean().round(3))
rng=np.random.default_rng(3);A=[]
for i in range(400):
    g0={t:(rng.poisson(GF[t][0]),rng.poisson(GF[t][1])) for t in GF};A.append(vuelta(g0,N=20000,seed=i)['caz'])
print('80% CAZ campeón',np.percentile(A,[10,90]).round(3))
G2={'Chivas':(GF['Chivas'][0]+1,GF['Chivas'][1]+2),'Cruz Azul':(GF['Cruz Azul'][0]+2,GF['Cruz Azul'][1]+1)};print('sens. con ida en muestra',round(vuelta(G2)['caz'],3))
print('sens. con xG de la ida (1.76-0.82) en lugar de goles',round(vuelta({'Chivas':(27.82,16.76),'Cruz Azul':(38.76,27.82)})['caz'],3))
print('si fuera 0-0 global (sin ventaja)',round(vuelta(lead=0)['caz'],3),'| sin la ventaja: prob. que da el gol de Ibáñez',round(R['caz']-vuelta(lead=0)['caz'],3))
# Chivas en casa temporada regular: dato de ClaroSports no verificado hoy → no se usa
