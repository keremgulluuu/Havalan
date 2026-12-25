import re,json,numpy as np
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
def bz(p,u):
    x1,y1,x2,y2=p; lo=np.zeros_like(u);hi=np.ones_like(u)
    for _ in range(26):
        m=(lo+hi)/2; x=3*(1-m)**2*m*x1+3*(1-m)*m*m*x2+m**3; lo=np.where(x<u,m,lo);hi=np.where(x<u,hi,m)
    m=(lo+hi)/2; return 3*(1-m)**2*m*y1+3*(1-m)*m*m*y2+m**3
def fit(a):
    n,S,free=a; S=np.array(S,float); t,v=S[:,0],S[:,1]; R=v.max()-v.min(); best=None
    for g in [(.16,1,.3,1),(.7,0,.84,0),(.7,0,.2,1),(.33,0,.67,1)]:
        for s0 in ([0,-6] if free[0] else [0]):
            f=lambda x:(x[6]+(x[7]-x[6])*bz(np.clip(x[:4],[0,-1,0,-1],[1,2,1,2]),np.clip((t-x[4])/max(x[5]-x[4],1),0,1))-v)/R
            z=least_squares(f,np.r_[g,t[0]+s0,t[-1],v[0],v[-1]],x_scale=[.2,.2,.2,.2,3,3,R/9,R/9],bounds=([0,-.2,0,-.2,t[0]-(12 if free[0] else .5),t[-1]-(1 if not free[1] else 25),-1e5,-1e5],[1,1.4,1,1.4,t[0]+(6 if free[0] else .5),t[-1]+(.5 if not free[1] else 25),1e5,1e5]),max_nfev=60)
            if best is None or z.cost<best.cost: best=z
    x=best.x; return f"{n:22s} {x[4]:7.1f}->{x[5]:7.1f}  {x[6]:8.1f}->{x[7]:8.1f}  bez({x[0]:.2f},{x[1]:.2f},{x[2]:.2f},{x[3]:.2f})  sapma% {np.abs(best.fun).max()*100:.1f}"
def L(f,tag,idx):
    s=open(f'olcum/{f}').read().split('## '); b=[x for x in s if x.startswith(tag)][0]; o={}
    for m in re.finditer(r'(\d+):(-?\d+),(-?\d+),(\d+)x(\d+)',b): o[int(m[1])]=[int(m[i]) for i in (2,3,4,5)]
    return {k:(v[0]+v[2]/2 if idx=='cx' else v[1]+v[3]/2 if idx=='cy' else v[idx]) for k,v in o.items()}
def P(n,i): J=json.load(open(f'olcum/poz_{n}.json')); return {int(k):v[i] for k,v in J['f'].items()}
def seg(d,a,b): return [(k,v) for k,v in sorted(d.items()) if a<=k<=b]
c=L('p_a.txt','S04',2); l=L('p_b.txt','S05',2); ix=L('o_b.txt','ikon1',0) if 0 else None
T=[]
def A(n,d,a,b,free=(0,0)): 
    s=seg(d,a,b)
    if len(s)>4: T.append((n,s,free))
A('S04 kart w kucul',c,736,778,(1,1));A('S04 kart w buyu',c,781,850,(1,1));A('S04 kart w cik',c,850,868,(1,1))
lg=L('o_a.txt','logoS04',2);A('S04 logo w kucul',lg,756,780,(1,1));A('S04 logo buyu',lg,783,807,(1,1));A('S04 logo cik',L('o_a.txt','logo pembe',2),904,960,(1,1));A('S04 logo y',L('o_a.txt','logo pembe',1),904,960,(1,1))
A('S05 logo 1',l,976,1034,(1,1));A('S05 logo 2',l,1036,1164,(1,1));A('S05 logo cik',l,1166,1184,(1,1))
f=[x for x in (open(f'olcum/{q}').read() for q in ('o_b.txt',)) ][0]
i1=L('o_b.txt','ikon1',2);A('S06 ikon1 w',i1,1199,1233,(1,1));A('S06 ikon1 y',L('o_b.txt','ikon1',1),1199,1229,(1,1));A('S06 cam1 x',L('o_b.txt','ikon1',0),1229,1255,(1,1))
i2=L('o_c.txt','ikon2','cx');A('S06 ikon2 x gir',{k:v for k,v in L('o_c.txt','ikon2',0).items()},1233,1289,(1,1));A('S06 ikon2 x cik',L('o_c.txt','ikon2',0),1287,1317,(1,1));A('S06 ikon2 y',L('o_c.txt','ikon2',1),1253,1285,(1,1))
A('S06 ikon3 x',L('o_c.txt','ikon3',0),1286,1346,(1,1));A('S06 ikon3 y',L('o_c.txt','ikon3',1),1318,1346,(1,1));A('S06 cikis y',L('o_c.txt','ikon3',1),1346,1378,(1,1))
for n,rs in dict(panel=[(1410,1545)],odeme=[(2183,2255),(2262,2366)],odemeK=[(2375,2433)],meet=[(2474,2680)],kasa=[(3500,3607)],takvim=[(3690,3758)],fis=[(3800,3872)],telefon=[(3205,3250),(3245,3290)],odemeB=[(2800,2850),(2845,2912)]).items():
    for a,b in rs:
        for i,q in enumerate(['rx','ry','rz','tx','ty','tz']):
            d=P(n,i); s=seg(d,a,b)[::2]
            if max(v for _,v in s)-min(v for _,v in s)>(1.2 if i<3 else 12): T.append((f'{n} {q}',s,(1,1)))
A('S10 zoom w',L('o_e.txt','bank',2),2104,2161,(1,1));A('S10 x',L('o_e.txt','bank',0),2104,2161,(1,1));A('S09 pembe x',L('o_e.txt','everything',0),2010,2042,(1,1));A('S09 pembe w cik',L('o_e.txt','everything',2),2042,2070,(1,1))
A('S16 misafir w',L('o_d.txt','dahasi pembe',2),3343,3373,(1,1));A('S16 senin y cik',L('o_d.txt','your',1),3394,3430,(1,1));A('S21 odak w',L('o_d.txt','focus',2),3930,3952,(1,1))
A('S23 logo w',L('p_f.txt','son logo',2),4120,4175,(1,1));A('S23 logo y',L('p_f.txt','son logo',1),4170,4245,(1,1))
kd=L('p_e.txt','x',0) if 0 else None
if __name__=='__main__':
    with ProcessPoolExecutor(8) as e: r=list(e.map(fit,T))
    open('olcum/FIT.txt','w').write('\n'.join(r)); print('\n'.join(r))
