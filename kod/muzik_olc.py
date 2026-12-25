# tempo, ton, vuruş netliği, yoğunluk eğrisi
import glob,json,librosa,numpy as np,os
MJ=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]);MN=np.array([6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17]);N='C C# D D# E F F# G G# A A# B'.split()
def olc(p):
    y,sr=librosa.load(p,sr=22050,mono=True,duration=110); o=librosa.onset.onset_strength(y=y,sr=sr); t=float(librosa.feature.tempo(onset_envelope=o,sr=sr,start_bpm=114)[0]); ac=librosa.autocorrelate(o,max_size=400); ac/=ac[0]
    L=np.arange(20,100); q=L[np.argmax(ac[20:100])]; c=librosa.feature.chroma_stft(y=y,sr=sr).mean(1); s=[(np.corrcoef(np.roll(M,k),c)[0,1],N[k]+m) for k in range(12) for M,m in((MJ,''),(MN,'m'))]
    r=librosa.feature.rms(y=y)[0]; b=[round(20*np.log10(x.mean()+1e-6)) for x in np.array_split(r,11)]; return dict(bpm=round(t,1),net=round(float(ac[max(1,round(60/t*sr/512))]),2),ton=max(s)[1],ses=b,parlak=int(librosa.feature.spectral_centroid(y=y,sr=sr).mean()),on=round(float(len(librosa.onset.onset_detect(onset_envelope=o,sr=sr))/(len(y)/sr)),1))
if __name__=='__main__':
    R={}
    for p in sorted(glob.glob('../varlik/muzik/*.mp3')):
        try: R[os.path.basename(p)[:-4]]=olc(p)
        except Exception as e: print(p,e)
    json.dump(R,open('../varlik/muzik/olcu.json','w'))
    for k,v in sorted(R.items(),key=lambda x:x[1]['bpm']):
        if 104<=v['bpm']<=126: print(k,v['bpm'],v['net'],v['ton'],v['parlak'],v['on'],*v['ses'])
