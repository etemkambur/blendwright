# API glossary

Names are Turkish. `a` is an `Agac`, `ob` an object, `t` a tree. Also: `ad` name, `tip` type, `yol` path, `tohum` seed, `malzeme` material. The ready trees are listed in `SKILL.md`.

## Trees · `gn.py` (class `Agac`, here `a`)

| Call | Meaning |
|---|---|
| `Agac(ad, girdi=(), cikti=(), arac=False)` | new tree (`agac` = tree). Inputs: a panel name (ending in `-` = closed), or `(name, type, default, min, max, subtype, tooltip)`; `cikti`: extra outputs `[(name, type)]`; `arac`: node tool |
| `a.bolum(ad)` | `with` block: a frame (section) with its own Group Input |
| `a[ad]` | group input |
| `a.n(tip, gir=None, **oz)` | any node; `tip` without the prefix, `gir` inputs, `oz` node properties. `d[...]` picks another output |
| `a.ver(d, k, v)` | set or link input `k` of node `d`; stops on an invalid link |
| `a.bitir(geo, **cikti)` | link the output, check (`denetle`), lay out; returns the tree |
| `a.grup(agac, gir=None)` | another tree as a group node |

## Fields and math · `gn.py`

| Call | Meaning |
|---|---|
| `a.konum, a.sira, a.normal, a.zaman` | position, index, normal, scene time |
| `a.m(op, *g)` | Math node |
| `a.v(op, x, y=None, sc=None)` | Vector Math node |
| `a.kiyas(op, x, y)` | Compare; also `<`, `>`, `<=`, `>=` and `x.esit(y)` (equals) |
| `a.xyz(x=0, y=0, z=0)` | Combine XYZ |
| `a.sec(koşul, doğru, yanlış=None, tip=None)` | Switch: condition, value if true, value if false |
| `a.aralik(x, b, c, d=0, e=1, tip='LINEAR')` | Map Range from `b..c` to `d..e` |
| `a.kar(f, x, y, tip=None)` | Mix |
| `a.en_az(*g), a.en_cok(*g)` | minimum, maximum |
| `a.rast(x, y, tohum=0, kimlik=None, tip='FLOAT')` | Random Value: min, max, seed, ID. Per point unless `kimlik=0` |
| `a.gurultu(yer=None, olcek=1, ayrinti=2, w=None)` | Noise Texture around zero (not normalized): position, scale, detail, 4D value |
| `x.x, x.y, x.z, x.boy, x.birim, x.nokta(y), x.capraz(y)` | vector components, length, normalize, dot, cross |

## Geometry · `gn.py`

| Call | Meaning |
|---|---|
| `a.oku(ad, tip='FLOAT')` | Named Attribute (read) |
| `a.yaz(geo, ad, deger, tip='FLOAT', alan='POINT', secim=None)` | Store Named Attribute (write); `alan` is the domain |
| `a.uv(geo, deger, ad='UVMap')` | write a UV map (FLOAT2 + CORNER) |
| `a.renk(geo, r=0, g=0, b=0, al=1, ad='Col', alan='CORNER')` | write a color attribute |
| `a.yakala(geo, alan='POINT', **k)` | Capture Attribute; `k`: `name=(type, field)`; returns `(geometry, values)` |
| `a.at(deger, idx, alan='POINT', tip=None)` | Field at Index |
| `a.nesne(ob, ornek=False), a.koleksiyon(c, ayri=True)` | Object Info, Collection Info (RELATIVE) |
| `a.birlestir(*g), a.ornekle(nokta, ornek, **k), a.gercek(g)` | Join Geometry, Instance on Points, Realize Instances |
| `a.malzeme(g, m, secim=None)` | Set Material |
| `a.yumusak(g, aci=None)` | shade smooth; edges above `aci` (radians) stay sharp |
| `a.kutu_uv(g, karo=1, ad='UVMap')` | box projection UV, `karo` = metres per 1 UV |
| `a.profil(P, kapali=True)` | cross-section curve from a list of constant corners |
| `a.uyari(kosul, yazi, g)` | show warning `yazi` on the modifier when `kosul` is true; returns the geometry |
| `a.tekrar(sayi, **ogeler), a.simulasyon(**ogeler)` | Repeat and Simulation zones; `z.bitir(...)` closes them |

## Running and measuring · `gn.py`

| Call | Meaning |
|---|---|
| `dil(d)` | `'en'`: trees built afterwards have English names, tooltips, frames and warnings (`gn_en.py`); `'tr'` is the default |
| `uret(t, ad, veri=None, **k)` | new object with tree `t` as modifier; keyword = input name, `_` for a space |
| `girdi(ob, **k)` | set inputs; out-of-range numbers are clamped; a string on a number input is an attribute name |
| `girdiler(t)` | inputs of a tree, by name |
| `olc(ob), uyarilar(ob), ucgen(me)` | counts and warnings (dict), modifier warnings, triangle count |
| `pisir(ob, ad=None, en_cok=1_000_000, yuvalar=None, bagla=True)` | bake the result into a new mesh object; `en_cok` = triangle limit, `yuvalar` = material slots, `bagla` = link to the scene |
| `egri(ad, P, tip='POLY', kapali=False, yaricap=None)` | curve object from points (`yaricap` is not used) |
| `temiz(), kaydet(yol), denetle(t)` | empty scene; save the .blend; check a tree |

## Curve helpers · `egri.py`

| Call | Meaning |
|---|---|
| `bol(a, c, aralik)` | resample each spline into a whole number of pieces of about `aralik` |
| `supur(a, yol, kesit, karo, tur=None, olcek=1)` | sweep a profile along a path, with UV; `tur` rounds U to whole repeats |
| `kapak(a, yol, kesit, karo, olcek=1)` | flat caps at both ends |
| `govde(a, yol, kesit, karo, tur=None, olcek=1)` | `supur` + `kapak`, one closed shell; UV is computed from the unscaled profile |
| `zemine(a, g, zemin, pay=0, yumusat=0)` | drop geometry onto a ground object |

## Picture, test, export · `cek.py`, `uc_deger.py`, `disari.py`

| Call | Meaning |
|---|---|
| `Sahne(en=640, boy=480).cek(yol, O=None, yon=(1,-1.4,.8), yakin=1)` | quick EEVEE picture of the objects `O`; `yon` = view direction, `yakin` = zoom |
| `mat(ad, renk, puruz=.7, metal=0, isik=0), mat_col(ad, taban, R, G, B), mat_izgara(ad)` | plain material; material mixed by vertex color; UV checker |
| `tara(ob, tavan={}, atla=())` | push every input to its extremes; `tavan` caps a value, `atla` skips inputs |
| `denetim(o, uv=True, kapali=False), hazirla(o)` | counts + `SORUN` (problem) list; triangulate |
| `carpisma(o), seyrelt(o, ucgen, ad)` | convex collision mesh; LOD by Decimate |
| `fbx_yaz(O, yol, hareket=False), ozet(o), geri_oku(yol, once)` | write FBX; summary before writing; read back and compare (see `g6-cikis.md`) |
| `unity_yaz(nesneler, yol)` | instances as a Unity placement list (JSON) |
