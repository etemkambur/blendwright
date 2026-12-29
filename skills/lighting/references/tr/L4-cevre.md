# L4 · Çevre: gök, sis, hüzme

Denendi: kulübe ve orman sahnesi (39 bin yüz), taş salonda hüzme. `scripts/ornek_cevre.py` çalışan örnektir.

## Saatler (`SAAT`, `saat(ad, gunes_yon)`)
| Ad | Güneş | Gök | Pus | Nasıl durur |
|---|---|---|---|---|
| gunduz | 42°, oran 1,5, 5400 K | fiziksel | 20–470 m, 0,72 | berrak, soğuk gölge |
| gunbatimi | 8°, 1,7, 2700 K | fiziksel, 2,5° | 16–316 m, 0,75 | sıcak ufuk, uzun gölge |
| gece | ay 35°, 0,10, 9000 K | renk geçişi + yıldız | 12–212 m, 0,75 | mavi gece, tek sıcak odak: pencere ve fener |
| puslu | 40°, 0,3, açı 25° | gri geçiş | 3–98 m, 0,95 | gölgesiz, katman katman |

- `gunes_yon`: 0 kameranın karşısı (ters ışık), ±140 kamera arkasından, ±90 yandan. Kamera −Y'den +Y'ye bakarken.
- Gündüz **±140** ver: ±105'te kulübenin ön yüzü gölgede kaldı, resim düzleşti. Gün batımı 14: ufuk parlar.
- Gecede ay yalnız silueti ayırır; asıl ışık `nokta()` ve pencere Area'sıdır.

`saat` `cevre` modülünden (`from cevre import *`), `kompozit` `sunum` modülünden (`from sunum import *`) gelir.

## Pus (Mist geçişi)
1. `D = saat(...)`, sonra `kompozit(sis=D['mist'])`.
2. **Pus rengi = ufkun rengi.** `saat` bunu kameranın yönünden kendisi ölçer; elle turuncu yazınca gökle uyuşmadı.
3. Güneşe bakarken ölçülen renk çok parlak ve doygundur. Tavansız deneme bütün ormanı turuncuya boğdu; yalnız tavanla dağ yine turuncu kaldı. `ufuk_rengi` artık hem kısar (tavan 0,5) hem soldurur; dağ göğe oturdu.

**Tutmayan** yöntem: "mist < 1 olan yer nesnedir" maskesi. Uzak dağ pussuz kaldı, kenar tırtıklandı. Yerine saydam film + alfa + Environment geçişi kullanılıyor; kenar pikselinden göğün payı çıkarılıyor, yoksa ağaçlarda parlak hale kalır.

## Güneş
- Fiziksel gökteki disk ile `gunes()` aynı yönü kullanır (0, +40, −40'ta ölçüldü).
- "Disk EEVEE'de görünmez" kuşkusu vardı: **5.3.1'de görünüyor**, değeri Cycles ile aynı. Yine de `disk=False` + `gunes()` kullan; ikisi birden iki güneş demektir.

## Hüzme
`sis_kutusu` + `huzme` birlikte. Sis yoğunluğu odada 0,06; görüş mesafesi = 3,9 / yoğunluk.
| Motor | Çağrı | Sonuç |
|---|---|---|
| Cycles | `huzme(...)` | paralel, düzgün ışın; en iyisi |
| EEVEE | `huzme(..., spot=True)` | koni gibi açılır, ama inandırıcı |

EEVEE'de Area hüzmesi hedefe varmadı, heykel karanlıkta kaldı. `use_volumetric_shadows` bu sahnede görüntüyü değiştirmedi.

## Denenmedi
Yükseklik sisi ve gürültülü sis (`H`, `gurultu` parametreleri var), World Volume, HDRI, fırtına, su yansıması. Unity'ye geçiş yalnız hesap: Linear Fog `start` = mist başı, `end` = baş + derinlik, `fogColor` = ufuk rengi.
