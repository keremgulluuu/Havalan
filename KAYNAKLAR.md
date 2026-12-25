# Kaynaklar

Filmde kullanılan hazır dosyaların nereden geldiği.

## Repoda olmayan dosyalar (Mixkit)

[Mixkit lisansı](https://mixkit.co/license/) bu dosyaları filmde kullanmaya izin veriyor, dosyaların kendisini ayrıca dağıtmaya izin vermiyor. Bu yüzden repoda yoklar; aşağıdaki adreslerden inip gösterilen yere konurlar. Müzikten ve efektlerden üretilen ayrı ses kanalları (`cikti/muzik.wav`, `cikti/muzik_v.wav`, efekt kanalı) da aynı sebeple çıkarıldı.

| Dosya | Ne | Kaynak |
|---|---|---|
| `varlik/muzik/159.mp3` | Müzik, 114 BPM, Mixkit 159 | https://assets.mixkit.co/music/159/159.mp3 |
| `varlik/mixkit/26108.mp4` | Gökyüzü klibi, Mixkit 26108 | https://assets.mixkit.co/videos/26108/26108-1080.mp4 |
| `varlik/gok/deniz_x4.png` | Bulut denizi: Mixkit 16944 klibinin 930. karesi, temizlenip Real-ESRGAN ile büyütüldü (`kod/esr.py`) | https://assets.mixkit.co/videos/16944/16944-720.mp4 |

### Ses efektleri

Yeri: `varlik/sfx/NUMARA.wav`. Hepsini birden indirmek için `kod/` klasöründe:

```
mkdir -p ../varlik/sfx
python ses_indir.py 163 167 168 172 563 600 677 759 790 867 871 939 946 1175 1331 1349 1436 1461 1464 1465 1471 1486 1487 1490 1492 1530 1686 1994 2001 2002 2152 2183 2350 2354 2356 2357 2358 2364 2369 2384 2568 2574 2582 2584 2585 2589 2604 2605 2607 2608 2609 2625 2638 2658 2836 2857 2858 2925 2997
```

| No | Ad | Kaynak |
|---|---|---|
| 163 | Slow sweeping swoosh | https://assets.mixkit.co/active_storage/sfx/163/163.wav |
| 167 | Long sweeping air swoosh | https://assets.mixkit.co/active_storage/sfx/167/167.wav |
| 168 | Fast air sweep transition | https://assets.mixkit.co/active_storage/sfx/168/168.wav |
| 172 | Sweeping glass debris | https://assets.mixkit.co/active_storage/sfx/172/172.wav |
| 563 | Drum deep impact | https://assets.mixkit.co/active_storage/sfx/563/563.wav |
| 600 | Achievement bell | https://assets.mixkit.co/active_storage/sfx/600/600.wav |
| 677 | Cinematic glass hit suspense | https://assets.mixkit.co/active_storage/sfx/677/677.wav |
| 759 | Glass break with hammer thud | https://assets.mixkit.co/active_storage/sfx/759/759.wav |
| 790 | Cinematic trailer riser | https://assets.mixkit.co/active_storage/sfx/790/790.wav |
| 867 | Fairy glitter | https://assets.mixkit.co/active_storage/sfx/867/867.wav |
| 871 | Fairy magic sparkle | https://assets.mixkit.co/active_storage/sfx/871/871.wav |
| 939 | Christmas magic bell hit | https://assets.mixkit.co/active_storage/sfx/939/939.wav |
| 946 | Wrong answer fail notification | https://assets.mixkit.co/active_storage/sfx/946/946.wav |
| 1175 | Winter wind loop | https://assets.mixkit.co/active_storage/sfx/1175/1175.wav |
| 1331 | Big fire flame burning | https://assets.mixkit.co/active_storage/sfx/1331/1331.wav |
| 1349 | Fast ignition fire | https://assets.mixkit.co/active_storage/sfx/1349/1349.wav |
| 1436 | Camera auto focus | https://assets.mixkit.co/active_storage/sfx/1436/1436.wav |
| 1461 | Short wind swoosh | https://assets.mixkit.co/active_storage/sfx/1461/1461.wav |
| 1464 | Quick swoosh accent | https://assets.mixkit.co/active_storage/sfx/1464/1464.wav |
| 1465 | Vacuum swoosh transition | https://assets.mixkit.co/active_storage/sfx/1465/1465.wav |
| 1471 | Cinematic wind swoosh | https://assets.mixkit.co/active_storage/sfx/1471/1471.wav |
| 1486 | Cinematic tunnel reverb woosh | https://assets.mixkit.co/active_storage/sfx/1486/1486.wav |
| 1487 | Dagger woosh | https://assets.mixkit.co/active_storage/sfx/1487/1487.wav |
| 1490 | Fast whoosh transition | https://assets.mixkit.co/active_storage/sfx/1490/1490.wav |
| 1492 | Cinematic whoosh fast transition | https://assets.mixkit.co/active_storage/sfx/1492/1492.wav |
| 1530 | kâğıt sesi (adı kaydedilmemiş) | https://assets.mixkit.co/active_storage/sfx/1530/1530.wav |
| 1686 | Underground explosion impact echo | https://assets.mixkit.co/active_storage/sfx/1686/1686.wav |
| 1994 | Cards deck hits | https://assets.mixkit.co/active_storage/sfx/1994/1994.wav |
| 2001 | Poker card placement | https://assets.mixkit.co/active_storage/sfx/2001/2001.wav |
| 2002 | Poker card flick | https://assets.mixkit.co/active_storage/sfx/2002/2002.wav |
| 2152 | Quick knife slice cutting | https://assets.mixkit.co/active_storage/sfx/2152/2152-preview.mp3 |
| 2183 | Glass hitting a metal | https://assets.mixkit.co/active_storage/sfx/2183/2183.wav |
| 2350 | Magic sparkle whoosh | https://assets.mixkit.co/active_storage/sfx/2350/2350.wav |
| 2354 | Message pop alert | https://assets.mixkit.co/active_storage/sfx/2354/2354-preview.mp3 |
| 2356 | Dry pop up notification alert | https://assets.mixkit.co/active_storage/sfx/2356/2356.wav |
| 2357 | Bubble pop up alert notification | https://assets.mixkit.co/active_storage/sfx/2357/2357.wav |
| 2358 | Long pop | https://assets.mixkit.co/active_storage/sfx/2358/2358.wav |
| 2364 | Hard pop click | https://assets.mixkit.co/active_storage/sfx/2364/2364.wav |
| 2369 | kâğıt sesi (adı kaydedilmemiş) | https://assets.mixkit.co/active_storage/sfx/2369/2369.wav |
| 2384 | kâğıt sesi (adı kaydedilmemiş) | https://assets.mixkit.co/active_storage/sfx/2384/2384.wav |
| 2568 | Cool interface click tone | https://assets.mixkit.co/active_storage/sfx/2568/2568.wav |
| 2574 | Software interface start | https://assets.mixkit.co/active_storage/sfx/2574/2574.wav |
| 2582 | Quick switch click | https://assets.mixkit.co/active_storage/sfx/2582/2582.wav |
| 2584 | Magical light moving | https://assets.mixkit.co/active_storage/sfx/2584/2584.wav |
| 2585 | On or off light switch tap | https://assets.mixkit.co/active_storage/sfx/2585/2585.wav |
| 2589 | Shot light energy flowing | https://assets.mixkit.co/active_storage/sfx/2589/2589.wav |
| 2604 | Deep air woosh | https://assets.mixkit.co/active_storage/sfx/2604/2604.wav |
| 2605 | Quick air woosh | https://assets.mixkit.co/active_storage/sfx/2605/2605.wav |
| 2607 | Fast air woosh | https://assets.mixkit.co/active_storage/sfx/2607/2607.wav |
| 2608 | Air zoom vacuum | https://assets.mixkit.co/active_storage/sfx/2608/2608.wav |
| 2609 | Whoosh resonating metallic hit | https://assets.mixkit.co/active_storage/sfx/2609/2609.wav |
| 2625 | Fast air zoom | https://assets.mixkit.co/active_storage/sfx/2625/2625.wav |
| 2638 | Magic transition sweep presentation | https://assets.mixkit.co/active_storage/sfx/2638/2638.wav |
| 2658 | Wind blowing ambience | https://assets.mixkit.co/active_storage/sfx/2658/2658.wav |
| 2836 | Glasses clinking | https://assets.mixkit.co/active_storage/sfx/2836/2836.wav |
| 2857 | Gear fast lock tap | https://assets.mixkit.co/active_storage/sfx/2857/2857.wav |
| 2858 | Gear metallic lock sound | https://assets.mixkit.co/active_storage/sfx/2858/2858.wav |
| 2925 | Soap bubble sound | https://assets.mixkit.co/active_storage/sfx/2925/2925.wav |
| 2997 | Clear mouse clicks | https://assets.mixkit.co/active_storage/sfx/2997/2997.wav |

Listede yalnız numarayla geçen `L(...)` sesleri Kerem'in kendi ses arşivindendir, repoda yok.

## Repoda olan dosyalar

| Dosya | Kaynak | Lisans |
|---|---|---|
| `varlik/foto/kapadokya.jpg` | https://stocksnap.io/photo/218CADB4A3 | CC0 |
| `varlik/foto/havuz.jpg` | https://stocksnap.io/photo/7L59PVXGJN | CC0 |
| `varlik/foto/yatak.jpg` | https://stocksnap.io/photo/OJLOIYVJ9B | CC0 |
| `varlik/foto/kahvalti.jpg` | https://stocksnap.io/photo/BT5N1WHKER | CC0 |
| `varlik/foto/bornoz.jpg` | https://stocksnap.io/photo/3R2MSVMHPD | CC0 |
| `varlik/foto/kumsal.jpg` | https://stocksnap.io/photo/N0QHWXQCJA | CC0 |
| `varlik/foto/pencere.jpg` | https://stocksnap.io/photo/UEFJA1MILJ | CC0 |
| `varlik/foto/gol.jpg` | https://stocksnap.io/photo/WI6FAC7DYM | CC0 |
| `varlik/foto/liman.jpg` | https://stocksnap.io/photo/Y6DTYPUCZD | CC0 |
| `varlik/foto/yelkenli.jpg` | https://stocksnap.io/photo/6HIAAM72PR | CC0 |
| `varlik/foto/kubbe.jpg` | https://stocksnap.io/photo/WSVGGWY1GB | CC0 |
| `varlik/foto/kus.jpg` | https://stocksnap.io/photo/WTEE181A77 | CC0 |
| `varlik/foto/sapka.jpg` | https://stocksnap.io/photo/FYY46JHNIQ | CC0 |
| `varlik/foto/deniz.jpg` | https://stocksnap.io/photo/OQ7ZZXSTN7 | CC0 |
| `varlik/foto/sonsuz.jpg` | kaydedilmemiş | bilinmiyor |
| `varlik/gok/s/4MT2FRBJ88.jpg` ve `katman_*.png` | StockSnap bulut fotoğrafları (ilki: https://stocksnap.io/photo/4MT2FRBJ88) | CC0 |
| `varlik/gok/ph/` | Poly Haven, "Citrus Orchard Road (Pure Sky)": https://polyhaven.com/a/citrus_orchard_road_puresky | CC0 |
| `varlik/font/` | Plus Jakarta Sans, Roboto | açık lisanslı |
| `varlik/lucide.json` | Lucide simgeleri: https://lucide.dev | ISC |
| `varlik/logo/`, `varlik/uyg/` | Airbnb, Booking.com, Expedia, Visa, Google Meet ve diğer markaların logoları | sahiplerinin tescilli markası, yalnız gösterim için |
| `cikti/voiceover_tr.wav`, `varlik/anlatim_ses.wav` | Yapay sesle üretildi (Chatterbox), gerçek bir kişinin sesi değil | |

Hareket ve zamanlama referansı: Onmoon, https://x.com/OnmoonAgency/status/2135120136038474158
