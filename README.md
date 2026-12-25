# Havalan

74,68 saniyelik tanıtım filmi: 2560×1440, 60 fps, 4481 kare. "Havalan", tur ve otel işletmelerine rezervasyon altyapısı satan **kurmaca** bir marka; simgesi pembe bir sıcak hava balonu.

Hareketler, zamanlama ve görsel stil Onmoon'un X'teki videosundan ölçülerek çıkarıldı: https://x.com/OnmoonAgency/status/2135120136038474158. Marka, metinler, sahne içerikleri ve kodun tamamı sıfırdan yapıldı.

![Filmden 42 kare](belge/gorsel/sahneler.jpg)

## Videolar

| Dosya | Ses |
|---|---|
| [cikti/Havalan 2K60.mp4](cikti/Havalan%202K60.mp4) | müzik ve ses efektleri |
| [cikti/Havalan 2K60 anlatımlı.mp4](cikti/Havalan%202K60%20anlat%C4%B1ml%C4%B1.mp4) | aynı film, Türkçe seslendirmeli |

## Belgeler

| Belge | İçinde ne var |
|---|---|
| [belge/YAPIM.md](belge/YAPIM.md) | Yapılma mantığı: ölçümden son kodlamaya kadar bütün akış, komutlar |
| [belge/HAREKET.md](belge/HAREKET.md) | Hareket kuralları, hız eğrileri, sahne sahne hareket tarifleri, denetim yöntemi |
| [belge/TEMA.md](belge/TEMA.md) | Renkler, yazı, yüzeyler, ışık, metin dili |
| [spec.md](spec.md) | Referanstaki sahnelerin kare aralıkları ve Havalan karşılıkları |
| [KAYNAKLAR.md](KAYNAKLAR.md) | Müzik, ses, fotoğraf ve logoların kaynakları |
| [DEVAM.md](DEVAM.md) | Kısa durum notu |

## Klasörler

- `kod/film/`: filmin kendisi. `motor.js` hareket motoru, `ortak.js` ortak parçalar (logo, cam, kart, telefon), `s/` sahneler.
- `kod/`: kare yakalama, gökyüzü ve kule üretimi, ses, denetim araçları.
- `ref/olcum/`: referanstan ölçülen kare kare değerler ve oturtulan eğriler.
- `varlik/`: filmin kullandığı görseller, simgeler ve yazı tipleri.
- `cikti/`: iki film ve anlatımın ayrı ses dosyası.

Büyük dosyalar Git LFS ile duruyor. Klonlamadan önce bir kez `git lfs install` çalıştır, yoksa videoların yerine küçük metin dosyaları iner.

## Repoda olmayanlar

- **Mixkit'ten inen ham müzik, ses efektleri ve klipler.** Adresleri ve indirme komutu [KAYNAKLAR.md](KAYNAKLAR.md) içinde.
- **Referans video.** Başkasının işi; yukarıdaki bağlantıda.
- **Gökyüzü ve kule kareleri** (3,6 GB) ile **4K film kareleri**. Koddan yeniden üretilir, komutlar [YAPIM.md](belge/YAPIM.md) içinde. Üretmeden film sayfası gökyüzü sahnelerini göstermez.
- 646 MB'lık yüksek veri hızlı kopyalar.
- Kullanılmayan müzik, ses, fotoğraf ve anlatım denemeleri.

## Haklar

- Hazır dosyaların tek tek kaynağı [KAYNAKLAR.md](KAYNAKLAR.md) içinde.
- Müzik, ses efektleri ve bulut klipleri Mixkit'ten. Filmde kullanılabilir, ham hâlleri dağıtılamaz; bu yüzden repoda yoklar.
- Airbnb, Booking.com, Expedia, Visa, Google Meet gibi logolar gerçek markalara ait; burada yalnız gösterim için var, bir ortaklık anlamına gelmez.
- Anlatım yapay sesle üretildi, gerçek bir kişinin sesi değil.
