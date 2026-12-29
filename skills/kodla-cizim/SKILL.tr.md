# Kodla çizim

> Bu dosya [SKILL.md](SKILL.md) ile aynı içeriktir; konuşma Türkçeyse yalnız bunu ve `references/tr/` klasörünü oku. Kullanıcı hangi dilde yazıyorsa o dilde cevap ver.

Python ile 2B resim. Kural: **şekli noktayla uydurma; formu 3B kur, tek kamerayla izdüşür, çizgiyi ve ışığı ondan çıkar.** Perspektif, gölge ve görünüşlerin tutması böyle kendiliğinden gelir. Son hakem kullanıcıdır.

## Başlangıç

İş klasörüne kendi betiğini yaz; skill klasörüne çıktı yazma. Gereken: Python ve numpy, scipy, Pillow, numba, matplotlib paketleri (`pip install numpy scipy pillow numba matplotlib`). Windows'ta `python` yoksa `py -3` yaz. Kod 4 iş parçacığı kullanır. Blender yalnız turnaround'u referans olarak yerleştirirken gerekir (`blender_ref.py`); o adımda `blender_sira.py` Blender'ı önce `BLENDER_EXE` değişkeninde, sonra PATH'te, sonra olağan klasörlerde arar.

```python
import sys; sys.dont_write_bytecode=True
sys.path.insert(0, r"<skills>/kodla-cizim/scripts")
from malzeme import *      # cizim ve form da gelir
```

`<skills>` bu skill'lerin durduğu klasördür.

| İş | Kopyalanacak örnek | Önce oku |
|---|---|---|
| İlk deneme, basit prop | `ornek_ilk.py` | |
| Yalnız çizgi, tek ton gölge | `ornek_cizgi.py` (top arabası) | `references/tr/form-cizgi.md` |
| Malzemeli prop, silah | `ornek_balta.py` | `references/tr/isik-malzeme.md` |
| Prop sayfası: 3/4 + ön + yan; cam, iç ışık | `ornek_fener.py` | `references/tr/isik-malzeme.md` |
| Ayakta figür, poz | `ornek_figur.py` | `references/tr/figur-bas.md` |
| Baş, yüz | `ornek_bas.py` | `references/tr/figur-bas.md` |
| Turnaround, 3D referans | `ornek_turnaround.py`, `blender_ref.py` | `references/tr/turnaround.md` |
| Çevre taslağı | `ornek_cevre.py` | `references/tr/cevre-kompozisyon.md` |
| Renkli karakter konsepti | `ornek_konsept.py` + `karakter.py` | figür ve ışık dosyaları |
| Stilize karakter (büyük baş, iri el, kısa bacak) | `ornek_stilize.py` | `references/tr/figur-bas.md` |
| Yeni kıyafet, kendi vücut ölçün (tıknaz, iri) | `ornek_demirci.py` | `references/tr/figur-bas.md` |
| Döşenen taş, ahşap doku | `doku.py` | `references/tr/isik-malzeme.md` |

**Argümanlar:** `ornek_ilk`, `ornek_balta`, `ornek_cevre`, `ornek_fener`: `[çıktı] [ss]`. `ornek_cizgi`: `[çıktı]`. `ornek_figur`, `ornek_bas`, `ornek_konsept`, `ornek_stilize`, `ornek_turnaround`, `ornek_demirci`: `[çıktı] [voksel] [ss]`. Turnaround'a ek olarak `[kare klasörü] [stilize]`; yalnız kare istersen çıktı `-`. `doku.py`: `<klasör> [boy]`. Çıktı .png dosyası ya da klasör olabilir; klasörse dosya içine yazılır. Eksik sayı deneme ayarıdır.

Modüller: `cizim.py` (tuval, vuruş, fırça izi, denetim), `form.py` (kamera, formlar, hatlar, gölge), `malzeme.py`, `beden.py` (iskelet, gövde, el, ayak), `kafa.py`, `karakter.py` (giyimli örnek karakter), `su_sis.py` (su, yansıma, sis). Kullanım dosya başlarında ve işlev açıklamalarında.

## Sıra

| Aşama | Yapılacak | Geçiş ölçütü |
|---|---|---|
| 1 Niyet | Ne, nereden bakılıyor, ışık nerede, göz nereye gidecek: birer cümle | Dördü de yazılı |
| 2 Kaba form | Büyük parçalar, kamera; figürde iskelet ve poz | Düz siyah silüet tanınıyor |
| 3 İkincil form | Kemer, kıvrım, pah, sargı | Gri halde parçalar ayrılıyor |
| 4 Çizgi | `hatlar` → `agirlik` | Dış çizgi kalın, iç ince; uçlar taşmıyor |
| 5 Değer | `golge`, `ao`, ışık ve gölge ayrı aile | Küçük gri halde konu okunuyor |
| 6 Renk, malzeme | `boya_sahne`, `kenar_isigi`, `ressam` | Malzemeler renk olmadan da ayrılıyor |
| 7 Son hal | Küçük voksel, `ss=2`, `denetim`, `kucuk` | Yakın kesitte leke, kopuk çizgi yok |

Her aşamada görsel üret, aç (görsel okuyan araçla, ör. Read), kusurları yaz, düzelt. **En az 2-3 tur** bekle: denemede her iş 3-5 tur sürdü. Yüzü, eli ve birleşim yerlerini ayrıca kesip 2 kat büyük bak; kusurların çoğu bütün resimde görünmedi.

Denemeyi küçük yap (`ss=1`, iri voksel, 6-30 sn). Son hal 10-110 sn sürer. Betikleri tek tek çalıştır. **Büyük sayfada bellek:** 2800x1480'i bütün halde `ss=2` çizmek 7,4 GB tuttu. Sayfayı `ss=1` aç, her görünüşü `pencere(...)` içinde `ss=2` çiz, `yapistir` ile yerine koy (`ornek_fener.py`, `ornek_turnaround.py`).

## Akış

```python
B=sahne(P,K,s)                       # derinlik, kimlik, normal
t.boya(B['var']*1., boya_sahne(B,L,TARIF,golge(B,L3),ao(B,.15)))
t.cizgiler(agirlik(hatlar(B,eps=.015,detay=D),4.5,isik=L[:2]),'#221a1e')
```

- Çağrı imzaları, eksen ve işaret tuzakları: `references/tr/api.md`. Kaynakları açmadan önce bunu oku.
- Eksen: x sağ, y yukarı, z ekranın içine. Karakter -z'ye bakar. `P@R` satır vektörü.
- İki ışık yönü var: dünya (`golge`) ve ekran (`boya_sahne`, `agirlik`). Çevirmek için `ekranL(K,L3)`.
- `eps`: gizlilik payı, sahnenin yaklaşık %1'i. Küçükse çizgi kopar, büyükse arkadaki çizgi öne geçer.
- `detay=[(noktalar, normal, ad)]`: yüzeye çizilen damar, dikiş, yüz çizgisi.
- `Hacim`: kaynaşan organik form (beden, kumaş, kürk). Sert parçada `kutu`, `torna`, `levha`, `tup`; düz yüzlü eğik parçada `blok(alt, üst)`, çok kenarlı gövde ve çatıda `cokgen(prof, n)`. Kendi yazdığın ağı `kaynat` ile birleştir, yoksa dış çizgi kopar.
- Aynı `ad`lı iki parça arasında temas çizgisi çıkmaz; ayrı görünecekse adını değiştir.

## Kurallar (denendi, tuttu)

1. **Tek form, çok görünüş.** Turnaround'u ayrı ayrı çizme.
2. **Çizgi üç kademe:** dış 1, siluet .5-.6, iç .25-.35. Işık tarafı incelir, gölge tarafı kalınlaşır.
3. **Işık ve gölge ailesi karışmaz:** gölgedeki en açık yer, ışıktaki en koyudan koyu kalır (`isikT`).
4. **Gölge siyah değil:** soğuk ve doygun bir koyu ton. Zeminde `carp` kipiyle.
5. **Metal çevreyi yansıtır:** koyu ufuk şeridi olmadan metal plastik görünür.
6. **Kenar parlatma kesintili:** yalnız ışığa bakan kenarda, tam beyaz değil.
7. **Figürde önce poz:** S eğrisi, omuz ve kalça ters eğik, ağırlık tek bacakta. Baldır, ön kol ve kalça iki yanda farklı yükseklikte şişer.
8. **Uzak plan:** siyah tabanı yükselt (`mix` ile sis), yalnız maviye boyama.
9. **Ayrıntı seyrek:** yüzeyin yaklaşık %70'i boş; ayrıntı odakta ve sınırda.
10. **Fırça izi yüzde az:** `ressam` yüzü bozar, yüzde kapat.

## Belirti → düzeltme

| Belirti | Düzeltme |
|---|---|
| Figür kukla gibi | `Iskelet(leg, gogus)` roll değerlerini ters ver; `Hacim` kaynaşma payı `k`'yı büyüt |
| Çizgi ucu öndeki nesnenin içinden çıkıyor | `hatlar(hale=2, hale_z=...)`, `eps` küçült |
| Kısa kesik çizgi kırıntısı | `enaz` büyüt (7-10); değen parçaları biraz ayır |
| Gölgede şerit şerit çizgi | `golge(..., kapsam=P)`: zemini gölge haritasına katma; `pay` büyüt |
| Kumaşta kemer, bordür yüzeyden kopuk | Ayrı boru yerine `h.kusak(...)` |
| Alt kattaki giysi dıştakinden taşıyor | Görünmeyen kısmı `kes` ile at, payı büyütme |
| Palto kıvrımı kırık çizgi | `kivrim` yolunu kısalt, keskin yırtmaca değdirme |
| Metal levha tek renk | Yüz göze dönükse `metal(duz=.4)`; 3/4 dönükse `yassi(metal(...))` |
| Cam görünmüyor ya da iç ışık sönük | `ornek_fener.py`: cam ayrı katman, ışık içeriden, hale en son |
| Kolsuz görünüşte kol dikişi havada | Kol ayrıntısına dördüncü alan `"kol"` ver, o görünüşte ele |
| Önlük, manto gibi içi boş kabukta delik ya da pütür | Kalınlık en az .12 ya da 2,5 voksel; yüzey ararken `yuzey(..., disaridan=True)` |
| Ahşap damarı yanlış yönde ya da benek benek | `ahsap(olcek=...)`: büyük değer damarın uzadığı eksen |
| Yuvarlak gövdede (fıçı, sap) damar kayıyor | Parçanın `T`'sini kendin ver: `T.x` boy, `T.y` açı*yarıçap (`ornek_ilk.py`); tahta arasını `detay` ile çiz |
| Döner sargıda şerit burkuluyor | `tup(..., yuz=)` ile yüz yönünü ver |
| El nesneyi tutmuyor | Avuç merkezini sap eksenine getir (`ornek_konsept.py` `poz()`), yakından bak |
| Yumruk eldiven gibi | `el(kivrim=.8-.9)` ayrım çizgisini verir; başparmağın göründüğü yana çevir (parmak kökleri yana, uçlar göze) |
| Belde duran el halka gibi kapanıyor | Yumruk değil açık el: `kivrim=.3`, parmak yönü öne, `on=(0,1,.1)` |
| İnce kabuğun altındaki çizgi dışarı sızıyor | O parçaya küçük `p.eps` ver (göz .004, saç .010) |
| Yüzde ya da bedende tek başına duran kısa siluet çizgisi | `p.sus=[(merkez, yarıçap)]`: o bölgede iç silueti çizmez |
| Arkadaki ot figürün önünde | `cizgiler(..., kes=1-figür maskesi)` |
| Göz iri ve şaşkın | Beyazını kıs (`#d6cbbd`), `bas(kas=-.7)`, `kac=.1` |
| Alın çok açık | Saç çizgisini indir (`kafa.py`, `sacli`) |
| Konu zeminde kayboluyor | Konu ile zemin arasında L farkı 30 civarı; arkasını aç |

## Bitince

1. `denetim`: L dağılımı ve doygunluk. Sayı iyi diye bitti sayma, gözle bak.
2. `kucuk`: 160 px renkli, gri ve iki değerli hal. Konu ilk ikisinde kesin, iki değerlide kabaca okunmalı.
3. Yüz, el, ayak, tutuş: 2 kat büyük kesit.
4. Turnaround'da satır, ayna ve model sınaması (`references/tr/turnaround.md`).
5. Kullanıcıya bütün görseli ve kalan kusurları göster.

## Sınırlar

**Denendi:** yukarıdaki tablodaki her örnek, birer konu üzerinde. Turnaround Blender 5.3'te yerleştirildi ve kaba modelle karşılaştırıldı.

**Zayıf kalan:**
- Üslup tek: temiz çizgi + yumuşak boya. Serbest, eskiz gibi el çizgisi çıkmıyor; gesture çizgisi bile düzgün duruyor.
- Eller: açık el, yumruk, sap kavrama ve bele dayama okunuyor. Tek tek parmak pozu yok.
- Demircinin (yeni kıyafet) bileği ince, ensesi düz kaldı.
- Stilize oran tutuyor ama yüz yarı gerçekçi kalıyor; iri göz, burun, çene dışında şekil dili yok. Yanakta küçük ada gölge çıkabiliyor: ışığı biraz çevir.
- Kumaş kıvrımı elle yerleştiriliyor, biraz mekanik. Kendi düşen kumaş yok.
- Yüz tek tip. Yaş, ifade, benzerlik sınırlı.
- Bulut ve uzak dağ gürültüden; yakından bakınca şekli zayıf.

**Denenmedi:** `sisir` (2B şekilden hacim), kadın ölçüsü (`KADIN`, `bas(kadin=True)`), çocuk, 3 başın altındaki oran, hayvan, oturan ya da koşan poz, iç mekân, gece ışığı, tek kaçışlı şehir, dokunun Unity'de görünüşü.

**Notta yazıp tutmayan:** `references/tr/` dosyalarının sonunda.
