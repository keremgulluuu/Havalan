import cv2,numpy as np,sys,subprocess
p=sys.argv[1]; F=list(range(1788,1934,6))
if 'hi' in p: subprocess.run('python hi.py '+' '.join(map(str,sorted(set(F)|{f+3 for f in F}))),shell=True,stdout=subprocess.DEVNULL)
# 3 karelik fark, kart ve ışın hariç
for f in F:
    A,B=[cv2.cvtColor(cv2.resize(cv2.imread(p%q),(960,540),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for q in(f,f+3)]
    pt=cv2.goodFeaturesToTrack(A,900,.01,8); q,st,_=cv2.calcOpticalFlowPyrLK(A,B,pt,None,winSize=(25,25),maxLevel=4); b,s2,_=cv2.calcOpticalFlowPyrLK(B,A,q,None,winSize=(25,25),maxLevel=4); ok=(st[:,0]==1)&(np.linalg.norm(b-pt,axis=2)[:,0]<.4); x=pt[ok,0]*2; d=(q-pt)[ok,0]*2/3
    o=[]
    for y0,y1 in((0,130),(130,260),(260,400),(400,500),(790,900),(900,1080)):
        m=(x[:,1]>=y0)&(x[:,1]<y1); 
        if m.sum()<12: o.append('   -   '); continue
        sx=np.polyfit(x[m,0]-960,d[m,0],1); o.append(f'{np.median(d[m,1]):+5.2f} [{np.percentile(d[m,1],15):+.1f},{np.percentile(d[m,1],85):+.1f}] ax{sx[0]*1000:+.1f}')
    print(f,' | '.join(o))
