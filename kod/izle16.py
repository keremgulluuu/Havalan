import cv2,numpy as np,sys,json
C={'pem':(218,0,130),'mor':(140,95,250),'yes':(165,235,50),'mav':(95,145,225)}
R={k:{} for k in C}
for f in range(3368,3560):
    im=cv2.imread(f'../ref/f960/{f:05d}.jpg')[:,:,::-1].astype(int)
    for k,c in C.items():
        r,g,b=im[...,0],im[...,1],im[...,2]
        if k=='pem': m=(r>190)&(g<75)&(b>90)&(b<190)
        if k=='mor': m=(b>225)&(r>105)&(r<195)&(g>60)&(g<165)&(b-g>80)
        if k=='yes': m=(g>205)&(b<115)&(r>125)&(r<232)
        if k=='mav': m=(b>190)&(r<165)&(r>60)&(g>105)&(g<195)&(b-r>62)&(g-r>25)
        m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))
        n,l,s,ce=cv2.connectedComponentsWithStats(m)
        L=[]
        for i in range(1,n):
            if s[i,4]<12: continue
            q=cv2.minAreaRect(np.argwhere(l==i)[:,::-1].astype(np.float32)); w,h=q[1]
            if min(w,h)<3 or max(w,h)/min(w,h)>1.45: continue
            a=q[2]; a=a-90 if a>45 else a
            L.append((int(s[i,4]),round(q[0][0]*2,1),round(q[0][1]*2,1),round((w+h),1),round(a,1)))
        if L: R[k][f]=sorted(L,reverse=True)[:3]
json.dump(R,open('../ref/olcum/cip.json','w'),default=float)
for k in R:
    print('##',k)
    for f in list(range(3368,3400,2))+list(range(3400,3430,10))+list(range(3430,3500,3)): print(f,*[x[1:] for x in R[k].get(f,[])][:2 if k!='pem' else 3])
