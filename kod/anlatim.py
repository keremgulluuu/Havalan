# Türkçe seslendirme. Her satır: (başlangıç sn, en geç bitiş sn, metin). Zamanlar referans anlatımın cümle başlarına oturur.
import sys,os,json,re,difflib
SAT=[
(2.16,3.45,"Yükseliyor musun?"),
(5.95,9.55,"İşte tam o anda platformlar ödemelerini donduruyor."),
(11.5,13.5,"Havalan'ı bu yüzden kurduk."),
(13.75,15.95,"Yükselmen için gereken her şey burada."),
(16.44,19.5,"Önce seni bütün rezervasyon kanallarına açıyoruz."),
(19.7,22.6,"Turlar, transferler, oteller."),
(23.16,25.4,"Sonra hepsini tek panelden yönetiyoruz."),
(25.6,27.1,"Rüzgâr gülüyle tanış."),
(27.25,31.9,"Her ödemeyi, onaylanma ihtimali en yüksek kanala yönlendirir."),
(32.4,34.1,"Her ödemeye biz bakıyoruz."),
(34.3,38.6,"Tek düğme yeter, gelen her parayı otomatik takip ediyoruz."),
(39.2,44.2,"Birinde sorun çıkarsa, kanalla çoktan telefonda oluyoruz."),
(44.85,45.6,"İşte, çözüldü."),
(45.75,48.3,"Sen parmağını bile kıpırdatmadın."),
(48.7,50.5,"Rezervasyonlar da anında onaylanır."),
(50.75,54.4,"Misafirin ister kartla ödesin, ister tek dokunuşla."),
(54.75,55.8,"Dahası var."),
(56.0,59.6,"Misafir bilgilerin kendi kasanda saklanır."),
(60.1,64.3,"Yarın kanal değiştirsen bile, misafirin fark etmez."),
(64.7,66.6,"Artık sen de havalan."),
(68.1,69.2,"Havalan!"),
(69.5,72.6,"İhtiyacın olan son rezervasyon sistemi."),
]
K='../varlik/anlatim2/'
if __name__=='__main__':
    import torch,torchaudio
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    if 'indir' in sys.argv: 
        from huggingface_hub import snapshot_download; snapshot_download('ResembleAI/chatterbox',allow_patterns=['ve.pt','t3_mtl23ls_v2.safetensors','s3gen.pt','grapheme_mtl_merged_expanded_v1.json','conds.pt','Cangjie5_TC.json']); print('indi'); sys.exit()
    os.makedirs(K,exist_ok=True); D=os.environ.get('CIHAZ','cuda'); torch.set_num_threads(10); m=ChatterboxMultilingualTTS.from_pretrained(device=D); N=int(sys.argv[1]); sec=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(len(SAT))
    for i in sec:
        for n in range(N):
            y=f'{K}{i:02d}_{n}.wav'
            if os.path.exists(y): continue
            torch.manual_seed(1000*i+n+7); w=m.generate(SAT[i][2],language_id='tr',audio_prompt_path='../varlik/anlatim_ses.wav',exaggeration=[.5,.6,.45,.55][n%4],cfg_weight=[.5,.4,.5,.3][n%4],temperature=.7); torchaudio.save(y,w.cpu(),m.sr); print(i,n,round(w.shape[1]/m.sr,2),flush=True)
