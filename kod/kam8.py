import numpy as np,json
from scipy.optimize import least_squares
# karo koordinatı (455x256): spi, gL,gR kılıç ucu, sL,sR omuz, tL,tR kanca ucu
O={1555:dict(gL=(193,111),gR=(263,111)),1568:dict(gL=(189,115),gR=(267,113)),1578:dict(gL=(177,119),gR=(278,119),sp=(226,99)),1584:dict(gL=(163,122),gR=(291,120),sp=(227,95)),
1590:dict(gL=(136,131),gR=(316,123),sp=(226,88),sL=(164,115),sR=(291,109)),1594:dict(gL=(110,139),gR=(342,131),sp=(226,81),sL=(152,115),sR=(301,110)),
1598:dict(gL=(70,151),gR=(375,143),sp=(224,73),sL=(141,115),sR=(314,111),tL=(184,74),tR=(266,77)),1602:dict(gL=(14,172),gR=(428,161),sp=(224,62),sL=(122,117),sR=(329,112),tL=(180,74),tR=(270,72)),
1606:dict(sp=(224,46),sL=(100,113),sR=(351,111),tL=(172,58),tR=(278,58)),1610:dict(sp=(223,33),sL=(82,115),sR=(366,111),tL=(166,50),tR=(282,48)),1614:dict(sp=(222,26),sL=(64,113),sR=(379,115),tL=(159,43),tR=(284,43)),
1622:dict(sp=(222,15),sL=(40,117),sR=(402,115),tL=(153,32),tR=(290,30)),1630:dict(sp=(222,9),sL=(22,116),sR=(416,114),tL=(145,24),tR=(290,22)),1638:dict(sp=(220,0),sL=(0,113),sR=(434,113),tL=(140,16),tR=(302,13)),1646:dict(sL=(-12,113),sR=(450,117),tL=(133,8),tR=(303,4))}
FR=list(O)
def R(p,y,r): # kamera: x sağ, y yukarı, -z ileri ; p=0 ufka +y yönüne bakar, 90 yukarı
    cp,sp=np.cos(p),np.sin(p); f=np.array([np.sin(y)*cp,np.cos(y)*cp,sp]); r0=np.array([np.cos(y),-np.sin(y),0]); u=np.cross(r0,f); c,s=np.cos(r),np.sin(r); return r0*c+u*s,u*c-r0*s,f
def pt(M):
    gy,gz,sx,sy,tx,ty,tz,py,pz=M[:9]; return dict(gL=(-1,gy,gz),gR=(1,gy,gz),sL=(-sx,sy,0),sR=(sx,sy,0),tL=(-tx,ty,tz),tR=(tx,ty,tz),sp=(0,py,pz))
def pr(c,X,F):
    r,u,f=R(c[3],c[4],c[5]); d=np.array(X)-c[:3]; z=max(d@f,.02); return 227.5+F*(d@r)/z,128-F*(d@u)/z
def art(v):
    M=v[:10]; F=v[9]*100; P=pt(M); C=v[10:].reshape(-1,6); e=[]
    for c,fr in zip(C,FR):
        for k,(x,y) in O[fr].items(): a,b=pr(c,P[k],F); e+= [a-x,b-y]
        e+=[(c[0])*30,(c[1]+.43)*25,c[4]*60,c[5]*60]
    Z=C[:,2]; f=np.array(FR); V=np.diff(Z)/np.diff(f); e+=list(np.diff(V)*150); W=np.diff(C[:,3])/np.diff(f); e+=list(np.diff(W)*400)
    e+=[(M[0]+0)*4,(M[7])*20,(M[1]+1.6)*2,(M[2]-1)*3,(M[9]-3.3)*3,(M[3])*4]
    return np.array(e)
if __name__=='__main__':
    best=None
    for F0 in (2.6,3.3,4.2):
        v0=[0,-1.6,1,0,.4,0,.6,0,1.3,F0]; 
        for fr in FR: v0+= [0,-.43,-1.6-F0*100/np.interp(fr,[1555,1578,1590,1598,1602,1610,1646],[35,51,90,152,207,650,900]) if fr<1604 else -F0*100/np.interp(fr,[1606,1614,1630,1646],[126,159,197,232]),np.interp(fr,[1555,1602,1622,1646],[1.45,1.42,1.2,1.1]),0,0]
        s=least_squares(art,v0,x_scale='jac',max_nfev=400); 
        print(F0,round(s.cost,1)); 
        if best is None or s.cost<best.cost: best=s
    v=best.x; print('model',v[:10].round(3)); C=v[10:].reshape(-1,6)
    for fr,c in zip(FR,C): 
        P=pt(v); print(fr,c[:3].round(3),np.degrees(c[3:]).round(1),' '.join(f'{k}:{pr(c,P[k],v[9]*100)[0]-x:.0f},{pr(c,P[k],v[9]*100)[1]-y:.0f}' for k,(x,y) in O[fr].items()))
    json.dump(dict(M=v[:10].tolist(),fr=FR,C=C.tolist()),open('../ref/olcum/kam8.json','w'))
