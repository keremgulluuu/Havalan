# Hareket

Bu filmin akıcılığı tek tek efektlerden değil, hızın hiç kırılmamasından geliyor. Aşağıdaki kurallar referanstan ölçüldü, sayılar koddan alındı. Kare numaraları 1'den başlar, saniye = (kare − 1) / 60.

## Temel kurallar

1. **Hiçbir şey tam durmaz.** Yerine oturan öge de birkaç piksellik yavaş bir salınıma geçer (`sal`: 2–6 px, 1–15 saniyelik dönem). Kamera ve zemin ışıkları da sürekli süzülür.
2. **Gelişler hızlı başlar, uzun yavaşlar.** Yolun çoğu ilk üçte birde alınır, kalan süre oturmaya gider.
3. **Çıkışlar hızlanarak kesmeye gider.** Çıkan sahne en hızlı anında kesilir, gelen sahne aynı yönde ve benzer hızda başlar. Göz kesmeyi değil tek bir hareketi görür.
4. **Yön kesmenin iki yanında aynıdır.** Yukarı çıkan karuselden sonra panel de aşağıdan yukarı gelir.
5. **Bir sonraki hareket öncekinin kuyruğunda başlar.** Önceki tam oturmadan yenisi girer; arada boş kare olmaz.
6. **Hareket bulanıklığı neredeyse hiç yok.** Bulanıklık derinlik için kullanılır: uzaktaki, sırası gelmemiş ya da geçip giden öge bulanıktır. Tek istisna "havalan" yazısındaki odak köşeleridir; hızlı anlarında 12 ara konum üst üste çizilir.
7. **Her öge bir önceki ögeden doğar.** Karolardaki simgeler sıraya dizilir, bildirimdeki kart uçup büyür ve telefondaki ödeme kartına dönüşür, etiketler kasadaki satırlara iner. Sahne değişse de nesne sürer.

## Hız eğrileri

Bezier değerleri After Effects ve CSS'teki `cubic-bezier(x1, y1, x2, y2)` ile aynıdır.

| Ad | Eğri | Nerede | Tipik süre |
|---|---|---|---|
| `gir` | .15, .80, .34, 1 | gelişler, küçülerek oturma | 35–55 kare |
| `git` | .35, .05, .35, .85 | ekranda bir yerden bir yere taşıma | 30–50 kare |
| `cik` | .65, .05, .80, .20 | kesmeye giden çıkış | 25–45 kare |
| `yum` | .40, 0, .20, 1 | genel yumuşak geçiş | 15–30 kare |
| `sin` | .37, 0, .63, 1 | opaklık, renk, küçük değişimler | 8–25 kare |
| `dis` | .20, .60, .35, 1 | kısa ve yumuşak geliş | 10–25 kare |
| `yay` | .30, 1.45, .50, 1 | aşıp geri oturma | 15–25 kare |
| `hiz` | .70, 0, .84, .10 | çok sert hızlanma | 10–20 kare |

After Effects'te `gir` için yaklaşık karşılık: ilk anahtarda çıkış etkisi %15, son anahtarda giriş etkisi %66; hız grafiği başta tepe yapıp uzun bir kuyrukla iner.

Referansta ölçülen eğrilerden birkaçı (tamamı [ref/olcum/FIT.txt](../ref/olcum/FIT.txt)):

| Hareket | Kareler | Eğri | Sapma |
|---|---|---|---|
| Sahne kartının küçülmesi | 729–785 | .20, .56, .38, 1.06 | %0,3 |
| Simge karosunun oturması | 1198–1233 | .15, .78, .34, .98 | %0,3 |
| Karuselden yukarı çıkış | 1348–1387 | .36, .08, .69, .16 | %0,9 |
| Takvimin yaklaşması | 3688–3753 | .18, .65, .35, .95 | %0,3 |
| Yazının içine dalış | 3931–3952 | .68, .05, .88, 0 | %1,5 |
| Kapanış logosu | 4120–4178 | .15, .82, .34, 1 | %0,9 |

## En önemli ders: anahtarları zincirleme

Bir hareketi A→B, B→C, C→D diye parçalara bölüp her parçaya ayrı eğri verince öge **her ara noktada yavaşlayıp yeniden hızlanır**. Gözle "takılma" diye hissedilen şey budur. Filmdeki hız çentiklerinin hemen hepsi buradan çıktı.

- Yalnız başı ve sonu olan hareket: `kf` (iki anahtar, bir bezier).
- İkiden fazla noktadan geçen hareket: `orn`. Bütün noktalardan tek ve kesintisiz bir eğri geçirir, hedefi aşmaz, ara noktada hız sıfırlanmaz.
- İki ayrı hareketin birleştiği yer: iki uçta konumun yanında **hızı da** eşitleyen Hermite geçişi. Örnek: telefon, 3254–3276 (`s14.js`, `poz`).

After Effects karşılığı: ara anahtarları "roving" yapmak ya da hız grafiğinde ara noktalarda sıfıra inmeyen tek bir eğri çizmek.

## Tekrar eden hareket kalıpları

Hepsi 60 fps'de, kare cinsinden.

**Kelime düşüşü** (başlıklar, `D` eğrisi). Kelime aşağıdan gelir, hedefi geçer, geri oturur. Yaklaşık 100 px yazıda dikey sapma:

| Kare | 0 | 3 | 6 | 10 | 14–18 | 22 | 28 | 34 | 42 | 50 |
|---|---|---|---|---|---|---|---|---|---|---|
| px | 48 | 32 | 16 | −6 | −16 | −10 | 0 | 5 | 2 | 0 |

Opaklık ilk 10 karede açılır. Vurgu kelimesi aynı anda koyudan pembeye döner.

**Patlayıp oturma** (rozet, etiket, `POP`). Ölçek: 0. kare 0 → 4. kare .99 → 8. kare 1.33 → 14. kare 1.10 → 21. kare .985 → 25. kare 1.

**Cam etiket.** 5 karede .38'e, 12. karede 1.045'e, 22. karede .995'e, 32. karede 1'e.

**Daktilo** (`Yazi`). Harfler 1–1,2 kare arayla gelir, pembe düşer, 13–17 karede koyulaşır.

**Kapanış sloganı.** Harf başına 3,66 kare. İmleç önce harfin iri pikselli halini çizer, sonra gerçek harfe döner; arkasında pembe parıltı taşır.

**Dev ölçekten iniş** ("Yükseliyor musun?", logolar). Ölçek üstel küçülür: ilk karelerde ekranı aşan bulanık şekil, 7–9 karede okunur boy, sonra uzun kuyruk. Yazının rengi inişle birlikte mor–pembe–sarı geçişinden beyaza kayar.

**Sayaç.** Değer yavaşlayarak artar, rakamlar eşit genişlikte olduğu için yazı titremez.

**Işık vuruşu.** Yeşil onayda (1857) ekran bir iki karede en yüksek değişime çıkar, 20–30 karede söner.

## Üç boyut

- Perspektif, 1920 px genişlikte yaklaşık **2900 px**. Uzun mercek etkisi: kartlar yatar ama bozulmaz.
- Panel, ödemeler kartı, toplantı penceresi, kasa, takvim, fiş ve telefonun duruşları referansta **kare kare** ölçüldü: üç dönüş ve üç konum. Değerler 13 karelik bir süzgeçle yumuşatılıp doğrudan kullanıldı (`pozjs.py` → `film/poz.js`). Elle anahtar koymaktan çok daha doğal durmasının nedeni bu.
- Kredi kartı 14 ince katmandan oluşur; döndükçe kenar kalınlığı görünür.
- Telefon gövdesi gerçek bir 3B biçim olarak shader'da çizilir, ekranı aynı duruşu paylaşan bir web düzlemidir.
- Logo bulutunda kartlar bir kürenin yüzeyindedir; kürenin dönüşü de referanstan ölçüldü.

## Sahne sahne

| Kare | Sahne | Hareketin özü |
|---|---|---|
| 1–266 | Açılış | Yıldız parlar, dört uçlu açıklık dönerek büyür, bulut ufku çıkar. "Yükseliyor" 153'te, "musun?" 163'te dev ölçekten iner. Balon yükselirken kelimeleri iki yana iter; harfler yay çizip dumana dağılır |
| 267–582 | Brülör ve kartlar | Kartlar 270, 315, 330'da gelir. 343–430 arası her şey donar. 443, 479, 515'te kartlar sırayla kötü habere döner |
| 583–722 | Düşüş | Balon eğik düşer, hızı giderek artar, buluta gömülür |
| 723–962 | Logo | Logo çok büyük ve bulanık gelir. Sahne yuvarlak köşeli karta küçülür. Kredi kartı ve ışın logoyu çapraz keser. Beş cam karo merkezden açılır, sonra simgeler eğri yollarla sıraya dizilir, cümle kelime kelime gelir |
| 963–1184 | Logo bulutu | Kanallar küre üzerinde yanımızdan geçer. 1086, 1113, 1140 civarında Airbnb, Expedia, Booking.com seçilir. Son 20 karede logoya dalınır |
| 1185–1380 | Karusel | Turlar, Transferler, Oteller. Kayma tek kesintisiz eğridir; sırası gelmeyen karo soluk ve bulanıktır. Yukarı çıkış panele bağlanır |
| 1381–1554 | Panel | Panel 3B döner, sayaçlar artar, 1525'ten sonra yukarı ivmelenir |
| 1555–1937 | Rüzgâr gülü | Altın kuleye tırmanış, ışın kolları dolaşır, uçtan buluta dalınır. Işın üç cam kartı yoklar, 1857'de birine vurur: yeşil onay |
| 1938–2055 | Gözler | "her ödemeye biz 👀 bakıyoruz". Yazı sola kayarak küçülür, gözler patlayarak gelir, 2036–2046'da kırpar |
| 2050–2163 | Anahtar | Anahtar dönerek gelir, imleç basar, nokta dalgası yayılır. Anahtar küçülüp bir satırın parçası olur |
| 2164–2429 | Ödemeler | Kart yaklaşır, satırlar dolar. 2367'de sahne kararır, Expedia ödemesi reddedilir |
| 2430–2752 | Toplantı | Pencere yavaşça dönerken üst şeritte adımlar tamamlanır, 2676'da "Çözüldü" |
| 2752–2913 | Geri dönüş | Aynı kart aydınlıkta, bu kez tamamı yeşil. Hızla uzaklaşır |
| 2914–3139 | Bildirimler | Üç bildirim üst üste yığılır. Sonuncunun kartı kopup büyür, kart ağlarının logoları çevresinde döner |
| 3138–3297 | Telefon | Telefon yandan dönerek gelir, uçan kart ekrana girip küçülür, ödeme tamamlanır |
| 3298–3440 | "Dahası var / misafir senin" | Yazı küçülürken dört etiket patlayarak çıkar |
| 3436–3607 | Misafir kasası | Etiketler geniş yaylar çizip kasada satır olur; varış 3477, 3501, 3521, 3540 |
| 3608–3672 | Kanal anahtarı | Airbnb'den Booking.com'a. Kapağın sağ ucu önce gider, sol ucu arkadan yetişir |
| 3672–3873 | Takvim ve fiş | Takvim nokta silmesiyle açılır, "Yarın" işaretlenir. Etiket küçülüp fişin simgesine dönüşür |
| 3874–3958 | "Artık sen de havalan" | Harfler gelir, köşeler odaklanır, kamera "a" harfinin içinden geçer |
| 3952–4091 | Küre | Rezervasyonlar küre üzerinde belirir, iki yanda gönderi sütunları akar |
| 4091–4481 | Kapanış | Logo dev boydan iner, slogan piksel imleçle yazılır, düğme açılır, balonlar yükselir |

## Denetim

![Hız eğrisi](gorsel/hiz_egrisi.jpg)

Gri: referans. Kırmızı: Havalan. Her satır yaklaşık 7,5 saniye; yükseklik, art arda iki kare arasındaki fark.

Bu grafik en işe yarayan araç oldu, çünkü gözün "bir şey takılıyor" dediği yeri kare numarasıyla gösterir:

- **Tek kare aşağı çentik:** hareket o karede duruyor. Neredeyse her zaman zincirlenmiş anahtar.
- **Tek kare yukarı sivri uç, kesme olmayan yerde:** konum sıçraması. İki hareketin ucu tutmuyor.
- **Aynı biçim ama kaymış:** zamanlama hatası.
- **Aynı yer ama farklı yükseklik:** içerik farkı ya da yolun uzunluğu.

`atlama.py` sıçramaları, `takilma.py` duran kareleri listeler, `egri.py` grafiği çizer.

Referansla benzerlik (9 karelik ortalamayla, 1 = aynı):

| Sahne | Benzerlik | Sahne | Benzerlik |
|---|---|---|---|
| Açılış | 0,92 | Bildirim ve telefon | 0,99 |
| Brülör | 0,78 | Kasa | 0,99 |
| Düşüş | 0,31 | Takvim ve fiş | 0,99 |
| Logo ve logo bulutu | 0,96 | "Artık sen de havalan" | 1,00 |
| Karusel | 0,89 | Küre | 1,00 |
| Panel | 0,99 | Kapanış | 0,96 |
| Rüzgâr gülü | 0,95 | Gözler ve anahtar | 0,98 |
| Ödemeler | 0,99 | Toplantı | 0,98 |

Bu sayı yalnız hareketin miktarını ve zamanını ölçer, görüntünün aynı olduğunu göstermez. Düşük çıkan iki yerin nedeni:

- **Düşüş (0,31):** hareket çok küçük, eğride referansın gürültüsü baskın.
- **Brülör (0,78):** referans burada kareleri ikişer tekrarlıyor, eğrisi testere dişi. Bizimki 60 karenin hepsinde akıyor.

Referans, kule çekiminde de (1555–1757) kare tekrarlıyor. Orada da hız aynı tutuldu, tekrarlar alınmadı.
