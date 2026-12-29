# Kodla Geometry Nodes

> Bu dosya [SKILL.md](SKILL.md) ile aynı içeriktir; konuşma Türkçeyse yalnız bunu ve `references/tr/` klasörünü oku. Kullanıcı hangi dilde yazıyorsa o dilde cevap ver.

Düğüm ağacını Python ile kur, arka planda çalıştır, sonucu ölç, render'ına bak, oyuna ver. Kural: **boş ya da bozuk sonuç çoğu zaman hata vermez; her ağacı ölç ve gör.** Blender 5.3.1'de denendi. Çıktılar Unity 6 URP'de de ölçüldü (ayarlar `references/tr/g6-cikis.md`).

## Önce karar

| Durum | Yol |
|---|---|
| Ayar sonradan değişecek, aynı araç çok yerde kullanılacak | Geometry Nodes |
| Dağıtım, eğri boyunca dizme, simülasyon, SDF | Geometry Nodes |
| Tek seferlik nesne, elle verilecek ölçüler | düz Python / bmesh |
| Yüz, pul gibi yere özel sanat kararı | blendwright:sculpt |
| Hazır ağaç aşağıdaki listede var | **yenisini kurma**, girdisini değiştir |

## Hazır araçlar (`scripts/`)

| İş | Ağaç | Ayrıntı |
|---|---|---|
| Zemine dağıtım, 3 katman, yol ve bina boş | `dagit.dagit_agaci` | `references/tr/g2-dagitim.md` |
| Çit, boru, sarkan kablo, ray | `egri.cit_agaci`, `boru_agaci`, `ray_agaci` | `references/tr/g3-egri.md` |
| Asma halat köprü: uzunluk, sarkma, tahta sayısı sonradan değişir | `ornek_kopru.kopru_agaci` | `scripts/ornek_kopru.py` |
| Eğri boyunca tahta iskele, yürüme yolu | `iskele.iskele_agaci` | `references/tr/g3-egri.md` |
| Kar, toz, yosun | `yuzey.birikme_agaci` | `references/tr/g4-yuzey.md` |
| Dalgalanan bayrak, yayılan buz | `hareket.bayrak_agaci`, `yayilma_agaci` | `references/tr/g5-hareket.md` |
| Sarmal/düz merdiven, cıvatalı panel | `hizala.merdiven_agaci`, `panel_agaci` | `references/tr/g7-matris-topoloji.md` |
| Parça kaynaştırma, kaya | `sdf.kaynastir_agaci`, `kaya_agaci` → `oyuna` | `references/tr/g8-sdf.md` |
| Kılıç izi, halka, kalkan, girdap, patlama | `vfx.*_agaci`, `mat_vfx` | `references/tr/g9-vfx.md` |
| Kırma, düşürme, kemikli animasyon | `kir.kir_agaci`, `parcala`, `dusur`, `kemige` | `references/tr/g10-yikim-vat.md` |
| VAT, flipbook | `doku.vat_yaz`, `flipbook` | `references/tr/g10-yikim-vat.md` |
| FBX, LOD, çarpışma, Unity yer listesi | `disari.*` | `references/tr/g6-cikis.md` |

Ortak dosyalar: `gn.py` (kurma, denetim, ölçme), `cek.py` (hızlı render), `uc_deger.py` (sınama). Girdi adlarını `print(list(girdiler(agac)))` ile gör. İşlev adları, argümanları ve anlamları: `references/tr/api.md`.

**Kullanıcı İngilizce yazıyorsa `from gn import *` satırından hemen sonra, ağaç kurmadan önce `dil('en')` çağır.** O zaman girdi adları, paneller, ipuçları, çerçeve adları ve modifier uyarıları İngilizce olur (tablo: `gn_en.py`); `girdi` ve `uret` İngilizce adı (`Plank_width`) alır, Türkçesini de kabul eder, yani belgelerdeki Türkçe adlar çalışmaya devam eder. İşlev adları ve konsol yazıları Türkçe kalır. Varsayılan Türkçedir.

Köprü olduğu gibi çalışır: `python "<skill>/scripts/blender_sira.py" -- --factory-startup --python-exit-code 1 -P "<skill>/scripts/ornek_kopru.py" -- <folder> en` komutu `kopru.blend`, `SM_Kopru.fbx` ve `kopru.png` yazar.

## Çalıştırma

Kullanıcının açık Blender penceresine dokunma; arka planda bir kopya üzerinde çalış. Arka plan süreci, ortak sıradan:

```bash
python "<skill>/scripts/blender_sira.py" --bekle 1500 --sure 240 -- --factory-startup --python-exit-code 1 -P is.py
```

`-b` ve `-t 4` kendiliğinden eklenir. Cycles, simülasyon ve uzun render için `--agir`. Birkaç işi tek açılışta topla. `blender_sira.py` Blender'ı `BLENDER_EXE` değişkeninden, sonra PATH'ten, sonra olağan kurulum klasörlerinden bulur. `python` yoksa Windows'ta `py -3` kullan. Windows'ta işler sıraya girer (aynı anda en çok 3, ağır iş 1); macOS/Linux'ta doğrudan çalışır.

```python
import sys; sys.path.insert(0, r'<skill>/scripts')
from gn import *; from cek import *; from disari import *
import egri as eg                                  # gn.egri işlevini ezmesin
temiz()
yol = egri('Yol', [(0,0,0), (0,0,2), (3,0,2)])
m = mat('M_Metal', (.5,.52,.55), .4, .6)           # malzemesiz bırakma: boş yuva SORUN sayılır
o = uret(eg.boru_agaci(), 'Boru', Eğri=yol, Yarıçap=.16, Dirsek=.45,    # boşluk yerine _
         Boru_malzemesi=m, Flanş_malzemesi=m)
print(olc(o))                                      # üçgen, örnek, uyarı
Sahne(640, 480).cek('C:/.../boru.png', [o])
s = hazirla(pisir(o, 'SM_Boru')); print(denetim(s, kapali=True))
once = {s.name: ozet(s)}; fbx_yaz([s], 'C:/.../SM_Boru.fbx'); print(geri_oku('C:/.../SM_Boru.fbx', once))
```

## Sıra

| Aşama | Yapılacak | Geçiş ölçütü |
|---|---|---|
| 1 Hesap | örnek × üçgen, alan / aralık², voksel sayısı | Sahnede en çok 1–2 M üçgen |
| 2 Kur | `Agac` + `bolum` + `bitir` | `denetle` durmadı |
| 3 Ölç | `olc(ob)` | `uyari` boş, üçgen beklenen kadar |
| 4 Gör | `Sahne.cek`, resmi **aç**, eleştir, düzelt | En az 2 tur |
| 5 Zorla | `uc_deger.tara(ob)` ve boş ağ | Çökme, NaN, patlama yok |
| 6 Çıkar | `pisir` → `hazirla` → `denetim` → `fbx_yaz` → `geri_oku` | SORUN boş, `AYNI` |

## Yeni ağaç yazarken

`gn.py` başındaki örneği kopyala. Alanlar işlemle yazılır: `+ - * / ** %  < >  & | ~  .x .y .z`.

- Python `if`, `and`, `or` alan üzerinde çalışmaz: `a.sec(koşul, doğru, yanlış)`, `&`, `|`, `~`. Boş mu diye `is None` ile bak.
- Düğüm adını ezberden yazma: `references/tr/dugumler.md` ya da `d.inputs` dökümü.
- Menü değeri arayüz yazısıdır: `'Length'`, `'Z Up'`; `'LENGTH'` değil.
- Her girdiye en az, en çok, birim ve kısa açıklama ver. Sayı ve çözünürlük girdisine **ağacın içinde de** sınır koy.
- `a.rast` **nokta başına** ayrı sayı verir (kimlik = sıra numarası). Bütün bir korkuluk ya da direk için tek sayı istiyorsan `kimlik=0` ver. Nokta başına sayı tek değer girişine bağlanırsa kurulum `gecersiz bag ...` ile durur, örneğin `ShaderNodeCombineXYZ.Vector (VECTOR) -> GeometryNodeCurvePrimitiveLine.Start (VECTOR)`.
- UV'yi örneklemeden, bükmeden ve birleştirmeden önce yaz.
- Geometri değişecekse gereken değeri önce `yakala`. Eğri boyunca parça dizip bükmenin kalıbı: `bol` → `yakala` → `ornekle` → `gercek` → yakalanan değerle `SetPosition`. Çalışan örnek: `scripts/iskele.py`.
- Eğri işlerinde `egri.py` yardımcılarını kullan: `bol(a, eğri, aralık)`, `govde(a, yol, kesit, karo)` (kapaklı, UV'li kabuk), `supur`, `kapak`, `zemine`. `govde` ve `supur` `olcek` alır (kesit ölçeği, örneğin halat yarıçapı); UV ölçeksiz kesitten hesaplanır (çevredeki tekrar sayısını `tur` ile ver).
- `a.profil` yalnız sabit sayı alır. Ölçüsü girdiden gelen kesit için birim profil kur, `SetPosition` ile ölçekle.
- Bozuk girdide sessiz kalma: `g = a.uyari(koşul, 'ne yapmalı', g)`; yazı `olc` çıktısında görünür.
- For Each içindeki Repeat'e dış alanı girdi öğesi olarak ver.
- Bölüm adlarını Türkçe ver; kullanıcı ağacı açıp okuyabilsin. Ağaç iki dilde de çalışacaksa adları Türkçe yaz, İngilizcelerini `gn_en.py` içine ekle.

Temel kavramlar ve 4.x → 5.3.1 farkları: `references/tr/g1-temel.md`.

## Belirti → düzeltme

| Belirti | Neden | Düzeltme |
|---|---|---|
| Sonuç boş, hata yok | alan tek değer girişine bağlı ya da iç içe bölge bağı | `denetle(t)`; bağı öğe olarak geçir |
| FBX boş | örnek gerçekleştirilmemiş | `a.gercek(g)` ya da `unity_yaz` |
| `doesn't support IDProperties` | eski `m["Socket_2"]` | `girdi(ob, Ad=…)` |
| `ReferenceError` geometri okurken | geometri kümesi tutulmamış | `gs = …evaluated_geometry()` değişkende kalsın |
| Değer değişti, sonuç aynı | güncelleme yok ya da eski önbellek | `girdi` kullan; simülasyonda 1. kareye dön |
| UV yok | tür/domain yanlış | `a.uv(...)` (FLOAT2 + CORNER) |
| Maske rengi kaymış | FBX sRGB | `colors_type='LINEAR'` |
| Boru hep kalın | Set Curve Radius işlemiyor | Curve to Mesh `Scale` |
| Tüpte bir şerit ters doku | kapalı profil | açık yay + UV + birleştir |
| Yolda tek tük bitki | maske yoğunlukta | noktada sil |
| Örnekler rastgele dönük | tek eksen verilmiş | Axes to Rotation |
| SDF boş | Math'ten sonra SDF düğümü | sırayı değiştir |
| Kaya patates gibi | yalnız gürültü | düzlem kesimi, dar gölge açısı |
| Kırılmamış duvarda çatlak görünüyor | normal yeniden hesaplanmış | güncel `kir.py` (köşe normali taşınır) |
| Parçalar yerinden oynamıyor | kuvvet ağırlığa göre küçük, çok parça sabit | kuvveti artır, sabiti azalt |
| Simülasyon boş | kare atlandı | `ilerlet(son)` |

## Sınırlar

- Unity 6 URP'de denendi: FBX'ler, LOD, yer listesi (445 örnek, fark en çok 0,23 mm), yıkım klibi (0,001 mm), VAT (0,0001 mm), flipbook dilimleri. **Unity'de denenmedi:** Shader Graph efektleri, parçacık sistemi, köşe rengi, Forward+/Deferred.
- Ağaç/bitki modeli burada yok; dağıtım hazır modelleri saçar.
- Halat köprü: LOD yok, çarpışma yok, Unity'de denenmedi; iki uç aynı yükseklikte ve X boyunca düz; FBX düz renk ve köşe rengi taşır, doku yok.
- Sıvı, duman, bez ve sert VAT yok.
- Bilinen kusurlar: kalkanın tepesinde efekt boşluğu, buz kristalleri düz diken, yosun kenarı kırık, yassı kayanın alt kenarı tırtıklı. Kapalı halka eğri, içbükey panel ve 100 bin+ nokta denenmedi.
- `uc_deger.tara` girdileri tek tek zorlar. Eğri kullanan ağaçta şunları elle dene: S, kapalı halka, 90° köşe, dar dönüş, yokuş, 10 cm'lik eğri, iki parçalı eğri.
- Yosun ağırdır (denemede bir çatı 13 bin üçgen); oyuna `oyuna` ile seyreltip ver.
- Zemin (arazi) için hazır araç yok; düz Python ile kur.
- Kullanıcı bir aracı onaylamadan onu oyun projesine koyma.
