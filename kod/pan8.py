import cv2,numpy as np,json
G=lambda f:cv2.cvtColor(cv2.resize(cv2.imread('../ref/hi/%05d.jpg'%f),(480,270),interpolation=3),6).astype('f4')
A={}
for f in range(1698,1757):
    a,b=G(f),G(f+1); 
    if np.abs(a-b).mean()<1.6: continue
    V=[]
    for x0,y0,x1,y1 in ((330,70,470,170),(280,60,420,180),(330,100,470,230),(200,60,340,150)):
        t=a[y0:y1,x0:x1]; X0,Y0=max(0,x0-190),max(0,y0-60); r=cv2.matchTemplate(b[Y0:min(270,y1+30),X0:min(480,x1+15)],t,cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(r)
        q=[0,0]
        for k,(i,j) in enumerate(((1,0),(0,1))):
            x,y=l
            if 0<x<r.shape[1]-1 and 0<y<r.shape[0]-1: m,c,p=r[y-j,x-i],r[y,x],r[y+j,x+i]; q[k]=.5*(m-p)/(m-2*c+p+1e-9)
        V.append((v,(X0+l[0]+q[0]-x0)*4,(Y0+l[1]+q[1]-y0)*4))
    V.sort(reverse=True); A[f]=V[0]; print(f,'%.2f %.1f %.1f'%V[0],'| %.2f %.1f %.1f'%V[1])
K=sorted(A); cx=cy=0; P=[(K[0],0.,0.)]
for f in K: cx+=float(A[f][1]); cy+=float(A[f][2]); P.append((f+1,cx,cy))
json.dump(P,open('../ref/olcum/pan8.json','w')); print([(p[0],round(p[1]),round(p[2])) for p in P])
