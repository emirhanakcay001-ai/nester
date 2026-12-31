# Tanıtım filmi · The film

**Türkçe** · [English](#english)

Projenin iki dakikalık filmi: [Türkçe](https://youtu.be/55f4mleSAms) (1 dakika 54 saniye) ve [İngilizce](https://youtu.be/CjfL27LStYc) (2 dakika 11 saniye), 3840×2160, 60 kare/sn. Sayıları aşağıdaki filmle aynı kayıtlardan gelir.

Bu klasör, ondan önceki uzun sürümün kaynaklarıdır: projeyi baştan sona anlatan animasyon filmi. İki dili var; görüntüler aynı, ses, yazılar ve altyazı ayrı:

| Sürüm | Film | Altyazı | Kapak |
|---|---|---|---|
| Türkçe | `nester_film.mp4` | `nester_film.srt` | `nester_kapak.jpg` |
| İngilizce | `nester_film_en.mp4` | `nester_film_en.srt` | `nester_kapak_en.jpg` |

1920×1080, 30 kare/sn, 8 dakika 45 saniye. Video dosyaları ve okunuş kayıtları büyük olduğu için depoda durmaz; bu klasördeki betikler onları baştan kurar.

Film iki izleyici düşünülerek kuruldu. Her bölüm, konuyu hiç bilmeyen birinin anlayacağı bir örnekle açılır (gergin ağ, çabem, domino, hava tahmini); ardından aynı olgunun ölçümü, yüzde 95 aralığı ve kaynağı gelir. Tutmayan beklentiler de filmdedir: D7 "karışık", A3 "doğrulanmadı".

## Sayılar nereden geliyor?

Ekrandaki bütün sayılar `veri.json` dosyasından okunur; o dosyayı `veri.py` doğrudan `results/` altındaki kayıtlardan yazar. Elle girilmiş sonuç yoktur. İki dilde de söylenen sayıların kayıtlarla aynı olduğunu `tests/test_video.py` denetler. Yalnız iki yer temsilîdir ve ekranda öyle yazar: açılıştaki örnek cümle ile "puan" kavramını anlatan 4 → 46 örneği.

## Dosyalar

| Dosya | İşi |
|---|---|
| `metin.py`, `metin_en.py` | Anlatım metni: satırlar, okunuşlar, duraklar. İngilizce satırlar, Türkçe satırların yerine sığacak uzunluktadır |
| `veri.py` → `veri.json` | Filmde görünen sayılar, kayıtlardan |
| `seslendir.py` | Seslendirme: her satırı birkaç kez okutur, konuşma tanımayla dinler, metne en sadık okuyuşu seçer, kelimelerin anlarını çıkarır (`voice/`, `voice_en/`) |
| `plan.py` → `zaman.json`, `zaman_en.json` | Zaman planı: sahneler, geçişler, 3B çekimlerin içindeki anlar. Hepsi sesin süresinden hesaplanır |
| `scenes3d/` | 3B çekimler (Blender): neşter, ağ, çabemler, mühür, kura, domino, tarama, hava, kalkan |
| `film/` | 2B katman: yazılar, grafikler, paneller, geçişler (tarayıcıda çizilir). `soz_en.json`: ekrandaki yazıların İngilizcesi ve sahnelerin beklediği kelimelerin karşılıkları |
| `muzik.py` | Müziğin yerleşimi, ses efektleri (sıfırdan üretilir) ve karışım |
| `birlestir.py`, `kontrol.py` | Kareler + ses + altyazı → film; bitmiş karelerin denetimi |

## Yeniden kurmak

```bash
python guide/video/veri.py
python guide/video/seslendir.py oku --referans guide/video/voice/referans.wav   # ekran kartı ister
python guide/video/seslendir.py sec
python guide/video/plan.py
python guide/video/scenes3d/hepsi.py --iz && python guide/video/scenes3d/hepsi.py
node guide/video/film/cizim.mjs --hedef guide/video/renders/2d --yan 4
python guide/video/muzik.py
python guide/video/birlestir.py
```

İngilizce sürüm aynı 3B kareleri kullanır:

```bash
python guide/video/seslendir.py oku --metin metin_en --ham raw_voice_en --referans guide/video/voice_en/referans.wav   # ekran kartı ister
python guide/video/seslendir.py sec --metin metin_en --ham raw_voice_en --cikti voice_en --dil en --yer guide/video/zaman.json
python guide/video/seslendir.py sik --satir p4 --sure 8.25 --cikti voice_en --dil en   # açılış cümlesi, sahne değişmeden bitsin
python guide/video/plan.py --dil en
node guide/video/film/cizim.mjs --dil en --hedef guide/video/renders/2d_en --yan 4
python guide/video/muzik.py --dil en
python guide/video/birlestir.py --dil en
```

İngilizce `c3` satırındaki "çabemler" ve "çabemlar" kelimeleri, aynı anlatıcının Türkçe kaydından alındı.

Gerekenler: Blender 5.3, Node ve `playwright-core`, `ffmpeg`; `seslendir.py` için `voxcpm` ile `faster-whisper`. Ara kareler `renders/` klasörüne yazılır (yaklaşık 40 GB) ve film bitince silinebilir. Metindeki bir satır değişirse yalnız o satırı okutmak (`--satir e4`) yeter; plan, görüntü ve müzik yeni süreye göre kayar.

## Lisanslar

Filmin metnini ve görüntülerini CC BY 4.0, kodunu MIT lisansıyla paylaşıyorum.

| Bileşen | Araç veya kaynak | Lisans |
|---|---|---|
| Yazı tipleri | Manrope, JetBrains Mono | SIL OFL 1.1 |
| Seslendirme | VoxCPM2 | Apache 2.0 |
| Müzik | ACE-Step 1.5 | MIT |
| Ses efektleri ve miks | [muzik.py](muzik.py) | MIT |

---

## English

The project as a two-minute film: [English](https://youtu.be/CjfL27LStYc) (2 minutes 11 seconds) and [Turkish](https://youtu.be/55f4mleSAms) (1 minute 54 seconds), 3840×2160, 60 frames per second. Its numbers come from the same records as the film below.

This folder holds the source of an earlier, longer cut: an animated film that tells the project from beginning to end. There are two versions with the same pictures; voice, on-screen text and subtitles are separate: `nester_film.mp4` in Turkish and `nester_film_en.mp4` in English (1920×1080, 30 frames per second, 8 minutes 45 seconds). The video files and the voice recordings are too large for the repository; the scripts in this folder rebuild them.

Every chapter opens with an example for readers who are new to the subject (a stretched net, an invented creature, dominoes, a weather forecast) and then gives the measurement of the same thing, with its 95% interval and its source. The expectations that failed are in the film as well: D7 "mixed", A3 "not confirmed".

Every number on the screen is read from `veri.json`, which `veri.py` writes straight from the records in `results/`. `tests/test_video.py` checks that the numbers spoken in both languages are those of the records. Two places are illustrations and say so on the screen: the sentence at the opening, and the 4 → 46 example that explains what a point is.

The film and script are available under CC BY 4.0 and the code under MIT. The credits above list the fonts, voice and music tools, and their licences.
