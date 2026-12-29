# API sözlüğü

Adlar: `nesneler` modeller, `boyut` resim boyu, `yer` konum, `hedef` bakılan nokta, `oran` ışık oranı, `yol` dosya yolu, `klasor` klasör.

## Kurulum ve kamera · `isikrender.py`

| Çağrı | Anlamı |
|---|---|
| `studyo(nesneler, duzen='klasik', az=0, el=5, mm=85, boyut=(960,1200), ...)` | ışık, fon, kamera, renk; ayrıca `fon`, `fonisik`, `serit`, `saydam`, `degis`, `f`, `silindir` |
| `temizle()` | önceki kurulumu siler |
| `kamera(P, az=0, el=5, mm=85, boyut=(960,1200), f=None)` | kamerayı `P` noktalarına sığdırır (`noktalar(nesneler)`) |
| `kamera_elle(konum, hedef, mm=35, boyut=(1280,720), f=None)` | konum ve hedefle kamera |
| `alan(ad, yer, hedef, en, boy, watt, K=6500), dunya(guc=.05, renk=(1,1,1))` | alan ışığı; düz dünya |
| `W_ALAN(d, oran=1), W_NOKTA(d, oran=1)` | uzaklık ve orana göre watt |
| `bagla(isik, nesneler)` | ışık bağlama |
| `malzeme(ad, renk, puruz=.6, metal=0, isik=0), cam(ad, ...), cam_sekme(n=16)` | malzeme; cam ya da sıvı; cam için sekme sayısı |

## Motor, renk, kare · `isikrender.py`

| Çağrı | Anlamı |
|---|---|
| `eevee(kalite='deneme')` | `'deneme'` ya da `'son'` |
| `cycles(kalite='deneme', gpu=True)` | `'deneme'`, `'sunum'`, `'son'`; aygıtı döndürür |
| `renk(gorunum='AgX', bakis='AgX - Medium High Contrast', ev=0)` | görünüm, bakış, pozlama |
| `cek(yol, ham=False), tek_tek(st, klasor)` | PNG çeker; her ışığı tek tek çeker |
| `toon(nesneler), toon_malzeme(ad), cizgi(o, kalinlik)` | çizgi film kurulumu, malzemesi, dış çizgisi |
| `oyun_isik(nesneler), oyun()` | kabaca Unity önizlemesi |

## Dış mekân · `cevre.py` (`from cevre import *`)

| Çağrı | Anlamı |
|---|---|
| `saat(ad, gunes_yon=-45, **degis)` | günün saati: `gunduz`, `gunbatimi`, `gece`, `puslu`; `degis` ile `gok`, `gecis`, `gunes`, `mist`, `ev` ezilir |
| `gokyuzu(yuk=35, yonu=0, guc=.12), gecis(duraklar, guc=1, yildiz=0)` | fiziksel gök; renk geçişli gök |
| `gunes(yuk, yonu, oran=1, K=5800, aci=.53), nokta(ad, yer, d, oran=1, K=2700)` | güneş; nokta lamba |
| `ufuk_rengi(az=None)` | pus için ufuk rengi |
| `sis_kutusu(boyut, merkez, taban, yogunluk), huzme(yer, hedef, oran=4, spot=False)` | sis hacmi; ışık hüzmesi |

## Kompozitör ve sunum · `sunum.py` (`from sunum import *`)

| Çağrı | Anlamı |
|---|---|
| `kompozit(sis=None, parlama=0, esik=1, vinyet=0, keskin=0, gren=0)` | pus, parlama, vinyet, keskinlik, gren; ayrıca `golge`, `isikli`, `yalniz_isiyan` |
| `dondur(nesneler, st, klasor, kare=48), video(desen, cikti, fps=16)` | dönen model kareleri; MP4 |
| `gorunus(nesneler, tur), aslina(nesneler)` | kil ya da tel görünümü; aslına döndürme |
| `gecis_kaydet(klasor, adlar, exr=False), gorunum_kaydet(yol, gorunum='AgX')` | geçişleri kaydeder; başka görünümle kaydeder |

## Sahne parçaları · `ornek_cevre.py` (`from ornek_cevre import dag`)

| Çağrı | Anlamı |
|---|---|
| `dag(m, r0, h, t, ad, yon=0, tam=False)` | dağ sırtı: malzeme, uzaklık, yükseklik, tohum, ad. Varsayılan: yalnız +Y yarısı; `yon` döndürür (derece, + = +X), `tam=True` tam çember |
| `kur(), cek_saat(ad, L, mc, klasor)` | örnek sahneyi kurar; bir saati çeker |
