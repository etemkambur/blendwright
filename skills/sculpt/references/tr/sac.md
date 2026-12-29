# Saç, kaş ve sakal

`scripts/sac.py` ile çalışır; tam örnek `scripts/ornek_sac.py` (kopyala, `SAC_`, `KAS_` ve `SAKAL_` satırlarını değiştir). Hazır bir **insan kafasının üstüne** ayrı nesne olarak kurulur. Katı, kapalı, tutam tutam heykel saçtır; tel tel gerçekçi saç değildir.

```python
from sac import *
bpy.ops.wm.open_mainfile(filepath=KAFA, load_ui=False); kafa = bpy.data.objects["kafa"]
Y = Kafa(kafa)                                   # yüzeyi bir kez okur (~10 sn), hepsine bunu ver
N = sac_kur(Y, "kisa", renk="kahve")             # nesne LİSTESİ döner
N += kas_kur(Y, "dogal", renk="koyu")             # iki nesne: kas_sol, kas_sag; kafadaki boyalı kaşı siler
N += sakal_kur(Y, "tam", renk="kahve")           # sakal ve bıyık iki ayrı nesne
for o in N: denetim(o)
gozler = [o for o in bpy.data.objects if o.name.split(".")[0] == "goz"]
kontrol(Y, N, gozler)                            # deri_nokta dışında hepsi 0
```

Kafa önce `kafa.md` ile kurulup `.blend` olarak kaydedilir; saç o dosyayı açıp üstüne eklenir. Kafa ölçüsü aynı olmalı: çene z=−1, tepe z=+1, yüz −Y, X simetrik. Saç çizgisi kulağın yerini kafadan okur ve kendisi oturur; kafa değişince **saçı yeniden kur**, eski saçı taşıma.

SKILL.md'deki aşama tablosu, `kopya`, `remesh` ve `ornek_balik.py` burada gerekmez; teslimde de aşama tablosu istenmez. Betiği ortak sırayla çalıştır (`kafa.md`, Denetim 3).

## Tipler

| Çağrı | Görünüş |
|---|---|
| `sac_kur(Y,"kisa")` | kısa, öne taranmış, tepe girdabı var, yanlar ve ense kısa |
| `sac_kur(Y,"yana")` | sol yandan ayrık, yana ve arkaya taranmış, üstü yüksek |
| `sac_kur(Y,"uzun")` | ortadan ayrık, düz, omza iner; daha uzunu için `uc` |
| `sac_kur(Y,"dalgali")` | dalgalı, ensede ve çene hizasında biter, alından geriye taranmış, hafif ayrık; kulağı örter |
| `sac_kur(Y,"topuz")` | geriye toplanmış, tepenin arkasında top; şakakta ince teller |
| `sac_kur(Y,"atkuyrugu")` | geriye toplanmış, arkada omza inen kuyruk |
| `kas_kur(Y,"dogal")` | orta kalınlıkta erkek kaşı |
| `kas_kur(Y,"kalin")` | geniş, kabarık kaş |
| `kas_kur(Y,"ince")` | ince, kavisli kaş |
| `sakal_kur(Y,"kisa")` | kirli sakal, bıyıkla birlikte |
| `sakal_kur(Y,"tam")` | çeneden aşağı uzayan dolgun sakal, bıyıkla birlikte |
| `sakal_kur(Y,"biyik")` | sakalsız, yalnız bıyık; uçları ağız köşesinden aşağı sivrilir |

`renk`: `siyah koyu kahve kumral sari kizil kir` ya da `(r,g,b)`; `kir` düz kır (gri) saçtır, karışık ak saç değil. Boyalı kaşın rengi değişmez: açık ya da kır saçta ya `kas_kur(..., renk=...)` ile heykel kaş koy ya da kafayı kurarken `kas=(r,g,b)` ver. Kaş genelde saçtan bir ton koyudur (sarı saça `kumral` kaş). `tohum`: aynı tipten farklı tutam dizilişi. İkisi de biçimi bozmaz.

## Ayarlar

`sac_kur(Y, tip, **ayar)`. Sakalda parça parça verilir: `sakal_kur(Y,"tam", sakal=dict(...), biyik=dict(...))`. Verilen ayar tipin değerinin yerine geçer, üstüne eklenmez.

| Ayar | Ne yapar | kisa · yana · uzun |
|---|---|---|
| `kal` | kalınlık noktaları: satır `(x,y,z,kalınlık)`, iki yanda aynı | tablo; toptan büyütmek için `SAC["kisa"]["kal"]*[1,1,1,1.2]` |
| `cizgi` | saç çizgisi noktaları, önden arkaya sağ yarı | `ERKEK` · `ERKEK` · `KADIN` |
| `akis` | tarama yönü noktaları `(x,y,z,dx,dy,dz)` | tablo |
| `ayrim` | ayrım çizgisi `(x, en[, derinlik])` | yok · (−.36,.05) · (0,.032,.55) |
| `girdap` | tepe girdabı `(x,y,z,çap,güç)` | (.09,.60,.80,.32,1.0) · yok · yok |
| `W`, `L`, `H` | tutamın eni, boyu, kabarıklığı (en az, en çok) | tablo |
| `daginik` | tutamların yoldan sapması | .12 · .12 · .05 |
| `tasma` | ön uçların alna taşması | .085 · .026 · yok |
| `uc` | uzun saçın bittiği z. Yalnız bunu ver, gövde ve tutam boyu uyar. −1.45 omuz üstü, −1.60 omuz altı; büst −1.72'de biter, −1.60'tan uzunu altından çıkar | yok · yok · −1.45 |
| `can` | uzun saçın gövde kesitleri `(z, yarı en, ön y, arka y)`; yalnız gövdenin biçimi değişecekse | yok · yok · `CAN_UZUN` |
| `dx` | ağ sıklığı | .0050 · .0052 · .0063 |

`topuz` ve `atkuyrugu` için ayrıca: `merkez=(0,y,z)` tokanın yeri (topuz (0,.62,.86), at kuyruğu (0,.84,.62)), `topuz` topun yarıçapı (.25), `renk`. Bu iki tipte saç çizgisi, kalınlık ve kenar telleri birbirine ayarlıdır; `cizgi`, `kal`, `cizgi_ek`, `yama` değerlerini tek tek değiştirme.

`dalgali` için yalnız `renk` ve `tohum` ver. Boyu sabittir, `uc` verilirse durur; `can`, `kal`, `on_tel` ve `uc_kume` birbirine ayarlıdır, tek tek değiştirme. Alın bölgesini `_on_tel` yeniden örer: kütlenin yüksekliği ölçülüp düzlenir, saç çizgisinde sıfıra iner, üstüne çizgiden geriye giden uzun tutamlar yatar.

Kaş ayarları: `yol` kaşın orta çizgisi `(x,z)` noktaları, `en` o noktalardaki yarı genişlik, `kal` kabarıklık. Kaş yüzün enine kendisi uyar: boyalı kaşı ölçer (`KAS en` satırı); boyasız kafada `oran=1.05` gibi elle ver. `boya_sil=False` boyalı kaşı bırakır.

`uc` −1.45'ten aşağıysa kafa alanı da uzamalı: `Kafa(kafa, lo=(-1.2,-1.35,uc-.45))`. Örnek betik bunu kendisi yapar.

`kal` satırlarının yeri (sıra 0'dan başlar; `k=SAC["uzun"]["kal"].copy(); k[1,3]=.06`, sonra `kal=k`):

| Bölge | `kisa`, `yana` | `uzun` |
|---|---|---|
| tepe | 0, 4 | 0 |
| alın | 1, 2, 3 | 1, 2 |
| yan üst, yan | 5, 6, 7 | 3, 4, 5 |
| şakak, kulak önü | 8, 9 | 6, 7 |
| arka, ense | 10, 11, 12 | 8, 9, 10 |
| arka yan | 13, 14 | 11, 12 |

Sakal ağzın yerini dudağın boyasından kendisi bulur (`AGIZ` satırı yazar): bıyık üst dudağa, sakalın üst kenarı alt dudağa göre oturur. Kafa boyasızsa ya da sonuç yanlışsa elle ver: `agiz=(yarı en, z, yarı boy, alt dudak kayması)`; sade erkek ağzı `(.20, −.540, .058)`, buradaki z dudağın ortası değil biraz üstüdür. Elle verdiğini `kontrol(..., agiz=...)` çağrısına da ver. `burun=(yarı en, alt z)` burun altıdır; o da kafanın yüzeyinden ölçülür (`BURUN` satırı), boya gerekmez.

## Neden böyle kuruluyor

- **Sıra:** kütle → saç çizgisi → akış → büyük tutam → küçük tutam → oluk → kaynatma. Önce şapka gibi bir kütle vardır, tutamlar onun üstüne yatar.
- **Tutamın ortası ekilir, kökü değil.** Oradan akışa ters yürünüp kök bulunur; yoksa ayrım, girdap ve alın çizgisi çıplak kalır.
- **Kenar deriye gömülür.** Kütle sınırda derinin altına iner. Üstte biterse kask gibi durur.
- **Sınıra yaklaşan tutam incelir ve daralır.** Geniş tutam alına pul gibi taşar.
- **İki kat vardır:** alçak ve sık alt kat boşluğu kapatır, iri tutamlar üstüne gelir.
- **Uzun saç tek çan gövdedir.** Yan ve arka ayrı kurulursa arada yarık kalır.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| `kontrol` satırında `deri_acik` sıfırdan büyük | tutam arasından kafa görünüyor | `kal`'ı o bölgede büyüt ya da `W`'yi artır |
| Alında saçtan ayrı duran damla, `kopuk` sıfırdan büyük | bir tutam alna girip aşağıda yeniden çıkıyor | `sac_kur` bunu kendisi gizler ve `KOPUK` satırında yerini yazar; yine de kalırsa `ada_sil(Y,sac)` çağır, sonra yakın resme bak |
| `kulak` sıfırdan büyük | saç kulağın içinde | kulak çevresindeki `kal` satırlarını küçült |
| `dudak` sıfırdan büyük | bıyık ağza giriyor | `agiz` ölçüsünü büyüt |
| Kask, bone gibi | alın çizgisinde kalınlık bir anda başlıyor | alın `kal` satırlarını .055–.06'ya indir; hafifletir, tam silmez |
| Ağaç kabuğu gibi | tutamlar çok üst üste | `W`'nin iki ucunu büyüt, `H`'nin iki ucunu küçült; yalnız alt ucu değiştirmek yetmedi |
| Yüzden iğne gibi uç çıkıyor | akış noktaları çelişiyor | o yerdeki `akis` satırlarını komşularıyla aynı yöne çevir |
| Kulağın üstünde kemer | uzun saçta yan kalınlık ile gövde yarışıyor | şakak ve kulak önü `kal` satırlarını (6, 7) yarıya indir; 4, 5, 6 kodda zaten yarıya inik |
| Dalgalı saçın alnı yün ya da hamur gibi | ezilmiş eski dalganın üstüne çok ince tel yığılıyor | tel ekleme; zemini düzleyip çizgiden arkaya giden geniş, uzun tutam ör (`_on_tel`) |
| Bıyıkla dudak arasında çıplak şerit | ağız yeri yanlış okundu | `AGIZ` satırına bak, `agiz`'i elle ver |
| Bıyık kılları burnun altına tırmanıyor | burun altı yanlış ölçüldü | `BURUN` satırına bak, `burun=(.18, z)` ile elle ver; sade burunda z −.420, uzun yüzde −.455 |
| Uçlar omuzda pençe gibi açılıyor | saç omza değdiği yerde bitiyor | `uc`'yi −1.45'te bırak ya da −1.60 yap; arası omza denk gelir |

## Denetim

1. **Gri**, sekiz açı: ön, iki üç çeyrek, yan, arka, arka üç çeyrek, **üst**, **alttan üç çeyrek**. Alttan bakış saçın içindeki boşluğu, üst bakış ayrımdaki çıplak yeri gösterir.
2. Yakın: alın çizgisi, şakak, kulak önü ve arkası, ense, tepe. Sakalda alttan bakış da şart.
3. `denetim`: her nesne tek parça, açık kenar 0, sıfır yüz 0. `kontrol`: `deri_nokta` dışındaki sayılar 0.
4. **Sayıların temiz olması bitti demek değildir.** Yanlış boyu, bıyık altındaki çıplak şeridi, omza batan ucu ve ağız kenarındaki çukuru sayılar yakalamaz; istenen boyla ve yakın karelerle karşılaştır.

## Sınır

- Bilinen küçük kusurlar: `uzun`'da bazı uçlar omza girer, `tam` sakalın yanak kenarı biraz düz, ağız kenarlarında küçük çukur, favoriyle sakal arasında ek yeri; bıyık uçları küt; kısa saçta kulak üstünde geniş açık yay; at kuyruğunun şakak çizgisi tarak dişi gibi, topuzun ensesinde koyu bir bant, `dogal` kaşın dış yarısı düz; `dalgali`da alın çizgisi karşıdan biraz düz, şakak köşesinde hafif gölgeli kıvrım, bir ense ucunda küçük delik.
- Saç yaklaşık yarım milyon, sakal çeyrek milyon noktadır. Oyuna girecekse retopoloji ya da kart saç gerekir; hareket ve rüzgâr yok.
