# L2 · EEVEE ve toon

## Hazır ayarlar
| Çağrı | Ne | 480×600 süre |
|---|---|---|
| `eevee('deneme')` | 24 örnek, yarım çözünürlük ışın | 0,1–1 sn |
| `eevee('son')` | 64 örnek, tam çözünürlük, gölge 2 ışın / 12 adım | 1–2 sn |
| `oyun_isik()` + `oyun()` | tek güneş, ekran yansıması yok, sert gölge | 0,2–0,6 sn |
| `toon(nesneler, ...)` | kopya + üç basamak + ters kabuk çizgi | 0,2–1,3 sn |

İlk kare gölgelendirici derlemesi yüzünden 1–3 sn uzun sürer.

**Denemede:** `deneme` ile `son` arasındaki fark küçük: baldırdaki gölge şeritleri ve yumuşak gölgedeki kum gitti. Karar için `deneme` yeter.

## Eski kodda geçip artık olmayan
`use_bloom`, `use_gtao`, `use_ssr`, `use_soft_shadows`, `BLENDER_EEVEE_NEXT`. Parlama kompozitörde: `kompozit(parlama=)`.

## Toon
- `toon()` modele dokunmaz, kopya kurar. Rengi eski malzemeden alır: düz renk, doku, köşe rengi.
- Görünüm `Standard`, ışın izleme kapalı, güneş açısı 0. Dünya ışığı 0; yoksa gölge basamağı kaybolur.
- Çizgi: `kalin=.0035` (S'nin binde 3,5'i). Unity'de aynı fikir ayrı shader ister.
- Eşikler `(.06, .42)`: küçült = daha çok aydınlık.
- Siyaha yakın modelde (tabanca) basamaklar görünmez, leke gibi durur. Toon için rengi aç.
- **Normal harita toon'a girmez;** kas ayrıntısı düz kalır. İstenirse ayrıntı ağda olmalı.
- Göz: saydam kornea nesnesini listeye koyma, kalanına `cizgisiz=('goz','iris')` ver. Korneayla göz beyaz ya da siyah çıktı.
- Kopya, modelin değiştiricilerini (Subsurf, Bevel, Armature) taşır. Animasyonlu rigde **denenmedi**.
- 5.3'ün ışık başına toon düğümleri (Light Evaluation, Light Accumulation) **denenmedi**.

## Oyun önizlemesi
- Metal bu düzende koyu ve ölü durur: yansıyacak şey yok. Unity'de yansıma probu olmadan da böyledir; hata değil, uyarıdır.
- Gerçek Unity karesiyle **karşılaştırılmadı**.
