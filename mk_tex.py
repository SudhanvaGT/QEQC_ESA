import json,numpy as np
from sym import sector_bases
g=json.load(open('gaps.json')); ring=np.load('qq.npy')
Mf={'full':lambda L:L*L+L,'ringrand':lambda L:4*L,'local1':lambda L:2*L}
rows=[]
for L in range(4,11):
    r=[str(L)]
    for m in ['full','ringrand','local1']:
        Ls,d,e=g[m]; i=Ls.index(L); E0=np.sqrt(Mf[m](L)/3)
        r+=['%d'%Mf[m](L),'%.3f$\\pm$%.3f'%(d[i],e[i]),'%.2f'%(d[i]*E0)]
    rows.append(' & '.join(r)+' \\\\')
T3='\n'.join(rows)
rows=[]
for Lq,qv,rr,ru in zip(*ring):
    L=int(Lq); rows.append('%d & %d & %d & %.3f & %.3f & %.3f & %.3f \\\\'%(L,2**L,len(sector_bases(L)),qv,rr,ru,qv*rr))
T4='\n'.join(rows)
t=open('report.tex.in').read().replace('@@T3@@',T3).replace('@@T4@@',T4)
open('report.tex','w').write(t)
