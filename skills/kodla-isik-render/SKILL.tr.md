# Kodla ışık ve render

> Bu dosya [SKILL.md](SKILL.md) ile aynı içeriktir; konuşma Türkçeyse yalnız bunu ve `references/tr/` klasörünü oku. Kullanıcı hangi dilde yazıyorsa o dilde cevap ver.

Model → ölçüsüne göre kurulan ışık, fon ve kamera → küçük deneme kareleri → bir kez büyük son kare. Kural: **her kareyi aç ve bak; ışığı ve kadrajı küçük karede bitir, büyük kareyi bir kez al.**

## Başlangıç

Kullanıcının açık Blender penceresine ve Unity'sine dokunma; arka plan süreci kullan. Kaynak .blend'i yalnız oku, kaydetme. Blender'ı ortak sıradan çalıştır (düşük öncelik; `-b -t 4` kendiliğinden):

```bash
python "<skill>/scripts/blender_sira.py" --sure 240 --bekle 2400 -- --factory-startup --python-exit-code 1 -P is.py -- arg...
```

Cycles için `--agir` ekle (aynı anda 1). Sıra yarım saat bekletebilir; `SIRA: … yer acilmadi` derse yeniden dene: **birkaç kareyi tek açılışta al.** `blender_sira.py` Blender'ı `BLENDER_EXE` değişkeninden, sonra PATH'ten, sonra olağan kurulum klasörlerinden bulur. `python` yoksa Windows'ta `py -3` kullan. Windows'ta işler sıraya girer (aynı anda en çok 3, ağır iş 1); macOS/Linux'ta doğrudan çalışır.

```python
import sys; sys.path.insert(0, r'<skill>/scripts'); from isikrender import *
bpy.ops.wm.open_mainfile(filepath='C:/.../model.blend', load_ui=False); nes = [bpy.data.objects['Kilic']]
studyo(nes, 'klasik', az=35, el=8, mm=85, boyut=(480, 600)); eevee('deneme'); cek('C:/.../a.png')
```

Modeli kodla kuruyorsan önce fabrika küpünü, ışığını ve kamerasını sil: `[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]`.

- `scripts/ornek_studyo.py`: beş düzen + toon + oyun önizlemesi. Kendi modelini `--blend x.blend --nesne Ad1,Ad2` ile verirsin. **İlk iş bunu çalıştır, düzeni gözle seç.**
- `scripts/ornek_cam.py`: mantarlı iksir şişesi, açık ve koyu düzen. Cama bundan başla.
- `scripts/ornek_cevre.py`: kulübe ve orman; gündüz, gün batımı, gece, puslu. Dış mekâna bundan başla.
- `scripts/isikrender.py` ışık, kamera, motor · `cevre.py` gök, sis, hüzme · `sunum.py` kompozitör, dönen model, sayfa · `pano.py` kareleri etiketli tek görselde dizer (sistem Python'u, Blender'sız).

## Hangi iş için hangi düzen

| İş | Çağrı | Motor |
|---|---|---|
| Modeli tanıt, denetle | `studyo(nes, 'klasik')` | EEVEE |
| Koyu metal, silah | `studyo(nes, 'klasik', az=60, el=12, mm=100, serit=12)` | Cycles |
| Karakter ya da yüz, sert hava | `studyo(nes, 'dramatik', az=25, mm=100)` | Cycles |
| Gizemli, arkadan ışık | `studyo(nes, 'ters')` | EEVEE |
| Katalog, açık zemin | `studyo(nes, 'urun')` + `renk('Khronos PBR Neutral', 'None')` | EEVEE |
| Cam, sıvı, şişe | malzeme `cam(...)`; `studyo(nes, 'urun', serit=8, fonisik=.8)` ya da `'dramatik', serit=12, fonisik=1.6` | **yalnız Cycles** |
| Düz, temiz yüz | `studyo(nes, 'kelebek', az=0)` | EEVEE |
| Güçlü duruş | `studyo(nes, 'dramatik', az=20, el=-9, mm=35)` | EEVEE |
| Çizgi film görünümü | `toon(nes)` | EEVEE |
| Unity'de kabaca nasıl durur | `oyun_isik(nes); oyun()` | EEVEE |
| Dış mekân | `kamera_elle` → `saat(ad, gunes_yon)` → `kompozit(sis=…)` | EEVEE |
| İç mekânda ışık hüzmesi | `sis_kutusu` + `huzme` | Cycles |
| Dönen video | `studyo(…, silindir=True)` → `dondur` → `video` | EEVEE |
| Saydam PNG | `studyo(…, saydam=True)`, parlama yok | ikisi de |

Dış mekân ve video satırlarının içe aktarmaları: `saat`, `sis_kutusu`, `huzme` `cevre` modülünden; `kompozit`, `dondur`, `video` `sunum` modülünden gelir: `from isikrender import *; from cevre import *; from sunum import *`.

## Sıra

| Aşama | Yapılacak | Geçiş ölçütü |
|---|---|---|
| 1 Model | Yalnız istenen nesneler, doku yolları sağlam, normal/AO Non-Color | Siyah yama, pembe malzeme yok |
| 2 Düzen | 480–640 pikselde 2–3 düzen | Biri açıkça önde |
| 3 Işık | `tek_tek(st, klasor)` | Ana tek başına formu anlatıyor, kenar ince çizgi, ikinci gölge yok |
| 4 Kadraj | `az`, `el`, `mm`; gerekirse `degis` | Uzuv kesik değil, siluet fondan ayrılıyor |
| 5 Renk | `renk(ev=…)`, kuşkuda `False Color` | Turuncu/kırmızı yalnız küçük parlamada |
| 6 Efekt | `kompozit(parlama=.15, vinyet=.3)` | Kapatınca fark az |
| 7 Son | 1280–1920, `cycles('sunum')` ya da `eevee('son')` | %100 yakınlıkta kum, leke, tırtık yok |

## Kurallar

- **Watt yazma, oran yaz.** `oran=1` gri kartı 0,18 yapar; watt uzaklıktan hesaplanır. 18 cm'lik tabanca ile 1,6 m'lik gövde aynı çağrıyla aynı parlaklıkta çıktı.
- **Kenar ışığı yalnız modele vurur** (`bagla`). Bağlanmazsa arkadaki zemini parlatır, model karanlık kalır.
- **Metal ışığı değil yansımayı gösterir.** Koyu metalde `serit=8–20`; şeritsiz düz siyahtır.
- Fon modelin koyu tarafından biraz açık, aydınlık tarafından koyu olsun. `fonisik` bunu sağlar.
- Yüzde 85 mm'nin altına inme. Küçük eşyada alan derinliğini kapat.
- Pozlamayı `renk(ev=)` ile oynat; ışıkların birbirine oranı bozulmaz.
- Genel görünüm AgX Medium High. Dokunun rengi sadık kalsın: Khronos. Toon: Standard.
- Pus rengi ufkun rengidir; `saat` ölçer, elle yazma. `saat`'i kameradan **sonra** çağır.
- `cycles()`'ı ışıklardan **sonra** çağır. Bağlı ışık varsa ışık ağacını kapatır; açık kalınca 5.3.1 sahneyi %77 fazla parlattı (`references/tr/L3-cycles.md`).
- `cycles()` `CPU` döndürürse dur; aynı kare 14 kat yavaşlar.
- Her yeni kurulum `temizle()` ile öncekini siler; modele dokunmaz. Tek istisna `oyun()`: malzemelerde arka yüzü gizler, en son çağır.

## Belirti → düzeltme

| Belirti | Düzelt |
|---|---|
| Düz, hacimsiz | dolguyu kıs: `degis={'dolgu': dict(oran=.1)}`; ana ışığı yana al (`az=60`) |
| Model fona karışıyor | `fonisik` artır ya da `fon` rengini değiştir |
| Zemin modelden parlak | kenar ışığı bağlı mı bak; `fon` koyult |
| Metal simsiyah | `serit=12`, kamerayı 5–10° döndür |
| Kenar çizgisi kalın, beyaz | `degis={'kenar_L': dict(oran=.8)}` |
| Ten turuncu | ana ışık `K=5500` |
| Yamalı siyah AO | doku başka UV'ye ait; doğru sürümü bul |
| Burun şiş, yüz dar | `mm=85` ya da üstü |
| Namlu ya da arka bulanık | `f=None` |
| Parlak renk sarıya, pembeye dönüyor | Standard ve Khronos'u bırak, AgX |
| Her şey soluk | Punchy bakışı ya da `ev=.3`; sonra efekt |
| Ufukta çizgi, dağ kesik | pus rengi elle yazılmış; `saat`'in ölçtüğünü kullan |
| Dümdüz arazide ufuk çizgisi yine kalıyor | uzağa dağ koy: `from ornek_cevre import dag`; yalnız +Y tarafını kaplar, `yon=90` (+X'e) ile döndür ya da `tam=True` ver |
| Cam simsiyah gölge atıyor, içi karanlık | `cam()` kullan, düz Principled değil |
| Camın içindeki sıvı yok | EEVEE; Cycles'a geç |
| Ağaç kenarında parlak hale | `kompozit(sis=)` kullan; kendi mist maskeni kurma |
| Her yer pus rengi | mist başını uzaklaştır, azamiyi düşür |
| Dünya simsiyah | `film_transparent` açık kalmış; `temizle()` |
| Hüzme hedefe varmıyor | EEVEE'de `spot=True` ya da Cycles |
| Koyu duvarda kurtçuk gibi leke | denoise'a bilgi az: `sc().cycles.samples=600`, eşik 0,01 |
| Toon'da göz boş ya da siyah | saydam kornea nesnesini listeden çıkar |
| Turntable'da eski kare | klasörü boşalt; `dondur` var olan kareyi atlar |

## Süre ve kalite

RTX 5060 laptop, sıra beklemesi hariç. Bir işin ilk karesi 1–3 sn uzun sürer.

| Kare | EEVEE deneme | EEVEE son | Cycles sunum |
|---|---|---|---|
| Stüdyo 480×600 | 0,3–0,9 sn | 1–2 sn | 1–1,5 sn |
| Yüz 1280×1600 | | | 3,3 sn |
| Silah 1600×1280 | | | 3,7 sn |
| Dış mekân 1280×720 | | 1,3–1,7 sn | |
| Sisli hüzme 1600×1066 | | | 7 sn (192 örnek), 26 sn (600) |
| Turntable 48 kare, 640×480 | 13,7 sn | | |

## Sınırlar

- **Denendi:** başsız insan gövdesi, tabanca, stilize kafa, kulübe ve orman, taş salon, deneme maymunu, cam şişe ve sıvı (Cycles), kodla kurulmuş köy.
- **Denenmedi:** saç kartı, deri altı saçılması, HDRI, bulut, su yansıması, rigli karakterin animasyonu.
- Oyun önizlemesi gerçek Unity karesiyle karşılaştırılmadı; yalnız kaba fikir verir. Unity kararı Unity'de verilir.
- `toon()` normal haritayı kullanmaz; ayrıntı ağda değilse kaybolur.
- Puslu ve stilize çevre "oyun kapağı" düzeyidir, gerçekçi doğa değildir.

## Kaynaklar

`references/tr/`: `references/tr/L1-studyo.md` ışık formülü ve düzenler · `references/tr/L2-eevee.md` EEVEE, toon, oyun · `references/tr/L3-cycles.md` ölçümler · `references/tr/L4-cevre.md` gök, sis, hüzme · `references/tr/L5-kamera-renk.md` mercek, alan derinliği, görünüm · `references/tr/L6-sunum.md` kompozitör, geçiş, video · `references/tr/api.md` işlev adları, argümanlar, modüller.
