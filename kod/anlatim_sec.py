# denemeleri keser, whisper ile doğrular, en iyisini seçer -> cikti/anlatim_sec.json
import glob,json,re,difflib,numpy as np,librosa,sys
from faster_whisper import WhisperModel
from anlatim import SAT,K
nz=lambda t:re.sub(r'[^a-zçğıöşüâ ]','',t.replace('İ','i').replace('I','ı').lower()).replace('â','a').replace(' ','')
m=WhisperModel('large-v3-turbo' if 'l' in sys.argv else 'small',device='cpu',compute_type='int8',cpu_threads=8); R={}
for p in sorted(glob.glob(K+'??_*.wav')):
    i=int(p[-8:-6]) if p[-6]=='_' else int(re.search(r'(\d\d)_',p).group(1)); y,sr=librosa.load(p,sr=16000); s,_=m.transcribe(y,language='tr',word_timestamps=True,condition_on_previous_text=False); W=[w for x in s for w in x.words]
    if not W: continue
    t=' '.join(w.word.strip() for w in W); e=librosa.feature.rms(y=y,frame_length=640,hop_length=160)[0]; on=np.where(e>.02*e.max()*2)[0]; a=max(on[0]*.01-.03,0); b=min(W[-1].end+.25,on[-1]*.01+.06)
    if b-a<.4: continue
    f0,_,pv=librosa.pyin(y[int(a*sr):int(b*sr)],fmin=60,fmax=400,sr=sr); R.setdefault(i,[]).append(dict(p=p,a=round(a,3),b=round(b,3),sure=round(b-a,2),puan=round(difflib.SequenceMatcher(None,nz(t),nz(SAT[i][2])).ratio(),3),metin=t,f0=round(float(np.nan_to_num(np.nanmedian(f0)))),oyn=round(float(np.nanstd(12*np.log2(f0/np.nanmedian(f0)))),1)))
json.dump(R,open('../cikti/anlatim_sec.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
for i,L in R.items():
    print(i,SAT[i][2],'| yer',round((SAT[i+1][0] if i+1<len(SAT) else 74)-SAT[i][0],2))
    for x in sorted(L,key=lambda q:-q['puan']): print('    ',x['p'][-8:],x['puan'],x['sure'],x['f0'],x['oyn'],x['metin'])
