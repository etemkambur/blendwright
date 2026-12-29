# İnsan vücudu

`scripts/vucut.py` ile çalışır; tam örnek `scripts/ornek_vucut.py` (kopyala, `TIP` ve `EK` satırlarını değiştir). Gövde, kol, bacak ve ayak tek parça çıkar. **Kafa ve el yoktur:** boyun ve bilek düz kesik kalır. Kollar 38° açık durur.

```python
from vucut import *
h = vucut_kur("kadin", 4, ad="vucut", kalca=1.12, bel=.82)     # Heykel; h.o nesne, h.A ayarlar
vucut_boya(h)                                                   # ten + düz şort, yalnız önizleme
```

Ölçü **metredir**: ön −Y, yukarı +Z, taban z=0. `boy` kafa dahil boydur; kesik boyun yaklaşık `.86 × boy` yüksekliğindedir. Kafa birimiyle (`kafa_yuz.py`, çene −1, tepe +1) bağ: `kafadan(p)` = `p × .115 + KAFA0`, 1,80 boyda. Kafayı ve eli gövdeye kaynatma **henüz yapılmadı**; istenirse bunu baştan söyle.

## Önce hızlı önizleme, sonra Blender

Ayar ararken Blender açma. Aşağıdaki komut 15–30 saniyede gri tablo ve oran ölçüsü verir (`numpy`, `scipy`, `numba`, `Pillow` ister):

```bash
python "<skill>/scripts/vucut_onizle.py" kadin out/a.png genel,govde 2 kalca=1.12 bel=.82
```

Takımlar: `genel`, `govde`, `omuz`, `kol`, `bacak`, `diz`, `ayak`, `kasik`. Form bitince `ornek_vucut.py` ile bir kez üret (`M=4`, 2–5 dk). Önizleme ile son iş aynı alandan çıkar; yalnız incelik farklıdır.

## Tipler

| Tip | Nasıl biri |
|---|---|
| `sade` | ortalama erkek, başlangıç noktası |
| `kasli` | belirgin kas ve karın |
| `ince` | zayıf erkek; köprücük ve göğüs kemiği okunur |
| `kilolu` | göbek, yan yağ, kalın uzuv, kas çizgisi yok |
| `kadin` | dar omuz ve bel, geniş kalça, 1,68 boy |
| `yasli` | sırt öne eğik, omuz düşük, ince uzuv, sarkan göğüs ve göbek, 1,72 boy |

En yakın tipten başla, birkaç ayar değiştir. Yazmadığın ayar tipten gelir (`TIPLER_VUCUT`), orada da yoksa 1 ya da 0'dır (`B0`).

## Ayarlar

Aralık altı tipte denenen değerlerdir; dışına çıkarsan önce önizlemede bak.

| Ayar | Ne yapar | Denenen aralık |
|---|---|---|
| `boy` | kafa dahil boy (m); oran değişmez, hepsi ölçeklenir | 1.68–1.80 |
| `omuz` | omuz genişliği | .87–1.09 |
| `gogus`, `gogus_d` | göğüs kafesi eni, derinliği | .86–1.18, .90–1.14 |
| `bel`, `bel_d` | bel eni, derinliği | .86–1.44, .90–1.22 |
| `kalca`, `kalca_d` | kalça eni, derinliği | .92–1.22, .92–1.14 |
| `boyun`, `trapez`, `scm`, `girtlak` | boyun kalınlığı, omuz kası, boyun yan kası, âdemelması | .90–1.10, .80–1.12, .5–1.15, 0–1.15 |
| `kol`, `onkol`, `bilek` | kol, önkol, bilek kalınlığı | .70–1.26, .68–1.20, .82–1.19 |
| `bacak`, `baldir`, `eklem`, `ayak` | uyluk, baldır, diz/dirsek/ayak bileği, ayak boyu | .77–1.24, .80–1.18, .87–1.12, .94–1 |
| `popo` | kalça arkası dolgunluğu | .66–1.15 |
| `kas` | kas kalınlığı | .34–1.65 |
| `oluk` | kaslar arası çizgi derinliği | .12–1.45 |
| `kemik` | köprücük, dirsek, diz, bilek çıkıntısı | .3–1.25 |
| `yag` | deri altı, her yeri eşit kalınlaştırır (m) | 0–.004 |
| `gobek`, `yan_yag` | göbek çıkıntısı, bel yanı (m) | 0–.085, 0–.012 |
| `meme` | .6 üstü kadın göğsü, altı erkekte yağ ya da sarkma | 0–.9 |
| `sark` | göbek ve göğsün aşağı kayması (m) | 0–.022 |
| `kambur`, `omuz_dus` | sırtın öne eğilmesi, omzun düşmesi (m) | 0–.085, 0–.022 |
| `gogus_yay` | göğüs kası tek yaygın levha olur. 0 iken ayrı lifler; `kas` .7'nin altındaysa liflerin yerine bunu kullan | 0–1.05 |
| `omuz_in` | omuz kasının ucu kolda yumuşak biter | 0–1 |
| `kemik_yuz` | zayıf gövdede köprücük çukurları ve göğüs kemiği oluğu. Yalnız `gogus_yay` ile denendi | 0–1 |
| `yum` | son yumuşatma; büyüdükçe ayrıntı erir. Tam sayı | 3–12 |
| `kol_aci`, `onkol_aci` | kolun ve önkolun açıklığı (derece). Yalnız varsayılan (38, 30) denendi | – |

## Nasıl çalışır

Fırçayla yontulmaz. Vücut bir uzaklık alanıdır (`alan.py`): her uzuv dört hatlı bir kesit borusu (`Boru`), kas ya ayrı hacim (`Yumru`, `serit`) ya da yüzey kabartmasıdır (`Alan.kabart`, eksi değer oluk). Yalnız x≥0 yarısı hesaplanır, simetri tamdır. Yeni kas eklerken yeri elle yazma: `I.on(x,z)`, `I.arka(x,z)`, `I.kol.yuzey(t,açı)` yüzey noktası verir, tip değişse de yerinde kalır.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Göğüste top top yastık ya da şerit izi | az kaslı tipte lifler ayrı duruyor | `gogus_yay=1`; yükseklik ekleyerek değil, ön yüzün hedef kesiti kurularak yapılır |
| Zayıf gövdede göğüs düz tahta gibi | köprücük ve göğüs kemiği okunmuyor | `kemik_yuz=1`, `yum` 5 |
| Göğüs kemiği yara izi gibi | oluk dar ve derin | geniş ve sığ tut (yarıçap .03, derinlik .0035 m); kararı `vucut_onizle.py` ile değil Blender görseliyle ver, ön izleme ışığı sertliği saklar |
| Oyuğun altında parlak, yatay bir yastık | oyuk dar ve kenarı dik | aynı yere geniş, sığ ikinci oyuk ekle; alt kenar geniş sönsün |
| Koltuk altında çift koyu kıvrım | ön omuz kasının alt kenarı kolda ayrı çizgi bırakıyor | çizginin üstüne `kabart` ile yumuşak dolgu (`omuz()` içinde hazır); birleşme genişliğini artırmak çizgiyi taşır, silmez |
| Koltuk arkası yırtık gibi | omuz ile gövde dar birleşiyor | birleşme genişliğini arkada artır |
| Kasık ortasında kırık ya da düğüm | iki bacak aynada sert buluşuyor | bacak kendi aynasıyla da yumuşak birleşir (`vucut_F`) |
| Kesik boyun kenarı dalgalı | kesim yumuşatmadan önce | kesimi en sona al |
| Küçük kas ayrıntısı görünmüyor | `yum` eritiyor | önce yüksekliği değil `yum`'u düşür |
| Dirsek önünde basamak | kol ekseni köşeli | eksen yayla döner (`Iskelet`); açıyı değiştirdiysen buraya bak |

## Kontrol

`denetim(o)`: `parca` 1, `acik_kenar` 0, `sifir_yuz` 0. `kirik(o)`: en çok birkaç sert kenar, hepsi ayak parmaklarının arasında (z < .02); başka yerde 0. Oranı `vucut_onizle.py`'nin `OLCU` satırlarından oku. Hatalar genel görünümde saklanır: göğüs, koltuk altı (önden, alttan, arkadan), kasık, diz ve ayağa ayrı bak; `ornek_vucut.py` bunları `_yakin` tablosunda verir.

## Sınır

- Vücut yalnız bu ayakta duruş için kuruldu; başka poz denenmedi.
- Oyuna girecekse retopoloji ve bake gerekir. Kıyafet ve stilize vücut dersleri henüz işlenmedi.
