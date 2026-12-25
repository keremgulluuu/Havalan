# seçilen denemeleri keser, eşitler, yerine koyar -> cikti/anlatim.wav (48k stereo, 74.683 sn)
import json,subprocess,numpy as np,soundfile as sf,sys
from anlatim import SAT,K
S=json.load(open('../cikti/anlatim_sec.json',encoding='utf8')); SR=48000; N=int(74.6834*SR); out=np.zeros(N)
#  satır: (deneme, başlangıç, hız)
YER={0:(3,2.16,1),1:(3,5.95,1),2:(4,11.5,1),3:(0,13.75,1.02),4:(2,16.42,1.01),5:(3,19.72,1),6:(4,23.1,1.09),7:(2,25.6,1),8:(3,27.32,1),9:(2,32.4,1),10:(1,34.3,1),11:(4,39.2,1),12:(2,44.55,1),13:(1,45.8,1),14:(0,48.38,1.05),15:(1,50.78,1),16:(4,54.78,1),17:(2,56.0,1),18:(0,60.1,1),19:(3,64.75,1),20:(0,68.12,1),21:(2,69.5,1)}
rap=[]
for i,(n,t0,hz) in YER.items():
    x=next(q for q in S[str(i)] if q['p'].endswith(f'{i:02d}_{n}.wav'))
    f=f"atrim={x['a']}:{x['b']+.04},asetpts=N/SR/TB,aresample=48000,highpass=f=75,equalizer=f=240:t=q:w=1:g=-1.5,equalizer=f=3400:t=q:w=1.1:g=2.2,highshelf=f=9000:g=2,deesser=i=.35,acompressor=threshold=-24dB:ratio=3:attack=6:release=90:makeup=1"+(f",rubberband=tempo={hz}:formant=preserved" if hz!=1 else '')
    r=subprocess.run(['ffmpeg','-v','error','-i',x['p'],'-af',f,'-ac','1','-f','f32le','-'],capture_output=True); assert r.returncode==0,r.stderr[-300:]
    y=np.frombuffer(r.stdout,'f4').astype(float); fi,fo=int(.012*SR),int(.05*SR); y=y.copy(); y[:fi]*=np.linspace(0,1,fi); y[-fo:]*=np.linspace(1,0,fo)**1.5
    e=np.sqrt(np.convolve(y**2,np.ones(2400)/2400,'same')); g=.105/np.sqrt(np.mean(y[e>e.max()*.12]**2)); g=min(g,.62/np.abs(y).max()*1.25); y*=g
    a=int(t0*SR); out[a:a+len(y)]+=y; rap.append((i,t0,round(t0+len(y)/SR,2)))
for p,q in zip(rap,rap[1:]): print(p, 'boşluk',round(q[1]-p[2],2)) if 1 else 0
out=np.tanh(out/.7)*.7
# çok hafif oda: kuru sesi müziğe oturtur
rs=np.random.RandomState(3); ir=rs.randn(2,int(.32*SR))*np.exp(-np.arange(int(.32*SR))/SR/.075); ir[:,:int(.012*SR)]=0
from scipy.signal import fftconvolve,butter,sosfilt
sos=butter(2,[300,5200],'band',fs=SR,output='sos'); w=np.stack([sosfilt(sos,fftconvolve(out,ir[k])[:N]) for k in (0,1)],1); w*=.055*np.sqrt(np.mean(out**2)/np.mean(w**2))/.55*.55*1.6
sf.write('../cikti/voiceover_tr.wav',np.stack([out,out],1)+w,SR,subtype='PCM_24'); print(rap[-1],np.abs(out).max())
