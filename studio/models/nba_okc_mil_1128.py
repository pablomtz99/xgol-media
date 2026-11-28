"""NBA sáb 28 nov 19:00 CDMX: Thunder (10-9) en Bucks (2-18). Bucks en back-to-back (perdió vie en DET); OKC 2 días de descanso (Hoops Nightly, Predictem, Sports Mole).
Puntos por partido: OKC 113.0/110.4 (+2.6), MIL 108.5/119.9 (−11.4) (Hoops Nightly; Predictem 119.8). OKC sin 7: Holmgren, Jalen Williams, Wallace, Mara, Topic, Sorber, Jaylin Williams.
Modelo NBA v1 (versión SRS, nba_srs_1119.py): calidad = MOV actual + SOS de B-Ref al 19 nov; prior 90% de 2025-26 (OKC 64 victorias), K=16, local +2, σ=14.7; back-to-back −2.1 (lab, p=0.011)."""
import numpy as np, io, contextlib, importlib.util
from scipy.stats import norm, binom
spec=importlib.util.spec_from_file_location('m','studio/models/nba_srs_1119.py')
with contextlib.redirect_stdout(io.StringIO()):
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
NOW={'Thunder':(10,9,2.6,113.0,110.4),'Bucks':(2,18,-11.4,108.5,119.9)}
K,H,SIG,B2B=16,2.0,14.7,-2.1
def q(t,prior=0.9):w,l,mov,_,_=NOW[t];n=w+l;srs=mov+m.S[t][3];return (n*srs+K*prior*(m.W25[t]-41)/2.7)/(n+K),n,srs
qa,na,sa=q('Thunder');qh,nh,sh=q('Bucks')
mg=qh-qa+H+B2B;print('calidad OKC',round(qa,2),'MIL',round(qh,2),'| margen MIL',round(mg,1),'P(OKC)',round(1-norm.cdf(mg/SIG),3))
mg0=qh-qa+H;print('sin back-to-back P(OKC)',round(1-norm.cdf(mg0/SIG),3))
# sensibilidad: prior que ignora 2025-26 (las lesiones cambian al equipo)
qa2,_,_=q('Thunder',0.0);qh2,_,_=q('Bucks',0.0);mg2=qh2-qa2+H+B2B;print('solo 2026-27 P(OKC)',round(1-norm.cdf(mg2/SIG),3))
rng=np.random.default_rng(1128);N=200000
p=1-norm.cdf((rng.normal(qh,SIG/np.sqrt(nh+K),N)-rng.normal(qa,SIG/np.sqrt(na+K),N)+H+B2B)/SIG);print('80%',np.percentile(p,[10,90]).round(3))
# Pitágoras (exp 14) y probabilidad del récord
for t in NOW:
    w,l,mov,pf,pa=NOW[t];py=pf**14/(pf**14+pa**14);n=w+l
    print(t,f'pitag {py:.3f} -> {py*n:.1f} de {n}; P(<= {w}) = {binom.cdf(w,n,py):.3f}; P(>= {w}) = {binom.sf(w-1,n,py):.3f}')
# OKC: ¿10-9 es compatible con el nivel de 2025-26? (64-18 → 0.780)
print('OKC P(<=10 de 19 | 78%)',round(binom.cdf(10,19,64/82),4),'| con nivel actual por puntos ->',round(1-norm.cdf(-2.6/12),3))
# caída de nivel: 2025-26 MOV aprox (64 victorias ~ +12.9? usamos (W-41)/2.7)
print('nivel prior OKC (pts/partido vs promedio)',round((64-41)/2.7,1),'vs SRS actual',round(sa,1),'| caída',round((64-41)/2.7-sa,1))
print('ritmo 82 OKC',round(10/19*82),'MIL',round(2/20*82))
