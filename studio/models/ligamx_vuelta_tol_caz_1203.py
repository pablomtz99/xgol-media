"""Liga MX semifinal vuelta sáb 5 dic 21:00 CDMX, Estadio Banorte: Cruz Azul vs Toluca. Ida: Toluca 2-1 (Excélsior, ClaroSports). Empate global → Cruz Azul (mejor ubicado; ClaroSports).
Modelo xGol Liga MX v0 (ligamx_tol_caz_1201.py): dif. de goles encogida (K=8), Poisson, localía +0.35. Cruz Azul necesita ganar por 1+ (global empatado o mejor).
Toluca con suplentes (Mohamed dividirá plantel; Infobae/Medrano: 11 viajan a Catar): supuesto de fuerza: titulares → nivel de liga promedio (r=0) y → por debajo (r=−0.3). Sin dato propio de suplentes → escenario, no medición."""
import numpy as np, io, contextlib, importlib.util, os
spec=importlib.util.spec_from_file_location('m',os.path.join(os.path.dirname(os.path.abspath(__file__)),'ligamx_j17_1119.py'))
with contextlib.redirect_stdout(io.StringIO()):
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
MU=m.MU;GF={'Cruz Azul':(37,27),'Toluca':(35,23)};K=8
r={t:(GF[t][0]-GF[t][1])/(17+K) for t in GF};b=2/MU;print('MU',round(MU,3),'r',{k:round(v,3) for k,v in r.items()})
def vuelta(rt,HA=.35,N=400000,seed=1203):
    rng=np.random.default_rng(seed);d=r['Cruz Azul']-rt
    c=rng.poisson(MU/2*np.exp(b*d/2+HA/MU),N);t=rng.poisson(MU/2*np.exp(-b*d/2-HA/MU),N);return c,t
res={}
for lab,rt in [('Toluca titular',r['Toluca']),('Toluca nivel promedio',0.0),('Toluca debajo (−0.3)',-0.3)]:
    c,t=vuelta(rt);adv=(c-t)>=1;res[lab]=adv.mean()
    print(f'{lab}: P(CAZ gana vuelta) {(c>t).mean():.3f} empate {(c==t).mean():.3f} TOL {(c<t).mean():.3f} | CAZ avanza {adv.mean():.3f} | por 2+ {((c-t)>=2).mean():.3f} | goles esp CAZ {c.mean():.2f} TOL {t.mean():.2f} | TOL avanza {1-adv.mean():.3f}')
# incertidumbre (remuestreo Poisson de GF/GC, Toluca titular y promedio)
for lab,base in [('titular',None),('promedio',0.0)]:
    rng=np.random.default_rng(7);A=[]
    for i in range(1500):
        g={t:(rng.poisson(GF[t][0]),rng.poisson(GF[t][1])) for t in GF};rr={t:(g[t][0]-g[t][1])/(17+K) for t in g}
        d=rr['Cruz Azul']-(rr['Toluca'] if base is None else base);c=rng.poisson(MU/2*np.exp(b*d/2+.35/MU),20000);t=rng.poisson(MU/2*np.exp(-b*d/2-.35/MU),20000);A.append(((c-t)>=1).mean())
    print('80% CAZ avanza',lab,np.percentile(A,[10,90]).round(3))
print('valor del gol de Ibáñez: con 2-0 en ida CAZ necesitaría ganar por 2+ →',end=' ');c,t=vuelta(r['Toluca']);print(((c-t)>=2).mean().round(3))
print('fijado antes (1 dic): CAZ avanza con TOL +1 = 0.44')
for t in GF:print(t,'GF/p',round(GF[t][0]/17,2),'GC/p',round(GF[t][1]/17,2))
