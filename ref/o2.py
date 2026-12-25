import sys,cv2,numpy as np
from kutu import rd,M,bb
def out(n,r): print('##',n); print(' '.join(r))
k=sys.argv[1]
if k=='a': # S04 kart kutusu
    r=[]
    for i,f in rd(727,898,3):
        m=cv2.morphologyEx(((f.min(2)<150)&~M(f,'pink')).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9))); 
        y=np.where(m.mean(1)>.12)[0]; x=np.where(m.mean(0)>.10)[0]
        r.append(f"{i}:"+(f"{x[0]},{y[0]},{x[-1]-x[0]+1}x{y[-1]-y[0]+1}" if len(x) and len(y) else '-'))
    out('S04 kart',r)
if k=='b': # logo S05: sağ alt "ub" ve sol "R" sütunları
    r=[]
    for i,f in rd(976,1185,4):
        m=M(f,'pink')&(f[...,1]<60); m=m[400:700,600:1330]; n,l,s,c=cv2.connectedComponentsWithStats(m.astype(np.uint8)); s=s[1:]; s=s[s[:,4]>250]
        r.append(f"{i}:{600+s[:,0].min()},{400+s[:,1].min()},{(s[:,0]+s[:,2]).max()-s[:,0].min()}x{(s[:,1]+s[:,3]).max()-s[:,1].min()}" if len(s) else f'{i}:-')
    out('S05 logo',r)
if k=='c': # kredi kartı döner dörtgen
    r=[]
    for i,f in rd(3013,3200,3):
        m=M(f,'pink')&(f[...,1]<115); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25))); m[:300]=0
        n,l,s,c=cv2.connectedComponentsWithStats(m); 
        if n<2: r.append(f'{i}:-'); continue
        j=1+np.argmax(s[1:,4]); (cx,cy),(w,h),a=cv2.minAreaRect(np.argwhere(l==j)[:,::-1].astype(np.float32)); r.append(f"{i}:{cx:.0f},{cy:.0f},{w:.0f}x{h:.0f},{a:.0f}")
    out('kart min alan',r)
if k=='d': # küre: dış halka
    r=[]
    for i,f in rd(3957,4091,4):
        g=f.astype(int); row=g[:, 700:1220]; m=(g[...,2]-g[...,1]>45); x=np.where(m[500:560,:].sum(0)>8)[0]; y=np.where(m[:,930:990].sum(1)>8)[0]
        r.append(f"{i}:x{x[0] if len(x) else 0}-{x[-1] if len(x) else 0} y{y[0] if len(y) else 0}-{y[-1] if len(y) else 0}")
    out('kure',r)
if k=='e': # beyaz büyüyen kart ödeme + meet koyu
    r=[]
    for i,f in rd(2437,2478,2):
        m=(np.abs(f.astype(int)-np.array([36,34,33])).max(2)<9); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((15,15))); r.append(f"{i}:{bb(m,20)}")
    out('meet buyume',r)
    r=[]
    for i,f in rd(3608,3690,3):
        d=(f.min(2)>250); d[:, :300]=0; d[:,1650:]=0; m=cv2.morphologyEx((f[...,1]<243).astype(np.uint8)&(np.abs(f[...,2].astype(int)-f[...,1])<14),cv2.MORPH_OPEN,np.ones((7,7))); r.append(f"{i}:{bb(m,12,(200,100,1720,900))}")
    out('toggle S18 hap',r)
if k=='f': # son logo beyaz bağlı bileşen; 3 metin satırı
    r=[]
    for i,f in rd(4110,4250,5):
        m=((M(f,'pink')&(f[...,2]>225)&(f[...,0]>190))|(f.min(2)>225)); m=m[60:560,480:1440]; n,l,s,c=cv2.connectedComponentsWithStats(m.astype(np.uint8)); s=s[1:]; s=s[s[:,4]>max(300,.12*s[:,4].max())]
        r.append(f"{i}:{480+s[:,0].min()},{60+s[:,1].min()},{(s[:,0]+s[:,2]).max()-s[:,0].min()}x{(s[:,1]+s[:,3]).max()-s[:,1].min()}")
    out('son logo',r)
    r=[]
    for i,f in rd(2917,3070,6): r.append(f"{i}:{bb(M(f,'dark'),3,(100,60,1910,440))}")
    out('Subscriptions siyah',r)
