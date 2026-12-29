---
name: retopology
description: Use when turning a sculpt or a dense model into a clean game mesh in Blender by Python code - retopology, retopo, low poly, LOD, UV unwrap, seams, normal map and AO baking, high to low - or the user says "make this game ready", "reduce the polygon count", "unwrap the UVs", "bake it". Also for dark oval patches or black dots in a bake, mixed-up surfaces between fingers, armpit creases, a twisted arm mesh, overlapping UVs, visible seam lines, an angular silhouette. Turkish - "bunu oyuna hazırla", "poligonu düşür", "UV'sini aç", "bake al", "retopo yap". For sculpting the form use blendwright:sculpt; for hard surfaces such as weapons and machines use blendwright:hard-surface.
---

# Retopology, UV and baking by code

> **Language:** reply in the language the user writes in. If that is Turkish, read [SKILL.tr.md](SKILL.tr.md) and `references/tr/` instead (same content) and stop here.

A game mesh from a dense form: cross-section rings → named cage → subdivide once → snap to the surface → seams and UV → bake normal + AO (base colour optional). The cage itself is the far version, the subdivided one the near version; both use one texture set. Rule: **choose the loops through the joints by hand, let the code fix the spacing.** Relaxing does not fix a wrong connection.

## Getting started

Never touch a Blender window the user has open; use a background process. Only read the source sculpt, work on a copy.

```bash
blender -b -t 8 --factory-startup --python-exit-code 1 -P is.py -- "C:/.../cikti"
```

- If `blender` is not on PATH, or other Blender work is running in the background: `python <skill>/scripts/blender_sira.py -- --factory-startup --python-exit-code 1 -P is.py -- ...`. It looks for Blender in the `BLENDER_EXE` variable first, then PATH, then the usual folders. On Windows use `py -3` if `python` is missing.
- `scripts/ornek_basit.py`: a small standing creature, the whole chain (~20 s). **For a biped, start by copying this.**
- `scripts/ornek_dortayak.py`: horizontal body, four legs, ears, tail (~40 s). **For a quadruped, copy this**; not tried on birds and fish. Not approved yet.
- `scripts/ornek_govde.py`: the tested and approved human body; its input is `examples/form.blend` in the repository root. Take the hand, finger, shoulder, groin and foot connections from it; it is the quality bar.
- `scripts/ornek_kaplumbaga_oyun.py`: sea turtle, flat flippers, shell rim loop, base-colour bake, separate eyes, FBX; its input is the file written by `scripts/ornek_kaplumbaga.py` of blendwright:sculpt. **For flippers, a shell or a painted sculpt, copy this.** Not approved, not tried in Unity, not bent with a skeleton, and not clean: it reports 5 problems, mostly at the front flipper root and in the far version (listed in its docstring).
- `scripts/retopo.py` mesh, `uv.py` UV, `pisir.py` bake and FBX, `goruntu.py` images. The docstrings at the top of the files show the usage; the calls an example needs are listed in `references/api.md`. `goruntu.py` and blendwright:sculpt's `sahne.py` both have a `Goruntu` class and they are different: do not import both. The curve helper `egri` is in blendwright:sculpt's `scripts/heykel.py`. The examples import the library by full path; your copy works in the job folder.
- **Real form:** in place of the form section of the example, `form = yukle(r'...\sculpt.blend', 'Nesne')`. It gives a copy with modifiers and location applied, and reports open edges.
- **For ring counts and pole placement on parts such as head, face, hand** see `references/akis.md`.

## Order

| Stage | What to do | Pass criterion |
|---|---|---|
| 1 Form | One piece, closed, scale applied, metres, x=0 symmetry. Eyes, teeth, clothing as separate objects | 0 open edges; joint points written down |
| 2 Cage | Standing body `yarim_halka`, horizontal body `orta_halka`; `govde` weaves both; limb `halka` + `boru(hizala=True)`; end `kapak`, `yarim_kapak` | In the wire image the rings cross the joints straight, no twist |
| 3 Versions | `nesne` → `bol` → `surumler` → `denetle` | `SORUN YOK` or every remaining place seen close up and written down |
| 4 UV | `dik(...)` on the cage, `ac`, `uv_denetle`, `uv_tasi` | 0 overlaps, scale ratio < 2 |
| 5 Bake | `hepsi(low, form, klasor, ad, 2048)`; painted sculpt: add `renk='Renk'` | Bake without problems and the `kiyas` (comparison) image resembles the form |
| 6 Bending | Elbow, knee, shoulder, hip bent 90° | Volume does not collapse |

Stage 6 needs a skeleton; it was tried on the approved body, the mesh bent correctly except at the groin. Do not say "ready for animation" before bending it.

## Cage rules

- **The lower edge of the arm hole should be slightly below the armpit, on the torso** (6% of body height in the example). If it is right in the fold, the vertex sticks to the arm and makes a web-like bridge; if it is above, creases appear. Measure the armpit from the form: the highest point of the gap between arm and torso. Scan a few values in a loop without baking and choose with `denetle`.
- **Thighs should be separate up to the groin.** If they are stuck together in the sculpt, the groin vertex stays low and stretches like a web when the leg opens. Separate them in the form or raise the groin vertex by hand (4.5 cm on a 1.7 m body); before the bake.
- **Matching edge counts must be equal.** Limb circumference 8 or 10, half torso 8, finger 4 (twice that after subdividing). A half ring needs a multiple of 4 segments, a cap needs an even number of vertices.
- **At least 3 loops per joint:** the bend line and both sides of it.
- **A small ring near the end:** at paw, ear and tail tips put one more ring between the last joint and the tip; otherwise the tip stays pointed in the far version.
- **Twist:** pass `hizala=True`. If you order by hand, all rings should start from the same side and turn the same way.
- **The ray should stay on its own limb:** `halka(tavan=...)` cuts a ray that runs far. 1.35 at the shoulder section, 2.2 on a limb.
- **Do not put detail into the mesh.** Muscle lines, veins, scales go to the texture; what shows in the silhouette goes into the mesh.
- **Asymmetric part:** `Kafes(ayna=False)`.

## Horizontal body (quadruped)

`yarim_halka` only cuts horizontally; on a horizontal body the ring wraps from nose to tail and gives no error. Instead:

1. `orta_halka(F, (0,y,z), (0,1,e), OZ)`: a half section perpendicular to the body, 0 back, 8 belly. `e` tilts the section perpendicular to the neck. Its `tavan` (default 1.35 × the median ray) clips rays that run into a leg; on a wide, flat section (shell, ray, flat fish) it also clips the sides: raise it (`tavan=9`) and ray a copy of the form without limbs.
2. `K.govde(R, [(halka_no, ilk_sütun), ...])` (ring number, first column): weaves the torso, opens a hole of 2×2 cells for each limb, gives the 8-vertex root ring. The hole reaches from one ring before to one ring after; those three rings should cover the width of the limb.
3. A leg root is a slanted ring: from the inner fold under the belly to the outside of the shoulder or hip. Its inner end should be slightly inside the fold, above the belly.
4. A limb on the midline such as tail or trunk: `K.orta_uzuv`, with `n=4` half rings. `K.boru` is not used on the midline.
5. Seams: chin and belly midline, neck ring, limb roots, a short link from each hole to the belly line. The back stays without a seam.

## Flippers, shell and separate eyes

Taken from `scripts/ornek_kaplumbaga_oyun.py`.

- **Torso rings:** ray them on a copy of the sculpt **without** flippers, or the rays run out along the flipper.
- **Shell rim loop:** sample a dense half section (`orta_halka(..., 64, tavan=9, esit=0)`), make the widest point vertex 4, and space 0–4 and 4–8 by arc length. Every ring then has a vertex on the rim.
- **Flipper:** open the hole at column 4 (`(ring_no, 4)`), so its root sits just under the rim. Rings along the flipper's centre line with `halka(F, c, tangent, (0,0,1), 8, tavan=3.0, esit=.6)`, then `boru(hizala=True)` and `kapak`. Put one ring close outside the rim, or one face cuts across it.
- **Shell seams:** one seam along the rim from nose to tail (`K.dik(*[r[4] for r in R])`, continued through both end caps) makes the top of the shell one island. On a flipper: the root ring plus its leading and trailing edge.
- **Far version on thin parts:** if the snap turns or folds a face, `surumler` tries shorter snap distances and keeps the best.
- **Separate eyeballs:** they do not go through the bake. Make a low UV sphere (16×10, far 10×6), project the UVs flat along the gaze, send the back half to one white texel, draw a small texture (iris, pupil, catch light, 256 px), give it its own material, and join the eyes into each version **after** the bake (two material slots). Export with `fbx_yaz`.

## Snapping to the surface

Region functions given to `surumler`: take a +X vertex, return True/False; applied to the other half automatically.

| | Where | What it does |
|---|---|---|
| `dar` | Touching fingers, toes | Does not look far; the vertex does not jump to the neighboring finger. Distance and creases are not measured in this region, **look by eye** |
| `kirisik` | A deep fold such as the armpit | Smooths without pulling back to the surface. First fix the place of the loop, apply to what remains. **Leave the hand out**, it crushes the base of the thumb |
| `kilit` | Lip edge, eyelid | The vertex does not move along, only snaps to the surface |

## UV

- Seams must separate the whole part: a ring at the limb root + one lengthwise line on the inner side. Torso front/back from the side, hand back/palm, foot top/sole.
- No seams across the face, middle of the chest, back of the hand and front of the shin.
- Method `MINIMUM_STRETCH`: scale spread on the body 0.84–1.18; `ANGLE_BASED` gave 0.50–1.51.
- Where there is a hard edge there must be a seam too.
- `uv_tasi` works because the far version's vertices are the first vertices of the near version. If vertices are inserted or merged in between it breaks; finish those first.
- Target density (suggestion): third person 512–1024, first person hand 1024–2048 pixels/m.

## Bake

- `hepsi` builds a cage that swells per vertex. A fixed offset loses on both sides: if small, the ray starts inside the form (dark oval patch), if large it hits the neighboring finger.
- `hepsi(..., uzak=lod1)` triangulates both versions and gives them the same material. **These triangulated meshes go to Unity;** if triangulated again the shading shifts. For a wire image take a copy before the bake.
- Output: `Ad_normal.png` and `Ad_ao.png` at half size. Only the normal is connected to the Blender material; AO goes into the Occlusion slot in Unity.
- Normal: 16 bit, Non-Color, +X +Y +Z. Unity uses this direction, do not flip the green.
- The far version is not baked separately, it takes the same texture.
- **Base colour (optional):** `hepsi(..., renk='Renk')` bakes that colour attribute of the form (blendwright:sculpt's `boya` names it `Renk`) into `Ad_basecolor.png` (sRGB) and connects it to the material. Without `renk` the paint is not carried over. Pack the images or keep them next to the `.blend`.
- **Game FBX:** `fbx_yaz(path, [lod0, lod1])`, after `hepsi` (the meshes are then triangulated): selected meshes only, `apply_scale_options='FBX_SCALE_ALL'`, `mesh_smooth_type='FACE'`, `use_tspace=True`, default axes (-Z forward, Y up), textures copied beside the file (`gom=True` embeds them).
- Other objects must be hidden from render, otherwise black areas appear in AO; `pisir` does this.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Dark oval patch with a sharp border | The ray starts inside the form | `kafes(...)`; do not give `cage_extrusion` by hand |
| Fingers mixed into each other | A vertex snapped to the neighboring surface | Make that region `dar` |
| Crease in the armpit | The hole edge is above the fold, or the form is really sharp there | Lower the ring; `kirisik` for what remains |
| Web or bridge in the armpit | Hole edge right in the fold, vertex stuck to the arm | Move the ring a bit further down, onto the torso |
| Wire spiralling on the arm | Rings start from different vertices | `hizala=True` |
| `ters bakan piksel` | A place with no counterpart, such as between fingers | `temizle` sets them to a flat normal; above 1% a problem is reported, look at that region |
| `N dortgen katlanmis` | Vertex squeezed in a narrow place | Look closely at the reported place; reduce the ring count or widen the spacing |
| `N acik kenar` | Missing face, or a middle vertex whose x is not 0 | Look at the reported place; if the mouth is open on purpose `denetle(acik=True)` |
| `isin bosa gitti` | Section center outside the form | Put the center inside the form |
| `dikis kenari agda yok` | Non-adjacent vertices given to `dik` | Write the vertices in between too |
| Script hangs for minutes | Writing `v.co` one by one and reading `v.normal` in a loop | `foreach_get` / `foreach_set` |
| Angular heel, fingertip | Too few rings; a texture does not fix the silhouette | Add a ring there |
| Triangle budget not met | The far version is the cage itself | Reduce the ring or circumference count; thin the cage for an in-between version |
| Faces turned or folded on a thin part (flipper, ear, leaf) in the far version | The far version's snap reached the other face | `surumler` retries with a shorter snap distance, keeps the best result and says so; if any remain, mark the part `dar` |
| Sides of a flat body cut off in the cage | `orta_halka` `tavan` | Raise it: `tavan=9` |
| Large deviation in the far version | A sparse mesh cuts a plump form | Up to 3% is normal; look at the silhouette |
| Pitch black image from behind | Fixed light | `Goruntu` rotates the light with the camera |

## Delivery

1. Read the output of `denetle`, `uv_denetle` and the bake. `SORUN YOK` only sees what is measured: the first check missed an armpit crease, the image caught it. **Open the `tel` (wire) and `kiyas` (comparison) images; add close framings for hand, armpit, groin, foot.**
2. Send the user the form | flat mesh | textured mesh comparison, the triangle counts and the remaining flaws.
3. FBX and Unity **after** approval. If the user asked for an FBX from the start, write it with the delivery, and say that it is not approved yet and not tried in Unity.
4. Add the user's correction to the table above as one row.

## Limits

- Left on the approved body: a few folded quads between the fingers, at the groin and toes; angular heel; in the far version a flipped face and a small UV overlap in the armpit.
- If eye socket and mouth are passed without loops, the face only gets texture detail; not enough if expressions are needed. A separate eyeball does not go into this chain, its UV is given by hand.
- A head was not tried with these tools. The body was bent with a skeleton and went into Unity. The face numbers in `references/akis.md` are from videos; not built by code.

## Script messages

| Turkish output | Meaning |
|---|---|
| `SORUN YOK` / `SORUN:` | no problems / problem: |
| `sirada N sn beklendi / waited N s in the queue` | `blender_sira.py` waited for a free slot |
| `yuz`, `UCGEN`, `dortgen %` | faces, triangles, share of quads |
| `kutuplar {3: .., 4: .., 5: ..}` | vertex count by number of edges (poles) |
| `fark ort / %95 / en cok` | distance of face centres from the form in mm: mean / 95th percentile / largest |
| `en/boy`, `simetri` | face aspect ratio, symmetry error |
| `UV ...: ada, doluluk, yogunluk, aci sapmasi, boy orani, ada arasi` | islands, fill, pixels per metre, angle distortion, scale ratio, gap between islands |
| `kafes: ort N mm, en cok M mm` | bake cage inflation: mean, largest |
| `karsiliksiz piksel duz normale cekildi` | share of pixels with no hit, set to a flat normal |
| `RENK: ... pisirildi` | base colour baked |
| `uzak surum: oturtma uzakligi kisaltildi` | the far version used a shorter snap distance because it jumped through a thin part |
| `TOPLAM` | total (final verdict of an example script) |
| `UYARI: once formu kapat` | warning: close the form first |
| `formun konum/donus/olcegi uygulanmamis` | the form's transforms are not applied, use `yukle()` |
| `isin bosa gitti, merkez formun disinda` | rays missed, the center is outside the form |
| `halka cift sayida nokta istiyor` | the ring needs an even number of vertices |
| `yarim halka 4un kati aralik istiyor` | the half ring needs a multiple of 4 segments |
| `butun noktalari x=0 olan yuz` | a face whose vertices are all at x=0 |
| `dikis kenari agda yok` | a seam edge is not in the mesh (vertices not adjacent) |
| `acik kenar` / `kirisik kenar` | open edge / creased edge |
| `dortgen katlanmis` | folded quad |
| `yuz forma ters bakiyor` | faces point against the form |
| `formdan N mm uzaklasan yuz` | a face N mm away from the form |
| `piksel ust uste` / `olcek farki buyuk` | overlapping UV pixels / large scale difference |
| `adalar cok yakin` | UV islands too close |
| `ters bakan piksel` / `AO'da genis siyah alan` | back-facing bake pixels / large black area in AO |
| `BAKE SORUN YOK` | bake finished with no problems |
