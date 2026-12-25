import sys,re,difflib,subprocess
from faster_whisper import WhisperModel
from anlatim import SAT
nz=lambda t:re.sub(r'[^a-zçğıöşü ]','',t.replace('İ','i').replace('I','ı').replace('â','a').lower())
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-ac','1','-ar','16000','../cikti/_a.wav']); m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=8)
s,_=m.transcribe(__import__('librosa').load('../cikti/_a.wav',sr=16000)[0],language='tr',word_timestamps=True,condition_on_previous_text=False); W=[w for x in s for w in x.words]
for i,(t0,t1,t) in enumerate(SAT):
    b=SAT[i+1][0]-.15 if i+1<len(SAT) else 99; h=' '.join(w.word.strip() for w in W if t0-.35<=w.start<b-.1); r=difflib.SequenceMatcher(None,nz(t),nz(h)).ratio(); print(f'{t0:6.2f} {r:.2f} | {t} | {h}')
