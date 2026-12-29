# API glossary

Names are Turkish: `nesneler` objects, `boyut` image size, `yer` place, `hedef` target, `oran` light ratio, `yol` file path, `klasor` folder.

## Setup and camera · `isikrender.py`

| Call | Meaning |
|---|---|
| `studyo(nesneler, duzen='klasik', az=0, el=5, mm=85, boyut=(960,1200), ...)` | lights, backdrop, camera, color; also `fon`, `fonisik`, `serit`, `saydam`, `degis`, `f`, `silindir` |
| `temizle()` | remove the previous setup |
| `kamera(P, az=0, el=5, mm=85, boyut=(960,1200), f=None)` | fit a camera to the points `P` (from `noktalar(nesneler)`) |
| `kamera_elle(konum, hedef, mm=35, boyut=(1280,720), f=None)` | camera by position and target |
| `alan(ad, yer, hedef, en, boy, watt, K=6500), dunya(guc=.05, renk=(1,1,1))` | area light; flat world |
| `W_ALAN(d, oran=1), W_NOKTA(d, oran=1)` | watts for a given distance and ratio |
| `bagla(isik, nesneler)` | light linking |
| `malzeme(ad, renk, puruz=.6, metal=0, isik=0), cam(ad, ...), cam_sekme(n=16)` | material; glass or liquid; more bounces for glass |

## Engine, color, frames · `isikrender.py`

| Call | Meaning |
|---|---|
| `eevee(kalite='deneme')` | `'deneme'` test, `'son'` final |
| `cycles(kalite='deneme', gpu=True)` | `'deneme'`, `'sunum'` (presentation), `'son'`; returns the device |
| `renk(gorunum='AgX', bakis='AgX - Medium High Contrast', ev=0)` | view transform, look, exposure |
| `cek(yol, ham=False), tek_tek(st, klasor)` | render a PNG; each light alone |
| `toon(nesneler), toon_malzeme(ad), cizgi(o, kalinlik)` | cartoon setup, material, outline |
| `oyun_isik(nesneler), oyun()` | rough Unity preview |

## Outdoors · `cevre.py` (`from cevre import *`)

| Call | Meaning |
|---|---|
| `saat(ad, gunes_yon=-45, **degis)` | time of day: `gunduz` day, `gunbatimi` sunset, `gece` night, `puslu` hazy; `degis` overrides `gok`, `gecis`, `gunes`, `mist`, `ev` |
| `gokyuzu(yuk=35, yonu=0, guc=.12), gecis(duraklar, guc=1, yildiz=0)` | physical sky; gradient sky |
| `gunes(yuk, yonu, oran=1, K=5800, aci=.53), nokta(ad, yer, d, oran=1, K=2700)` | sun; point lamp |
| `ufuk_rengi(az=None)` | horizon color for the haze |
| `sis_kutusu(boyut, merkez, taban, yogunluk), huzme(yer, hedef, oran=4, spot=False)` | fog volume; light shaft |

## Compositor and presentation · `sunum.py` (`from sunum import *`)

| Call | Meaning |
|---|---|
| `kompozit(sis=None, parlama=0, esik=1, vinyet=0, keskin=0, gren=0)` | haze, bloom, vignette, sharpen, grain; also `golge`, `isikli`, `yalniz_isiyan` |
| `dondur(nesneler, st, klasor, kare=48), video(desen, cikti, fps=16)` | turntable frames; MP4 |
| `gorunus(nesneler, tur), aslina(nesneler)` | clay or wire view; restore |
| `gecis_kaydet(klasor, adlar, exr=False), gorunum_kaydet(yol, gorunum='AgX')` | save render passes; save with another view transform |

## Scene parts · `ornek_cevre.py` (`from ornek_cevre import dag`)

| Call | Meaning |
|---|---|
| `dag(m, r0, h, t, ad, yon=0, tam=False)` | mountain ridge: material, distance, height, seed, name. Default: only the half towards +Y; `yon` turns it (degrees, + = +X), `tam=True` full circle |
| `kur(), cek_saat(ad, L, mc, klasor)` | build the example scene; render one time of day |
