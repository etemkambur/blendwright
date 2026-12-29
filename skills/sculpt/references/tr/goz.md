# İnsan gözü

`scripts/goz_cevresi.py` ile çalışır; tam örnek `scripts/ornek_goz.py`. Hayvan ve stilize yaratık gözü için bunu değil, SKILL.md'deki göz kapağı tarifini kullan.

```python
from goz_cevresi import *            # heykel ve sahne'yi de getirir
temiz(); h = kafa()                  # ya da kendi kafan
S, N = goz_kur(h, "sade", iris=(.10,.055,.025))
Goruntu(CIK,900,760).cek("goz", N, [("on",ON,(S['c'][0],S['c'][1]-S['R'],S['c'][2]),.17)], renkli=True)
```

`goz_kur(h, tip, iris, boyali, yer, **ayar)`: yeri bulur, ağı sıklaştırır, kapağı sarar, boyar, göz nesnelerini koyar. Tek çağrıdır; aşama aşama yazma kuralı kafanın kendisi içindir, gözde ayarı değiştirip yeniden çalıştırırsın.

**İris rengi** Blender'ın doğrusal (linear) RGB'sidir, ekrandan alınan renk çok açık çıkar. Denenenler: kahve (.10,.055,.025), koyu kahve (.05,.022,.012), mavi (.06,.16,.22), gri yeşil (.14,.17,.13), yeşil (.05,.16,.06), ela (.16,.115,.035).

**Kendi kafanı kullanacaksan** önce aynı ölçüye getir: çene z=−1, tepe z=+1, yüz −Y'ye bakar, X simetrik. Göz çukuru ve kaş kemeri hazır olmalı; kapak düz yüzeye sarılmaz. `ten_boya` kaşı, dudağı ve kızarıklığı bu ölçüdeki sabit yerlere sürer; yüzün farklıysa `boyali=False` ver, kendin boya. Kaş ve ten rengi `goz_kur`'da ayar değildir; `ten_boya`'nın `kas`, `ten` parametreleridir. Göz yeri tutmazsa `yer=dict(x=..,z=..,R=..,yan=..)`.

## Tipler ve ayarlar

Hazır tipler: `sade`, `genis`, `ortulu`, `yasli`, `kizgin`, `iri`, `kapali`. En yakın tipten başla, birkaç ayarı değiştir. Ölçülerin hepsi göz yarıçapına orandır.

| Ayar | Ne yapar | Sade | Denenen aralık |
|---|---|---|---|
| `acik` | açıklık; **iki kapağı birden** oynatır. .5 altında alt kapak kalkar, kornea içinden çıkar. 0 = kapalı göz (ayrı tarif) | 1 | .68–1.35 |
| `ust`, `alt` | kapak çizgilerinin (x,y) noktaları, iç köşeden dışa; x'leri ve uç noktaları değiştirme | `B0` | aşağıda |
| `egim` | + dış köşe yukarı, − aşağı | 0 | −.16–.10; belirgin düşüklük için −.10 yetmez |
| `katlanti` | katlantının kapak kenarından yüksekliği | .30 | .05–.44 |
| `kat_der` | katlantı derinliği | .075 | .02–.075 |
| `yag` | kaş altı dolgunluğu | .10 | .08–.24 |
| `ust_dolgu` | kaş altının genel önde duruşu | .50 | .50–.95 |
| `sarkma` | derinin kapağa sarkması | 0 | 0–.15 |
| `torba` | göz altı torbasının şekli; rengi yok, morluğu kendin boya | .04 | .04–.18 |
| `dolgu` | göz altının önde duruşu | .97 | yalnız .97 |
| `kenar_sik` | kapak kenarında ağın iki kez bölündüğü şerit | (.14,.085) | değiştirme |
| `ic_uz`, `dis_dar` | iç köşe buruna uzar, dış köşe içeri gelir | .05, .23 | **ikisi birlikte** |

**Yarı kapalı göz.** `acik` ile kısma, yalnız üst kapak çizgisini indir. Yorgun göz örneği (bir denemeden, kullanıcı onayından geçmedi):

```python
S,N = goz_kur(h,"yasli",iris=(.16,.115,.035),acik=.68,egim=-.16,torba=.18,sarkma=.10,katlanti=.30,kat_der=.075,yag=.10,ust_dolgu=.60,
  ust=[(-1.30,-.20),(-1.02,-.078),(-.55,.101),(-.05,.180),(.45,.176),(.92,.098),(1.27,.01)])
```

Zayıf yanı: katlantı yandan sırt gibi çıkıntılı, kornea alt kapağa değdiği yerde hafif basamak var. Kaş kavisli kaldığı için ifade tam yorgun değil.

## Yer ve oran

- Gözler baş boyunun ortasında. Baş eni 5 göz, iki göz arası bir göz. Göz önden dışa 14° dönük.
- Yandan göz, kaş ile elmacığı birleştiren hattın gerisinde kalır.
- **Göz eni / iris çapı 2,3–2,45** (gerçek fotoğraflar). Denemede 2,84 "geniş" bulundu, 2,43 onaylandı.
- Açıklık / iris çapı 0,7–1,0. Üst kapak irisin tepesini keser; kesmezse bakış ürkek durur.
- İç köşeler arası gerçekte ~31 mm, onaylı gözde ~36 mm. Daha yakın istenirse gözü genişletme, `yer=dict(x=...)` ile gözleri yaklaştır (denenmedi).

## Neden böyle kuruluyor

- **Kapak küreye sarılan sabit kalınlıkta kabuktur.** Fırçayla kovalarsan her yerde küreye oturmaz.
- **Göz katmanlıdır:** saydam kornea, hemen arkasında onun kubbesini izleyen iris, tek parça göz akı. Düz iris yandan boşluk gibi görünür. Göz akı parçalardan kurulursa kenarları gri görünümde halka gibi seçilir.
- **Parlama boya değildir**, korneadaki ışık yansımasıdır. Yalnız korneayı gören `goz_isigi` bunu yapar ve `Goruntu` kurar; dosyayı başka sahneye taşırsan ışığı ve bağlantısını yeniden kur.
- **Kapalı göz, açık gözün kapatılmışı değildir.** Katlantı ve kaş altı yağı açılır, kapak tek parça kubbe olur. Tek keskin yer iki kapağın birleştiği çizgidir; az kavislidir ve ucu eriyerek biter.
- Keskin kalacak yer yalnız kapak kenarı ve katlantının ortasıdır. Katlantı ucu, göz kuyruğu ve göz altı yumuşak geçer; aynı çizginin üstüne koyu boya sürme.

## Belirti → düzeltme

| Görünen | Sebep | Düzeltme |
|---|---|---|
| Kapak kenarında çentik | Sıklaştırma sınırı kapağı kesiyor ya da kenarda ağ seyrek | `siklastir(son=.74)`, `kenar_sik`; kenarı yumuşatma, çentik uzar |
| Alt kapakta çentik, içinden parlak kabarıklık çıkıyor | `acik` çok düşük, kornea kapağı deliyor | `acik` ≥ .68, üst kapağı `ust` ile indir |
| Kapalı gözde ince iz | Katlantı ya da yağ az da olsa kalmış | `kat_der=0`, `yag=0` |
| Göz geniş | İç köşe uzamış, dış köşe yerinde | `dis_dar` artır |
| İç köşede çukur, kesik göz akı | `insan_gozu` köşe yüzeyini almamış | `cevre=S` ver (`goz_kur` verir) |
| Göz kuyruğunda yatay basamak | İki kapağın kalınlığı ayrı bitiyor | `kuyruk_yum=1` |
| Köşede tende dik kenar | Et, keskin kapak çizgisini izliyor | `et_yum=.09` |
| Torba gibi alt kapak | Altı doldurulmamış | `dolgu` artır |
| Göz akında tırtıklı gölge | EEVEE gölge ayarı | `golge_ince()` |
| Bütün yüz parlıyor | `goz_isigi` alıcısız kurulmuş | Kapalı gözde ışığı kurma |

## Denetim

1. Önce **gri** ve yakından: önden, 3/4, iç köşe, dış köşe. Renkli görüntü köşe hatasını saklar; Düzeltilmesi gereken yerlerin çoğu gride görüldü.
2. `denetim(h.o)`: tek parça, açık kenar 0.
3. Renkli çekimi aynı anda en çok üç tane çalıştır; dördü ekran kartını boğup takılıyor.

## Sınır

- Açık gözlü kafa ~630 bin, iri göz ~1 milyon nokta.
- Kirpik ve ten dokusu yok, kirpik dibi yalnız boyadır.
- Açık ve kapalı gözün köşeleri tam aynı yerde değil; göz kırpma animasyonuna hazır değil.
- Gerçek bir kişinin gözüne benzetme denenmedi.
