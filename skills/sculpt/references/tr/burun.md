# Burun

`scripts/burun.py` ile çalışır; tam örnek `scripts/ornek_burun.py` (kopyala, üstteki `BURUN`, `KULAK`, `AGIZ`, `GOZ` satırlarını değiştir). Yalnız **insan burnu**. Bütün yüz istendiyse `kafa.md`'den başla; oradaki `yuz_kur` burnu da kurar, ayarları yine buradadır.

```python
from burun import *                    # kulak, agiz, goz_cevresi, heykel ve sahne'yi de getirir
temiz(); h = kafa_yalin()              # kafa() DEĞİL: taslak burun ve kulak yeni gelenle üst üste biner
B = burun_kur(h, "sade", kemer=.012)   # tip + istediğin ayar
K = kulak_kur(h, "sade"); A = agiz_kur(h, "sade"); S, N = goz_kur(h, "sade")
dudak_boya(h, A); burun_boya(h, B); kulak_boya(h, K)
```

Yüz aşama aşama değil, bu tek çağrılarla kurulur; SKILL.md'deki aşama tablosu ve `kopya` burada gerekmez. İkinci `BICIM` satırı kulağındır.

Sıra sabittir: `burun_kur` → `kulak_kur` → `agiz_kur` → `goz_kur` → boyalar. Kafa kulaksız başladığı için kulak da kurulmalı; ayarları `kulak.md`'de. Ayar değişince kafadan başla, aynı kafaya ikinci kez `burun_kur` çağırma. Sonrasında `remesh` yapma: delik kapanır.

`burun_kur` kafaya bir koruma bırakır, `agiz_kur` bu sayede burna dokunmaz. Burun bölgesine dokunan yeni bir adım yazarsan `h.koru(noktalar)` ile çarp (1 yüz, 0 burun).

**Kendi kafanı kullanacaksan** ölçü `goz.md`'dekiyle aynı olmalı (çene z=−1, tepe z=+1, yüz −Y, X simetrik) ve burun yeri boş, düz olmalı.

## Tipler ve ayarlar

Hazır tipler: `sade`, `kemerli`, `kartal` (kemerli, ucu aşağı), `kalkik`, `genis`, `ince`, `yuvarlak`, `yasli`. En yakınından başla. Birim baş birimidir; 1 birim ≈ 11,5 cm. "Aralık" denenen değerlerdir; aradaki değer bozmaz ama gözle görülür fark yaratacağını da garanti etmez. Dışına çıkarsan griden bak.

| Ayar | Ne yapar | Sade | Aralık |
|---|---|---|---|
| `kemer` | sırttaki kemik çıkıntısı | 0 | 0–.024 |
| `cukur` | sırtın içe kavisi | 0 | 0–.014 |
| `uc_z` | ucun yüksekliği; büyüdükçe (sıfıra yaklaştıkça) kalkık | −.326 | −.350 – −.304 |
| `uc` | ucun öne çıkışı | 1.000 | .984–1.012 |
| `uc_en`, `uc_boy` | ucun eni ve boyu | .053, .056 | .043–.068, .056–.066 |
| `kanat_en` | kanatların yarı açıklığı | .146 | .128–.170 |
| `kanat_boy`, `kanat_kal` | kanadın boyu, kalınlığı | .055, .033 | .050–.066, .029–.034 |
| `kok_en`, `kemik`, `bel`, `sirt_uc` | sırtın yarı eni, yukarıdan aşağı | .056, .060, .050, .060 | .050–.064, .051–.072, .042–.064, .050–.078 |
| `alt` | uç merkezinden alt düzleme mesafe | .056 | .050–.060 |
| `taban_z`, `kanat_z` | burun altının dudağa döndüğü yerin ve kanadın yüksekliği | −.421, −.364 | −.421 – −.380, −.366 – −.330 |
| `dolgu`, `oluk`, `yay` | uç ile kanat arasındaki dolgunluk; kanadın gövdeye kaynaması; yan duvarın kanat üstünde açılması | .026, .054, .18 | .026–.028, .054–.068, .18–.28 |
| `kok` | gözler arasındaki kökün öne çıkışı | .848 | .838–.856 |
| `dip` | kanadın yüze kaynama yumuşaklığı | .050 | .050–.066 |
| `delik` | delik boyu | 1 | .82–1.08 |
| `vox` | kaynatma ağı | .0105 | .008–.0105 |

### Tiplerin sadeden farkı

Değiştirmeden önce tipin kendi değerine bak; `genis` + `uc_z=-.340` gibi küçük bir fark görünmez.

| Tip | Değerler |
|---|---|
| `kemerli` | kemer=.024, kok=.852, uc=1.005, kemik=.066 |
| `kartal` | kemer=.02, kok=.856, uc_z=-.35, uc=1.004, alt=.05, taban_z=-.414, uc_en=.048, kanat_z=-.366 |
| `kalkik` | cukur=.014, uc_z=-.304, uc=.985, alt=.058, kemik=.055, bel=.046, sirt_uc=.056, uc_en=.05, kanat_en=.138, delik=.95, vox=.008 |
| `genis` | kanat_en=.17, kanat_kal=.034, kanat_uz=.072, kanat_boy=.066, kanat_z=-.36, kanat_egim=10, kanat_don=42, kanat_yat=36, dolgu=.028, oluk=.068, dip=.066, yay=.28, kok_en=.064, kemik=.072, bel=.064, sirt_uc=.078, uc_en=.066, uc_boy=.062, uc_cift=.024, uc=.984, uc_z=-.33, kok=.838, delik=1.05 |
| `ince` | kanat_en=.128, kanat_kal=.029, kanat_boy=.05, kok_en=.05, kemik=.051, bel=.042, sirt_uc=.05, uc_en=.043, uc_cift=.018, uc=.992, direk=.021, delik=.82, vox=.008 |
| `yuvarlak` | uc_en=.068, uc_boy=.066, uc_cift=.024, uc=.995, kanat_en=.16, sirt_uc=.074, cukur=.008, alt=.06, dip=.06 |
| `yasli` | uc_z=-.35, uc=1.012, kemer=.012, kanat_boy=.06, kanat_en=.154, uc_en=.06, uc_boy=.06, taban_z=-.416, bel=.05, delik=1.08, dip=.06 |

### Tip karıştırma

Taban olarak **eni tutan tipi** seç (geniş, ince, yuvarlak), sırtı ve ucu ayarla ekle. Kemer ve uç yandan değerlendirilir, önden görünmez.

| İstenen | Eklenecek ayar | Durum |
|---|---|---|
| hafif kemer | `kemer=.020` (.012 neredeyse görünmez) | denendi |
| belirgin kemer | `kemer=.024` | `kemerli` tipinin değeri |
| geniş, hafif kemerli, ucu **biraz** aşağı | `"genis", kemer=.020, uc=1.0, uc_z=-.350, alt=.054, taban_z=-.394, kanat_z=-.340` | denendi, temiz |
| geniş, kemerli, ucu **belirgin** aşağı | `"genis", kemer=.022, uc=1.004, uc_z=-.350, alt=.056, taban_z=-.380, kanat_z=-.330, uc_en=.058` | denendi, temiz |
| sade, ucu aşağı | `"sade", uc_z=-.350, alt=.054, taban_z=-.388, kanat_z=-.338` | denendi, temiz |

**Ucu aşağı baktıran şey ucu indirmek değil, taban ile kanadı yukarı almaktır.** Ucun altı tabandan aşağıda kalmalı. `uc_z`'yi −.350'nin altına indirme: burun, kurulduğu alanın altına taşar ve orta direk yırtılır (`KIRIK` yüzlerce çıkar).

- **Genişletirken** yalnız `kanat_en` büyütülmez: `dip`, `dolgu`, `oluk`, `yay` da artar. `genis` tipinden başla.
- **Küçük delikte** (`delik` 1'in altında) ya da dar burunda `vox=.008` ver; kaba ağ deliğin dibinde katlanır. `kalkik` ve `ince` bunu kendisi yapar.

## Yer ve oran

- Yandan üçgen kama: kök göz hizasında, uç en önde, taban dudağa döner. Kanadın yarısı yüze gömülü durur.
- Yan duvar kısa sürede (~15 mm) biter, orada yanak başlar. Yanağa kadar inen uzun eğim burnu çadır gibi gösterir.
- Sırt dar ve yuvarlaktır, tek parlak çizgi verir. Düz ve geniş sırt iki paralel çizgi verir.
- Alttan: önde uç, yanlarda kanat, ortada direk. Delikler yuvarlak değil, eğik fasulye.
- Geniş burunda sırt orta kalır, aşağı doğru kanatlara açılır.

## Neden böyle kuruluyor

- **Önce burnun oturacağı et.** Yanak burnun yanında geri kaçarsa burun yapıştırılmış görünür; `burun_kur` yanağı kendisi doldurur.
- **Önce kama, sonra şişkinlik.** Uç ve kanat ayrı toplar olarak eklenirse "üç top" çıkar.
- Ağ, kaynatmadan sonra istenen biçime geri oturtulur; genel yumuşatma kanat kenarını bozar.
- **Bir adım noktalarını normale göre seçiyorsa taşan parçada dikiş bırakır** (önü itilir, arkası kalır). Seçim konuma göre ve yumuşak sönmeli.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Kanadın arkasında, altında tırtıklı iz | Burundan sonraki bir adım kanadın yalnız önünü itmiş | O adımı `h.koru` ile çarp |
| `KIRIK` sıfırdan büyük, görünürde sorun yok | Delik dibi katlanmış | `vox=.008` |
| `BICIM` satırında oran sıfırdan büyük | Ağ biçime oturmamış, kanat delinmiş olabilir | Son ayarı geri al, alttan yakın çek |
| Delik içinde gri halka | Boya çağrılmamış ya da `goz_kur`'dan önce çağrılmış | `burun_boya`'yı `goz_kur`'dan sonra çağır |
| İki burun iç içe | `kafa()` ya da `kafa_kulaksiz()` ile başlanmış | `kafa_yalin()` ile başla |

## Denetim

1. Önce **gri**, `puruzsuz(h.o)` ile. Hatalar önden görünmez. Kemer ve uç için tam yan şart: `YAN`, `(0,-.90,-.24)`, `.24`. Dikiş için şu dört yakın açı şart (yön, hedef, boy); uzun burunda boyu biraz artır:
   - alt yan `(.75,-.45,-.62)`, `(.13,-.86,-.38)`, `.085`
   - arka `(.55,0,-.85)`, `(.15,-.84,-.40)`, `.06`
   - kanat `(.95,-.55,-.05)`, `(.13,-.86,-.38)`, `.10`
   - dipten `(0,-.42,-.95)`, `(0,-.90,-.38)`, `.14`
   Gri görselde deliğin dibinde yuvarlak bir disk görünmesi normaldir, boya kapatır.
2. `kirik(h.o)` (`agiz_kur`'dan sonra herhangi bir anda) 0, `denetim(h.o)` tek parça ve açık kenar 0.
3. Bir tip gri ve renkli birlikte ~2–5 dakika; `vox=.008` ile ~2,8 milyon nokta. Aynı anda en çok iki Blender.

## Sınır

- `kemerli` ile `kartal` önden birbirine benzer, fark yandan görünür.
- Eğri, kırık ya da asimetrik burun yok; iki yan birbirinin aynası.
- `kafa_yalin()` tek, erkeğe yakın eski kafadır; kadın, yaşlı ya da farklı çene için `kafa.md`.
- Burun kılı, piercing, gerçek bir kişinin burnuna benzetme denenmedi.
