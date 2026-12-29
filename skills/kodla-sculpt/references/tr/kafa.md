# Kafa ve bütün yüz

| İstenen | Kullan | Örnek |
|---|---|---|
| **Erkek yüzü** (genel, yetişkin) | `erkek_yuz()`, `scripts/erkek_yuz.py` | `ornek_erkek_yuz.py` |
| Kadın, köşeli, yuvarlak, uzun, yaşlı; karışık tip; etüt kafası | `yuz_kur(tip)`, `scripts/kafa_yuz.py` | `ornek_kafa.py` |
| Mimik (gülümseme, göz kırpma...) istenecek yüz | `erkek_yuz()`, sonra `mimik.md` | |

`erkek_yuz` daha yenidir: kaş kemeri, elmacık ve göz kapağı gerçek kafa ölçüsüne göre kuruldu. İki yolun ayarları ayrıdır, birbirine verilmez.

## Erkek yüzü (`erkek_yuz`)

```python
from erkek_yuz import *
temiz()
o, N, c = erkek_yuz()                  # o: kafa nesnesi, N: kafa + göz nesneleri, c: göz merkezi
o, N, c = erkek_yuz(govde=dict(sakal=.2, burun=dict(kemer=.022), parca=dict(elmacik=.045), boya=dict(kas=(.10,.06,.035))),
                    goz=dict(iris=(.06,.16,.22)), asim=1)
```

`govde` ve `goz` yalnız yazdığın ayarı değiştirir. Aşama aşama yazmaya gerek yok, tek çağrı yüzü bitirir; griden sen bak. Ayar değişince baştan çalıştır; `goz_tak` kafanın ağını yeniler, eski `Heykel`'i sonra kullanma.

| `govde` ayarı | Ne yapar | Varsayılan |
|---|---|---|
| `gx`, `gz`, `korn` | gözün yanda ve düşeydeki yeri; korneanın kaş önünden gerisi | .28, .045, .094 |
| `kok`, `uc`, `kemer` | burun kökü ve ucunun öne çıkışı, kemer | .838, 1.025, .012 |
| `kanat_en`, `burun_alt`, `dz`, `uc_yuk` | burun kanadının eni, altı; burnun ve ucunun yüksekliği | .136, .049, .056, .008 |
| `az`, `ust_dol` | ağız yüksekliği, üst dudak dolgunluğu | −.558, .042 |
| `boyun`, `sakal` | boyun kalınlığı; gri sakal gölgesi (0 yok) | 1.06, .5 |
| `burun`, `kulak`, `agiz` | o modülün ayarları (`burun.md`, `kulak.md`, `agiz.md`) | |
| `parca` | kafatası parçalarının miktarı, + dışarı: `kas_ic`, `kas_dis`, `sakak`, `elmacik`, `yanak_cukuru`, `cigneme`, `cene_ucu`, `cene_yani`, `cene_dar`... (`PARCA` tablosu) | tablodaki |
| `boya` | `ten`, `kas` (kaş rengi), `kas_en` | |

`goz`: `iris` rengi; `ust`, `alt` kapak açıklığı (.80, .96; küçük = kısık); öteki adlar kapak biçimidir (`GOZ` tablosu), dokunma. `asim=0` yüzü tam simetrik yapar.

Denenmiş renkler (doğrusal RGB; ekranda yazdığından açık ve canlı çıkar, koyu başla): kaş kumral `(.23,.105,.045)`, kahve `(.10,.06,.035)`; göz yeşil `(.055,.115,.045)`, mavi `(.06,.16,.22)`. Sakal gölgesi neredeyse yok: `sakal=.06`. Kaş burada boyadır; yakın plan ya da kabarık kaş istenirse `sac.md`'deki `kas_kur`.

Varsayılan değerler denemede onaylanan yüzdür. Denenen değişiklik: `sakal`, `burun` kemeri, `elmacik`, kaş ve göz rengi. Başkasını değiştirirsen griden bak.

**Neden böyle kuruluyor**
- **Kafa tek yüzeydir.** Ön, yan ve arka üç eğri ile adlı parçalar tek uzaklık tablosu verir. Ön ve yan yüzeyi kesiştirerek kurulan kafa kutuya benziyordu.
- **Burun ve ağız alttaki yüzün üstüne kabartı olarak eklenir**, kendi derinliğini dayatmaz. Yoksa ağız çevresi çanak gibi çöker, burun altında raf kalır.
- **Göz kapağı ayrı bir halkadır**: küreyi sarar, kalın kenarı vardır, dış kenarı açılan tene dikilir. Yüzeye oyulan kapakta kenar ince ve tırtıklı kalıyordu.
- **Kaş kenarı son adımda geri oturtulur**; parça eklerken yapılan yumuşatma onu siler.

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Göz dış köşesinde koyu boşluk | Küre fazla geride | `korn` küçült |
| Burun yapıştırılmış gibi | Kanat oluğu dar ve derin | `burun=dict(oluk=.040, kanat_kal=.029)`; sığ ve geniş kalsın |
| Dudak üstünde gri bant | Sakal gölgesi fazla | `sakal` .5 ya da altı |

## Öteki tipler (`yuz_kur`)

`scripts/kafa_yuz.py` ile çalışır; tam örnek `scripts/ornek_kafa.py` (kopyala, `TIP` ve `EK` satırlarını değiştir). Burun, kulak, ağız ve göz ayrı ayrı dizilmez, `yuz_kur` hepsini doğru sırada kurar. Buradan aşağısı (tipler, `kafa` ve `sekil` ayarları, belirtiler) yalnız `yuz_kur` içindir; **Oran** ve **Denetim** ikisi için de geçerlidir.

```python
from kafa_yuz import *                 # burun, kulak, agiz, goz_cevresi, heykel ve sahne'yi de getirir
temiz()
h, N = yuz_kur("kadin")                # h: Heykel, N: kafa + göz nesneleri
h, N = yuz_kur("koseli", burun=("kemerli", dict(kemer=.020)), agiz="ince", goz=dict(acik=.9),
               kafa=dict(yanak=.9), sekil=dict(cene=1.05), iris=(.06,.16,.22), kas=(.10,.06,.035))
```

`burun`, `kulak`, `agiz`, `goz` üç biçimde verilir: `"tip"`, `("tip", {ayar})` ya da yalnız `{ayar}` (tipin kendi parçasına eklenir). `kafa` ve `sekil` de tipin değerlerine eklenir: yalnız yazdığın ayar değişir, ötekiler tipten gelir. Parça ayarları kendi dosyasındadır: `burun.md`, `kulak.md`, `agiz.md`, `goz.md`. Son serbest ayarlar `ten_boya`'ya gider (`ten`, `kas`, `kas_en`, `kirpik`). `yuz_kur` kafayı kendisi kurar; önüne `kafa()` ya da `kafa_yalin()` koyma. Ayar değişince baştan çalıştır. SKILL.md'deki aşama aşama yazma ve aşama tablosu burada istenmez; `yuz_kur` tek çağrıdır.

`kas` iki yerde ayrı şeydir: `kafa=dict(kas=1.3)` kaş **kemiği**, `yuz_kur(..., kas=(r,g,b))` kaş **rengi**.

### Tipler

| Tip | Nasıl biri | Parçalar |
|---|---|---|
| `erkek` | eski genel erkek; yeni işte `erkek_yuz` kullan | hepsi sade |
| `koseli` | güçlü çene, belirgin kaş | burun kemerli, ağız ince, göz kızgın |
| `kadin` | dar çene, dolgun yanak, iri göz | burun ince, kulak küçük, ağız dolgun, göz geniş |
| `yuvarlak` | kilolu, gıdılı, ince çene hattı yok | burun yuvarlak |
| `uzun` | dar ve uzun yüz | burun kartal, ağız geniş, göz örtülü |
| `yasli` | sarkan yanak, kırışık, gri kaş | dördü de yaşlı |

Yeni insan için en yakın tipten başla. **Önce kafa ve şekil, sonra parça:** aynı kafaya başka burun takmak kardeş yüzler verir.

**Tiplerin kendi değerleri** (yazmayan her şey varsayılandır; kaynak `TIPLER_KAFA`):

| Tip | `kafa` | `sekil` |
|---|---|---|
| `koseli` | boyun 1.06, scm 1.05, trapez 1.12, cene_kose 1.25, kas 1.35, elmacik 1.1, duzlem .6 | cene 1.07, cene_ucu 1.16, cene_ileri .02, alt 1.05, kas_ileri .012 |
| `kadin` | arka .85, boyun .90, scm .34, trapez .80, girtlak .5, cene_kose .6, kas .25, elmacik .8, yanak 1.25, sakak .6, duzlem .12 | cene .90, cene_ucu .82, alt .93, goz 1.10, burun .82, agiz .95, alin_egim −.02 |
| `yuvarlak` | boyun 1.10, scm .25, trapez 1.10, girtlak 0, cene_kose .75, yanak 1.45, gidi 1, elmacik .75, sakak .4, kas .6, duzlem .08 | en 1.05, elma 1.06, cene 1.05, alt .94, goz .95 |
| `uzun` | boyun .92, cene_kose .8, yanak .85, elmacik 1.05, duzlem .45 | en .94, alin 1.03, orta 1.05, alt 1.10, cene .95, cene_ucu .95 |
| `yasli` | boyun .92, scm 1.15, trapez .9, girtlak 1.15, yanak .45, elmacik 1.2, sakak 1.7, sarkik 1, yas 1, duzlem .4 | alt .95, cene 1.02 |

**Tip karıştırma.** Gövdeyi en yakın tipten al, öteki tipin yalnız parçalarını ve birkaç `kafa` ayarını ekle. Denenmiş örnek, kilolu ve yaşlı erkek:

```python
h, N = yuz_kur("yuvarlak",
    kafa=dict(yas=.7, bant=.25, cukur=0, gidi=.7, cene_kose=.6, sakak=.8, duzlem=.12),
    burun=("yasli", dict(kemer=.020)), kulak="yasli", agiz=("yasli", dict(gulus_iz=.45, kukla=.003)), goz="yasli",
    sekil=dict(en=1.03, elma=1.04, cene=.94, cene_ucu=.84, alt=.94), iris=(.06,.16,.22), kas=(.20,.155,.12))
```

İki tipin `kafa` değerlerini olduğu gibi üst üste koyma: `sarkik` ile `yanak`, `bant` ile `gidi` çakışır (Belirti tablosu). `yas` açıkken `gidi` .35'e inince çene altında kat kat kıvrım çıktı, .7'de kayboldu.

## `kafa` ayarları (form; baştan kurulurken)

Aralık altı tipte denenen değerlerdir; dışına çıkarsan griden bak.

| Ayar | Ne yapar | Varsayılan | Aralık |
|---|---|---|---|
| `arka` | kafatasının arkaya uzunluğu | .865 | .85–.865 |
| `boyun` | boyun kalınlığı | 1 | .90–1.10 |
| `scm`, `trapez`, `girtlak` | boyun yan kası, omuz kası, âdemelması | 1 | .25–1.15, .8–1.12, 0–1.15 |
| `cene_kose` | çene köşesi (çiğneme kası) | 1 | .6–1.25 |
| `elmacik`, `kas`, `sakak` | elmacık, kaş kemiği, şakak çukuru | 1 | .75–1.2, .25–1.35, .4–1.7 |
| `yanak` | elmacık altı dolgunluğu | .6 | .45–1.45 |
| `gidi`, `sarkik` | gıdı; çene hattından sarkan yanak | 0 | gıdı 0, .7, 1; sarkık 0 ya da 1 |
| `yas` | alın çizgisi, kaş arası, göz kenarı, boyun bandı; oranlıdır | 0 | 0, .7, 1 |
| `bant` | `yas` açıkken boyun bantlarının oranı; gıdılı boyunda düşür | 1 | .25–1 |
| `cukur` | yanaktaki sabit çukur; dolgun yanakta 0 | 1 | 0 ya da 1 |
| `duzlem` | yüzü düz yüzeylere doğru çekme | .35 | .08 (yumuşak)–.6 (sert) |

## `sekil` ayarları (en sonda; deri ve gözler birlikte bükülür)

| Ayar | Ne yapar | Varsayılan | Aralık |
|---|---|---|---|
| `alin`, `orta`, `alt` | yüzün üç parçasının boyu | 1 | 1–1.03, 1–1.05, .93–1.10 |
| `en`, `elma` | yüz eni; elmacık hizası eni | 1 | .94–1.05, 1–1.06 |
| `cene`, `cene_ucu`, `cene_ileri` | çene eni, ucunun eni, öne çıkışı | 1, 1, 0 | .90–1.07, .82–1.16, 0–.02 |
| `kas_ileri`, `alin_egim` | kaş öne, alın geriye (+) | 0 | 0–.012, −.02–0 |
| `goz`, `burun`, `agiz` | parçayı yerinde büyütme | 1 | .95–1.10, .82–1, .95–1 |
| `goz_ara`, `goz_z` | gözleri ayırma, yükseltme | 0 | denenmedi |

`en`, `elma` ve `cene` aynı yerde üst üste biner. Çene hizasında `en` + `cene` fazlası toplam .10'u geçerse yüz kutulaşır.

## Oran (çene −1, tepe +1)

- Göz tam ortada (z=0), kaş +.14, burun altı −.43, ağız −.62. Saç çizgisi, kaş, burun altı ve çene arası üç eşit parça.
- En/boy yaklaşık .67. En geniş yer kafatasının üst arkasıdır, yüz değil.
- Kulak yandan kafanın ortasının gerisinde, kaş ile burun altı arasında.
- Boyun öne eğiktir ve kafatasının altına geniş yayılarak girer. Düz silindir boru gibi durur.
- Yan düzlem: şakaktan çeneye inen hat yüzün önünü yandan ayırır. Bu hat okunmuyorsa kafa yumurta gibi görünür.

## Neden böyle kuruluyor

- **Kütleler hacim olarak karışır** (kafatası, yüz, boyun, kaslar), sonra tek ağ olur. Fırçayla eklenen kütle eklem yeri bırakır.
- **Düzlem, kafesle verilir:** adı belli ~45 yüz noktası düz üçgenlere bağlanır, deri ona doğru çekilir. Kafatasında etkisi azaltılır, yoksa saçsız kafada köşe kalır.
- **Ağız modülü yüzeyi sabit derinliğe getirir.** Yanak dolgunluğu değişince sınırında kanca gibi kıvrım kalır; `agiza_hazirla` ağızdan önce, `yanak_erit` sonra bunu siler. Gülen ağızda yanak kıvrımı da silinirse `erit=.4` gibi düşür (denenmedi).
- **Bükme gözlere de uygulanır.** Yalnız deri bükülürse göz akı deriden taşar, iç köşede pembe şerit çıkar.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Ağzın yanında kanca çizgi | Yanak ile ağız derinliği farklı | `yuz_kur` kullan; elle diziyorsan `agiza_hazirla` ve `yanak_erit` |
| İç göz köşesinde pembe şerit | Göz nesneleri bükülmemiş | `yuz_sekli`'ne `[h.o]` değil `N` ver |
| Çene altı yumru yumru | Gıdı ile çene hattı ayrı kütle | `gidi` kullan, elle top ekleme |
| Kafatasında köşe izi | `duzlem` saçlı bölgede tam güçte | `duzlemle(..., sac=.35)` |
| Yüzler kardeş gibi | Yalnız parça değişmiş | `kafa` ve `sekil` değiştir |
| Yanakla çene arasında çentik | `sarkik` ile yüksek `yanak` birlikte | Dolgun yüzde `sarkik=0`, yerine `gidi` |
| Çene altında iki çentik | Boyun bandı gıdıya giriyor | `bant=.25` |
| `yanak` arttı, yanak hâlâ çukur | Sabit çukur ve ağzın gülme kıvrımı | `cukur=0`, ağızda `gulus_iz` .45 |
| Çene altında kat kat kıvrım | `yas` açık, `gidi` az | `gidi` .7–1 |
| Yüz kutu gibi, çene kare | `en`, `cene`, `cene_kose` üst üste | `cene` .94, `cene_kose` .6, `cene_ucu` .84 |
| Gri kaş mavi görünüyor | nötr gri, sıcak tenin yanında maviye kaçar | sıcak ve koyu gri: `kas=(.20,.155,.12)` |
| Yaşlı değil, yorgun görünüyor | Yalnız kırışık eklenmiş | `sarkik`, düşük `yanak`, yüksek `sakak`, gri kaş rengi birlikte |

## Etüt kafası (Asaro)

`TIP="etut"`: burunsuz, düz yüzeyli çalışma kafası. Işığın nerede kırıldığını görmek için; bitmiş yüz değildir.

## Denetim

1. Gri 8 açı: siluet, ense, çene altı. Sonra renkli: göz iç köşesi, ağız yanı, burun altı. Burun kemeri değiştiyse `burun.md`'deki yakın yan kareyi de çek.
2. `KIRIK` 0, `denetim` tek parça, açık kenar 0, `sifir_yuz` 0. `PROFIL sifir yuz` satırında bakılacak sayı `kalan`dır; ilki düzeltilmeden önceki sayıdır. `DUDAK ters` 0 olmalı: ağız çizgisinde ters dönmüş yüz yırtık gibi görünür. `agiz_alttan` karesine de bak.
3. `yuz_kur` 1,8–3,1 milyon nokta, 3–7 dakika; `erkek_yuz` 1,2 milyon nokta, 2–3 dakika. Boş bellek 4 GB'ın altındaysa başlama. Windows'ta ortak sıra bunu kendisi bekler: `python "<skill>/scripts/blender_sira.py" --sure 900 --bekle 1500 -- --factory-startup -P <betik> -- ...`.

## Sınır

- Kafatası altı tipte de hemen hemen aynıdır; fark yüzün alt yarısındadır.
- `kadin`da çene köşesi biraz geniş kalır.
- Saç yok; kafa kel çıkar. Kaş boyadır, kıl değildir. `yuz_kur` yüzü simetriktir, `erkek_yuz` hafif asimetriktir. Çocuk yüzü yok. Gerçek kişiye benzetme onaylı değil.
- `erkek_yuz` ölçüleri tek bir kafaya göre ayarlandı: genel erkek için. Öteki beş tipin bu yolla kurulmuş hâli henüz onaylanmadı, skill'de yok; onlar `yuz_kur` ile kurulur.
- `erkek_yuz` göz çevresinde birbirini kesen küçük yüzler bırakır (785); görüntüde iz yok.
