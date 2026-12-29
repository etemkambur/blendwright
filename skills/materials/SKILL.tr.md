# Kodla malzeme ve doku

> Bu dosya [SKILL.md](SKILL.md) ile aynı içeriktir; konuşma Türkçeyse yalnız bunu ve `references/tr/` klasörünü oku. Kullanıcı hangi dilde yazıyorsa o dilde cevap ver.

Sıra: UV → ağ haritası (kenar, oyuk, AO) → katmanlı malzeme → 4 doku → pişmiş hâli yordamsal hâlle karşılaştır → FBX. Kural: **önce maskeyi pişir, malzemeyi maskeden kur.** Canlı kenar/AO düğümü yavaş ve kumludur, pişmiş hâli de tutmaz.

## Başlangıç

Kullanıcının açık Blender penceresine dokunma. Kaynak modeli salt oku, kopyada çalış. Blender'ı ortak sıradan aç (aynı anda başka ajanlar da çalışıyor olabilir); `-b` ve `-t` kendiliğinden eklenir:

```bash
python "<skill>/scripts/blender_sira.py" --agir --bekle 1500 -- --factory-startup --python-exit-code 1 -P <skill>/scripts/ornek_klok.py -- <model.blend> <çıktı> 1024 640
```

`blender_sira.py` Blender'ı `BLENDER_EXE` değişkeninden, sonra PATH'ten, sonra olağan kurulum klasörlerinden bulur. `python` yoksa Windows'ta `py -3` kullan. Windows'ta işler sıraya girer (aynı anda en çok 3, ağır iş 1); macOS/Linux'ta doğrudan çalışır.

`<model.blend>` senin verdiğin sert yüzey modelidir. `ornek_klok.py` adı `Klok19_LOD0` ile biten nesneyi ve son parçası tanıdığı adlardan biri olan (`GunMetal`, `GunPolymer`…) malzeme yuvalarını arar; kendi modelin için bu adları ver ya da betiğin kopyasındaki eşlemeyi değiştir. Betikteki boy (`boy=.185`) ve aşınma bölgesi koordinatları da örnek tabancaya özgüdür.

- `scripts/ornek_klok.py`: sert yüzey, gerçekçi, zincirin tamamı. **Silah ve makineye bunu kopyala.**
- `scripts/ornek_boyali.py`: boyası soyulan metal kap, zincirin tamamı. **Varil, kapı, alet, makine gövdesine bunu kopyala.**
- `scripts/ornek_lamba.py`: cam, alev, pas, düz yüzeyde soyulmuş boya. **Gaz feneri, şişe, vitrin, göstergeye bunu kopyala.**
- `scripts/ornek_fener.py`: `Model`den FBX'e el feneri: iskelet, düğme kemiği, iki LOD, ayrı mercek, aşınmış boya. **El fenerine ve iskelet, LOD ile doku birlikte gereken her işe bunu kopyala.**
- `scripts/ornek_stilize.py`: elle boyanmış üç eşya, tek atlas. **Stilize eşyaya bunu kopyala.**
- `scripts/ornek_cilt.py`: UV'li gövdeye stilize cilt.
- `scripts/ornek_toplar.py`: 15 hazır malzemenin küre görüntüsü.
- `malzeme.py` malzeme ve katman, `pisir_malzeme.py` UV + pişirme, `atlas.py` atlas + palet + FBX, `sahne.py` tarafsız önizleme, `esya.py` deneme eşyaları. Kendi modelini blendwright:hard-surface ile kurduysan `finish()` yerine `esya.tek_ag(p, ad)` çağır: parçalara `m0`, `m1`… yuvalarını ver, sırası korunur. Bu yol tek parça durgun nesne içindir; modelde iskelet ya da LOD varsa *İskeletli ve LOD'lu model* bölümüne bak.
- **Unity'ye gidecekse** `references/tr/unity.md` (malzemeyi `scripts/unity/MalzemeKur.cs` tek tıkla kurar); **doku boyu, atlas, palet** `references/tr/olcek.md`.
- `blendwright:retopology` ve (deneme eşyaları için) `blendwright:hard-surface` betiklerine yaslanır; ikisi kurulu olmalı.

Denemede doku 512–1024, görüntü 480–640; 2048 yalnız beğenilen son hâl. 2048 doku + 1280 görüntü tek başına 2 dakika, dolu makinede 5 dakika sürer: `--sure 600` ver.

## Sıra

| Aşama | Yapılacak | Geçiş ölçütü |
|---|---|---|
| 1 Hazırlık | Ölçek uygulanmış, metre, tek nesne; malzeme yuvaları parçalara göre ayrılmış | `o.scale` 1 |
| 2 UV | Organik: blendwright:retopology. Sert: `uv_sert(o, px, az=gizli(o))`, `uv_denetle` | Üst üste binme ~0; yoğunluk ölçülüp yazıldı |
| 3 Ağ haritası | `h = ag_haritasi(o, px, 64)`; ciltte 128 örnek | Kenar yalnız dışbükeyde beyaz |
| 4 Taban | `hazir(tür, ...)` ya da `stilize(palet, ...)`, `denetle(m)` | Boş liste; malzemeler yan yana ayrılıyor |
| 5 Katman | Aşınma → çizik → kir → toz, bu sırayla | Aşınma `bolge`'de toplanmış, yüzeyin çoğu temiz |
| 6 Bak | `Sahne.bak/cek`: ön, arka, yakın | Aşağıdaki kontrol listesi |
| 7 Pişir | `pisir_hepsi(o, h, klasör, ad, px)` → `pismis(ad, klasör)` → `fark` | Nesne farkı ≤ 3 / 255 |
| 8 Çıkış | `fbx([...], yol)` | Tek yuva, UV var, boyut doğru |

## İskeletli ve LOD'lu model

blendwright:hard-surface'in `Model` sınıfıyla kurulan model iskeletini ve iki LOD'unu korur; `esya.tek_ag` ile yeniden kurma.

```python
r = kur_lod(kur, 'Fener'); denetle(r, butce=(8000, 16000))
model_pisir(r, {'Boya': lambda ad, K: boya(ad, K), 'Celik': lambda ad, K: hazir('celik', ad, **K)}, klasor, 'Fener', 2048)
disa_aktar(r, klasor2, ek=[cam])
```

- `model_pisir` (`pisir_malzeme.py` içinde): anahtarlar modelin palet adlarıdır, her işlev bir `Mal` döndürür. LOD0 ve LOD1 ayrı UV ve doku seti alır (`Ad_*`, `Ad_LOD1_*`, LOD1 `px // 4`, en az 512); yuvalar tek `M_Ad` / `M_Ad_LOD1` malzemesine iner.
- Önce `denetle` (malzeme başına yüz sayısını yazar, pişirme bunları birleştirir), en son `disa_aktar`. Kemikler ve ağırlıklar kalır.
- Cam `pisir_hepsi` ile ayrıca pişirilir, sonra `disa_aktar`'a `ek` ile verilir (`scripts/ornek_fener.py`'ye bak).
- İskeletsiz parçalar (`m.static`) pişirilmez.
- Dokular FBX'e gömülmez; iskeletli dosyanın Unity ayarları blendwright:hard-surface `references/tr/unity.md`'de, malzeme bu skill'in `references/tr/unity.md`'sinde.

## Taban değerler (`TABLO`)

| Tür | Renk (sRGB) | Metal | Pürüz (aralık) |
|---|---|---|---|
| çelik | `#C5C6C8` | 1 | 0,30 (0,12–0,55) |
| koyu çelik (oksit, nitrür kaplama) | `#67686C` | 1 | 0,40 (0,25–0,60) |
| altın / pirinç / bakır | `#FFD06A` / `#C8AB62` / `#EDB397` | 1 | 0,16 / 0,36 / 0,32 |
| boyalı metal | istenen renk | **0** | 0,42 (0,25–0,70) |
| polimer / kauçuk | `#2C2D30` / `#2E2D2C` | 0 | 0,58 / 0,82 |
| deri / kumaş | `#6A4129` / `#50607A` | 0 | 0,52 / 0,90 |
| ahşap / beton / taş | `#8A5F3A` / `#97948C` / `#7E7A72` | 0 | 0,62 / 0,88 / 0,82 |
| cilt / cam | `#C08B72` / `#F6F9F8` | 0 | 0,48 / 0,05 |

- Metal 0 ya da 1. Ham metal parlaklığı ≥ 180 (pirinç ≥ 165); metal olmayan 30–243. Tek istisna kaplamalı koyu metal: 80–124, çünkü oksidin yansıtması gerçekten düşük.
- Boya metal değildir. Boya soyulunca altından metal 1 çıkar; kir ve toz metali 0'a çeker. Üç kanal birlikte değişir (`ustune`).

## Katman kuralları

- **Aşınmanın hikâyesi olsun.** `bolge=[((x,y,z), yarıçap)]` ile elin, kılıfın, zeminin sürttüğü yeri ver. Bölgesiz aşınma her kenarda eşit çıkar ve yapay durur.
- **Boylar gerçek:** `boy` nesnenin en uzun kenarı (m), `yog` ölçülen piksel/m. Kenar şeridi boyun %0,65'i, en az 0,8 mm.
- **Boyalı metalde `astar` ver:** boya ile çelik arasında ince renkli kat, aşınmayı inandırıcı yapan odur.
- **Düz yüzeydeki soyulma ayrı iştir:** `asinma()` yalnız kenarı soyar. Darbe yerleri için `soyul(bolge)`; yarıçapları farklı ver, yoksa lekeler aynı boyda çıkar.
- **Çelikte pas:** `pas(g, bolge=...)`; oyukta ve dipte iki tonlu, mat.
- **Kir `oyuk`tan, toz `yukari`dan gelir.** İkisi de gürültüyle kırılır.
- Güç 0,2–0,6 arası. Yeni eşya 0,2; savaş görmüş 0,6.
- Dar yiv, sırt ve koyu boya bundan fazlasını ister. El fenerinde denenen değerler (koyu yeşil `#43593C`):

| İstenen | İlk denenen | Doğru duran |
|---|---|---|
| Sırtlarda kenar aşınması | `asinma(.55)`: neredeyse yok | `asinma(.80, renk='#A3A29C', ruf=.40, astar='#6E3A28')` |
| Soyulan lekeler | Varsayılan `#B9B8B6` ile `soyul(g=.55)`: beyaz çıkartma | `soyul(g=.38, renk='#8E8D88', astar='#6E3A28', boy=.006, ruf=.45)` |

- Çizik düz ve sivri uçludur. Gürültünün eşik çizgisi saç gibi kıvrılır; kullanma.
- **Bump `Distance` her zaman elle** yazılır (5.x varsayılanı 0,001). `s.bump(yük, derinlik_metre)` bunu yapar.

## Stilize

`stilize()` bütün gölgeyi tek değerde toplar (yükseklik geçişi + yukarı bakan yüz + fırça lekesi − oyuk) ve dört renkli paletten geçirir: koyu, orta, açık, kenar ışığı. Koyulaşınca renk de kayar; siyahla çarpınca oluşan çamur çıkmaz.

- **Koyu uç siyah değil,** doygun ve biraz soğuk ya da kızıl. Paletler `BOYA`'da; yenisi dört hex.
- Biçim gölgesi ve oyuk boyanır; **düşen gölge boyanmaz**, oyunun ışığıyla çelişir.
- `tahta=.1`: her tahta ayrı tonda. `damar`: tahtanın uzandığı eksen; yönü farklı tahtalar ayrı yuva ister, yoksa yan yüzde kıvrım çıkar.
- Cilt: `allik=(renk, güç, bölgeler)` ile diz, dirsek, el, ayak, omuz kızarır.
- Çıktı: Base + Maske, **Normal yok**, Unity'de Occlusion boş (gölge zaten boyalı).
- Görüntüyü `gorunum='Standard'` ile al; AgX paleti soldurur.

## Cam ve ışık veren yüzey

- **Cam ayrı nesne ve ayrı doku.** Gövdeyle tek ağda olursa gövde de saydam malzemeye geçer.
- Camın kiri geçirgenliği kapatır: `kir`, `toz`, `ustune` bunu kendisi yapar. İsi dibe ve üste ver, orta temiz kalsın.
- İsli camın pişmiş hâli Blender'ın canlı hâlinden **koyu** çıkar, doğrusu odur: Principled is ile camı düz karıştırıp isi beyaz pus gibi gösterir, pişirme (`saydam_renk`) isin kendi rengini geri alır. Bu yüzden cam görüntülerinde `fark` büyük çıkar.
- Pişirme: `pisir_hepsi(..., normal=False, saydam=.04)`. Kalın duvarlı fanusta iki yüz üst üste biner: alfa 0,04–0,07. Tek katlı camda 0,1–0,25. Ayna reflektörün önündeki el feneri merceği çok daha azını ister: 0,045 (0,10 süt gibi durdu, reflektörü kapattı).
- Alev, lamba, ekran: `m.isik(renk ya da rampa, guc=3)`. Pişince `Ad_Isik.png` çıkar.
- Saydam hâl yordamsal camdan farklı görünür (kırılma yok). Fark ölçüsünü cam için kullanma.

## Pişirme

- Renk, metal, pürüz `EMIT` ile pişer. `DIFFUSE` metalde siyah verir.
- Görünüm ayarı (AgX, pozlama) pişmiş dokuya karışmaz: AgX + 2,5 pozlamada `#885E36` dosyada 136, 94, 54 okundu. `save_render` kullanma.
- Maske: R metal, G AO, B boş, A 1 − pürüz. Hepsi Non-Color; yalnız Base sRGB.
- `pisir_tek` örnek sayısını ve gürültü gidermeyi geri yükler. Elle pişirirsen sen yükle, yoksa sonraki görüntü kumlu çıkar.
- **Farkı ölç:** `fark(yordamsal.png, pismis.png)` → (kare, nesne). Ölçüt nesne farkıdır; boş zemin kare ortalamasını düşürür.
- İnce tel, zincir, kafes UV'de çok ada yapar ve doluluğu düşürür (lamba: 198 ada, %29). Normaldir; yer gerekiyorsa teli ayrı küçük dokuya al.
- UV denetimindeki "ada arası" 1024 karede kaba ölçülür; ≥ 16 yazıyorsa sorun yok.
- Gizli yüzler (`gizli`) UV'de yer almaz. Hareket edince açılan yüz (sürgü altı) de gizli sayılır; görünmesi gerekiyorsa listeden çıkar.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Metal gri plastik gibi | Renk koyu, pürüz 0,5 üstü, yansıyacak şey yok | Renk ≥ 180, pürüz < 0,4, sahnede parlak alan |
| Metal lekeli, alacalı | Pürüz oynaması fazla | ±0,03; ince uzun taşlama yönü |
| Kenar maskesi içbükey köşede de beyaz | Bevel düğümü yönü ayırmaz | Yakın AO ile çarp (`kenar` yapıyor) |
| Yuvarlak dönüşte aşınma yok | Dar Bevel yarıçapı | `kenar(genis=...)`, ikinci geniş tarama |
| Parçanın bütün yüzü aşınmış | İçten AO, iç içe parçada yanılır; Pointiness az poligonda yanılır | Bevel + dış AO |
| Çizikler saç ya da çatlak gibi | Gürültü eşik çizgisi | `cizik()` (Voronoi + düzlem) |
| Deri, polimer deseni kaybolmuş | Desen 2,5 pikselden ince | `yog`'u ölç ve ver; doku boyunu artır |
| Pişmiş görüntü kumlu | Gürültü giderme kapalı kalmış | Ayarı geri yükle |
| Renk soluk | Hex doğrusal sanılmış | `hx()` |
| UV'nin yarısı minik ada | Kabartma dişleri beşer ada, gizli yüzler | `uv_sert(az=gizli(o))` |
| Atlas doluluğu düşük, kenarlar noktacık dolu | Çökmüş gizli yüzler ayrı ada sayılmış | UV'yi yeniden paketlersen gizlileri seçme, sonra `cokert(o)` (`atlas_uv` yapıyor) |
| Uzakta kenarda koyu çizgi | Ada dışı siyah, mip'te sızıyor | `doldur` (hazır) |
| Unity'de her yer parlak ya da mat | sRGB açık ya da Smoothness 1 değil | `references/tr/unity.md` |

## Kontrol listesi

- [ ] Gri bakınca (renksiz) malzemeler parlaklıktan ayrılıyor
- [ ] Aşınma kesik kesik ve bir yanda toplanmış; geniş yüzey temiz
- [ ] Arkada ve altta boş, düz renk yüz yok
- [ ] Stilizede kenar yüzden açık, oyuk koyu ama siyah değil
- [ ] Maske R, G, A ayrı ayrı açıldı; R'de geniş gri alan yok
- [ ] Yordamsal | pişmiş yan yana ve fark sayıyla yazıldı

## Sınır

**Denendi:** 15 küre, Klok 19 (gerçekçi, tek doku seti), bidon (soyulan boya), sandık + çekiç + bidon (stilize, tek atlas), gaz lambası (cam, alev, pas, soyulan boya), gövde (stilize cilt), Klok LOD0 + LOD1 tek palet, FBX'i Blender'da geri okuma. Yordamsal ile pişmiş arasında görüntü farkı ortalama 0,2–1,3 / 255.

**Unity 6 URP'de denendi:** Klok 19, palet Klok, sandık, bidon, çekiç, gaz lambası (cam ve alev), stilize ve gerçekçi cilt; gözle Blender'la aynı (`references/tr/unity.md`).

**Denenmedi:** cilt shader'ı (yakın plan yüz), üst üste birkaç cam, trim sheet, UDIM, döşenen doku, hareketli modelde sıyrılan yüzler.

**Bilinen kusur**
- `ornek_fener.py` Unity'de denenmedi. Boyası düz, ezik yok, kafadaki soyulmalar hâlâ benek gibi ve referanssız yapıldı.
- LOD1'in UV'si ayrıdır; aşınmalı doku LOD0'dan ona geçmez, kendi pişirmesini ister. Palet her LOD'da çalışır.
- Atlas paketleyicisi çerçeve biçimli adanın içini boş bırakır: üç eşyada doluluk %28'de kaldı (gizli yüzler çıkarılmışken). Yer gerekiyorsa çerçeveyi dört parçaya böl.
- 1024 dokuda silah kenarı yakından yumuşak; birinci şahısta 2048 (Klok 19'da ölçülen: görünen yüzde 5232 piksel/m).
- `tahta` ve ton farkı parçaya bağlı: tek parça modelde etkisiz kalır.
- Yüz, dudak, kaş, dövme boyanmaz; bu yol yalnız genel ten içindir.

**Yaygın tariflerden tutmayanlar**
- Yalnız Bevel düğümüyle kenar: içbükeyi de yakıyor, yakın AO ile çarpmak gerekti.
- Pointiness: az poligonda köşeyi bulamıyor.
- Canlı AO/Bevel ile doğrudan pişirme: kumlu; ağ haritası bunun için var.
- Tek paletli boyama her kenarı aynı kalınlıkta çiziyor, demiri tahtadan ayırmıyor; `stilize` bu yüzden parça başına palet ve kesikli kenar kullanır.
- `DIFFUSE` metal 1'de 0,000, metal 0'da 0,537 okudu: metalde `EMIT` şart.
