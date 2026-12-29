# Teknik araçlar

`scripts/arac.py`, `heykel.py` fırçalarının yapamadığını yapar: bölge seçme, kabuk çıkarma, panel, oluk, düz yaslama, kusur doldurma, ayrıntıyı saklama. Çalışan örnek `scripts/ornek_kask.py`.

```python
from arac import *        # heykel ve sahne'yi de getirir
A = cokgen_alan([(0,-.5,.3),(0,.4,.3),(0,.4,-.2),(0,-.5,-.2)], (1,0,0))   # yandan çizilen çokgen
k = kabuk(h, A, kalin=.05, aralik=.02, dx=.01)                             # gövdeden ayrı plaka
panel(k, B, .03, .035, ic); oluk(k, B, .03, .015, ic)                      # ic: kabuğun ortası
```

**Alan (`A`)** bir fonksiyondur: `A(p)` içeride artı, dışarıda eksi uzaklık verir. Hepsi |x| ile çalışır, iki yan birden işlenir; x simetrik olmayan modelde kullanma. Birleşim `np.maximum(A(p),B(p))`, kesişim `np.minimum`, tersi `-A(p)`, daraltma `A(p)-.06`.

## Hangi araç

| İstenen | Araç | Dikkat |
|---|---|---|
| Şekil seçme (kutu, kement) | `cokgen_alan(C, yon)` | arka yüze geçmesin: `derin=0` |
| Eğri boyunca şerit | `bant_alan(K, en)` | kabukta `K` için `dis_yol` kullan |
| Zırh, kask, kıyafet | `kabuk` | kulak ve burun kabuğa çıkıyorsa `yum=.10` |
| Kabarık ya da gömük plaka | `panel(h,A,t,pah,merkez)` | `t<0` gömer; `pah` ≥ 3 × voxel |
| Panel arası çizgi | `oluk(h,A,en,der,merkez)` | alanın **sınırını** oyar |
| Bir yanı düzleme yaslama | `yasla` | sonra aynı voxel'le `remesh`; çok büyük parçada `kes_duz` |
| Çıkıntı, çizik, çukur silme | `dolgu(h, x)` | `x` kusuru biraz aşsın; içindeki ayrıntı da gider |
| Yalnız bir parçayı işleme | `L=ada(h)`, `yalniz(h,L==1)`, bitince `h.ac()` | parçalar kaynamamış olmalı |
| Kaynatıp yine parça bilme | `h,L=kaynat_no(parcalar,ad,vox)` | sonraki `remesh` `L`'yi bozar |
| Ayrıntıyı bozmadan formu değiştirme | `K=ayir(h)`, formu çek, `geri(h,K)` | arada `remesh` **yok** |
| Ayrıntıyı güçlendirme | `belirgin(h,guc)` | gürültüyü de büyütür |
| Tek parmağı çekme | `cek_bagli(h,c,delta,r)` | bağ `r` içinde aranır; `r` avuca değerse yanındaki de oynar |

## Sıra

Siluet → parçaları kaynat → oran → poz → sık voxel → panel ve oluk → ayrıntı → boya. Panel ve oluktan sonra bir kez `remesh` + `yumusat(tur=3)`; ayrıntıdan sonra remesh yok.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Panel kabuğun içinden de çıkıyor | `merkez` verilmemiş | `merkez=ic` ver |
| Çizgi kabuğun iç yüzüne atladı | `h.yol` ince kabukta öbür yüzü buluyor | `dis_yol(k,K,ic)` |
| Panel kenarı tırtıklı | `pah` voxel'e göre dar | `pah` ≥ 3 × voxel ya da voxel'i küçült |
| Kabuk kenarında düğüm | Kenar, altındaki formun kıvrımından geçiyor (ense) | Çokgeni kıvrımdan uzaklaştır |
| Kabuk kafaya giriyor | `aralik` küçük ya da `yum` büyük | `aralik` büyüt; `KASK kafanin icinde` 0 olmalı |
| `remesh` formu dağıttı | Ağ açık ya da kendine giriyor | Önce `denetim`: açık kenar 0 |

## Denetim

`denetim(k.o)`: parça 1, açık kenar 0. Kabukta ayrıca gövdenin içinde kalan nokta 0 olmalı (`ornek_kask.py`'deki `icinde`). Kabuğa alttan ve içten de bak.

## Sınır

- Kask örneği kafaya göre ölçülüdür (çene −1, tepe +1). Başka gövdede çokgenleri ve ölçüleri o gövdeye göre yaz.
- Örneğin arka alt kenarında çok yakından seçilen küçük bir pürüz var.
- Düz, sert mekanik parça (silah, bina) için `blendwright:hard-surface` skill'i.
