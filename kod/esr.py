import torch,torch.nn as nn,torch.nn.functional as F,numpy as np,sys
from PIL import Image
class R(nn.Module):
    def __init__(s,n=64,g=32):
        super().__init__()
        for i in range(5): setattr(s,f'conv{i+1}',nn.Conv2d(n+g*i,g if i<4 else n,3,1,1))
    def forward(s,x):
        L=[x]
        for i in range(4): L.append(F.leaky_relu(getattr(s,f'conv{i+1}')(torch.cat(L,1)),.2))
        return s.conv5(torch.cat(L,1))*.2+x
class RR(nn.Module):
    def __init__(s): super().__init__(); s.rdb1,s.rdb2,s.rdb3=R(),R(),R()
    def forward(s,x): return s.rdb3(s.rdb2(s.rdb1(x)))*.2+x
class N(nn.Module):
    def __init__(s):
        super().__init__(); c=lambda a,b:nn.Conv2d(a,b,3,1,1); s.conv_first=c(3,64); s.body=nn.Sequential(*[RR() for _ in range(23)]); s.conv_body=c(64,64); s.conv_up1=c(64,64); s.conv_up2=c(64,64); s.conv_hr=c(64,64); s.conv_last=c(64,3)
    def forward(s,x):
        l=lambda q:F.leaky_relu(q,.2); f=s.conv_first(x); f=f+s.conv_body(s.body(f)); f=l(s.conv_up1(F.interpolate(f,scale_factor=2))); f=l(s.conv_up2(F.interpolate(f,scale_factor=2))); return s.conv_last(l(s.conv_hr(f)))
torch.set_num_threads(8); m=N(); m.load_state_dict(torch.load(sys.argv[1],weights_only=True)['params_ema']); m=m.eval(); a=np.array(Image.open(sys.argv[2]).convert('RGB')).astype('f4')/255; H,W=a.shape[:2]; o=np.zeros((H*4,W*4,3),'f4'); T,P=240,16
A=np.pad(a,((P,P),(P,P),(0,0)),'reflect')
with torch.no_grad():
    for y in range(0,H,T):
        for x in range(0,W,T):
            h,w=min(T,H-y),min(T,W-x); t=torch.from_numpy(A[y:y+h+2*P,x:x+w+2*P].transpose(2,0,1).copy())[None].float(); r=m(t)[0].float().clamp(0,1).cpu().numpy().transpose(1,2,0); o[y*4:(y+h)*4,x*4:(x+w)*4]=r[P*4:P*4+h*4,P*4:P*4+w*4]
Image.fromarray((o*255).round().astype('u1')).save(sys.argv[3]); print(o.shape)
