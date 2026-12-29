# Calls an example needs

Module in the section title; all are in `scripts/`. `h` = `Heykel`, `PN` = stroke path from `h.yol`, `r` = radius. Basic import: `from heykel import *; from sahne import *`.

## heykel.py

| Call | Meaning |
|---|---|
| `Heykel(obj, sim=True)` | sculpt wrapper, X symmetry; `h.v` vertices, `h.n` normals |
| `h.yol(K, yon=None, adim=.02)` | stroke path on the surface through points `K`; `yon` = ray direction |
| `h.cek(c, delta, r)` | grab |
| `h.uzat(yol, r0, r1, vox)` | snake hook: grows a limb, remeshes |
| `h.kil(PN, r, h, sert=.3, bas=None)` | clay strips; `h`<0 carves |
| `h.ciz(PN, r, h, bas=None)` | draw: round ridge or hollow |
| `h.sisir(PN, r, h, tur=6, bas=None)` | inflate |
| `h.yumusat(c, r, tur=5, guc=.5, PN=None, w=None)` | smooth a sphere (`c`,`r`), a path (`PN`,`r`) or weights `w` |
| `h.cizgi(PN, r, der, sik=.35, bas=None)` | crease; `der`<0 makes a ridge |
| `h.kivrim(PN, r, der, sik=.35, bas=None), h.keskin(PN, r, der, bas=None), h.kis(PN, r, guc=.25, tur=4)` | soft crease, sharp slit, pinch |
| `h.kazi(PN, r, guc=.8, tur=3, kip='kazi'), h.sirt(PN, r, aci=35)` | scrape / fill / flatten; two-plane ridge |
| `h.kes_duz(nokta, normal, vox), h.kes(cokgen, yon, vox, derinlik=20, ekle=False)` | cut by plane or polygon |
| `h.kilitle(PN, r, sert=.6, guc=1), h.ters(), h.ac(), h.maske(izler, r)` | protect, invert, clear; weights only |
| `h.ortustur(parcalar, kalinlik, geri=(0,1,0), us=1.3)` | overlapping scales; returns height per vertex |
| `h.ekle(parcalar, vox), h.remesh(vox), h.takim(PN)` | weld parts, voxel remesh, local frame at a point |
| `egri(K, n)` | `n` evenly spaced points on a Catmull-Rom curve through `K` |
| `yumusak(t), plato(t, sert=.5), sivri(t)` | falloff curves 1→0 |

## sahne.py: shapes and materials

| Call | Meaning |
|---|---|
| `temiz()` | empty scene |
| `nesne(ad, V, F)` | mesh object from points and faces |
| `kesit_govde(ad, G, n=90, m=72)` | closed loft along Y; `G` rows (y, z centre, half height, half width); returns object, `R` |
| `kure(ad, merkez, olcu, n=48)` | sphere or ellipsoid |
| `uzuv(ad, K, r, taban=None, n=40, m=72)` | round limb along `K` with radii `r` |
| `yassi(ad, A, B, C, E, bombe=0, t0=.12, t1=.075, n=40)` | flat part; root `A`-`B`, tip `C`-`E`; returns object, `P(u,v)`, direction, normal |
| `aynala(o), birlestir(L, ad)` | mirrored copy; join (last one is the main part) |
| `koordinat(o, f), kopya(h, ad), puruzsuz(o)` | edit coordinates, stage copy, smooth shading |
| `malzeme(ad, renk, puruz=.35, nitelik=None), boya(o, C, puruz=.33)` | material; per-vertex colour into attribute `Renk` |
| `goz(konum, R, bak, iris=.7, kabarik=.06, parilti=True, cift=True, renk=None, dikey=False)` | eyes as separate objects; returns a list |
| `kapaklar(merkez, R, N, ust=.54, alt=-.63, kalin=1)` | upper and lower lid tubes |
| `boru(v, Q, rad, sim=True), ss(x, a, b), mix(c, d, w)` | paint helpers: distance to a curve, smooth step, mix |

## sahne.py: images and check

| Call | Meaning |
|---|---|
| `Goruntu(klasor, en=720, boy=560)` | image sheet maker |
| `g.cek(ad, nesneler, acilar, renkli=False, kolon=2)` | one sheet `ad.png`; a view is (name, direction[, target, `kat`]); `kat`<1 moves closer |
| `UCCEYREK, YAN, ON, ARKA, UST` | ready view directions |
| `denetim(o)` | prints and returns vertices, parts, open edges, zero faces |

This `Goruntu` is not the one in blendwright:retopology's `goruntu.py` (other constructor, methods `tel` and `kiyas`).

## Human part modules

| Call | Meaning |
|---|---|
| `kafa_yuz.yuz_kur(tip='erkek', ...)` | whole head; returns `h,N`; see `references/kafa.md` |
| `erkek_yuz.erkek_yuz(govde={}, goz={}, asim=1.)` | male face; returns `o,N,c` |
| `goz_cevresi.goz_kur(h, tip='sade', iris=None, boyali=True, yer={})` | human eyes; returns `S,N` |
| `agiz.agiz_kur(h, tip='sade'), agiz.dudak_boya(h, D)` | mouth, lip paint |
| `kulak.kulak_kur(h, tip='sade'), burun.burun_kur(h, tip='sade', vox=None)` | ears, nose |
| `sac.Kafa(o), sac.sac_kur(Y, 'kisa'), sac.kas_kur(Y, 'dogal'), sac.sakal_kur(Y, 'tam')` | hair, brows, beard; each returns a list |
| `vucut.vucut_kur(tip='sade', m=4, asama=3, ad=None)` | body without head and hands; returns `h` |
| `el.el_kur(tip='sade', poz='rahat'), el.el_boya(h), el.sol_el(h)` | right hand, paint, mirror to left |

## arac.py

| Call | Meaning |
|---|---|
| `cokgen_alan(C, yon), bant_alan(K, en), ada(h), yalniz(h, x)` | select a region or a part |
| `kabuk(h, A), panel(h, A, t, pah, merkez), oluk(h, A, en, der, merkez)` | shell, plate, groove; see `references/arac.md` |
| `yasla(h, nokta, normal), dolgu(h, x), belirgin(h), ayir(h), geri(h, K), cek_bagli(h, c, delta, r)` | flatten, fill, boost, keep detail, pull one limb |
