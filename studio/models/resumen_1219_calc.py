"""xGol — Resumen vie 18 dic: 12 probabilidades NBA fijadas el 18 dic (models/ideas_1218.py, portada 2-nba-noche-12).
Resultados: Reuters vía WJOX (joxfm.com, 19 dic) + Respect My Region (19 dic); coinciden los 12."""
import numpy as np
from scipy.stats import norm
# (partido, favorito, P, ganó favorito, marcador)
G = [('GSW@TOR','TOR',.543,1,'GSW 112-115 TOR'),('NYK@WAS','NYK',.715,0,'NYK 105-108 WAS'),('OKC@CHA','OKC',.559,0,'OKC 109-121 CHA'),
     ('CLE@DET','DET',.574,1,'CLE 109-118 DET'),('ORL@BKN','BKN',.514,0,'ORL 101-97 BKN'),('UTA@BOS','BOS',.850,1,'UTA 129-144 BOS'),
     ('CHI@SAS','SAS',.802,0,'CHI 111-107 SAS'),('HOU@MEM','HOU',.586,1,'HOU 131-104 MEM'),('LAC@MIA','MIA',.713,1,'LAC 106-117 MIA'),
     ('LAL@MIN','MIN',.525,0,'LAL 131-116 MIN'),('PHX@MIL','PHX',.687,1,'PHX 119-113 MIL'),('SAC@NOP','NOP',.706,0,'SAC 123-112 NOP')]
p = np.array([g[2] for g in G]); h = np.array([g[3] for g in G])
d = np.array([1.])
for q in p: d = np.convolve(d, [1-q, q])
print('vie', h.sum(), 'de 12 esp', p.sum().round(2), 'Brier', ((p-h)**2).mean().round(3), 'P(<=6)', d[:7].sum().round(3), 'P(6)', d[6].round(3))
print('dist', d.round(3))
# monedas: Brier 0.25
k = p >= .7; print('70%+ noche', h[k].sum(), 'de', k.sum(), 'esp', p[k].sum().round(2))
for g in G: print('  ', g[0], g[1], g[2], 'Brier', round((g[2]-g[3])**2, 3), g[4])
# acumulado NBA desde 30 nov (62 previos, de ideas_1218)
W = np.array([.54,.585,.705,.443,.476,.575,.478,.512,.595,.385,.573,.741,.537,.605,.404,.56,.589,.381,.565,.661,.516,.757,.577,.525,.636,.44,.555,
              .796,.523,.666,.686,.569,.531,.642,.585, .61,.58,.784,.75,.624, .64,.749,.542,.623,.738, .70,.52,
              .858,.547,.602,.554,.511,.536,.599,.574,.675,.861,.581,.840,.656, .700,.670])
H = np.array([0,0,1,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,1,1,1,1,0,1,1,0, 1,1,0,0,0,1,1,0, 1,1,1,1,1, 1,1,0,1,1, 1,1,
              1,1,0,0,0,1,1,1,1,1,1,1,0, 1,0])
assert len(W)==62 and H.sum()==38
W = np.r_[W, p]; H = np.r_[H, h]
d2 = np.array([1.])
for q in W: d2 = np.convolve(d2, [1-q, q])
z = (H.sum()-W.sum())/np.sqrt((W*(1-W)).sum())
print('acum', H.sum(), 'de', len(W), 'esp', W.sum().round(1), '80%', np.searchsorted(d2.cumsum(), [.1,.9]), 'Brier', ((W-H)**2).mean().round(3), 'z', z.round(2), 'p', (2*norm.sf(abs(z))).round(2),
      'pct', (H.mean()*100).round(1))
for lo, hi in [(0,.5),(.5,.6),(.6,.7),(.7,1)]:
    kk = (W>=lo)&(W<hi); print(' ', lo, hi, 'n', kk.sum(), 'dijimos', W[kk].mean().round(3), 'pasó', H[kk].mean().round(3), H[kk].sum())
kk = W>=.7; print('70%+ acum', H[kk].sum(), 'de', kk.sum(), 'esp', W[kk].sum().round(1))
# Hosmer-Lemeshow simple por 4 tramos
chi = 0
for lo, hi in [(0,.5),(.5,.6),(.6,.7),(.7,1)]:
    kk=(W>=lo)&(W<hi); e=W[kk].sum(); o=H[kk].sum(); v=(W[kk]*(1-W[kk])).sum(); chi += (o-e)**2/v
from scipy.stats import chi2; print('chi2 calib', round(chi,2), 'p', round(chi2.sf(chi,4),3))
# locales vs visitantes en la noche
print('visitantes ganaron', sum(1 for g in G if g[4].split()[0] in g[4] and int(g[4].split()[1].split('-')[0])>int(g[4].split()[1].split('-')[1])), 'de 12')
