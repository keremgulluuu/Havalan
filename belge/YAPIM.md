# Yapılma mantığı

## Yaklaşım

Referansı "benzetmeye" çalışmak yerine **ölçtük**. Her nesnenin konumu, boyu, dönüşü ve opaklığı kare kare çıkarıldı, bu sayılara eğri oturtuldu, film o eğrilerle sıfırdan yazıldı. Sonra iki film aynı ölçümden geçirilip farklar kapatıldı.

1. **Böl.** 4K referans 4481 kareye ayrıldı, 23 sahneye bölündü → [spec.md](../spec.md)
2. **Ölç.** Kenarlar, köşeler ve logolar kare kare izlendi. Eğik kartların perspektif duruşu (3 dönüş + 3 konum) köşe noktalarından çözüldü → `ref/olcum/`
3. **Oturt.** Her harekete en yakın bezier bulundu (`ref/fit.py`) → [FIT.txt](../ref/olcum/FIT.txt). Tek bezier'e uymayan hareketler ölçülen noktalardan geçen kesintisiz eğriyle yapıldı.
4. **Yeniden kur.** Aynı hareketler, yeni marka ve içerikle.
5. **Karşılaştır.** Yan yana kareler ve hız eğrisi. Farkı kapat, yeniden çek, yeniden ölç.

Çeviri tablosu: roket → sıcak hava balonu, dev altın mızrak → dev altın rüzgâr gülü, ödeme altyapısı → rezervasyon altyapısı. Biçim değişti, hareketin görevi aynı kaldı.

## Neden web sayfası

Film, kare numarası alan tek bir fonksiyondur: `seek(f)`. Sayfada zaman akmaz, animasyon oynamaz; her öge yalnız kare numarasına bakıp yerini hesaplar.

- Aynı kare her zaman aynı görüntüyü verir. Tek bir sahne ya da tek bir kare düzeltilip yeniden çekilebilir.
- Yavaş bilgisayar akıcılığı bozmaz; kare ne kadar sürerse sürsün sonuç 60 fps'dir.
- Yazı, gölge ve cam tarayıcı kalitesinde. Aynı sayfa iki kat ölçekle 4K verir; 2K film bu 4K karelerden küçültüldü.

Ağır görüntüler (bulutlar, kule) önceden kare olarak üretilir, sayfa onları arka plan gibi kullanır.

## Parçalar

| Ne | Nasıl | Dosya |
|---|---|---|
| Hareket motoru | `kf` (iki anahtar + bezier), `orn` (çok noktalı kesintisiz eğri), `sal` (salınım), `T` (konum/dönüş/ölçek) | `kod/film/motor.js` |
| Ortak parçalar | logo, simge kutusu, kıran cam, kredi kartı, telefon, anahtar, ödemeler kartı, toplantı penceresi | `kod/film/ortak.js` |
| Sahneler | her biri `kur` (bir kez kurar) ve `ciz(f)` (kareyi yerleştirir) | `kod/film/s/` |
| Ölçülen duruşlar | panel, kartlar, takvim, fiş, telefon | `kod/film/poz.js` |
| Bulut ufku | hacimsel bulut shader'ı | `kod/bulut.py`, `kod/plaka.py` |
| Rüzgâr gülü gökyüzü | bulut fotoğrafları + gerçek 360° gökyüzü + ölçülen kamera | `kod/plaka8.py` |
| Altın kule | Blender, Cycles | `kod/kule.py` |
| Balon ve brülör | Blender | `kod/balon.py`, `kod/brulor.py` |

## Baştan üretme

Hepsi `kod/` klasöründen çalışır. Kurulu olması gerekenler: Node 26, Python 3.13 (numpy, opencv-python, scipy, moderngl, librosa, soundfile, numba, fonttools), ffmpeg, Blender 5.3, Chrome. Ekran kartı şart (kodlama NVENC ile).

**1. Gökyüzü ve kule.** 4K için genişlik 3840, deneme için 1920.

```
python plaka.py s01 3840 28-266
python plaka.py s03 3840 583-905
python plaka.py s23 3840 4091-4481
python plaka8.py 3840 1555-1937
bash blend.sh kule.py ../cikti/plaka/kule_3840 3840 32 1555-1700
```

`plaka8.py` 4K'da ilk karede yaklaşık 5 dakika hazırlanır, sonra kare başı birkaç saniye sürer.

**2. Kareler.** Son sayı aralıktır; tek kare de olur.

```
node yakala.mjs ../cikti/tam 2 jpg 1-4481
```

**3. Ses.**

```
python anlatim.py 5
python anlatim_sec.py
python anlatim_yer.py
python muzik.py
python muzik_duck.py
```

Seslendirmeyi değiştirmeyeceksen ilk üçünü atla; `cikti/voiceover_tr.wav` hazır duruyor. Müzik ve ses efektleri repoda yok; önce [KAYNAKLAR.md](../KAYNAKLAR.md) içindeki adreslerden indir.

**4. Kodlama ve karışım.** Efektleri yerleştirir, iki sürümü de çıkarır.

```
python encode_2k.py
```

Bu adım 646 MB'lık kopyaları (`Havalan_2k60.mp4`, `Havalan_anlatimli_2k60.mp4`) üretir. Repodaki 159 MB'lık filmler bunların cq 25 ile yeniden kodlanmış hali. Karışım için bilgisayarda `real-sfx` becerisi kurulu olmalı; bazı efektler onun kütüphanesinden gelir.

**5. Denetim.** İlk ikisi önce çalışmalı; referans video `ref/ref_4k.mp4` olarak durmalı.

```
python atlama.py
python takilma.py
python egri.py
```

## Bir şeyi değiştirmek

- **Metin ya da tutar:** ilgili `kod/film/s/sXX.js` içinde ara. Yazı uzarsa sıkışmaya bak, kutular çoğu yerde sabit boy.
- **Renk:** `kod/film/stil.css` başındaki değişkenler ve `ortak.js` içindeki `IKR`.
- **Logo:** `kod/logo.py` yazıyı harf eğrilerine çevirir. Uzunluğu değişirse `s04.js` içindeki `CK` oranını ayarla.
- **Zamanlama:** sahnenin `orn`/`kf` noktaları. Değiştirdikten sonra hız eğrisine bak; yöntem [HAREKET.md](HAREKET.md) içinde.
- Yalnız değişen aralığı yeniden çek: `node yakala.mjs ../cikti/tam 2 jpg 2914-3297`, sonra 4. adım.
