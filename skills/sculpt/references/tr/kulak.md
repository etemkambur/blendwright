# Kulak

`scripts/kulak.py` ile çalışır (`scripts/hacim.py`'yi kullanır); tam örnek `scripts/ornek_kulak.py`. Yalnız **insan ve elf kulağı**. Hayvan kulağı için SKILL.md'deki `uzuv` / `cek` satırlarını kullan.

```python
from kulak import *                    # agiz, goz_cevresi, heykel ve sahne'yi de getirir
temiz(); h = kafa_kulaksiz()           # kafa() DEĞİL: taslak kulak kalırsa iki kulak üst üste biner
K = kulak_kur(h, "sade", don=30)       # tip + istediğin ayar; iki kulak birden kurulur
A = agiz_kur(h, "sade"); S, N = goz_kur(h, "sade")
dudak_boya(h, A); kulak_boya(h, K)     # boyalar goz_kur'dan SONRA
```

Sıra sabittir: `kulak_kur` → `agiz_kur` → `goz_kur` → boyalar. Gerçek burun da istenirse `burun_kur` en başa gelir. Kulak kafanın ağını yeniden kurar; ağız ve göz ondan sonra gelmezse bozulur. Ayar değişince kafadan başla, aynı kafaya ikinci kez `kulak_kur` çağırma. `kulak_kur`'dan sonra `remesh` yapma: ince kenar ve delik kapanır.

**Kendi kafanı kullanacaksan** ölçü `goz.md`'dekiyle aynı olmalı (çene z=−1, tepe z=+1, yüz −Y, X simetrik). Kulak yeri boş ve düz olmalı: taslak kulak da, onun için açılmış oyuk da kalmasın. Kulak kafanın yan yüzeyini kendisi ölçer ve ona gömülür.

## Tipler ve ayarlar

Hazır tipler: `sade`, `kepce`, `kucuk`, `buyuk`, `yapisik` (meme yanağa bitişik), `yasli`, `sivri` (elf). En yakınından başla. Birim baş birimidir; 1 birim ≈ 11,5 cm.

| Ayar | Ne yapar | Sade | Denenen aralık |
|---|---|---|---|
| `don` | arkası kafadan kaç derece açılır (kepçelik) | 25 | 25–46 |
| `egim` | üst tarafın arkaya yatması, derece | 11 | 11–16 |
| `boy`, `en` | tümünün boyu; yalnız eni | 1, 1 | .86–1.15, .96–1 |
| `lob` | memenin sarkması | 0 | −.012–.055 |
| `lob_yapisik` | 1: meme yanağa bitişik | 0 | 0 ya da 1 |
| `sivri` | 1: tepe elf gibi uzar | 0 | 0 ya da 1 |
| `y_sirt` | iç Y kabartısının yüksekliği; kepçede azalır | .034 | .024–.034 |
| `oluk`, `kivrim` | kenar içindeki oluk, kenar borusunun kalınlığı | .018, .0235 | .018–.022, .022–.0235 |
| `yer_y`, `yer_z` | ön kökün yeri, kulak ortasının yüksekliği | .045, −.135 | değiştirilmedi |
| `kepce`, `kalin`, `ucgen`, `gom`, `yaslan` | çukur derinliği, kalınlık, üst üçgen çukur, gömülme | .082, .032, .026, .024, .55 | değiştirilmedi |

Denenmiş ara değer: "biraz kepçe" için `sade` + `don=36, y_sirt=.029`. `lob=.028` memeyi ancak belli belirsiz sarkıtır; gözle görülsün istersen `.04` ve üstünden başla, griden bak. Yarım `sivri` ve yarım `lob_yapisik` denenmedi. Kulak tek başına yaş okutmaz; orta yaş için göz ve ağız ayarları da değişmeli.

## Yer ve oran

- Kafanın yandan ortasının hemen arkasında başlar. Üstü kaş, altı burun altı hizasında, hafif arkaya yatık.
- Yandan "9": üstü geniş, memesi dar. Üstten arkaya açılan üçgen.
- **C:** dış kıvrım kepçenin içinden doğar, tepeden döner, memede söner. **Y:** iç kabartının iki kolu kıvrımın altına girer, aralarında üçgen çukur kalır.
- Kepçe en derin yerdir. Delik içeri ve öne gider, önünü tragus kapatır.

## Neden böyle kuruluyor

- **Önce boşluk, sonra kulak.** Birleştirme kepçenin çukurunu kafayla doldurur. O yüzden boşluk önce kafadan çıkarılır, sonra kulak eklenir.
- **Kenar yumuşatılarak değil geri oturtularak temizlenir.** Ağ düzgünleştirilir, sonra istenen biçime birkaç kez geri çekilir. Son yumuşatma kenarı tırtıklı yapar.
- **Arkadaki dolgu kafanın eksenindedir.** Kulağın eksenine konursa kulak açıldıkça geriye kayıp yumru yapar.
- Delik kısa ve dik girer, sonra öne kıvrılır. Dümdüz inerse yandan göz gibi halka halka görünür.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| İki kulak iç içe ya da kulağın önünde koyu leke | `kafa()` ile başlanmış | `kafa_kulaksiz()` ile başla |
| Meme yanaktan ayrı duruyor | Kafanın yanı çok eğik ya da kulak yeri değişmiş | `yer_y`, `yer_z`'yi sadeye döndür; `gom`'u biraz artır |
| Kenar tırtıklı | Kulaktan sonra `remesh` ya da genel `yumusat` | Kulaktan sonra ikisini de yapma |
| `BICIM` satırında ".004 üstü oran" sıfırdan büyük | Ağ istenen biçime oturmamış, bir yer delinmiş olabilir | Son değiştirdiğin ayarı geri al, `delik` görünümünü yakından çek |
| `KeyError: key "Renk" not found` | `kulak_boya`, `goz_kur`'dan önce çağrılmış | Sırayı düzelt |

## Denetim

1. Önce **gri**, `puruzsuz(h.o)` ile: yandan `(1,0,0)`, önden çapraz `(.8,-.75,.05)`, arkadan `(.45,1,.1)`. Hedef `(.75,.19,-.13)`, boy `.31`. Delik yakından: yön `(1,.15,.1)`, hedef `(.62,.14,-.19)`, boy `.10`.
2. `denetim(h.o)`: tek parça, açık kenar 0. Yüzle birlikte ~1 milyon nokta.
3. Bir tip gri ~1,5, renkli ~2–4 dakika. Aynı anda en çok iki Blender; üçüncüde bellek yetmez.

## Sınır

- İki kulak birbirinin aynası; tek kulağı farklı yapma yok.
- Kulak açıldıkça (`don` 36 ve üstü) arkadaki dolgu yakından hafif köşeli bir kabartı gibi görünür. Arkası yakın çekilecekse söyle.
- Tam yandan ve çok yakından delikte hafif bir halka seçilir; çaprazdan görünmez.
- Meme altında küçük koyu bir çukur kalabilir.
- `kafa_kulaksiz()`'ın burnu taslaktır. Yüz bütün olarak görünecekse `burun.md`'deki sırayla (`kafa_yalin` → `burun_kur` → `kulak_kur`) kur.
- Küpe deliği, kıl, gerçek bir kişinin kulağına benzetme denenmedi.
