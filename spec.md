# Havalan: Resub filminin hareket klonu, yeni içerik
Hedef: ref/ref_4k.mp4 (3840x2160, 60 fps, 4481 kare, 74.68 sn). Sadakat: hareket birebir, içerik/marka yeni, görsel stil aynı (pastel beyaz, pembe+lime, cam, 3B kart).
Kerem uzun video stili KULLANILMIYOR (Kerem söyledi). Kare no = 1 tabanlı, t=(kare-1)/60.
Marka: Havalan (kurgusal; tur/otel rezervasyon altyapısı). Roket -> sıcak hava balonu. Trident -> dev altın rüzgâr gülü "Pusula".
## Sahneler (ref -> Havalan)
S01 1-266 yıldız parlaması iris, bulut ufku; 128 ışık, 152 "Scaling" dev ölçekten iner, 163 "fast?"; 199-218 kelimeler ayrılıp yamulur, 217-242 dumana dönüşür; roket yükselir, 253+ hızlanır -> "Yükseliyor | musun?" balon
S02 267-582 motor yakın; kart1 270 sayaç, kart2 315, kart3 330; 343-430 buz; 443/479/515 kartlar hataya döner -> balon brülörü. Kartlar: Aylık ciro ₺248.930 +%212 / Aktif misafir 2.640 +%38 / Bugünkü rezervasyon 168 +%64 -> Ödemeler bekletiliyor / Hesap kapatıldı / Kapora bloke
S03 583-722 roket eğik düşüp buluta gömülür (hız 1->artan)
S04 723-962 logo dev+bulanık gelir, sahne yuvarlak karta küçülür; 766-797 kredi kartı+ışın keser, logo yarılır; 797-850 büyür, 5 cam karo; 855-900 kart küçülüp yok, karolar ikona döner sıraya dizilir; "Everything you need to keep scaling." kelime kelime -> "Yükselmen için gereken her şey burada."
S05 963-1185 logo bulutu 3B; 1093 Kurv, 1120 payarc, 1147 Paynote seçilir -> Airbnb, Expedia, Booking.com
S06 1186-1380 ikon karuseli Nutra/Dropshipping/Digital -> Turlar/Transferler/Oteller
S07 1381-1554 panel 3B, sayaçlar; 1525+ yukarı ivme
S08 1555-1937 altın yapı tırmanış + ışın; bulut; 3 cam kart; 1857 vuruş -> lime "Onaylandı"
S09 1938-2055 "we watch over 👀 everything" -> "her şeye biz 👀 bakıyoruz"
S10 2053-2163 toggle + imleç + nokta dalgası -> "Bankanı bağla / Her ödemeyi takip et"
S11 2164-2433 Payouts kartı -> "Ödemeler"; 2367 karanlık/Declined
S12 2434-2752 Google Meet
S13 2752-2912 kartlara geri dönüş, Complete, küçülme
S14 2913-3140 "Subscriptions get approved too." -> "Rezervasyonlar da anında onaylanır."; kart 3040+ uçar, logolar yörüngede
S15 3140-3297 telefon ödeme
S16 3298-3440 "Even better / your tokens" -> "Dahası var / misafir senin"
S17 3436-3607 token vault -> "Misafir kasan / Platformda değil, sende saklanır"
S18 3608-3672 toggle adyen->nmi (Airbnb->Booking.com)
S19 3672-3770 takvim -> "Temmuz" (1'i Çarşamba), "Yarın"
S20 3770-3872 fiş
S21 3873-3957 "So you can focus" -> "Sen sadece işine odaklan"
S22 3957-4091 küre + sosyal medya sütunları
S23 4092-4481 kapanış: logo, "İhtiyacın olan son rezervasyon sistemi", "Hemen başla ->", balonlar yükselir
## Ölçüm sonucu (ref/olcum/FIT.txt, poz_*.json)
Perspektif ~2900 px (1920 genişlikte). Kare aralıklı bezier keyframe'ler:
- Gelişler: bez(.15,.8,.34,1) ~35-55 kare (expo-out). Taşımalar: bez(.35,.05,.35,.85). Kesmeye çıkış: bez(.65,.05,.8,.2) hızlanarak; sonraki sahne aynı yönde hızlı başlar (hız devamlılığı).
- 3B kart pozları poz_*.json içinden doğrudan yumuşatılıp kullanılır (mocap).
- Hareket bulanıklığı yok; derinlik bulanıklığı var.
