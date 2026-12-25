# Durum (24 Aralık 2026)
Kurmaca marka "Havalan" için 74,68 sn, 60 fps film. Referans: Onmoon'un X videosu. Stil referansın stili; "Kerem uzun video stili" bu işte kullanılmaz.

## Akış (hepsi `kod/` içinden çalışır)
1. Plakalar: `plaka.py s01|s03|s23 <genişlik> <a-b>`, `plaka8.py <genişlik> 1555-1937` (kule göğü, savrulma, sis, bulut denizi), `bash blend.sh kule.py ../cikti/plaka/kule_<genişlik> <genişlik> 32 1555-1700` (Blender 5.3, Cycles).
2. Kareler: `node yakala.mjs <klasör> <ölçek 1|2> jpg <a-b>` (tek aralık kabul eder; ölçek 2 = 4K). Sayfa `film/index.html`, kare numarası referansla aynı (1-4481).
3. Ses: `anlatim.py` (Chatterbox, yerel) → `anlatim_sec.py` → `anlatim_yer.py` → `muzik_duck.py` → `ses_listesi.py <video>` → `karistir.sh <liste> <çıktı>`.
4. Denetim: `ks.sh` (referans | bizimki), `hareket.py` (hareket eğrisi ilişkisi), `anlasilir.py` (anlatım karışımda okunuyor mu), `yakin.py`.

## Bilinmesi gerekenler
- Kule çekiminde (1555-1757) hareket ilişkisi düşük çıkar: referans orada kare tekrarlıyor, bizimki 60 karenin hepsinde akıyor. Hız eğrisi aynı.
- Plaka betiklerinin ilk karesi 4K'da ~5 dk sürer, sonrası kare başı birkaç saniye.
- Seslendirme ve Blender aynı anda ekran kartına sığmaz; seslendirmeyi `CIHAZ=cpu` ile çalıştır.

## Lisanslar
Müzik ve deniz klibi Mixkit; gökyüzü Poly Haven (CC0); bulut fotoğrafları CC0; harfler Plus Jakarta Sans, Inter, Roboto. Logolar gerçek markalara ait, yalnız gösterim için.

## Hareket denetimi (en işe yarayan yöntem)
`atlama.py` 4K kareleri küçültüp kare farklarını çıkarır, `takilma.py` duran kareleri, `egri.py` bütün filmin hız eğrisini referansınkiyle üst üste çizer. Çentiklerin hemen hepsi, art arda gelen `kf` parçalarının her birinin kendi içinde yavaşlayıp hızlanmasından çıktı; aynı noktalar `orn()` ile tek eğriye çevrilince düzeldi.

## Teslim (24 Aralık 2026)
`cikti/Havalan 2K60.mp4` (müzik + efekt) ve `cikti/Havalan 2K60 anlatımlı.mp4`: 2560x1440, 60 fps, 4481 kare, 159 MB. `Havalan_2k60.mp4` ve `Havalan_anlatimli_2k60.mp4` aynı filmin yüksek veri hızlı kopyaları (646 MB). Üretim: `python encode_2k.py`. 4K kareler `cikti/tam/`. Kerem'in değerlendirmesi bekleniyor.
