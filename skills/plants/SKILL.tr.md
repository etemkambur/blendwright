# Kodla ağaç ve bitki

> Bu dosya [SKILL.md](SKILL.md) ile aynı içeriktir; konuşma Türkçeyse yalnız bunu ve `references/tr/` klasörünü oku. Kullanıcı hangi dilde yazıyorsa o dilde cevap ver.

İskelet → kaynaşık gövde → yaprak kümeleri → hacim normali → LOD → rüzgâr verisi → FBX. Kural: **önce siluet ve ışık kütlesi, sonra yaprak.** Taç uzaktan 3–6 yumuşak kütle olarak okunmuyorsa yaprak dokusu kurtarmaz.

**Durum:** Blender 5.3.1'de denendi. Unity 6000.6 + URP 17.6 boş projesinde de denendi: içe aktarma, LOD, gölge, rüzgâr çalışıyor (`references/tr/oyun.md` sonu). Oyun hızı ölçülmedi.

## Başlangıç

Kullanıcının açık Blender penceresine ve Unity'sine dokunma; kopya üzerinde arka planda çalış:

```bash
python "<skills>/plants/scripts/blender_sira.py" --sure 240 --bekle 1500 -- --factory-startup --python-exit-code 1 -P is.py -- "C:/.../cikti"
```

`<skills>` bu skill'lerin durduğu klasördür. Windows'ta `python` yoksa `py -3` yaz. `blender_sira.py` Blender'ı önce `BLENDER_EXE` değişkeninde, sonra PATH'te, sonra olağan klasörlerde arar; Windows'ta işi sıraya koyar (aynı anda en çok 3, ağır iş 1), macOS ve Linux'ta doğrudan çalıştırır.

- `scripts/ornek.py`: doku, ağaç, çam, çalı, çimen, papatya, kontrol görseli, FBX. **Tek bitki için bunu kopyala.**
- `scripts/ornek_sahne.py [sonbahar]`: iki ağaç, öbekli çiçek, çalı, çimen, patika, CSV. **Saçma ve sahne için bunu kopyala.**
- `scripts/ornek_sogut.py`: altında çimen ve çiçekle salkım söğüt, kontrol görseli, rüzgâr ölçümü, CSV, FBX, `.blend`. **Sarkan taç için bunu kopyala.** `scripts/sarkan.py`: sarkan teller (`references/tr/yaprak.md`).
- `scripts/bitki.py`: üreticiler, malzeme, FBX, rüzgâr sınaması. `iskelet.py`: ağaç türleri. `doku.py`: atlas ve kabuk. `sahne.py`: ışık, kamera, tablo. `dagit.py`: saçma ve CSV.
- `scripts/unity/`: gölgelendirici, içe aktarma ayarı ve boş projede sınama betiği (`BitkiDene.cs`), CSV yerleştirici (`BitkiSac.cs`, **Unity'de denenmedi**).
- Ayrıntı: gövde `references/tr/govde.md`, yaprak ve küçük bitki `references/tr/yaprak.md`, LOD, rüzgâr, FBX `references/tr/oyun.md`.

| İstenen | Çağrı |
|---|---|
| Geniş yapraklı ağaç | `agac_kur('kahraman', boy=6, tohum=5)` |
| Salkım söğüt (sarkan taç) | `Y = sarkan.atlas(D)`, `sarkan.salkim_kur(boy=7, tohum=3)` |
| Yaşlı, eğri ağaç | `agac_kur('kuru', 5, 6, kume=dict(r=(.13,.18), en_az=.62, yassi=.5, topla=0, kaldir=.1), sik=2.4)` |
| Çam | `cam_kur(8, tohum=1)`; dar ya da geniş: `en=.24–.31` |
| Çalı | `cali(.8, tohum=5, meyve=18)` |
| Çimen, kuru ot | `cimen(tohum=1)`, `cimen(.60, 44, .2, 3, 'cimen_kuru', .018, .7)` |
| Geniş yaprak, eğrelti | `genis_yaprak(.5)`, `egrelti(.75)` |
| Çiçek | `cicek('papatya' / 'lale' / 'sari' / 'basak', boy, sap, tohum)` |
| Sonbahar | `doku.atlas(D, **doku.SONBAHAR)`; kendi rengin: `atlas(D, yaprak=(dip, uç), ic=..., renk={'cimen': ...}, cam=...)` |

`boy` bitmiş ağacın metre boyudur. Hepsi `[LOD0, LOD1, LOD2]` döndürür. Çimen, geniş yaprak, eğrelti ve çiçekte `nesne(..., ince=True)` ver.

## Sıra

| Aşama | Yapılacak | Geçiş ölçütü |
|---|---|---|
| 1. Doku | `doku.atlas`, `doku.kabuk` | "UYARI" yok: yaprak kart kenarında kesilmiyor |
| 2. İskelet | `tohumlar(M, 'tohum.png', 'kahraman', 6)`: altı tohum, üstte gövde, altta taç. Üçer üçer böl, süre yetmez | Dört yandan da dolu; dallar yelpaze gibi tek düzlemde değil |
| 3. Taç | Kümeleri kur, önce uzaktan bak | 3–6 kütle okunuyor, biri büyük; aralarında gökyüzü var |
| 4. Işık | Üç yönden render | Aydınlık ve gölge tek parça; koyu yama ve iç top yok |
| 5. Yakın plan | Gövde dibi ve taç altı | Kök toprağa giriyor; dal kümeye giriyor; kabuk uzamamış |
| 6. LOD | Üç kademe yan yana, aynı kamera | Siluet ve renk aynı; bütçe `references/tr/oyun.md` |
| 7. Rüzgâr | `ruzgar` ile dört an | Dip kayması 0; kart kopmuyor |
| 8. FBX | `fbx`, `fbx_denetle` | "SORUN YOK" |
| 9. Sahne | `maske_yaz`, `koleksiyon`, `sac`, `noktalari_yaz`; zemin bölünmüş olmalı. Unity'de denenmiş CSV okuyucu yok (`references/tr/oyun.md`) | Türler öbek öbek; patika ve açıklık boş |

Her aşamada görseli **aç ve bak**. Sayılar doğruyken taç yine çirkin olabilir. Ağaçta en az üç tur say.

## Kurallar

1. **Tohum seç, düzeltme.** Kötü iskeleti ayarla kurtarmaya uğraşma; altı tohum yan yana bas, birini seç.
2. **Kart dışa kabarır.** Dibi kümeye gömülü, ucu dışarı. Rastgele dönük kart dağınık durur.
3. **Normal kümeden gelir, karttan değil.** En son yazılır.
4. **Gölgeyi iç hacim düşürür, kart düşürmez.** Kart gölgesi taç üstünde benek yapar. Bu, Blender önizlemesinde de Unity gölgelendiricisinde de böyle (`_KartGolge` 0). Sarkan taç istisnadır: iç hacmi azdır, Blender'da `sarkan.golge_kopya` ekle (belirti tablosuna bak).
5. **Arka yüzde normali geri çevir.** Blender özel normali arka yüzde ters çevirir.
6. **Shader'da Normal girişine sayı yazma, düğüm bağla.** Boş Normal girişine yazılan değer sessizce yok sayılır.
7. **Tek atlas.** Çimen, sap ve çiçek de atlasın renk köşesini kullanır; ağaç iki malzeme, küçük bitki tek.
8. **Ağaçta kart fazı 0, çimende 0,8.** Ağaçta kart fazı kartı daldan koparır.
9. **Aynı ağacı tekrar etme.** Tür başına en az iki tohum; dönüş ve boy (±%15) farkı ver.
10. **Tür öbeklenir.** Çiçeği eşit saçma; 5–12'lik öbek, arası boş.

## Belirti → düzeltme

| Belirti | Neden | Düzeltme |
|---|---|---|
| Taç tek yeşil top | Küme az ya da eşit boyda | `en_az` düşür, `r` aralığını aç; kümeler arası karartmaya bak |
| Dağınık kart yığını | Kart normali ya da rastgele dönüş | Küme normali; `rulo` ≤ 42 |
| Taçta düz koyu yama | İç hacim düz renk | `doku.ic_uv` ile koyu yaprak şeridi; sonra `sik` artır |
| Yaprağın yarısı hep karanlık | Arka yüzde normal ters | Kural 5 ve 6 |
| Çiçek mavi-gri | Kendi gölgesine düşüyor | `ince=True` |
| Kökler görünmüyor | Dip açılması kökü yutuyor | `taban` .85, `kokR` 4 |
| Kökler boynuz ya da basamak gibi | Kök yatay başlıyor, yumuşatma az | Gövdeden yukarıda başlat, dibe ek yumuşatma (`references/tr/govde.md`) |
| Uzak sürümde taç şişiyor, iç top görünüyor | Kart silindi, iç hacim kaldı | `LOD_KART` son kademe `.32, 1.55` |
| FBX'te tek tük kara köşe | Normal sıfıra düşmüş | `custom_normal` özniteliğine doğrudan yaz (`Ag.nesne` böyle yapar) |
| Blender'a geri alınan FBX'te renk farklı | İçe aktarıcı rengi sRGB sayıyor | `fbx_denetle` dosyayı okur; elle alırken `colors_type='LINEAR'` |
| Kabuk gövdede bulanık yama | UV yakındaki daldan alındı | `en_yakin(..., oncelik)` ile gövdeye öncelik |
| Çamda katlar arası çıplak gövde | Kat aralığı geniş, kart yatık | `ara` düşür, `sarkma` artır |
| Çam karanlık | İç koni kartın önünde | Koniyi küçült ve alçalt |
| Çimen zeminden kopuk | Dip rengi zeminden farklı | Zemin rengini çimen dibine eşle |
| Yaprak kenarında kara çizgi | Boş atlas alanı siyah | `doku.tasir` |
| Sarı, turuncu yaprak gölgede zeytin yeşili | Gölge rengi mavi | `bitki.GOLGE = (.54, .50, .60)`, Unity'de malzemenin `_Golge` rengi |
| Yerdeki ağaç gölgesi düz daire | İç hacim tam küre | `ic_hacim(puruz=)` aralığını aç |
| Saçılan çimen, çiçek gölge düşürmüyor | `ince=True` gölgeyi kapatır | `dagit.sac` gölge kopyasını kendi kurar; elle saçarken `_golge` |
| Sarkan taç yere yalnız birkaç gölge lekesi düşürüyor | Kartlar gölge düşürmez, yalnız iç hacim düşürür | Blender önizlemesi: `sarkan.golge_kopya(o, Y)` (kamerada görünmeyen alfalı kopya). Unity: o atlas malzemesinde `_KartGolge` 1 (denenmedi) |
| `fbx` "sahnede zaten var" diyor | Aynı adlı nesne duruyor | Onu sil; ad `.001` alırsa Unity LODGroup kurmaz |
| Rüzgârda kart uçuyor | Kart fazı ana salınımda | Ağaçta `_KartFaz` 0 |

## Sınırlar

- Yakın planda kahraman ağaç değil: gövde 1000–1500 üçgen, ayrıntı dokudan. Yüzüne kamera giren tek ağaç için blendwright:sculpt + blendwright:retopology (birleşimi denenmedi).
- Salkım söğüt: teller fazla düzenli (3–6 kütle değil, başak gibi duran tek perde okunuyor); LOD1/2'de tel tepeleri küt ve tırtıklı; LOD0 ağaç bütçesinin iki katından fazla; yalnız `boy=7` çalıştırıldı; rüzgâr yalnız `ruzgar` ile ölçüldü, **Unity'de denenmedi**. Başka sarkan türler (sarmaşık, mor salkım) denenmedi.
- Yaprak dokusu kodla çizildi; elle boyanmış gibi değil, düzenli ve tekrar eder.
- Atlas doluluğu 0,33–0,42: üst üste çizim pahalı. Telefon hedefinde kartı kırp.
- Geniş yapraklı ağaç üçgen bütçesini biraz aşıyor (3133; hedef 2500). Çamın uzak sürümü biraz dar ve koyu.
- Tepe kümesi bazı tohumlarda top gibi okunur; başka tohum seç. Çalının ve ağacın son kademesinde yapraklar gözle görülür biçimde irileşir. Kökler yakından ayrı koni gibi okunur.
- Impostor, kış ve bahar rengi, kırılma, sarmaşık, palmiye, `narin` / `bogumlu` / `tombul` türleri denenmedi.
- Işık ve renk Unity'de gözle Blender'a yakın; sayıyla ölçülmedi. Çamda eteğin altından koyu iç koni görünür, uzak sürümde katlar arası açılır.
- Meyveli çalıda taç gölgesinin dışında kalan meyveler yere ayrı ayrı küçük gölge düşürür; yakın planda göze batarsa meyveyi azalt.
