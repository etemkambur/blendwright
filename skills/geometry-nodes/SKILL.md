---
name: geometry-nodes
description: >-
  Use when something in Blender must stay adjustable or repeat by rule (geometry nodes, procedural, scatter, instances, SDF, simulation zone): scatter rocks, grass or trees on ground; fence, pipe, cable or rail along a curve; snow or moss cover; stairs, panels, bolts; fuse parts, generate rocks; sword trail, shock ring, shield, vortex, explosion meshes; fracture a wall; bake VAT or flipbook. Also for an empty node tree result, an empty FBX, "doesn't support IDProperties", or old Geometry Nodes code failing in Blender 5. Organic form is blendwright:sculpt; hand-built hard surface is blendwright:hard-surface; skeletons are blendwright:rig. Turkish: geometry nodes, geometri düğümleri, prosedürel, zemine taş ot ağaç dağıt, eğri boyunca çit boru kablo, kar ya da yosun örtüsü, merdiven, kaya üret, kılıç izi, duvar kır, VAT pişir, sonuç boş, FBX boş çıktı.
---

# Geometry Nodes by code

> **Language:** reply in the language the user writes in. If that is Turkish, read [SKILL.tr.md](SKILL.tr.md) and `references/tr/` instead (same content) and stop here.

Build the node tree with Python, run it in the background, measure the result, look at its render, deliver it to the game. Rule: **an empty or broken result usually raises no error; measure and look at every tree.** Tried in Blender 5.3.1. Outputs were also measured in Unity 6 URP (settings in `g6-cikis.md`).

## Decide first

| Situation | Way |
|---|---|
| A setting will change later, the same tool will be used in many places | Geometry Nodes |
| Scattering, laying along a curve, simulation, SDF | Geometry Nodes |
| One-off object, measurements given by hand | plain Python / bmesh |
| Place-specific art decisions such as a face or scales | blendwright:sculpt |
| A ready tree is in the list below | **do not build a new one**, change its input |

## Ready tools (`scripts/`)

| Job | Tree | Details |
|---|---|---|
| Scatter on ground, 3 layers, path and building left clear | `dagit.dagit_agaci` | `references/g2-dagitim.md` |
| Fence, pipe, hanging cable, rail | `egri.cit_agaci`, `boru_agaci`, `ray_agaci` | `g3-egri.md` |
| Hanging rope bridge: length, sag, plank count stay adjustable | `ornek_kopru.kopru_agaci` | `scripts/ornek_kopru.py` |
| Plank boardwalk, walkway along a curve | `iskele.iskele_agaci` | `g3-egri.md` |
| Snow, dust, moss | `yuzey.birikme_agaci` | `g4-yuzey.md` |
| Waving flag, spreading ice | `hareket.bayrak_agaci`, `yayilma_agaci` | `g5-hareket.md` |
| Spiral/straight stairs, bolted panel | `hizala.merdiven_agaci`, `panel_agaci` | `g7-matris-topoloji.md` |
| Fusing parts, rocks | `sdf.kaynastir_agaci`, `kaya_agaci` → `oyuna` | `g8-sdf.md` |
| Sword trail, ring, shield, vortex, explosion | `vfx.*_agaci`, `mat_vfx` | `g9-vfx.md` |
| Fracture, drop, bone animation | `kir.kir_agaci`, `parcala`, `dusur`, `kemige` | `g10-yikim-vat.md` |
| VAT, flipbook | `doku.vat_yaz`, `flipbook` | `g10-yikim-vat.md` |
| FBX, LOD, collision, Unity placement list | `disari.*` | `g6-cikis.md` |

Shared files: `gn.py` (building, checking, measuring), `cek.py` (quick render), `uc_deger.py` (testing). See the input names with `print(list(girdiler(agac)))`. Function names, arguments and their meanings: `references/api.md`.

**If the user writes in English, call `dil('en')` right after `from gn import *`, before building any tree.** Input names, panels, tooltips, frame labels and modifier warnings are then English (table: `gn_en.py`); `girdi` and `uret` take the English name (`Plank_width`) and still accept the Turkish one, so the Turkish names in the references keep working. Function names and console messages stay Turkish. The default is Turkish.

The bridge runs as it is: `python "<skill>/scripts/blender_sira.py" -- --factory-startup --python-exit-code 1 -P "<skill>/scripts/ornek_kopru.py" -- <folder> en` writes `kopru.blend`, `SM_Kopru.fbx` and `kopru.png`.

## Running

Never touch a Blender window the user has open; work on a copy in the background. Background process, shared queue:

```bash
python "<skill>/scripts/blender_sira.py" --bekle 1500 --sure 240 -- --factory-startup --python-exit-code 1 -P is.py
```

`-b` and `-t 4` are added by themselves. Use `--agir` for Cycles, simulation and long renders. Collect several jobs into one launch. `blender_sira.py` finds Blender through the `BLENDER_EXE` variable, then PATH, then the usual install folders. On Windows use `py -3` if `python` is missing. On Windows jobs queue (at most 3 at once, heavy 1); on macOS/Linux they run directly.

`is.py` is your job script:

```python
import sys; sys.path.insert(0, r'<skill>/scripts')
from gn import *; from cek import *; from disari import *
import egri as eg                                  # do not shadow the gn.egri function
temiz()
yol = egri('Yol', [(0,0,0), (0,0,2), (3,0,2)])
m = mat('M_Metal', (.5,.52,.55), .4, .6)           # do not leave it without a material: an empty slot counts as a problem
o = uret(eg.boru_agaci(), 'Boru', Eğri=yol, Yarıçap=.16, Dirsek=.45,    # _ instead of a space
         Boru_malzemesi=m, Flanş_malzemesi=m)
print(olc(o))                                      # triangles, instances, warnings
Sahne(640, 480).cek('C:/.../boru.png', [o])
s = hazirla(pisir(o, 'SM_Boru')); print(denetim(s, kapali=True))
once = {s.name: ozet(s)}; fbx_yaz([s], 'C:/.../SM_Boru.fbx'); print(geri_oku('C:/.../SM_Boru.fbx', once))
```

## Order

| Stage | To do | Pass criterion |
|---|---|---|
| 1 Estimate | instances × triangles, area / spacing², voxel count | At most 1–2 M triangles in the scene |
| 2 Build | `Agac` + `bolum` + `bitir` | `denetle` did not stop |
| 3 Measure | `olc(ob)` | `uyari` empty, triangles as expected |
| 4 Look | `Sahne.cek`, **open** the image, criticize, fix | At least 2 rounds |
| 5 Stress | `uc_deger.tara(ob)` and an empty mesh | No crash, NaN or blow-up |
| 6 Export | `pisir` → `hazirla` → `denetim` → `fbx_yaz` → `geri_oku` | `SORUN` empty, `AYNI` |

## When writing a new tree

Copy the example at the top of `gn.py`. Fields are written with operators: `+ - * / ** %  < >  & | ~  .x .y .z`.

- Python `if`, `and`, `or` do not work on a field: `a.sec(koşul, doğru, yanlış)` (condition, true, false), `&`, `|`, `~`. Test for empty with `is None`.
- Do not write node names from memory: `references/dugumler.md` or a `d.inputs` dump.
- A menu value is the UI text: `'Length'`, `'Z Up'`; not `'LENGTH'`.
- Give every input a minimum, maximum, unit and short description. Put a limit on count and resolution inputs **inside the tree** too.
- `a.rast` gives a different number **per point** (ID = index). For one number shared by a whole rail or post pass `kimlik=0`. Linked to a single-value input, a per-point number stops the build with `gecersiz bag ...` (invalid link), for example `ShaderNodeCombineXYZ.Vector (VECTOR) -> GeometryNodeCurvePrimitiveLine.Start (VECTOR)`.
- Write UVs before sampling, bending and joining.
- If the geometry is going to change, `yakala` (capture) the value you need first. The pattern for laying parts along a curve and bending them: `bol` → `yakala` → `ornekle` → `gercek` → `SetPosition` with the captured value. Working example: `scripts/iskele.py`.
- For curve jobs use the `egri.py` helpers: `bol(a, eğri, aralık)`, `govde(a, yol, kesit, karo)` (capped shell with UVs), `supur`, `kapak`, `zemine`. `govde` and `supur` take `olcek` (profile scale, for example a rope radius); UV is computed from the unscaled profile (set the repeats around it with `tur`).
- `a.profil` takes only a constant number. For a section whose size comes from an input, make a unit profile and scale it with `SetPosition`.
- Do not stay silent on bad input: `g = a.uyari(koşul, 'ne yapmalı', g)` (condition, what to do); the text shows in the `olc` output.
- Give an outer field to a Repeat inside a For Each as an input item.
- Name the sections in the user's language; the user should be able to open the tree and read it. In a tree that must work in both languages write Turkish names and add their English to `gn_en.py`.

Basic concepts and the 4.x → 5.3.1 differences: `references/g1-temel.md`.

## Symptom → fix

| Symptom | Cause | Fix |
|---|---|---|
| Result empty, no error | field linked to a single-value input, or a link across nested zones | `denetle(t)`; pass the link as an item |
| FBX empty | instances not realized | `a.gercek(g)` or `unity_yaz` |
| `doesn't support IDProperties` | old `m["Socket_2"]` | `girdi(ob, Ad=…)` |
| `ReferenceError` while reading geometry | geometry set not kept | keep `gs = …evaluated_geometry()` in a variable |
| Value changed, same result | no update or an old cache | use `girdi`; in a simulation go back to frame 1 |
| No UVs | wrong type/domain | `a.uv(...)` (FLOAT2 + CORNER) |
| Mask color shifted | FBX sRGB | `colors_type='LINEAR'` |
| Pipe always thick | Set Curve Radius has no effect | Curve to Mesh `Scale` |
| One strip of reversed texture on a tube | closed profile | open arc + UV + merge |
| Stray plants on the path | mask in density | delete on points |
| Instances randomly rotated | only one axis given | Axes to Rotation |
| SDF empty | SDF node after Math | change the order |
| Rock looks like a potato | noise only | plane cuts, narrow shading angle |
| Cracks visible on an unbroken wall | normals recalculated | current `kir.py` (corner normals are carried) |
| Pieces do not move | force small against the weight, many pieces fixed | raise the force, fix fewer |
| Simulation empty | frames skipped | `ilerlet(son)` |

## Limits

- Tried in Unity 6 URP: FBX files, LOD, placement list (445 instances, difference at most 0.23 mm), destruction clip (0.001 mm), VAT (0.0001 mm), flipbook slices. **Not tried in Unity:** Shader Graph effects, particle system, vertex color, Forward+/Deferred.
- There are no tree/plant models here; scattering spreads ready models.
- Rope bridge: no LOD, no collision, not tried in Unity; both ends at the same height and straight along X; the FBX carries flat colors and vertex color, no textures.
- No liquid, smoke, cloth or rigid VAT.
- Known flaws: an effect gap at the top of the shield, ice crystals are straight spikes, the moss edge is broken, the lower edge of a flat rock is jagged. Closed loop curves, concave panels and 100 thousand+ points were not tried.
- `uc_deger.tara` stresses the inputs one by one. In a tree that uses a curve, try these by hand: S, closed loop, 90° corner, tight turn, slope, a 10 cm curve, a two-part curve.
- Moss is heavy (13 thousand triangles on one roof in a test); decimate with `oyuna` before giving it to the game.
- There is no ready tool for ground (terrain); build it with plain Python.
- Do not put a tool into a game project before the user has approved it.

## Script messages

| Turkish output | Meaning |
|---|---|
| `BOS cikti` | the result is empty |
| `yuz yok` | no faces |
| `ornek gercek degil` | instances are not realized; realize or use `unity_yaz` |
| `ucgen, sinir` | triangle count is over the limit |
| `gecersiz bag` | invalid link between nodes |
| `alan if/and/or icinde kullanilamaz` | a field cannot be used in `if/and/or`; use `& \| ~` and `a.sec(...)` |
| `boyle dugum yok` | no such node |
| `eslesme; acik soketler` | socket name matched zero or several sockets; the enabled sockets follow |
| `yok; var:` | no such input; the existing ones follow |
| `sinir disi, ... yapildi` | value out of range, clamped to the shown value |
| `deneme, ... bulgu` | number of trials and findings (`uc_deger.tara`) |
| `SORUN` / `AYNI` | problem list from `denetim` / FBX read-back is identical |
| `acik kenar`, `yuzler ters`, `malzeme yuvasi bos`, `UV yok` | open edges, inverted faces, empty material slot, no UV |
| `sifir alanli ucgen`, `basibos nokta`, `sonsuz/NaN konum` | zero-area triangles, loose points, infinite/NaN positions |
| `dosyada yok` | object missing in the FBX file |
| `kose sayisi degisiyor` | vertex count changes, VAT is not possible |
| `bos ornek atlandi`, `eksi olcek` | empty instances skipped, negative scale |
| `kaydedildi` | saved |
| `SIRA: ... sure asildi` / `yer acilmadi` | queue: time limit exceeded, raise `--sure` / no free slot, retry later |
