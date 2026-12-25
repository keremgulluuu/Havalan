"""Homografilerden CSS perspective modeli: her kare için rx ry rz tx ty tz."""
import json,numpy as np,sys
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
def V(l,off=(0,0)): return [((a[0]-off[0])*1.92,(a[1]-off[1])*1.92) for a in l]
C=dict(
 odeme=dict(h=[V([(208,89),(806,78)]),V([(199,503),(815,507)])],v=[V([(208,89),(199,503)]),V([(806,78),(815,507)])]),
 odemeK=dict(h=[V([(312,105),(586,111)]),V([(317,229),(594,227)]),V([(322,357),(602,349)])],v=[V([(312,105),(322,357)]),V([(586,111),(602,349)])]),
 meet=dict(h=[V([(181,118),(819,116)]),V([(184,510),(822,502)])],v=[V([(181,118),(184,510)]),V([(819,116),(822,502)])]),
 meetA=dict(h=[V([(138,121),(819,120)]),V([(140,534),(819,534)])],v=[V([(138,121),(140,534)]),V([(819,120),(819,534)])]),
 kasa=dict(h=[V([(166,721),(833,721)],(0,563)),V([(166,940),(833,940)],(0,563))],v=[V([(166,721),(166,940)],(0,563)),V([(833,721),(833,940)],(0,563))]),
 takvim=dict(h=[V([(166,404),(833,404)]),V([(154,539),(845,539)])],v=[V([(166,404),(154,539)]),V([(833,404),(845,539)])],eq=[V([(166,404),(161,470),(154,539)])]),
 fis=dict(h=[V([(336,204),(663,228)]),V([(336,305),(668,328)]),V([(336,356),(670,380)])],v=[V([(336,183),(336,337)]),V([(660,214),(670,355)])]),
 panel=dict(h=[V([(263,392),(713,385)]),V([(256,467),(551,467)])],v=[V([(263,392),(247,544)]),V([(713,385),(723,540)])]),
 telefon=dict(h=[V([(330,220),(670,220)]),V([(326,304),(674,303)])],v=[V([(331,173),(325,338)]),V([(670,220),(674,303)])]),
)
C['odemeB']=json.load(open('odemeB_c.json')) if __import__('os').path.exists('odemeB_c.json') else None
c0=np.array([960,540.])
def Rm(rx,ry,rz):
    a,b,c=np.radians([rx,ry,rz]); cx,sx,cy,sy,cz,sz=np.cos(a),np.sin(a),np.cos(b),np.sin(b),np.cos(c),np.sin(c)
    X=np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]);Y=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]);Z=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
    return X@Y@Z  # css: rotateX rotateY rotateZ
def proj(l,p,P):
    w=(Rm(*p[:3])@np.c_[l,np.zeros(len(l))].T).T+p[3:6]; k=P/(P-w[:,2]); return c0+w[:,:2]*k[:,None]
def unproj(s,p,P):
    R=Rm(*p[:3]); d=np.c_[np.asarray(s)-c0,-P*np.ones(len(s))]; o=np.array([0,0,P]); n=R[:,2]; t=((p[3:6]-o)@n)/(d@n); w=o+d*t[:,None]
    return ((w-p[3:6])@R)[:,:2]
def solve(n):
    J=json.load(open(f'olcum/{n}.json')); f={int(k):np.array(v['q']) for k,v in J['f'].items()}; pts=np.array(J['pts']); R=J['R']; cs=C[n]; ks=sorted(f)
    ks=[k for k in ks if J['f'][str(k)]['n']>60 and np.abs(f[k]).max()<1e4]; sub=[ks[i] for i in np.linspace(0,len(ks)-1,8).astype(int)]; S6=np.array([1,1,1,10,10,10])
    t0=np.r_[pts.mean(0)-c0,0.]
    def dirr(u): d=u[1]-u[0]; return d/np.hypot(*d)
    def geo(pr,P):
        r=[]
        for e in cs['h']: r.append(dirr(unproj(e,pr,P))[1]*300)
        for e in cs['v']: r.append(dirr(unproj(e,pr,P))[0]*300)
        for e in cs.get('eq',[]): u=unproj(e,pr,P); r.append(((u[1]-u[0])-(u[2]-u[1]))[1])
        return r
    full=lambda a:np.r_[a,t0]
    def res(x):
        P=np.exp(x[0])*2000; pr=full(x[1:4]*10); l=unproj(pts,pr,P); r=[g*.7 for g in geo(pr,P)]+[x[0]*3]
        for i,k in enumerate(sub): r+=list((proj(l,x[4+6*i:10+6*i]*S6,P)-f[k]).ravel()*.5)
        return r
    best=None
    for sx,sy in [(1,1),(-1,1),(1,-1),(2,0)]:
        x0=np.r_[0,sx,sy,0]; pr=full(x0[1:4]*10); l=unproj(pts,pr,2000)
        for k in sub:
            q=least_squares(lambda q:np.clip(proj(l,q*S6,2000)-f[k],-1e4,1e4).ravel(),np.r_[sx*10,sy*10,0,(f[k].mean(0)-c0)/10,0],max_nfev=40); x0=np.r_[x0,q.x]
        z=least_squares(res,x0,x_scale='jac',loss='soft_l1',max_nfev=60)
        if best is None or z.cost<best.cost: best=z
    x=best.x; P=np.exp(x[0])*2000; pr=full(x[1:4]*10); l=unproj(pts,pr,P); O={}; er=[]
    lo=min(ks,key=lambda k:abs(k-R)); order=[k for k in ks if k>=lo]+[k for k in ks[::-1] if k<lo]; p0=np.r_[pr[:3],pr[3:6]]; p=p0
    for k in order:
        if k==max([q for q in ks if q<lo],default=-1): p=p0
        s=least_squares(lambda q:(proj(l,q*np.array([1,1,1,10,10,10]),P)-f[k]).ravel(),p/np.array([1,1,1,10,10,10])); p=s.x*np.array([1,1,1,10,10,10]); O[k]=p.round(4).tolist(); er.append(np.abs(s.fun).max())
    O=dict(sorted(O.items())); json.dump(dict(P=P,local=l.tolist(),ref=pr.tolist(),f=O),open(f'olcum/poz_{n}.json','w'))
    s=f'== {n} P={P:.0f} cost={best.cost:.2f} geo={np.round(geo(pr,P),2).tolist()} maxerr={max(er):.2f} local={l.round(0).tolist()}\n'
    for k in ks[::max(1,len(ks)//9)]+[ks[-1]]: s+=f"  {k}: "+' '.join(f'{v:8.2f}' for v in O[k])+'\n'
    return s
if __name__=='__main__':
    with ProcessPoolExecutor(5) as e:
        for s in e.map(solve,sys.argv[1:] or [k for k in C if C[k]]): print(s)
