# Kodla animasyon

> Bu dosya [SKILL.md](SKILL.md) ile aynı içeriktir; konuşma Türkçeyse yalnız bunu ve `references/tr/` klasörünü oku. Kullanıcı hangi dilde yazıyorsa o dilde cevap ver.

Rig'li karakterden oyuna giren kliplere: sayı tablosu → poz → denetim → kare şeridi → düzelt → tek FBX. Kural: **denetim temiz demek doğal demek değil. Şeridi aç, bak, düzelt, yeniden çek; önemli klipte en az 3 tur.**

## Başlangıç

Kullanıcının açık tuttuğu Blender penceresine ve Unity'sine dokunma; arka planda, kopyada çalış.

```bash
python <skill>/scripts/blender_sira.py --sure 400 --bekle 3400 -- --factory-startup --python-exit-code 1 -P scripts/ornek_klipler.py -- govde_rig.blend "C:/.../cikti"
```

`python` yoksa Windows'ta `py -3` kullan. `blender_sira.py` Blender'ı önce `BLENDER_EXE` değişkeninde, sonra PATH'te, sonra alışılmış klasörlerde arar. Komutu `<skill>` klasöründe çalıştırmıyorsan betiğin tam yolunu ver. Blender sırası uzun olabilir: komutu **arka planda** çalıştır, bitince haber gelir. `--bekle` kısa kalırsa iş sıraya girmeden düşer.

- **Girdi:** `kodla-rig/scripts/ornek_govde.py` çıktısı gibi bir rig: metre, -Y'ye bakar, solu +X, Unity kemik adları, `AyakTut`/`ElTut` IK kontrolleri. Kontrol yoksa önce kodla-rig'in `kontrol` adımı. Kendi iskeletin için "Başka rig" bölümüne bak.
- `scripts/klipler.py`: denenmiş tablolar. **Yeni klibe en yakınını kopyalayarak başla.**
- `scripts/anim.py`: kütüphane. Kanallar, işaretler, uzaylar ve `serit` argümanları: `references/tr/kanallar.md`.
- `scripts/silah.py`: iki elle tüfek: silah kemiği, tutuş, dört klip, tutuş denetimi. Örneği `scripts/ornek_silah.py`.
- `scripts/ornek_yeni.py`: **yeni klip için bunu kopyala** (tek klip, denetim, şerit, her LOD ile FBX, `.blend`; ~20 sn). Başka klasörden de çalışır.
- `scripts/ornek_selam.py`: döngülü el sallama; kol hareketine buradan başla, tarifi `references/tr/kanallar.md`. Mekanik görünür; Unity'de denenmedi.
- `scripts/ornek_klipler.py`: 17 klibin hepsi, ek yeri denetimi, tek FBX. Klip adları içinde birbirine bağlıdır; şablon diye kopyalama.
- `scripts/top.py`: zamanlamanın en küçük örneği.

```python
R = Karakter(arm, o)                       # Root kemiği yoksa ekler, ayak derisini ölçer
T = Tablo(30, dongu=True); T.hiz = 1.3; T.basan['L'] = [(0, 17)]
T.koy('kz', {0: -.037, 3.5: -.047, 8.5: -.018}, 1)      # 1: ikinci yarı aynı; -1: ters işaretli
T.koy('ay', {0: (.255, LIN), 17: -.48, 28: .28})        # yalnız sol; sağ yarım döngü sonra
act = R.pisir('Walk_Loop', T); denetle(R, act, T); serit(R, act, range(0, 30, 4), 'C:/.../serit.png')
```

## Sıra

| Aşama | Yapılacak | Geçiş ölçütü |
|---|---|---|
| 1 Olaylar | Kareleri yaz: temas, dip, kopuş, vuruş. 30 fps | Her olayın karesi belli |
| 2 Ayak ve kalça | `basan`, `ay az aeg`, `kz kx` | Kayma < 1 mm/kare, bacak < %99, batma < 5 mm hedefle (`denetle` ancak 3 ve 12 mm'de durdurur) |
| 3 Gövde | `kyaw kyat kegim`, `gyaw` ters yönde | Şeritte siluet okunuyor |
| 4 Kol ve baş | `kol dirsek yan` ya da el hedefi `ex ey ez` | El gövdeye girmiyor |
| 5 Zamanlama | `gec=`, uzatma karesi, asimetri, `SERT` | Her şey aynı karede durmuyor |
| 6 Bakış | `serit` yandan, önden; şüphede üstten, çaprazdan | Listeden geçti, en az 3 tur |
| 7 İkincil | `yayla` (saç, kayış, kuyruk) | Tur farkı < 0,5° |
| 8 Çıkış | `fbx_klipler`, `fbx_denetle` | Klip sayısı ve boyu tam, fark < 0,5 mm |

Ayak ve kalça bitmeden kola geçme; kalça değişince hepsi değişir.

## Zamanlama (30 fps, 1,7 m gövdede denendi)

| Klip | Kare | Olaylar |
|---|---|---|
| Bekleme | 120 | nefes tepesi 60; kol 6-9, bilek 12-15 kare geç |
| Yürüyüş 1,3 m/sn | 30 | topuk 0 · **en alçak 3-4** · geçiş ve en yüksek 8-9 · kopuş 17 |
| Koşu 3,6 m/sn | 20 | temas 0 · **en alçak 2-3** · kopuş 5 · en yüksek 8 · karşı temas 10 |
| Zıplama 0,40 m | 54 | dip 9 · kopuş 14 · iniş 31 (öteki ayak 32) · dip 36 · duruş 54 |
| Yumruk | 40 | beklenti 9, mikro 10 · kalça 13 · **vuruş 14** · tutma 20 · guard 38 |
| Çömelme yürüyüşü 0,9 m/sn | 32 | topuk 0 · en alçak 4 · en yüksek 10,5 · kopuş 20 |
| Göğse darbe | 38 | temas 0 · göğüs en geride 4-5,5 · kalça 6 · geri adım 4→10 · dip 13,5 · dönüş adımı 21→28 · guard 35 |
| Sola kaçınma 1,2 m | 36 | yüklenme 3 · sol kalkar 4 · sağ iter, kopar 8 · sol basar 12 · sağ basar 16 · dip 18 · guard 33 |
| Sağa kaçınma 1,2 m | 36 | sola kaçınmanın kareleri, ayak sırası ters |
| Geriye kaçınma 1,1 m | 36 | ön ayak iter, kopar 7 · arka ayak basar 12 · ön ayak basar 16 · dip 18 |
| Sırtüstü ölüm | 66 | darbe 0 · geri adım 3→9 · diz boşalır 12 · kalça yerde 21 · **sırt yerde 27** · eller 31 · kıpırtısız 45 |
| Yüzüstü ölüm | 74 | darbe 0 · **dizler yerde 16** · 26'ya kadar asılı · el 36 · **göğüs yerde 38** · kıpırtısız 50 |
| Tüfek nişan | 90 | tek nefes, namlu hedefte |
| Tek atış | 14 | **tepe 1** · omuz 2 · göğüs 3 · baş 4 · aşma 6 · oturma 11 |
| Şarjör | 66 | eğ 6 · el şarjörde 13 · çıkar 17 · kemer 28 · hizala 41 · **45 tek karede otur** · sürgü 52 · nişan 63 |

Oran: vuruş 1-4 kare, tutma 5-8, toparlanma 15-20.

## Pozlar

| | Yürüyüş | Koşu | Bekleme | Zıplama dibi | Yumruk vuruşu |
|---|---|---|---|---|---|
| Kalça iniş çıkışı | 3 cm | 6,5 cm | 1,3 cm | -33 cm | -12 cm |
| Kalça / göğüs dönüşü | 8° / 7° ters | 9° / 14° ters | 4° / 4° | 0 | 18° / 46° |
| Gövde öne | 3-6° | 11-15° | 0-5° | 44° | 18° |
| Diz | 17-68° | 18-126° | 19-32° | 106° | 51-68° |
| Kol öne / arkaya | 18° / 22° | 38° / 48° | — | arkaya 58° | %97 uzanmış |

| | Çömelme yürüyüşü | Göğse darbe | Sola kaçınma |
|---|---|---|---|
| Kalça yüksekliği (duruşa göre) | -24,5 / -28 cm | -9,5 → -19 | -9,5 → -20,5 · uçuş -12,5 · dip -27,5 |
| Kalça / göğüs dönüşü | 9° / 8° ters | -35 → -49° / -38 → -74° | -35 → -22° / -38 → -24° |
| Göğüs yatması | 26-29° öne | 25° geri, sonra 19° öne | 27° sola + 24° öne, dipte 31° öne |
| Öteki | adım `ay` +0,27 → -0,33 · diz 7°, burun 9° dışa | kalça 22,5 cm geri · sağ ayak -0,26 → -0,52 | kök: 8'de 0,40 · 12'de 0,84 · 20'de 1,17 · 25'te 1,20 m |

## Kurallar

- **Yerdeki ayak sabit hızla geri gider** (`LIN`); hızı `T.hiz / 30`. Ayağın yana yeri de basma boyunca sabit.
- **Topuk kalkınca ayak parmak kökünde döner.** Bilek sabit tutulursa parmak kayar. `aeg` bunu yapar.
- **En alçak an temas değil, birkaç kare sonrası.** Kollar da temastan sonra uca varır.
- **Çarpan şey yavaşlamaz:** `SERT`. Beklentide ve toparlanmada yumuşak.
- **Dizi hiç dümdüz yapma.** `pisir` "DIZ KILITLENIR" derse kalçayı indir ya da topuğu erken kaldır; eğriyi yumuşatmak çözmez.
- **Yön değişen yere uzatma karesi:** 1-3 kare sonra aynı poz biraz daha derin.
- **Zincir sırası:** ayak → kalça → göğüs → omuz → el. Vuruşta kalça elden 1 kare önce varır.
- **Sağ-sol ikiz olmasın:** ikinci ayak 1 kare geç, bir kol %8 küçük, ağırlık bir bacakta.
- **Kök hareketi yalnız `Root` kemiğinde** (`kok_x` sola, `kok_y` ileri, `pisir(..., kok=True)`). Yürüme ve koşu yerinde; atılma, kaçınma kök hareketli. `T.hiz` ile `kok_y` birlikte verilmez. Kök yana giderken basan ayağı `dunya_ayak` yerinde tutar.
- **Dövüş klipleri `klipler.guard` duruşunda başlar ve biter**; böylece birbirine bağlanır (fark 1 mm altı, örnek denetler).
- **Gövde dönükken yatmayı `yatir` ile ver; 30°'yi geçerse `devir`** (`yatir` 60°'de 7°, 90°'de 20° sapar). `gegim`/`gyat` dönmüş gövdenin kendi eksenindedir; göğüs 70° dönükken `gegim` geri değil yana yatırır.
- **`SERT` varış içindir.** Darbe yiyen gövde ise ilk karede en hızlıdır: ilk anahtara çıkış eğimi ver, `{0: (-38, (0, -13)), 4: -72}`.
- **Göğüs çok dönünce kol içeri girer.** Dirsek yönü `dyon` 58-72, el 17-27 cm dışarı.
- **Döngüde iki yan ayrı yazılacaksa önce `yan='L'`, sonra `yan='R'`.** `L` tek başına yazılınca sağı da doldurur; sıra tersse `koy` durur.
- **Düşen gövdede kalçayı elle indirme:** önce gövde ve ayak kanalları, sonra `yere_koy(R, T, ilk, yat)`, **en son eller** (`dunya_el`). Eller önce yazılırsa gövdeyle birlikte kayar, yere girer.
- **Yere değen el her karede yazılır:** gövde hâlâ inerken iki anahtar arası el yere girer. `{t: dunya_el(...) for t in range(36, 47)}`.
- **Yatan elin avuç yönü kola bağlı:** ön kol ayaklara doğruysa ve gövde sırtüstüyse avuç aşağı (`yere` 1), yüzüstüyse yukarı (-1); ön kol başa doğruysa tersi. Ters seçilince bilek 170° burulur, `denetle` söyler. Bilek yüksekliği: avuç aşağı 5-6 cm ve parmaklar açık (`yumruk` 0,1 altı), avuç yukarı 3-4 cm.
- **Yan yatan bacakta `gevsek` 1:** yoksa havadaki ayağın tabanı yere paralel kalır. Tam yan yatarken `kyaw` 0'a yakınsa diz yönü ters döner; kalçayı -20° ya da ötesine çevir.
- **Yatan bacakta dizi yana yatır** (`dizyat`) ve bacağı neredeyse aç; kırık diz kalçayı havada tutar.
- **Silah öncü, eller izleyici** (`tut` = 1): silahı oynat, elleri değil. Silah değişince `Silah(...)` sayılarını modelden ölç; klip tabloları aynı kalır.
- **Silah klipleri nişanın ilk karesinde başlar ve biter**; `ornek_silah.py` denetler.
- **Düzeltmeyi tabloda yap.** Klipte her karede anahtar vardır; elle düzeltilen kare sonraki pişirmede silinir.

## Bakış listesi

- **Yandan:** temasta ön diz neredeyse düz mü; dip temastan sonra mı; koşuda iki ayak da havada mı; el yolu düzgün yay mı (`yol=['Hand.R']`).
- **Önden:** kalça basan ayağın üstüne kayıyor mu; uçan taraf biraz alçak mı; eller orta çizgiyi geçiyor mu; iki yan ikiz mi.
- **Üstten (`ust`):** omuz ve kalça çizgisi X gibi mi. Darbede ve kaçınmada da bak; vuran kol sağdaysa `yan_sag`.
- **Döngü:** 3 tur ardı ardına izle; dikişte takılma var mı.
- **Oyun kamerasından:** hareket o uzaklıkta okunuyor mu. Şerit küçük titremeyi göstermez, videoya bak.

## Belirti → düzeltme

| Görünen | Neden | Düzeltme |
|---|---|---|
| Hareket hiç yok | action'ın slotu boş | `ata(arm, act)` |
| Ayak kayıyor | `ay` yumuşak ya da `hiz` uymuyor | `LIN`; kopuş = başlangıç - hız/30 × kare |
| Ayak yere batıyor | topuk kalkınca deri iner (bu gövdede 18 mm) | `Karakter` ölçüp telafi eder; ağ değiştiyse yeniden kur |
| Diz patlıyor, titriyor | bacak %100 uzamış | kalçayı indir, adımı kısalt, topuğu erken kaldır |
| Ördek gibi | kalça inip çıkmıyor | `kz` |
| Robot gibi | karşı dönüş ve gecikme yok | `gyaw` ters, `gec` 1-3 |
| Vuruş güçsüz | son karede yavaşlıyor | `SERT`, son kare en uzun yol |
| Videoda klip yerine duran poz | öteki NLA izinde tutulan son poz | bütün şeritleri tek ize diz |
| Dirsek bir karede dönüyor | el omuza çok yakın ya da açılma tek karede | eli 20 cm'den uzak tut, bir önceki kareye `uzan(..., .76)` |
| Guard'da el ya da kol kaburgaya giriyor | dirsek gövdeye yapışık, el çok yakın | `yumruk(dirsek=, disa=, ileri=)`; `R.dal` hangi karede, nerede olduğunu verir |
| Darbe zayıf | gövde yavaş başlıyor, eller gövdeyle gitmiyor | ilk kareye çıkış eğimi; el göğüs uzayında (`gogse`, `el`) |
| Darbede kollar öne uzanmış | göğüs geri giderken el yerinde kaldı | elleri 4-10. karelerde 20-26 cm geri çek |
| `BAK: kare … hizi birden degisiyor` | olay olmayan karede ani hız | şeritte o kareye bak; vuruşsa `T.olay`'a yaz |
| İniş ağırlıksız | uzatma karesi yok | dipten 2 kare sonra biraz daha derin |
| Yüzüstü yatan gövde havada, diz ve elle duruyor | ayaklar kalçaya yakın, diz kırık | ayağı geri al, `dizyat` 25-35 |
| Yatarken el dikiliyor, dirsek bir karede dönüyor | dirsek yönü ayakta duruşa göre | `yere` ±1 ve `dile` ±1,2-1,6 |
| `bilek … derece burulmus` | yatan elde avuç ters yöne bakıyor | `yere` işaretini çevir ya da `dile` ile dirseği öbür yana al |
| Parmak silahın içinden geçiyor | tutuş bu silaha göre değil | `silah.py` `tutus_uydur`; elle: `isaret` `orta` `yuzuk` `serce` `basp` (0-1, -1 = `yumruk` ile), `basyan` ±45 |
| Bilek 75°'den çok bükük (silahta) | dirsek fazla dışarıda, kabza fazla eğik, dipçik kısa | `dyon` 20-55, `kabza_egim` 10-15, dipçik kabzadan 30 cm |
| Zıplama ay yürüyüşü gibi | havadaki süre yüksekliğe uymuyor | `ziplama(yuk=)` süreyi hesaplar |
| Saç kırbaç gibi | yay gevşek | `hz` 5-6, `sonum` 0,75 |
| `view_layer.objects` içinde None | nesne silindi, katman yenilenmedi | `bpy.context.view_layer.update()` |

## Başka rig

- Boy farklıysa tablo bacak boyuna göre ölçeklenir (`R.s`); başka boyda **denenmedi**, kol ve gövde oranı farklıysa yeniden bak.
- Kemik adları farklıysa `Karakter.kur`'daki adları eşle; kemik yönü farklı rig'de önce tek kanal ver, şeritte yönü gör.
- Dört ayaklı bu skill'in dışında. Auto-Rig Pro: `references/tr/A7-auto-rig-pro.md` (denenmedi).

## Teslim

`.blend` (her klip ayrı action), tek FBX, `.json` (döngü, hız, olay), her klibin şeridi, kısa video (döngüler 3 tur). FBX döngü bayrağı taşımaz; Unity'de `.json`'a göre açılır (`scripts/unity/KlipAyar.cs`; Assets içindeki bir Editor klasörüne koy, `.json`'ı FBX'ten önce kopyala).

`kodla-rig/scripts/ornek_govde.py`'nin yazdığı `Govde.fbx` yalnız rig deneme kliplerini (`Deneme`, `Kacin_L`) taşır; teslim edeceğin animasyon o değildir.

## Sınır

- **Denendi:** başsız bir insan gövdesinde bekleme, yürüyüş, koşu, zıplama, düz yumruk, çömelme yürüyüşü, göğse darbe, üç yana kaçınma, sırtüstü ve yüzüstü ölüm, kutudan bir tüfekle nişan, ateş, şarjör ve nişanlı yürüyüş; yay zinciri; 17 ve 4 klipli FBX'in Blender'a geri okunması (kare sayıları tam, en büyük fark 0,011 mm). Unity 6000.6 URP, Generic rig: 17 klip ve tüfekli 4 klip, döngü, olay kareleri, ileri ve yana kök hareketi (kaçınma tam 1,200 m); Blender'a göre en çok 0,12 mm.
- **Humanoid'de denendi:** 21 klibin hepsi oynuyor; silah ve şarjör 0,02 mm, eller en çok 3 mm, parmak uçları en çok 24 mm uzakta (`references/tr/A6-klip-fbx.md`). Silah gibi ek kemikler için `KlipAyar.cs` şart, yoksa şarjör ele gelmez. Başka iskelete aktarma denenmedi.
- **Denenmedi:** gerçek silah modeli, tabanca (işi görmemiş bir ajan yaptı, Unity'de denenmedi), ragdoll'a geçiş, mocap ve aktarım, dönüş ve yan yürüyüş, başka yönden darbe, başın hareketi (gövdede kafa yok), Auto-Rig Pro. Yüzde yalnız kod sınandı, gerçek yüz denenmedi.
- Kodla gelen hareket temiz ama biraz düzenlidir. Kahraman klipte son dokunuş için kullanıcının gözü ya da mocap gerekir.

Konular: `references/tr/` A1 temel · A2 döngüler · A3 aksiyon · A4 ikincil · A5 yüz · A6 klip ve FBX · A7 Auto-Rig Pro · `kanallar.md` kanallar ve kol hareketleri.
