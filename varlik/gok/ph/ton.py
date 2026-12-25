import cv2,numpy as np
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ton(a,kol=8):
    f=a.astype('f4')/255; H,W=f.shape[:2]; s=W/8192; l=f@np.array([.2,.45,.35],'f4'); d=f[...,0]-f[...,2]; B=lambda q,r:cv2.resize(cv2.GaussianBlur(cv2.copyMakeBorder(cv2.resize(q,(1024,H*1024//W),interpolation=3),0,0,256,256,cv2.BORDER_WRAP),(0,0),r,borderType=cv2.BORDER_REFLECT)[:,256:-256],(W,H),interpolation=2)
    d=cv2.GaussianBlur(d,(0,0),2.2*s); g=ss(.055,.185,d+.25*(B(l,30)-l)*0)          # mavi boşluk
    lm=B(l,55); n=(l-lm)*1.55+(lm-.70)*.45+.52
    X=[.10,.28,.42,.54,.66,.80,.96]; C=np.array([(.55,.45,.64),(.655,.54,.71),(.76,.62,.77),(.865,.705,.81),(.95,.805,.865),(.99,.91,.93),(1,.98,.97)]); c=np.stack([np.interp(n,X,C[:,k]) for k in range(3)],-1).astype('f4')
    gk=np.stack([.645+(n-.5)*.7,.62+(n-.5)*.62,.815+(n-.5)*.34],-1); g=(g*.86)[...,None]; r=c*(1-g)+gk*g; return (np.clip(r,0,1)[...,::-1]*255+.5).astype('u1')
if __name__=='__main__':
    a=cv2.imread('g8.png'); cv2.imwrite('k8.png',ton(a)); a=cv2.imread('g16.png'); H,W=a.shape[:2]
    cv2.imwrite('k16.png',ton(a),[cv2.IMWRITE_PNG_COMPRESSION,2])
