# Kodla sert yüzey

> Bu dosya [SKILL.md](SKILL.md) ile aynı içeriktir; konuşma Türkçeyse yalnız bunu ve `references/tr/` klasörünü oku. Kullanıcı hangi dilde yazıyorsa o dilde cevap ver.

Model, bir Python kurucusudur: ölçü tabloları → kesitlerden hacim → gerçek kesim → pah → ince ayrıntı. Aynı kurucu iki kez koşar (yakın ve uzak sürüm). Kural: **ölçmeden kurma, görsele bakmadan ilerleme.** Yöntem bir oyun projesinin 40 silahında kullanıcı onayından geçti; son hakem kullanıcıdır.

## Başlangıç

Kullanıcının açık Blender penceresine dokunma; kopya üzerinde arka planda çalış. Dosyalar projenin kendi klasörüne gider.

```bash
python "<skills>/hard-surface/scripts/blender_sira.py" --sure 900 --bekle 1500 -- --factory-startup --python-exit-code 1 -P is.py -- "C:/.../cikti"
```

`<skills>` bu skill'lerin durduğu klasördür. Windows'ta `python` yoksa `py -3` yaz. `blender_sira.py` Blender'ı önce `BLENDER_EXE` değişkeninde, sonra PATH'te, sonra olağan klasörlerde arar; Windows'ta işi sıraya koyar (aynı anda en çok 3, ağır iş 1), macOS ve Linux'ta doğrudan çalıştırır.

- `scripts/ornek_klok19.py`: kullanıcının onayladığı tabanca, baştan sona. **Yeni işe başlamadan oku; yapısını kopyala, kalite ölçütü olarak bunu al.** Çalıştırıp görsellerine bak.
- `scripts/sertyuzey.py`: kütüphane. Başındaki açıklama kullanımı gösterir.
- `scripts/foto.py`: fotoğraftan ölçü ve üst üste karşılaştırma (sistem Python'u).
- **Unity'ye gidecekse** `references/tr/unity.md`; **silah ya da eklentiyse** `references/tr/silah.md`.

## Sıra

| Aşama | Yapılacak | Geçiş ölçütü |
|---|---|---|
| 1 Ölçü | Gerçek boy, referans, `foto.py izgara` ile dış hat noktaları; pivot, oynayan parçalar, üçgen bütçesi | Tablolar yazılı, ölçek bilinen bir parçayla doğrulandı |
| 2 Kaba | Ana hacimler `loft_y`, `secs`, `ylathe` ile | Yandan referansla üst üste oturuyor |
| 3 Kesim | Delik, pencere, yuva: `cut`; ardından `bevel_sharp` | Gri görselde delikler gerçek, kenarlar ışık tutuyor |
| 4 Ayrıntı | Yiv, tırtık, vida, düğme: yalnız `if hi():` | Yakından bakınca boş büyük yüzey yok |
| 5 Uzak sürüm | Aynı kurucu `lod=1` | Oran %30–40, siluet aynı |
| 6 Denetim | `denetle(..., hareket=...)`, `Studyo.hepsi()` | `SORUN YOK` **ve** görseller temiz |

2\. aşamadan itibaren her turda referansla bölge bölge ve iki yandan karşılaştır; karşılaştırmayı sona bırakma. **Referans tercih edilir:** kullanıcının verdiğini ara ya da iste. Referanssız yapılan akülü matkap denetimden temiz geçti ama kullanıcı "olmadı" dedi; onaylanan silahların hepsinin referansı vardı. Kullanıcı vermezse ya da istek sıradan bir istekse takılıp kalma: ölçüleri yaz, varsayım olduklarını söyle ve devam et.

## Hangi araç

| İstenen | Araç |
|---|---|
| Gövde, dipçik, kundak, kasa | `loft_y` (üst, alt, en: `ctab` tabloları) |
| Elde tutulan kabza | `secs` + `gsec` halkaları: her z için ön kenar, arka kenar, en |
| Yan profili karmaşık kabza (parmak oyuklu, karambit) | `oval_plate` + `oval_prof` |
| Kabza yanağı, lastik kaplama | `dome_panel`; bombeli yüzeyde `x0=lambda y, z: gx(...) - 0.2` |
| Namlu, tüp, mandren, düğme | `ylathe`, 32+ dilim |
| Yanları düz, köşesi yuvarlak kesit | `pill` (`sup` yanları şişirir) |
| Mandal, kol, ince metal parça | `plate(rnd(...))`, pah ≤ 0,6 mm |
| Tetik | `plate(taper(crescent(...)))` |
| Delik, pencere, yuva, oluk | `cut`; ince düz yiv için `groove` |
| Eğri şarjör, boru | sabit eğrilikli tek yay; `sweep` |
| Kablo, halka | `sweep`, `torus`, `flat_loop` |
| Vida, pim | `screw` |
| Oynayan ya da takılan parça | `m.bone(...)` + `m.part('Kemik')` |
| Yere düşen, ayrılan parça | `m.static(...)`: aynı geometri fonksiyonuyla |

## Kurallar

- **Elde tutulan her şey oval kesitle başlar.** Yan profilden levha + pah "tahta parçası" gibi durur; karambit ve pala bu yüzden geri çevrildi.
- **Levha gövde olmaz.** `plate` yalnız ince parçada. Gövde en az üç farklı kesitten geçer.
- **Tabloyu `ctab` ile oku;** doğrusal `lerp_tab` kabzada kırık bırakır.
- **Kesim sırası:** büyük kesim → `bevel_sharp` → ince yiv. Kesen de kesilen de kapalı hacim olur. Kesiciler birbirine değiyorsa `self_union=True`. Kesici yüzeyi en az 0,5 mm aşar; eş düzlemli kesici yapma.
- **Kesimi parçada yap, sonra kat:** `g = m.sub()` → kur, kes, pahla → `p.add(g)`. İç içe geçmiş çok parçayı tek seferde kesme.
- **Kabartmayı yüzeye göm:** kutunun tabanı yüzeyin 1 mm içinde olsun, konumunu yüzey fonksiyonundan al (`gx`, `ctab`), elle x yazma.
- **Oynayan parçanın boşluğu gerçek olsun:** tetik yuvası, kızak kanalı. `HAREKET` sözlüğüyle yarım ve tam yolda denetlenir. İç içe geçme dışarıdan görünmüyorsa (sürgü–namlu) kemiği `izin`'e yaz, nedenini yanına not et.
- **Uzak sürümde ayrıntıyı silme, seyrekleştir:** 5 yarık yerine 4 iri yarık. Hepsi silinirse oran düşer, siluet değişir.
- **Malzemeyi parlaklık ayırır** (dokusuz modelde): metal pürüz 0,3–0,4; polimer 0,7; ahşap 0,4. Oyuk içi `Black`.
- **Cam ayrı mesh'tir,** `Model`in parçası değil: `g = m.sub()` → kur → `g.name = ...` → `cam = g.finish_w(col)`, sonra `disa_aktar(r, klasor, ek=[cam])`.
- Aynı satırda birden çok `m.bone(...)` varken satır içine `#` koyma; kalanı sessizce yoruma düşer.

## Ölçü alma

1. Fotoğraf düz yan profil ve ≥ 2 piksel/mm olsun; değilse zayıf olduğunu kullanıcıya söyle.
2. Ölçeği **fotoğraftaki bilinen parçadan** çıkar (ray dişi 10,0 mm, vida, pil). Katalog boyuna güvenme: fotoğraftaki örnek başka sürüm olabilir (iki silahta %9–25 fark çıktı).
3. `foto.py kutu` → kutu nesneye sıkı otursun; birkaç piksel gevşeklik dış çizgiyi kaydırır.
4. `foto.py izgara foto.png --uc sag --boy 200 -o izgara.png`; bölge için `--kes y0 y1 z0 z1`. Noktaları buradan oku.
5. Model kurulunca `Studyo(...).kiyas_icin()`, sonra `foto.py karsilastir foto.png <klasör> <Ad> --uc sag -o kiyas.png`.
6. Eğik fotoğrafı önce `foto.py dondur` ile düzelt. Perspektifli görselden yalnız oran al. Üretilmiş (Gemini) görsellerde iki yan aynı oranda değildir: ölçüde sağ yan esas.

## Bütçe

| Nesne | LOD0 üçgen |
|---|---|
| Küçük eklenti, düğme kutusu | 1.000–3.000 |
| Bıçak, balta, jop | 4.000–8.000 |
| Tabanca, matkap boyu el aleti | 10.000–15.000 |
| İki elle tutulan uzun nesne | 18.000–28.000 |

Bunlar birinci şahısta elde tutulan modeller içindir. Uzaktan görülen eşyada projenin kendi bütçesini kullan. `denetle` en pahalı altı parçayı yazar; aşımda oradan kıs.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Kabza tahta gibi | Düz levha + pah | `gsec` halkaları ya da `oval_plate` |
| Model kutu gibi | Tek kesit uzatılmış | `loft_y`, uçlarda daralan halkalar |
| `UYARI kesim ... hicbir sey degistirmedi` | Kesici yüzeye değmiyor | Kesicinin merkezini yüzeye yaklaştır |
| Kesimden sonra parçanın bir yanı boş | Kesici dipleri eş düzlemli ya da açık hacim | İkinci kesiciyi 0,04 mm kaydır |
| Yanağın kenarı dalgalı | `x0` sabit, yüzey bombeli | `x0`'a fonksiyon ver |
| Tetik kırık, çengelli | `spline` ile çizilmiş | `taper(crescent(...))` |
| Eğri şarjör S çiziyor | Elle girilmiş noktalar | Tek yay |
| İnce şerit tel gibi | Pah fazla | `plate` pahı ≤ 0,6 |
| Ray, kutu yapıştırılmış gibi | Tabanı yok | `rail_saddle`, `rail_base`, `rail_clamp` |
| Karşılaştırmada tuttu, gerçekte yamuk | Dik görüntüde ölçek kaymış | `Studyo.cek` kullan (`sensor_fit` ayarlı); bilinen ölçüyü piksel sayarak doğrula |
| FBX "invalid UVs containing NaN" | Dar açılı levhada pah değiştiricisi | `bevel=None`, pahı geometride ver |
| Unity'de yüz eksik | Parça içi dışına dönük | `denetle` söyler; `merge` kullan, yüzü elle ekleme |
| Metalde beyaz benekler | Olası: yüzeyi sıyıran kesicinin bıraktığı ince yüzler | Kesiciyi derinleştir ya da kaldır |

## Teslim

1. `denetle` çıktısı `SORUN YOK`. Bu yalnız ölçülebileni görür, modelin iyi olduğunu göstermez: reddedilen matkap da `SORUN YOK` almıştı; kesilmemiş oluğunu ve dalgalı yanağını görsel yakaladı. **Bütün görselleri aç ve her biri için ne gördüğünü yaz.**
2. Kullanıcıya yandan, önden, arkadan, uzak sürüm ve hareket görsellerini gönder; zayıf bulduğun yerleri kendin söyle.
3. FBX ve Unity, kullanıcı onayından **sonra**. Kullanıcı baştan FBX istediyse görsellerle birlikte ver ve modelin henüz onaylanmadığını söyle.
4. Onaylı modeli yeniden kurarsan malzeme-yüz sayılarını eskisiyle karşılaştır; fark yalnız değiştirdiğin parçada olmalı.
5. Kullanıcının düzeltmesini bu dosyadaki ilgili tabloya bir satır olarak ekle.

## Sınır

- Bu skill UV ve doku üretmez; tek başına düz renkli palet içindir. Doku isteyen işte blendwright:materials ile devam et: `model_pisir` bir `Model`i iskeletini, LOD'larını, `denetle` ve `disa_aktar`'ı koruyarak pişirir.
- Esneyen parça yok: her köşe tek kemiğe bağlı.
- `oval_plate` içbükey köşede kırışabilir (denemede görüldü); o köşeyi gri görselde yakından kontrol et.
