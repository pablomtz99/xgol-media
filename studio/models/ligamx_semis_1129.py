"""ACTUALIZACIÓN 29 nov tras las vueltas del sábado: Atlas 2-2 Toluca (global 4-2, avanza Toluca) y América 0-2 Monterrey (global 0-2, avanza Monterrey) (Reuters vía Yahoo; El Imparcial; La Jornada San Luis).
Pendientes dom 29: Chivas–Pachuca (ida 1-2), Cruz Azul–León (ida 4-0).
Liguilla Apertura 2026 tras las idas de cuartos: Toluca 2-0 Atlas, Monterrey 0-0 América, Pachuca 2-1 Chivas, León 0-4 Cruz Azul (resumen_1126/1127).
Vueltas: sáb 28 Atlas–Toluca 19:00, América–Monterrey 21:10; dom 29 Chivas–Pachuca 19:07, Cruz Azul–León 21:00. Mismo modelo y reglas que ligamx_liguilla_1123.py
(Modelo xGol Liga MX v0; mejor ubicado cierra en casa y avanza con global empatado; semis re-sembradas; final: tiempo extra y penales 50/50). Antes de cuartos: AME 23.1, CHV 20.8, CAZ 18.8, TOL 15.3, PAC 8.9."""
import numpy as np, io, contextlib, importlib.util, os
spec=importlib.util.spec_from_file_location('m',os.path.join(os.path.dirname(os.path.abspath(__file__)),'ligamx_j17_1119.py'))
with contextlib.redirect_stdout(io.StringIO()):
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
MU=m.MU
SEED=['Chivas','Cruz Azul','América','Atlas','Toluca','Monterrey','León','Pachuca']
GF={'Chivas':(27,15),'Cruz Azul':(37,27),'América':(38,24),'Atlas':(30,33),'Toluca':(35,23),'Monterrey':(29,25),'León':(25,22),'Pachuca':(31,20)}
IDA={(0,7):(1,2),(1,6):(4,0),(2,5):(0,0),(3,4):(0,2)}  # (goles mejor ubicado, goles peor ubicado) en la ida
def run(K=8,HADV=0.35,N=400000,seed=1129):
    rng=np.random.default_rng(seed);r={t:(GF[t][0]-GF[t][1])/(17+K) for t in SEED};b=2/MU;h=HADV/MU
    def leg(H,A):
        d=r[H]-r[A];return rng.poisson(MU/2*np.exp(b*d/2+h),N),rng.poisson(MU/2*np.exp(-b*d/2-h),N)
    def tie(hi,lo,final=False):
        res=np.zeros(N,bool)
        for x in set(zip(hi,lo)):
            msk=(hi==x[0])&(lo==x[1])
            a1,b1=leg(SEED[x[1]],SEED[x[0]]);b2,a2=leg(SEED[x[0]],SEED[x[1]]);g_hi=b1+b2;g_lo=a1+a2
            if final:
                d=r[SEED[x[0]]]-r[SEED[x[1]]];e1=rng.poisson(MU/6*np.exp(b*d/2+h),N);e2=rng.poisson(MU/6*np.exp(-b*d/2-h),N)
                win=(g_hi>g_lo)|((g_hi==g_lo)&((e1>e2)|((e1==e2)&(rng.random(N)<.5))))
            else: win=g_hi>=g_lo
            res[msk]=win[msk]
        return np.where(res,hi,lo)
    def qf_vuelta(hi,lo):
        if (hi,lo)==(2,5): return np.full(N,5)
        if (hi,lo)==(3,4): return np.full(N,4)
        gh,gl=IDA[(hi,lo)];b2,a2=leg(SEED[hi],SEED[lo]);return np.where(gh+b2>=gl+a2,hi,lo)
    W=np.stack([qf_vuelta(a,c) for a,c in IDA],1);W.sort(1)
    s1=tie(W[:,0],W[:,3]);s2=tie(W[:,1],W[:,2]);hi=np.minimum(s1,s2);lo=np.maximum(s1,s2);ch=tie(hi,lo,final=True)
    semi={t:(W==i).any(1).mean() for i,t in enumerate(SEED)};fin={t:((s1==i)|(s2==i)).mean() for i,t in enumerate(SEED)};camp={t:(ch==i).mean() for i,t in enumerate(SEED)}
    # semifinal más probable
    pairs={};
    for a,c in zip(*np.unique(np.stack([W[:,0]*10+W[:,3],W[:,1]*10+W[:,2]],1),axis=0,return_counts=True)): pass
    return semi,fin,camp,W,ch
semi,fin,camp,W,ch=run()
BEFORE={'América':.233,'Chivas':.150,'Cruz Azul':.270,'Toluca':.193,'Pachuca':.111,'Monterrey':.031}  # 28 nov, tras las idas
for t in sorted(SEED,key=lambda t:-camp[t]): print(f'{t:10s} semis {semi[t]:.3f} final {fin[t]:.3f} campeón {camp[t]:.3f}  (antes {BEFORE.get(t,"—")})')
for K,HA in [(0,.35),(16,.35),(8,0),(8,.6)]:
    s,f,c,_,_=run(K,HA,N=100000,seed=7);print('sens',K,HA,{t:round(c[t],3) for t in ['Cruz Azul','Toluca','Monterrey','Chivas','Pachuca']})
# condicionales al domingo
for cond,lab in [((W==7).any(1),'si avanza Pachuca'),((W==0).any(1),'si avanza Chivas')]:
    print(lab,round(cond.mean(),3),{t:round(((ch==i)&cond).mean()/cond.mean(),3) for i,t in enumerate(SEED) if t in ('Cruz Azul','Toluca','Monterrey','Chivas','Pachuca')})
u,cnt=np.unique(W,axis=0,return_counts=True);o=np.argsort(-cnt)[:3]
for i in o: print('semifinalistas',[SEED[j] for j in u[i]],round(cnt[i]/len(W),3))
# error Monte Carlo
p=camp['Cruz Azul'];print('MC se',round(np.sqrt(p*(1-p)/400000),4),'| suma campeón',round(sum(camp.values()),3))
# Chivas: superlíder campeón 13 de 59 (ligamx_liguilla_1123)
