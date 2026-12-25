"""Düzlem takibi: referans karedeki dörtgen -> her karede köşeler (1920x1080 koordinat)."""
import cv2,numpy as np,json,sys
SC={ # ad:(ref kare, başlangıç, bitiş, köşeler 1000px ölçekte TL TR BR BL)
 'odeme':(2262,2183,2366,[(208,89),(806,78),(815,507),(199,503)]),
 'odemeK':(2425,2375,2436,None),
 'meet':(2540,2474,2680,[(181,118),(819,116),(822,502),(184,510)]),
 'meetA':(2705,2688,2760,[(1138-1000,121),(1819-1000,120),(1819-1000,534),(1140-1000,534)]),
 'odemeB':(2860,2794,2912,None),
 'kasa':(3560,3457,3607,[(130,20),(870,20),(870,487),(130,487)]),
 'takvim':(3745,3688,3772,None),
 'fis':(3860,3793,3872,None),
 'panel':(1505,1399,1554,None),
 'telefon':(3240,3184,3296,None),
}
def frames(a,b):
    c=cv2.VideoCapture('ref_4k.mp4'); c.set(cv2.CAP_PROP_POS_FRAMES,a-1)
    for i in range(a,b+1):
        ok,f=c.read()
        if not ok: break
        yield i,cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(1920,1080),interpolation=cv2.INTER_AREA)
def run(n):
    R,a,b,q=SC[n]; F=dict(frames(min(a,R),max(b,R)))
    s=cv2.SIFT_create(4000,contrastThreshold=.015); D={}
    for i in F: D[i]=s.detectAndCompute(F[i],None)
    m=cv2.BFMatcher()
    def H(i,j): # i->j
        k1,d1=D[i];k2,d2=D[j]
        if d1 is None or d2 is None: return None,0
        g=[x for x,y in m.knnMatch(d1,d2,k=2) if x.distance<.72*y.distance]
        if len(g)<10: return None,0
        A=np.float32([k1[x.queryIdx].pt for x in g]);B=np.float32([k2[x.trainIdx].pt for x in g])
        h,mk=cv2.findHomography(A,B,cv2.USAC_MAGSAC,1.5); return h,int(mk.sum()) if h is not None else 0
    out={}; 
    for i in range(a,b+1):
        h,c=H(R,i); out[i]=(h,c)
    pts=np.float32([[400,200],[1500,200],[1500,900],[400,900]]) if q is None else np.float32(q)*1.92
    res={i:dict(q=cv2.perspectiveTransform(pts[None],h)[0].round(3).tolist(),n=c,H=h.tolist()) for i,(h,c) in out.items() if h is not None}
    json.dump(dict(R=R,pts=pts.tolist(),f=res),open(f'olcum/{n}.json','w'))
    print(n,len(res),'/',b-a+1,'min eşleşme',min(v['n'] for v in res.values()))
for n in sys.argv[1:]: run(n)
