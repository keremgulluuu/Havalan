# Tek arada biten ağır işler: 2K 60 fps kodlama + iki ses karışımı. kod/ içinden: python encode_2k.py
import subprocess as S,time,sys
t=time.time(); g=lambda m:print('%4d sn  %s'%(time.time()-t,m),flush=True)
def c(a,**k):
    r=S.run(a,capture_output=True,text=True,encoding='utf8',errors='replace',**k); print((r.stdout+r.stderr).strip()[-1500:],flush=True)
    if r.returncode: g('HATA %s'%a[:3]); sys.exit(1)
V='../cikti/film_2k.mp4'
c(['ffmpeg','-y','-v','error','-framerate','60','-start_number','1','-i','../cikti/tam/%05d.jpg','-vf','scale=2560:1440:in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p','-c:v','h264_nvenc','-preset','p7','-tune','hq','-rc','vbr','-cq','16','-b:v','0','-maxrate','80M','-bufsize','160M','-spatial-aq','1','-temporal-aq','1','-bf','3','-profile:v','high','-g','120','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-movflags','+faststart',V]); g('goruntu bitti')
c([sys.executable,'ses_listesi.py',V]); g('ses listesi')
c([r'C:\Program Files\Git\bin\bash.exe','karistir.sh','ses_liste','Havalan_2k60']); g('muzikli bitti')
c([r'C:\Program Files\Git\bin\bash.exe','karistir.sh','ses_liste_v','Havalan_anlatimli_2k60','--voice-safe','--voice-depth','light']); g('anlatimli bitti'); print('BITTI')
