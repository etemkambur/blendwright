# İnsan eli

`scripts/el.py` ile çalışır; tam örnek `scripts/ornek_el.py` (kopyala, `TIP_`, `POZ_`, `EK` ve `SOL` satırlarını değiştir). Parmaklar, avuç, bilek ve kısa bir önkol tek parça çıkar.

```python
from el import *
temiz(); h = el_kur("sade", "rahat")          # Heykel; h.o nesne, h.A ayarlar
el_boya(h, DERI_TIP["sade"])                    # deri + tırnak rengi
sol_el(h)                                       # yalnız sol el istenirse, en son
```

Ölçü **santimetredir**, sağ el: +z parmaklara, +x baş parmak tarafı, +y el sırtı, −y avuç; (0,0,0) bilek çizgisinin ortası. Sade elin boyu (bilek çizgisi → orta parmak ucu) yaklaşık 19 cm'dir. Çevirme: kafa birimi için `× KAFA` (1/11,5), `vucut.py` için `× .01` (metre). Eli bileğe kaynatma **henüz yapılmadı**; istenirse bunu baştan söyle.

## Tipler ve pozlar

| Tip | Nasıl biri |
|---|---|
| `sade` | ortalama erkek, başlangıç noktası |
| `ince` | kadın eli: uzun, ince, boğum ve kiriş silik, tırnak uzun |
| `kalin` | iri, geniş avuç, kalın parmak ve bilek |
| `yasli` | eklem şiş, kiriş ve damar belirgin, deri çizgili, lekeli |

| Poz | |
|---|---|
| `rahat` | açık, parmaklar hafif kıvrık. Dört tipte de onaylı |
| `yumruk` | baş parmak işaret ve orta parmağın üstünde. `sade` ile onaylı |
| `isaret` | işaret parmağı düz, ötekiler kapalı. `sade` ile onaylı |

Pozlar diğer tiplerle de çalışır: `ince` + `yumruk` (sol el) ve `yasli` + `isaret` denendi, ikisi de tek parça ve açıksız çıktı. Bu ikisi kullanıcı onayından geçmedi. Görülen kusurlar: ince yumrukta baş parmak avuçtan biraz uzak durur, altında koyu bir oyuk kalır; yaşlı işarette işaret parmağının dibinde küçük bir şişlik görünür. Yeni birleşimde `_yakin` görüntüsüne mutlaka bak.

## Ayarlar

`el_kur(tip, poz, **ek)`: yazmadığın ayar pozdan, sonra tipten, sonra `E0`'dan gelir. Aralık onaylı dört tipte denenen değerlerdir; dışına çıkarsan görsele bak.

| Ayar | Ne yapar | Denenen aralık |
|---|---|---|
| `olcek` | bütün el | .89–1.05 |
| `kalin`, `avuc_en`, `bilek` | parmak kalınlığı, avuç eni, bilek | .85–1.15, .88–1.11, .86–1.13 |
| `boy` | dört parmağın (kök, orta, uç) kemik boyları (cm) | `sade` ve `ince` satırlarına bak |
| `eklem`, `bogum` | parmak eklemi şişliği, yumruk boğumları | .55–1.55, .82–1.12 |
| `yag` | parmak yastığı dolgunluğu | .86–1.02 |
| `tenar`, `hipotenar` | baş parmak dibi ve serçe altındaki avuç yastığı | .90–1.09, .92–1.09 |
| `ulna` | bileğin serçe tarafındaki kemik | .25–1.35 |
| `kiris`, `damar` | el sırtı kirişleri, damarlar | .32–2, 0–1.9 |
| `cizgi`, `bogum_cizgi` | avuç çizgileri, eklem kırışıkları | .85–1.25, .55–1.7 |
| `leke` | yaşlılık lekesi (yalnız boya) | 0–1 |
| `tirnak_boy`, `tirnak_en` | tırnak | .92–1.14, .95–1.03 |
| `yelpaze`, `bukum` | parmakların açılması, (kök, orta, uç) eklem bükümü; derece | `POZ` ve `yasli` satırları |
| `bp_…` | baş parmağın yeri, boyu, yönü, bükümü | `POZ` satırları |
| `asama` | 1 kaba, 2 form, 3 ayrıntı. Form ararken `asama=2, bolme=0` çok daha hızlıdır | 1–3 |

## Nasıl çalışır

Fırçayla yontulmaz; el bir uzaklık alanıdır, `openvdb` ile ağa çevrilir. Her kemik kendi ekseninde kesitli bir parçadır: sırtı düz ve kemikli, altı yastıklı. Parmaklar avuca yumuşak birleşir ama **birbirine birleşmez**, aralarında en az `ara` kadar boşluk kalır; kökteki deri perdesi ayrı parçadır. Kapalı pozda tersi olur: komşu parmaklar düz bir yüzle birbirine dayanır. Kiriş, damar, çizgi ve tırnak da alanın içindedir, sonradan çizilmez.

Yeni poz ararken: önce kök/orta/uç bükümünü ver, `asama=2, bolme=0` ile sekiz yönden bak, sonra baş parmağı yerleştir. Baş parmak öteki parmaklara **değmeli**; arada kalan boşluk el arkasından delik gibi görünür.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Parmaklar eriyip birleşmiş | parmaklar yumuşak birleştirilmiş | parmaklar arasında yumuşak birleşim yok, `ara` boşluğu var |
| Her eklem boğum gibi şiş | birleşme genişliği her yönde aynı | geniş birleşim yalnız iç (avuç) köşede, yanda ve sırtta dar |
| Bükülü eklemde sert kenar | birleşme genişliği en yakın kemiğe göre zıplıyor | genişlik sürekli değişmeli |
| Yüzeyde ince çizik | alan bir yerde atlıyor: arama payı birleşme genişliğinden küçük ya da bükük boruda en yakın nokta yanlış | payı en büyük birleşmeden büyük tut; boruda uzaklık değil (uzaklık − yarıçap) en küçüklenir |
| Parmak ucunu çepeçevre dolanan çizgi | uç kapağı profil daralırken başlıyor | kapak kemiğe paralel başlar |
| Parmakta ince yatay bantlar | profil tablosu doğru parçalı | tablo yumuşak eğriyle okunur (`_tablo`) |
| Yumrukta parmak içinde kare oyuk ya da çukur | kök ile uç kemik arası boş | kapalı parmak ayrı kesitle kurulur (`_kapali_parmak`): avuç yüzleri birbirine değene kadar dolar |
| Baş parmak ile işaret arasında karanlık delik | baş parmak parmaklardan uzakta | baş parmağı yaklaştır, `bp_et` ve `bp_dolgu` ile et ekle |
| Yumrukta avuç çizgisi parmakların üstüne çıkmış | çizgi yeri kapalı parmakla aranmış | çizgi, orta ve uç kemik gizliyken yerleştirilir (`kisa`) |

## Kontrol

`denetim(o)`: `parca` 1, `acik_kenar` 0, `sifir_yuz` 0. `kirik_el(h)`: tırnak kenarındaki sert kenar normaldir. Tırnak dışında açık elde 0'a yakın, kapalı pozda yüz kadar olabilir; hepsi parmakların değdiği kıvrımlarda olmalı, düz yüzeyde olmamalı. Hatalar avuç tarafında ve parmak aralarında saklanır: `ornek_el.py`'nin `_yakin` tablosuna mutlaka bak.

## Sınır

- Onaylı ama kusursuz değil: yumrukta serçenin orta boğumu yandan biraz köşeli, tam yandan yumruğun dış hattı kare; açık elde avuçtan bakınca serçe tırnağının altında küçük çukur var (en çok `yasli`).
- Yalnız üç poz var. Nesne tutma, açık avuç, parmakları birleştirme denenmedi.
- Oyuna girecekse retopoloji ve bake gerekir.
