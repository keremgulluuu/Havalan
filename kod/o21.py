import cv2,numpy as np
from scipy import ndimage as nd
def blob(m,mn=60,n=1):
    l,k=nd.label(m); 
    if not k: return []
    s=nd.sum(m,l,range(1,k+1)); o=np.argsort(-s)[:n]; r=[]
    for i in o:
        if s[i]<mn: continue
        y,x=np.where(l==i+1); r.append((x.min(),y.min(),x.max(),y.max(),int(s[i])))
    return r
if __name__=="__main__":
  for f in range(3875,3957,3):
      a=cv2.imread('../ref/hi/%05d.jpg'%f).astype(int); B,G,R=a[...,0],a[...,1],a[...,2]; mx=a.max(2); mn=a.min(2)
      lime=(G>200)&(B<190)&(G-B>45); red=(R>200)&(R-G>70)&(R-B<R-G+30)&(B<200)&(G<185)&(R-B>40); mor=(B>200)&(B-G>40)&(R<225)&(R>120); 
      gri=(mx<150)&(mx-mn<12)
      txt=(mn<120)
      out=[f]
      for nm,m in (('L',lime),('K',red),('M',mor)):
          b=blob(m,40); out.append(nm+(' %d,%d w%d'%((b[0][0]+b[0][2])/2,(b[0][1]+b[0][3])/2,b[0][2]-b[0][0]) if b else ' -'))
      sub=gri.copy(); sub[:640]=0; b=blob(sub,40); out.append('D'+(' %d,%d w%d'%((b[0][0]+b[0][2])/2,(b[0][1]+b[0][3])/2,b[0][2]-b[0][0]) if b else ' -'))
      if f>3896:
          m=(mn<150); m[:int(330)]=0 if f<3950 else m[:330]; m[720:]=0; m[:, :480]=0; m[:,1420:]=0
          ls=[b for b in blob(m,900,6)]; out.append('F '+' '.join('%d-%d/%d-%d'%(b[0],b[2],b[1],b[3]) for b in sorted(ls)))
      print(*out,sep=' | ')
  