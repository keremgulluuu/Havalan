# Ses efektleri: her satır filmdeki gerçek bir hareket, zaman = kare numarası (1 tabanlı, 60 fps)
import json,os,sys,numpy as np
KS=os.path.abspath('../varlik/sfx').replace('\\','/')+'/'; C=[]; r=np.random.default_rng(4)
def s(f,ad,rol,dB=0.,ank='start',et='',kes=None,**k):
    c=dict(t=round(float(max((f-1)/60,0)),4),label=et or str(ad),role=rol,gain_db=round(float(dB),1),anchor=ank)
    if isinstance(ad,tuple): c['id']=ad[1]
    else: c['file']=f'{KS}{ad}.wav'
    if kes: c['slice']=[round(float(kes[0]),3),round(float(kes[1]),3)]
    c.update(k); C.append(c)
L=lambda n:('L',n)
# S01 iris, ufuk, balon
s(4,2658,'ambience',-13,et='rüzgâr yatağı',kes=(4,9.4),fade_in=.8,fade_out=1.0)
s(30,2604,'whoosh',-5,'peak','iris açılır',max_dur=2.0); s(58,2584,'chime',-9,'peak','yıldız parıltısı',max_dur=2.4,fade_in=.4,fade_out=1.0)
s(128,1349,'whoosh',-9,'peak','brülör ışığı bulut altında',lowpass=3500); s(158,1471,'whoosh',-5,'peak','Yükseliyor iner'); s(170,563,'hit',-9,'peak','yazı oturur',max_dur=.8,fade_out=.4)
s(222,163,'whoosh',-9,'peak','yazı dumana döner',max_dur=1.8,lowpass=5000); s(210,1331,'ambience',-10,et='balon alevi',kes=(1.0,1.05),fade_in=.35,fade_out=.12,lowpass=6000); s(264,1465,'whoosh',-2,'end','balon hızlanır')
# S02 brülör yakın, kartlar, donma, hatalar
s(267,1349,'hit',0,'peak','brülör patlar',max_dur=1.4,fade_out=.7); s(268,1331,'ambience',-4,et='brülör alevi',kes=(1.5,1.9),fade_in=.02,fade_out=1.0)
for f,p,q in((270,-.45,0),(315,.45,1),(330,0,2)): s(f+4,1461,'whoosh',-7,'peak','cam kart gelir',pan=p,pitch=q); s(f+10,2364,'pop',-7,et='kart oturur',pan=p,pitch=q)
for i in range(12): s(276+i*3.3,2568,'click',-15+i*.3,et='sayaç',pitch=round(i*.35),pan=-.4,max_dur=.07,fade_out=.03)
s(348,1175,'ambience',-7,et='buz rüzgârı',kes=(1,3.6),fade_in=.6,fade_out=1.2); s(352,172,'glass',-9,et='buz tutar',kes=(.1,1.5),fade_in=.15,fade_out=.6,highpass=900); s(392,2836,'glass',-15,et='buz çıtlar',pitch=-3,highpass=1200); s(420,677,'hit',-12,et='donma tamam',max_dur=1.6,fade_out=1.0)
for f,p,q in((443,-.45,0),(479,.45,-1),(515,0,-2)): s(f,946,'ui',-8,et='kart hataya döner',pan=p,pitch=q,max_dur=.7,fade_out=.3); s(f+1,759,'hit',-14,et='hata darbesi',pan=p,max_dur=.35,fade_out=.2,lowpass=3000)
s(582,2608,'whoosh',-4,'end','geriye çekilir')
# S03 düşüş
s(585,1471,'whoosh',-5,'peak','donmuş balon'); s(600,167,'whoosh',-3,'peak','balon düşer',max_dur=2.6,pitch=-3,lowpass=4200); s(690,1686,'hit',-8,'peak','buluta gömülür',max_dur=1.8,fade_out=1.1,lowpass=1500)
# S04 logo, kart, kart keser, karolar
s(728,790,'riser',-6,'end','logo gerilimi'); s(731,1492,'whoosh',0,'peak','logo iner'); s(732,L(24),'hit',-3,'peak','LOGO',fade_out=1.0,max_dur=2.2); s(752,871,'chime',-10,et='logo parlar',fade_out=.8)
s(774,1464,'whoosh',-3,'peak','kredi kartı döner',pan=.35); s(788,1487,'whoosh',-1,'peak','kart keser',pan=-.1); s(790,2152,'hit',-4,et='logo yarılır',max_dur=.4); s(796,2589,'chime',-12,et='ışın',max_dur=1.0,fade_out=.5)
for i in range(5): s(814+i*5,L(26),'pop',-6,et='cam karo',pitch=i-1,pan=(-.5,.5,-.4,.45,0)[i]); 
s(812,2609,'whoosh',-8,'peak','karolar açılır',max_dur=1.2,fade_out=.5); s(868,2605,'whoosh',-4,'peak','sahne kapanır')
for i in range(5): s(888+i*4,2358,'pop',-8,et='ikon sıraya girer',pitch=i*2-3,pan=-.4+i*.2)
for i,f in enumerate((870,881,890,898,904,917)): s(f+3,1994,'click',-12,et='kelime',kes=((.005,.16),(.22,.16),(.445,.16),(.675,.16))[i%4],pan=-.4+i*.16,lowpass=5000)
for i in range(5): s(966+i*3.8,2354,'pop',-12,et='ikon söner',pitch=4-i*2,pan=.4-i*.2)
s(996,2604,'whoosh',-3,'peak','logo bulutu dolar',max_dur=2.2); s(1012,1490,'whoosh',-5,'peak','kartlar yanından geçer',pan=.4); s(988,2607,'whoosh',-6,'peak','kart geçer',pan=-.5)
for f,p,q in((1093,-.1,0),(1120,.4,2),(1147,-.4,4)): s(f+2,L(46),'ui',-3,et='kanal seçilir',pan=p,pitch=q); s(f+3,2925,'pop',-10,et='rozet',pan=p,pitch=q)
s(1183,1492,'whoosh',-1,'peak','logoya dalış')
# S06 karusel
s(1190,L(20),'whoosh',-6,'peak','ikon karosu iner'); s(1204,2358,'pop',-5,et='karo oturur'); 
for i,f in enumerate((1214,1272,1322)): s(f+8,2364,'pop',-9,et='simge çizilir',pitch=i*2); s(f+14,1994,'click',-11,et='ad yazılır',kes=((.005,.16),(.22,.16),(.445,.16))[i],lowpass=5200)
for i,f in enumerate((1262,1318)): s(f+2,L(45),'whoosh',-2,'peak','karusel kayar',pan=.3-.6*i)
s(1380,1490,'whoosh',-3,'end','yukarı çıkış')
# S07 panel
s(1392,1471,'whoosh',-3,'peak','panel yükselir'); 
for i in range(9): s(1397+i*2.6,L(66),'ui',-13,et='panel öğesi',pitch=i%5,pan=-.4+.1*i,max_dur=.2)
for i in range(15): s(1408+i*3.6,2568,'click',-14+4*np.sin(i/14*np.pi),et='ciro sayacı',pitch=round(i*.5),max_dur=.07,fade_out=.03,pan=-.1)
s(1470,L(35),'ui',-8,et='sayaç tamam'); s(1554,1492,'whoosh',-1,'end','yukarı ivme')
# S08 altın rüzgâr gülü
s(1556,2658,'ambience',-12,et='yüksek rüzgâr',kes=(20,8.2),fade_in=.3,fade_out=1.6); s(1562,2604,'whoosh',-4,'peak','direk tırmanışı',max_dur=2.3,pitch=-3); s(1600,2350,'whoosh',-7,'peak','ışın doğar',max_dur=2.6,fade_out=1.0)
for i,f in enumerate((1613,1628,1642,1656)): s(f,168,'whoosh',-6,'peak','ışın halka çizer',pan=(-.5,.5)[i%2],pitch=i)
s(1690,1465,'whoosh',-3,'peak','ışın fırlar',max_dur=1.8); s(1699,2183,'hit',-11,et='altın çınlar',max_dur=.9,fade_out=.5,pitch=-4); s(1702,939,'chime',-13,et='tepe',max_dur=1.6,fade_out=1.0)
s(1736,1492,'whoosh',-1,'peak','ışın geri döner',pan=.3); s(1752,2604,'whoosh',0,'peak','buluta dalış',pitch=-4,max_dur=2.0,lowpass=5000)
for i,f in enumerate((1772,1779,1786)): s(f,L(40),'ui',-8,et='cam kart belirir',pan=(-.5,0,.5)[i],pitch=i)
for i,f in enumerate((1806,1826,1844)): s(f,168,'whoosh',-7+i,'peak','ışın kanal arar',pan=(-.6,.6,-.3)[i],pitch=i*2)
s(1856,790,'riser',-3,'end','vuruş gerilimi'); s(1857,L(21),'hit',0,'peak','ONAY VURUŞU',fade_out=1.2,max_dur=2.6); s(1858,2589,'chime',-10,et='yeşil dalga',max_dur=1.4,fade_out=.8); s(1874,L(58),'ui',0,et='Onaylandı'); s(1936,2605,'whoosh',-4,'end','sahne geçer')
# S09 göz
for i,f in enumerate((1940,1956,1972)): s(f+3,1994,'click',-9,et='kelime',kes=((.005,.16),(.22,.16),(.445,.16))[i],pan=-.3+.3*i,lowpass=5000)
s(1998,1461,'whoosh',-4,'peak','yazı kayar',pan=.4); s(2003,2357,'pop',-5,et='gözler belirir'); s(2028,2356,'pop',-8,et='göz bakar',pan=.4); s(2050,1464,'whoosh',-4,'end','yazı toplanır')
# S10 anahtar
s(2060,2605,'whoosh',-7,'peak','anahtar gelir'); s(2080,2997,'click',2,et='tık',kes=(.0,.24)); s(2083,2585,'click',-1,et='anahtar açılır'); s(2086,L(46),'ui',-3,et='açık'); s(2090,2638,'whoosh',-12,'peak','nokta dalgası',max_dur=1.2,fade_out=.6)
s(2106,1471,'whoosh',-6,'peak','satıra dönüşür'); s(2116,1530,'paper',-8,'peak','yazı açılır'); s(2162,1490,'whoosh',-5,'end','çıkış')
# S11 ödemeler
s(2172,1461,'whoosh',-4,'peak','kart gelir')
for i,f in enumerate((2198,2232,2297)): s(f+2,L(54),'ui',-5,et='satır eklenir',pitch=i,pan=-.2+.2*i); [s(f+8+j*3.4,2568,'click',-17,et='tutar sayar',pitch=j,max_dur=.06,fade_out=.03) for j in range(6)]
for i,f in enumerate((2243,2300)): s(f,L(48),'ui',-3,et='Tamamlandı',pitch=2*i)
s(2366,2582,'click',4,et='ışık söner'); s(2370,L(12),'hit',-3,'peak','KARARMA',lowpass=2500); s(2371,946,'ui',-4,et='Reddedildi',max_dur=1.0,fade_out=.4,pitch=-3); s(2374,1486,'whoosh',-14,et='karanlık uğultu',max_dur=3.2,fade_in=.3,fade_out=1.6,lowpass=900)
for i in range(7): s(2372+i*6,2568,'click',-14,et='tutar düşer',pitch=-i,max_dur=.07,fade_out=.03)
# S12 toplantı
s(2446,2607,'whoosh',-5,'peak','pencere açılır'); s(2474,L(67),'ui',-3,et='toplantı kuruldu'); s(2516,2574,'ui',-9,et='katıldılar',max_dur=.9,fade_out=.4); s(2518,L(64),'ui',-4,et='bağlandı'); s(2556,L(66),'ui',-6,et='düzeltiliyor'); s(2577,L(69),'ui',-6,et='konuşan değişir'); s(2650,L(69),'ui',-7,et='konuşan değişir',pitch=-2)
s(2682,790,'riser',-7,'end','çözüm'); s(2686,2582,'click',4,et='ışık yanar'); s(2686,563,'hit',-3,'peak','ÇÖZÜLDÜ',max_dur=1.0,fade_out=.5); s(2688,L(63),'ui',1,et='onay hapı'); s(2690,867,'chime',-10,et='aydınlık',max_dur=1.4,fade_out=.8)
s(2764,1530,'paper',-3,'peak','satırlara iner'); 
for i in range(3): s(2772+i*7,2384,'paper',-7,et='satır dizilir',kes=(.02,.2),pan=-.3+.3*i,pitch=i)
s(2824,L(66),'ui',-7,et='sürüyor'); [s(2826+j*3,2568,'click',-14,et='tutar dolar',pitch=j,max_dur=.06,fade_out=.03) for j in range(7)]; s(2846,L(72),'ui',0,et='Tamamlandı'); s(2912,1465,'whoosh',-5,'end','kart küçülür')
# S14 rezervasyonlar
for i,f in enumerate((2917,2966,2976,2984,2992)): s(f+2,1994,'click',-10,et='kelime',kes=((.005,.16),(.22,.16),(.445,.16),(.675,.16))[i%4],pan=-.4+.2*i,lowpass=5000)
for i,(f,g) in enumerate(((2924,2936),(2962,2976),(2996,3008))): s(f,1461,'whoosh',-7,'peak','bildirim gelir',pitch=i); s(f+6,L(67),'ui',-6,et='bildirim',pitch=i); s(g,L(48),'ui',-5,et='Onaylandı',pitch=i,pan=.3)
s(3052,1464,'whoosh',-3,'peak','kart döner',pan=-.3); s(3078,2605,'whoosh',-4,'peak','kart büyür'); 
for i in range(6): s(3046+i*8,2358,'pop',-12,et='logo gelir',pitch=i-2,pan=(-.6,.6)[i%2])
s(3108,2625,'whoosh',-9,'peak','kart oturur'); s(3150,2607,'whoosh',-3,'peak','telefon yükselir',pitch=-2); s(3166,1487,'whoosh',-5,'peak','kart telefona dalar',pan=.2); s(3182,2857,'click',0,et='kart yerleşir',kes=(.09,.2)); s(3192,L(37),'ui',-4,et='Google Pay',pan=-.5); s(3203,2358,'pop',-7,et='rezerve edildi',pan=.5)
s(3209,L(74),'ui',-9,et='yükleniyor'); s(3219,L(72),'ui',2,et='ödeme tamam'); s(3222,L(26),'pop',-6,et='onay'); s(3225,600,'chime',-13,et='çın',max_dur=1.2,fade_out=.7); s(3297,1490,'whoosh',-3,'end','telefon iner')
# S16 kasa
for i,f in enumerate((3300,3315)): s(f+4,1994,'click',-8,et='kelime',kes=((.005,.16),(.22,.16))[i],pan=-.2+.4*i,lowpass=5000)
s(3368,1461,'whoosh',-5,'peak','yazı döner'); [s(3372+i*4,2364,'pop',-7,et='kimlik hapı',pitch=i,pan=(-.6,.5,.7,-.4)[i]) for i in range(4)]
s(3443,2605,'whoosh',-4,'peak','kasa kartı'); s(3472,2858,'hit',-2,et='kilitlenir',kes=(.21,.3)); 
for i,f in enumerate((3478,3508,3532,3556)): s(f,L(45),'whoosh',-8,'peak','kimlik satıra girer',pan=(-.3,.3)[i%2],pitch=i); s(f+26,L(48),'ui',-7,et='Saklandı',pan=.3,pitch=i)
s(3604,1471,'whoosh',-3,'end','kasa çıkar')
# S18 anahtar, takvim, fiş
s(3614,1461,'whoosh',-6,'peak','anahtar gelir'); s(3645,L(45),'whoosh',-3,'peak','kanal değişir',pan=.2); s(3656,2585,'click',0,et='yerine oturur',pan=.3); s(3676,1492,'whoosh',-3,'peak','takvim açılır'); s(3688,2638,'whoosh',-13,'peak','nokta dalgası',max_dur=1.0,fade_out=.5); s(3692,2358,'pop',-5,et='Yarın'); s(3706,2369,'paper',1,et='gün daire içine alınır',kes=(.02,.3))
s(3772,1530,'paper',-4,'peak','takvim fişe döner'); [s(3784+i*6,2002,'paper',-7,et='fiş satırı',kes=(.183,.13),pitch=i,highpass=500) for i in range(4)]; s(3808,L(63),'ui',-1,et='Ödeme onaylandı'); s(3872,1490,'whoosh',-1,'end','fiş yaklaşır')
# S21 odak
[s(3880+i*6,1994,'click',-11,et='kelime',kes=((.005,.16),(.22,.16),(.445,.16))[i],lowpass=5000) for i in range(3)]
[s(3894+i*4,2001,'click',-8,et='harf',kes=(.0,.12),pitch=i-2,pan=-.4+.13*i) for i in range(7)]; s(3904,2605,'whoosh',-6,'peak','köşeler kapanır'); s(3930,1436,'camera',-3,et='odak kilitlenir',kes=(.13,.075)); s(3933,1436,'camera',-3,et='odak kilitlenir',kes=(.64,.075)); s(3954,1492,'whoosh',0,'peak','harfin içine dalış')
# S22 küre
s(3966,2604,'whoosh',-5,'peak','küre belirir',max_dur=2.0); 
for i,f in enumerate((3990,4014,4030,4046,4062)): s(f+4,(L(53),L(67))[i%2],'ui',-6,et='rezervasyon düşer',pitch=(0,2,4,2,5)[i],pan=(-.4,.5,.3,-.5,.2)[i])
s(4090,1465,'whoosh',-1,'end','küreye dalış')
# S23 kapanış
s(4102,L(21),'hit',0,'peak','KAPANIŞ',fade_out=1.2,max_dur=2.6); s(4104,1492,'whoosh',-3,'peak','logo oturur'); s(4096,2658,'ambience',-13,et='rüzgâr',kes=(30,6.4),fade_in=.4,fade_out=1.6); s(4126,871,'chime',-9,et='logo parlar',fade_out=.8)
for i,f in enumerate((4150,4176,4210,4262,4320)): s(f+6,1331,'ambience',-15+i*.4,et='balon alevi',kes=(1.0+.9*i,.8),fade_in=.12,fade_out=.45,pan=(.4,-.5,.2,.6,-.3)[i],lowpass=4500)
s(4192,2350,'whoosh',-12,'peak','ışık yazıyı yazar',max_dur=2.6,fade_in=.3,fade_out=1.0); s(4316,L(26),'pop',-4,et='düğme doğar'); s(4338,L(45),'whoosh',-6,'peak','düğme açılır'); s(4344,L(24),'hit',-6,'peak','SON',fade_out=1.4,max_dur=2.4); s(4350,939,'chime',-11,et='son çın',max_dur=2.0,fade_out=1.4)
C.sort(key=lambda c:c['t']); vid=os.path.abspath(sys.argv[1]).replace('\\','/'); y=lambda a:os.path.abspath('../cikti/'+a).replace('\\','/')
# 1: yalnız müzik+efekt   2: anlatımlı (müzik anlatım altında kısılmış)
for ad,taban in(('ses_liste',[dict(file=y('muzik.wav'),keep_level=True,gain_db=-3)]),('ses_liste_v',[dict(file=y('muzik_v.wav'),keep_level=True,gain_db=-3),dict(file=y('voiceover_tr.wav'),keep_level=True,gain_db=0,role='voice')])):
    json.dump(dict(video=vid,base_audio=taban,cues=C),open(f'../cikti/{ad}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(len(C),'ses')
