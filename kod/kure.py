import numpy as np,json,cv2
from scipy.optimize import minimize
t=json.load(open('../varlik/land.json')); tr=t['transform'];sc,tl=tr['scale'],tr['translate']
A=[]
for a in t['arcs']: A.append(np.cumsum(np.array(a),0)*sc+tl)
W=1440; M=np.zeros((720,W),np.uint8)
def ring(r):
    p=[]
    for i in r: q=A[i] if i>=0 else A[~i][::-1]; p.append(q if not p else q[1:])
    return np.vstack(p)
for g in t['objects']['land']['geometries']:
    for pol in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
        pts=[np.round(np.column_stack([(q[:,0]+180)*4,(90-q[:,1])*4])).astype(np.int32) for q in map(ring,pol)]
        if np.ptp(pts[0][:,0])>1300 and np.ptp(pts[0][:,1])<80: continue
        m=np.zeros_like(M); cv2.fillPoly(m,pts[:1],255)
        for h in pts[1:]: cv2.fillPoly(m,[h],0)
        M|=m
if __name__=='__main__':
    cv2.imwrite('../varlik/kara.png',M)
    Mf=cv2.GaussianBlur(M,(0,0),3).astype(np.float32)/255
    X,Y=np.meshgrid(np.linspace(-1,1,181),np.linspace(1,-1,181)); 
    def proj(l0,b0,ro,D):
        # perspektif: kamera uzaklığı D (yarıçap), siluet yarıçapı 1'e ölçekli
        k=1/np.sqrt(D*D-1); dx,dy=X*k,Y*k; a=dx*dx+dy*dy+1; d=D*D-a*(D*D-1); ok=d>=0; s=(D-np.sqrt(np.maximum(d,0)))/a
        x,y,z=dx*s,dy*s,D-s; r=np.radians(-ro); x,y=x*np.cos(r)-y*np.sin(r),x*np.sin(r)+y*np.cos(r); b=np.radians(b0); y,z=y*np.cos(b)+z*np.sin(b),-y*np.sin(b)+z*np.cos(b)
        la=np.degrees(np.arcsin(np.clip(y,-1,1))); lo=np.degrees(np.arctan2(x,z))+l0
        m=cv2.remap(Mf,(((lo+180)%360)*4).astype(np.float32),((90-la)*4).astype(np.float32),cv2.INTER_LINEAR); return m*ok
    def hed(f,R):
        a=cv2.imread('../ref/hi/%05d.jpg'%f).astype(np.float32); cy=540+36*R/355.5
        m=((a[...,2]-a[...,1]>60)&(a[...,1]<140)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),7); 
        return np.clip(cv2.remap(m,(960+X*R).astype(np.float32),(cy-Y*R).astype(np.float32),cv2.INTER_LINEAR)*2.2,0,1)
    RR={3966:346,4002:358.5,4050:428.5,4066:528,4074:635,4083:850,4089:1050}
    w=(X*X+Y*Y<.86)
    # yazı etiketleri hariç
    H={f:hed(f,R) for f,R in RR.items()}
    def c(f,v):
        q=w&(np.abs(X*RR[f])<950)&(np.abs(36*RR[f]/355.5-Y*RR[f])<430); return -np.corrcoef(proj(*v)[q],H[f][q])[0,1]
    for f in RR:
        b=min(((c(f,(l,la,ro,D)),(l,la,ro,D)) for l in range(-90,1,5) for la in range(0,31,5) for ro in (-10,0,10) for D in (2.5,6)),key=lambda q:q[0])
        s=minimize(lambda v:c(f,v),b[1],method='Nelder-Mead',options=dict(xatol=.02,fatol=1e-5)); print(f,s.x.round(2),round(-s.fun,3))
