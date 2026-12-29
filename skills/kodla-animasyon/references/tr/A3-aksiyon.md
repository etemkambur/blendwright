# A3 · Aksiyon: vuruş, darbe, kaçınma, ölüm, silah

## Denendi: sağ düz yumruk (`yumruk(R)`, 40 kare)

| Kare | An | Ne olur |
|---|---|---|
| 0 | guard | yan duruş, dizler kırık, topuk hafif kalkık |
| 9 | beklenti | kalça ve göğüs geriye döner (-53° / -64°), çöker |
| 10 | mikro beklenti | aynı poz biraz daha |
| 13 | kalça varır | **kalça elden 1 kare önce** |
| **14** | **vuruş** | göğüs +46°, kol %97 açık. En uzun yol son karede |
| 14-20 | tutma | 6 kare; el ~%4 geri gelir |
| 38 | guard | son poz = ilk poz |

- Oran: vuruş 1-4 kare, tutma 5-8, toparlanma 15-20.
- Güç yerden gelir: arka ayak döner → kalça → göğüs → omuz → el. Hepsi aynı karede varırsa itme gibi görünür.
- **El hedefini elle tahmin etme.** `R.uzan(T, kare, 'R', hedef)` omuzdan hedefe, kol boyuna göre yer verir. `dunya` = 1: göğüs dönerken el hedefte kalır.
- Vuruştan bir önceki kareye de `uzan(..., .76)` ile ara el yeri ver. Yoksa dirseğin bütün açılması tek kareye kalır.
- El omuza 20 cm'den yakınsa dirsek bir karede ters yana atlar (174° görüldü).
- Arka dirsek guard'da kaburgaya girmesin. Bu gövdede el 15 cm yana, 28 cm öne, dirsek yönü 25-40° temiz çıktı; 12/24 cm girdi (37 mm). Değerler `yumruk(R, dirsek, disa, ileri)`.
- Beklenti oyunda gecikme demektir. Oyuncu saldırısında 3-5 kareye indir, düşmanda 9 ve üstü bırak (öneri, oyunda denenmedi).
- Vuruş karesi `T.olay = {'vurus': 14}`; `.json`'a yazılır.

## Denendi: göğse darbe (`darbe(R)`, 38 kare)

0 temas: hareket en hızlı burada başlar, beklenti yoktur. Göğüs 4. karede en geride, kalça 2 kare sonra, baş önce öne savrulur (2) sonra geri (7). Sağ ayak 4→10 geri adımla düşmeyi durdurur, 13,5'te dip, 21→28 geri döner. Kollar gövdeyle geri gelir ve düşer; öne uzanmış kalırsa zombiye benzer.

## Denendi: sola kaçınma (`kacin(R, yol=1.2)`, 36 kare)

3 yüklenme (kalça ters yana 5,5 cm) · 4 sol ayak kalkar · 8 sağ ayak iter ve kopar · 12 sol basar · 16 sağ basar · 18 dip · 33 guard. Yolun %70'i 12. karede bitmiştir. Gövde gideceği yana 27° yatar. Kök `kok_x` ile gider, ayaklar `dunya_ayak` ile dünyada durur.

Sağa (`kacin_sag`) ayna değildir: guard yan durur, ayak sırası ve dönüş ters yazıldı. Geriye (`kacin_geri`, 1,1 m): ön ayak iter ve 7'de kopar, arka ayak 12'de basar. Ön ayak 8'e kadar yerde kalınca diz kilitlendi (%104).

## Denendi: ölüm

- **Sırtüstü (`olum_geri`):** göğse vuruş, sağ ayak geri adımla tutmaya çalışır, diz boşalır, önce kalça (21), sonra sırt (27), en son eller (31) düşer. Baş sırttan 1-2 kare sonra çarpar.
- **Yüzüstü (`olum_one`):** karna vuruş, 16'da dizler yerde, 10 kare asılı kalır, sonra düşer. Bu bekleme olmazsa çökme değil devrilme görünür.
- Sıra: gövde ve ayaklar → `yere_koy` → eller. `yere_koy` deriyi ölçer; kalça kalkınca diz de yer değiştirdiği için birkaç tur döner.
- Yatan elde `yere` el başına yazılır: sırtüstünde sol (ön kol başa doğru) -1, sağ (ayaklara doğru) 1; yüzüstünde sol 1, sağ -1. İkisine aynı işaret verilince sağ bilek 177° buruldu; ağ incelir, şeritte zor görünür.
- `yere` ön kol dikken kendiliğinden kapalıdır, yatınca devreye girer.
- Yana ölüm (işi görmemiş ajan denedi, sınırlı): `devir` + `gevsek`; en zayıf yeri sağ kolun havaya dikilip hızla devrilmesiydi.
- Kök yerinde kalır, gövde `Hips` ile gider. Oyunda çarpışma kutusu gövdeyi izlemez; ragdoll'a geçiş denenmedi.

## Denendi: iki elle tüfek (`silah.py`)

- `Silah` kemiği `Hand.R`'nin, `Sarjor` kemiği `Silah`'ın çocuğu. Silah kanalı (`sx sy sz syaw syat segim`) öncü, iki el IK ile izler; sağ el klip boyunca silahtadır.
- `omuza(R, T, kare)` dipçiği omuz çukuruna oturtan yeri hesaplar; elle tahmin etme.
- Tutuş sayıları: dipçik kabzadan 30 cm geride, sol el 28,5 cm önde, `kabza_egim` 12°, sağ dirsek `dyon` 24. `dyon` 55'te ateş ederken silah gövdeye 44 mm girdi; dipçik 27 cm ve `dyon` 66 iken bilek 90° büküldü. Elin silaha oturuşu `Silah.ince` (yer), parmakların kapanması `Silah.el`; ikisi de `tutus_uydur` çıktısı.
- **Geri tepme:** 1. karede tepe (2 cm, 2,4°), omuz 2, göğüs 3, baş 4, 6'da %10 aşma, 11'de oturur.
- **Şarjör:** aynı ağ çıkar ve kemerde yenisi olur. Kemere inerken sol dirsek geride kalmalı (`dile` -1,6), yoksa bilek 110° bükülür. Şarjör tek karede oturur, silah o karede 4° zıplar.
- Unity Humanoid'de `Silah` ve `Sarjor` ancak `KlipAyar.cs` ile oynar (A6).
- `silah_denetle`: el kayması 3 mm, bilek bükülmesi 75°, burulma 95°, silahın gövdeye girmesi 12 mm, elin silaha girmesi 6 mm sınırı (şarjör klibinde her karede, geçişler dahil). Örnekte en çok 5,5 mm.
- **Başka silahta eli oturt:** önce `Silah(...)` sayılarını modelden ölç (5 cm içinde olsun), sonra `tutus_uydur(R, S, aglar, 'sag')`, aynısı `'sol'`, `'sarjorde'`, `'surguda'` (her biri ~45 sn, ayrı süreçlerde koşabilir). Çıktıyı `Silah.ince` ve `Silah.el` içine yaz, `ekle` bundan sonra. Yalnız kutudan tüfekte denendi.
- **El yer değiştirirken** önce avucun tersine çekilir (`ac` 10 cm), sonra gider; düz gidince parmaklar silahın içinden 24 mm geçti. Açık elde başparmak yakındaki tutuşun yanında kalır, tutuşta düz duran parmak kıvrılmaz; yoksa bırakırken 9-16 mm girer.
- İkinci silah aynı dosyaya `ekle` ile kurulmaz (durur): ayrı dosya yap ya da ağını aynı `Silah` kemiğine rijit bağla.

## Nottan, DENENMEDİ

- Kombo: bir vuruşun sonu ötekinin beklentisi olur. Kılıçta el önde, bıçak 1-2 kare geride.
- Silahı elden ele geçirme, eşya alma, tabanca, tek elle ateş.
