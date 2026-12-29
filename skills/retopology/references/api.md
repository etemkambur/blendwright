# Calls an example needs

Module in the section title; all are in `scripts/`. `F` = `Form`, `K` = `Kafes`, points are numpy 3-vectors in metres. Import: `from retopo import *; from uv import *; from pisir import *; from goruntu import Goruntu`.

## retopo.py: form and sampling

| Call | Meaning |
|---|---|
| `yukle(blend, ad)` | opens the file, returns a world-space copy of object `ad` with modifiers applied |
| `Form(o)` | source surface; `.boy` box diagonal, `.olcek` = `boy`/2 |
| `F.isin(p, d, uz=9.)` | ray from `p` along `d`: (point, normal, distance) or None |
| `F.yakin(p)` | nearest surface point: (point, normal, distance) |
| `halka(F, c, yon, bas, n, bas_i=0., sik=96, esit=.7, tavan=2.2)` | `n` points on the section through `c` perpendicular to `yon`; point `bas_i` looks towards `bas` |
| `yarim_halka(F, z, y0=0., n=8, sapma=lambda t: 0., esit=.75, sik=64)` | horizontal half section of an upright body: `n`+1 points, front to back |
| `orta_halka(F, c, yon, bas, n=8, tavan=1.35, esit=.7)` | +X half of a ring across x=0: 0 towards `bas`, `n` opposite |
| `bir(a), V3(x, y, z)` | unit vector, point |

## retopo.py: cage

| Call | Meaning |
|---|---|
| `Kafes(ayna=True)` | empty cage; with `ayna` only the +X half is built |
| `K.n(ad, p=None)` | number of the named point (made or moved if `p` given) |
| `K.p(i), K.yuz(*i)` | position of point `i`; add a face |
| `K.govde(R, delik=())` | weaves stacked half rings; `delik` = [(ring, column)] leaves 2×2 holes, returns their 8-point rims |
| `K.boru(bas, halkalar, on, hizala=False)` | tube from existing ring `bas` through the point lists; returns all rings |
| `K.kapak(H, F, on, yon, a=None)` | closes a ring with a quad grid; returns the grid |
| `K.yarim_kapak(H, F, on, yon)` | closes a half ring (top, bottom); returns grid `G[column][row]` |
| `K.orta_uzuv(G, H, on, F, uc)` | limb on the midline (tail) from a `yarim_kapak` grid |
| `K.otur_halka(kok, H)` | moves an existing ring onto the points `H` |
| `K.dik(*yol)` | marks a seam path through adjacent points |
| `K.nesne(ad)` | mirrored mesh object |

## retopo.py: versions

| Call | Meaning |
|---|---|
| `bol(o, ad)` | one Catmull-Clark subdivision, seams kept |
| `surumler(lod0, lod1, F, tur=24, dar=None, kirisik=None, kilit=None, uz=None)` | relaxes `lod0`, gives `lod1` its points and snaps both |
| `denetle(o, F, ad='', dar=None, sinir=None, acik=False)` | prints measurements, returns the list of problems; `sinir` in mm |

## uv.py

| Call | Meaning |
|---|---|
| `ac(o, yontem='MINIMUM_STRETCH', cozunurluk=2048, pay=8, tur=60)` | unwrap along seams and pack; `pay` = padding in pixels |
| `uv_denetle(o, cozunurluk=2048, pay=8, resim=None)` | prints UV statistics, returns problems |
| `uv_tasi(lod0, lod1)` | copies UVs to the far version |

## pisir.py

| Call | Meaning |
|---|---|
| `hepsi(low, high, klasor, ad, boy=2048, ao_ornek=48, uzak=None, renk=None)` | triangulate, bake normal + AO (+ base colour if `renk`), check, save PNGs |
| `pisir_renk(low, high, klasor, ad, boy=2048, nitelik='Renk', kf=None, ornek=4)` | base colour alone |
| `fbx_yaz(yol, nesneler, gom=False)` | game FBX of those meshes |

## goruntu.py

| Call | Meaning |
|---|---|
| `Goruntu(klasor, o, px=800)` | image maker framed on object `o` |
| `G.tel(o, ad, *kad, kol=3)` | wire sheet of an untriangulated mesh |
| `G.kiyas(form, low, doku, ad, *kad)` | form, flat mesh and textured mesh side by side; `doku` = the name given to `hepsi` |
| `G.kadraj['el'] = (yon, hedef, genislik)` | own framing; ready ones `on` `arka` `yan` `ust` `alt` |

This `Goruntu` is not the one in blendwright:sculpt's `sahne.py` (other constructor, method `cek`); its lights stay in the scene, remove `G.isik` objects before rendering with the other one. The curve helper `egri(K, n)` is in blendwright:sculpt's `scripts/heykel.py`.
