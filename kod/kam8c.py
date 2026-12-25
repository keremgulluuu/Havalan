import numpy as np,json
from scipy.optimize import least_squares
from kam8 import O,R,pr
FR=list(O); 
KEN={1555:(66,363),1568:(68,365),1578:(68,365),1584:(70,362),1590:(69,362),1598:(68,360),1606:(70,362),1622:(67,367),1630:(68,365),1638:(56,360)}
HC={1614:(110,170,150,275,150),1622:(114,152,160,287,160),1630:(112,150,165,298,163),1638:(113,143,168,300,168),1646:(117,128,176,305,178)}
HG={1590:(103,196,133,258,133),1598:(104,178,155,281,155),1602:(108,150,178,302,178),1606:(122,105,215,340,215),1614:(205,)}
NM=15
def pt(M):
    gy,gz,sx,sy,tx,ty,tz,py,pz=M[:9]; return dict(gL=(-1,gy,gz),gR=(1,gy,gz),sL=(-sx,sy,0),sR=(sx,sy,0),tL=(-tx,ty,tz),tR=(tx,ty,tz),sp=(0,py,pz))
def art(v,say=0):
    M=v[:NM]; F=v[9]*100; rp,rg,zg,rc,zc=M[10:15]; P=pt(M); C=v[NM:].reshape(-1,6); e=[]
    for c,fr in zip(C,FR):
        def ek(X,x,y,w=1):
            a,b=pr(c,X,F); 
            if say: print(fr,'%.0f,%.0f'%(a-x if x is not None else 0,b-y),end=' ')
            if x is not None: e.append((a-x)*w)
            e.append((b-y)*w)
        for k,(x,y) in O[fr].items(): ek(P[k],x,y)
        for H,r,z in ((HC,rc,zc),(HG,rg,zg)):
            if fr in H:
                h=H[fr]; ek((0,-r,z),None,h[0],.8); 
                if len(h)>1:
                    # görünür siluet uçları: teğet
                    d=max(-c[1],r+.01); a=np.arcsin(min(.999,r/d)); ek((-r*np.cos(a),-r*np.sin(a),z),h[1],h[2],.4); ek((r*np.cos(a),-r*np.sin(a),z),h[3],h[4],.4)
        if fr in KEN:
            r_,u,f=R(c[3],c[4],c[5]); D=np.hypot(c[0],c[1]); a0=np.arctan2(-c[0],-c[1]); a=np.arcsin(min(.99,rp/D))
            for x,s in zip(KEN[fr],(-1,1)):
                w=f*F+r_*(x-227.5)-u*(250-128); az=np.arctan2(w[0],w[1]); e.append((az-a0-s*a)*150)
                if say: print('k%.1f'%((az-a0-s*a)*150),end=' ')
        if say: print()
        e+=[c[0]*30,c[4]*60,c[5]*60]
    f=np.array(FR)
    for i,w in ((2,150),(1,1500),(3,400)): W=np.diff(C[:,i])/np.diff(f); e+=list(np.diff(W)*w)
    e+=list((C[:,1]-C[:,1].mean())*15)
    e+=[(M[0])*4,M[7]*10,(M[9]-3.0)*2,(M[8]-3)*1.0]
    return np.array(e)
best=None
for F0 in (2.2,3,4):
  for y0 in (-.3,-.45):
    v0=[0,-1.2,1,0,.5,-.2,.7,-.1,3,F0,.2,.22,-1.2,.22,-.3]
    for fr in FR: v0+= [0,y0,-1.4-F0*100/np.interp(fr,[1555,1578,1590,1598,1602,1606],[35,51,90,152,207,300]) if fr<1608 else -F0*100/np.interp(fr,[1606,1614,1630,1646],[126,159,197,232]),np.interp(fr,[1555,1602,1622,1646],[1.45,1.42,1.2,1.1]),0,0]
    try: s=least_squares(art,v0,x_scale='jac',max_nfev=500)
    except Exception as E: print(E); continue
    print(F0,y0,round(s.cost,1),s.x[:NM].round(3))
    if best is None or s.cost<best.cost: best=s
v=best.x; art(v,1); C=v[NM:].reshape(-1,6)
for fr,c in zip(FR,C): print(fr,c[:3].round(3),np.degrees(c[3:]).round(1))
json.dump(dict(M=v[:NM].tolist(),fr=FR,C=C.tolist()),open('../ref/olcum/kam8.json','w'))
