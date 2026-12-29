# Ağız ve dudak

`scripts/agiz.py` ile çalışır; tam örnek `scripts/ornek_agiz.py`. Yalnız **insan ağzı, kapalı**. Hayvan ağzı için SKILL.md'deki `cizgi` + `kis` satırını kullan.

```python
from agiz import *                   # goz_cevresi, heykel ve sahne'yi de getirir
temiz(); h = kafa()
A = agiz_kur(h, "sade", en=.210)     # tip + istediğin ayar
S, N = goz_kur(h, "sade")            # gözler
dudak_boya(h, A)                     # goz_kur'dan SONRA
Goruntu(CIK,900,760).cek("agiz", N, [("on",ON,(0,-.83,-.62),.19)], renkli=True)
```

Sıra sabittir: `agiz_kur` → `goz_kur` → `dudak_boya`. `goz_kur` tenle birlikte eski, sabit yerli bir dudak boyar; `dudak_boya` onu silip yenisini sürer. Aşama aşama yazma kuralı kafanın kendisi içindir; ağız tek çağrıdır. Ayarı değiştirince kafadan başlayıp yeniden çalıştır, aynı kafaya ikinci kez `agiz_kur` çağırma.

**Kendi kafanı kullanacaksan** ölçü `goz.md`'dekiyle aynı olmalı (çene z=−1, tepe z=+1, yüz −Y). `agiz_kur` ağız çevresini mutlak yerlere kurar: diş kemerinin önü y≈−.85, burun altı z≈−.45, çene ucu z≈−.86. Yüzün bu ölçüde değilse ağız yüze oturmaz. `goz_kur(..., boyali=False)` kullanırsan `dudak_boya`'dan önce kafayı kendin `boya(...)` ile boya; `Renk` katmanı yoksa hata verir.

## Tipler ve ayarlar

Hazır tipler: `sade`, `dolgun`, `ince`, `genis`, `gulen`, `asik`, `yasli`. En yakınından başla, birkaç ayarı değiştir. Birim baş birimidir; 1 birim ≈ 11,5 cm.

**Tip karıştırma:** dudağın kalınlığını veren tipi temel al, ifadeyi ve yaşı ötekinden ekle.
- İfade: `en`, `kose_z`, `gulus`, `kose_kabar`, `cene_oluk`. Hafif gülümseme için `kose_z` .02–.03.
- Yaş: `gulus_iz`, `kukla`, `ust_cizgi`, `burus`. Orta yaş, `sade` ile `yasli` arasıdır.
- Örnek, orta yaşlı ince dudaklı hafif gülümseyen (bir denemeden, kullanıcı onayından geçmedi): `agiz_kur(h,"ince",en=.236,ust=.032,alt=.047,ust_dol=.020,alt_dol=.022,kose_z=.029,kemer=2.1,gulus=.016,gulus_iz=.42,kose_kabar=.014,kukla=.001,ust_cizgi=.0001,cene_oluk=.007)`

| Ayar | Ne yapar | Sade | Denenen aralık |
|---|---|---|---|
| `en` | ağız yarı eni | .218 | .206–.250; iris ortası .275, geçme |
| `z` | ağız çizgisinin yüksekliği | −.612 | yalnız −.612 |
| `ust`, `alt` | dudak yüksekliği | .066, .090 | .032–.086, .047–.112 |
| `ust_dol`, `alt_dol` | dudağın öne çıkıntısı | .034, .036 | .018–.044, .021–.048 |
| `kose_z` | + köşe yukarı (gülen), − aşağı (asık) | −.006 | −.036–.036 |
| `yay`, `tepe` | M'nin derinliği, tepelerin ortaya uzaklığı | .14, .20 | .06–.14, .17–.20 |
| `kemer` | köşelerin arkaya dönüşü | 2.0 | 2.0–2.15 |
| `on` | ağız bölgesinin tümü ileri/geri | 0 | −.012–.004 |
| `cizgi` | ağız çizgisinin derinliği | .75 | .65–.75 |
| `filtrum` | burun altı oluğu | .0045 | .002–.0045 |
| `kose_cukur`, `kose_kabar` | köşe çukuru, dışındaki kas kabartısı | .010, .009 | .010–.013, .009–.015 |
| `cene_oluk` | alt dudağın altındaki gölge | .010 | .006–.015 |
| `gulus`, `gulus_iz` | yanak kabarması, burundan inen kıvrımın derinliği | .006, .40 | .006–.017, .28–.62 |
| `kukla` | köşeden çeneye inen kıvrım | 0 | 0–.006 |
| `kenar`, `tohum` | üst dudağın kenar sırtı, ince çizgilerin rastgele dizilişi | .0035, 3 | değiştirilmedi |
| `burus`, `ust_cizgi` | dudaktaki ince çizgi, üst dudak üstündeki yaş çizgisi | .00045, 0 | .00045–.0007, 0–.0006 |

Dudak rengi: `dudak_boya(h, A, ust=(.35,.105,.088), alt=(.47,.170,.138))`, doğrusal RGB. Üst dudak alttan koyu kalır.

## Yer ve oran

- Ağız çizgisi, burun altı ile çene arasının üstten yaklaşık üçte birinde. Sade ağız ~50 mm; üst dudak ~7,6 mm, alt ~10 mm.
- Köşe, gözün iris ortasını geçmez.
- Yandan üst dudak alttan öndedir. Alttan bakınca dudaklar yay çizer, düz durmaz.
- M hafiftir ve üst dudağın **üst kenarındadır**. Ağız çizgisi ortada yalnız biraz iner, V olmaz.
- Üst dudak orta damla ve iki yandan, alt dudak iki yastıktan oluşur.

## Neden böyle kuruluyor

- **Önce diş kemeri.** Dudak düz yüze çizilmez; fıçı gibi kabarık yüzeye sarılır, köşeler arkaya döner.
- **Oluk ve kıvrım çizgi değil, yüzey geçişidir.** Burun altı oluğu, gülme kıvrımı ve köşe ilk hâlinde cetvelle çizilmiş gibiydi. Genç yüzde kıvrımı derinleştirme, yanağı kabart (`gulus` yukarı, `gulus_iz` .28). Derin kıvrım yalnız yaşlı yüz içindir (.62).
- Gülme kıvrımı burun kanadından başlar, kavisle ağzın dışına iner ve kaybolur.
- Keskin kalacak tek yer iki dudağın birleştiği çizgidir; köşede o da erir.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Yanakta çizik gibi kıvrım | `gulus_iz` yaşa göre yüksek | Genç .28, orta yaş ~.4, yaşlı .62; `gulus`'u artır |
| Üst dudak kenarını kesen çizikler | `ust_cizgi` yaşa göre yüksek | Orta yaşta ≤ .0001 |
| Köşe ucunda parlak nokta | Köşe çukuru dar ve dik | `alan` içindeki köşe genişliklerini daraltma; `kose_cukur` azalt |
| Ağız çizgisi tırtıklı | Çizgi boyunca ağ seyrek | `agiz_kur` iki kat sıklaştırır; sonrasında `remesh` yapma |
| Yüzün ortasında dikey kırık | Formülde `abs(x)` var | `x*np.tanh(x/.016)` kullan |
| Yanakta kesik izi | Eklenen kabartı seçilen bölgenin sınırında sıfır değil | Alanı sınırda sıfıra indir (`iz` son satırı) |
| Eski dudak rengi taşıyor | `dudak_boya` çağrılmamış | `goz_kur`'dan sonra çağır |
| `KeyError: key "Renk" not found` | `dudak_boya`, `goz_kur`'dan önce ya da boyasız kafada çağrılmış | Sırayı düzelt ya da önce `boya(...)` |

## Denetim

1. Önce **gri**: önden, 3/4, yandan, köşe yakından. `goz_kur`'dan önce çekiyorsan `puruzsuz(h.o)` çağır. Sonra renkli ve bütün yüz.
   Hedefler: ağız `(0,-.83,-.62),.19`; köşe `(A['en'],-.75,A['z']+A['kose_z']),.05`; bütün yüz `(0,0,-.12),.64`.
2. `denetim(h.o)`: tek parça, açık kenar 0. Onaylı yüzler ~910–940 bin nokta.
3. Aynı anda en çok üç Blender.

## Sınır

- Ağız kapalı; açık ağız, diş, dil yok.
- Ağız simetriktir. Tek köşesi kalkan gülümseme bu ayarlarla yapılmaz.
- Yaş yalnız ağız ve göz çevresinde görünür; alın, kaş ve göz kenarı kırışığı yok.
- Burun `kafa()`'nın taslak burnudur; gerçek burun için `burun.md`'deki sırayla kur. Altındaki yatay sırt ve çentik oradan gelir. `gulus` ve `gulus_iz` artınca burun kanadının yanında çift sırt belirebilir, griden bak.
- Gülen ağızda gözler gülmez; alt kapağı kaldırmak ayrı iş, denenmedi.
- Gerçek bir kişinin ağzına benzetme denenmedi.
