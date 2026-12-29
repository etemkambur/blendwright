---
name: hard-surface
description: Use when modeling a flat, hard-surface object for a game in Blender with code (weapon, hand tool, machine, vehicle part, electronics, kitchen or ship item, grip, knife, weapon attachment), or when the user says "hard surface", "model the gun", "model the tool", "model it from the reference". Also when the model shows a grip like a block of wood, an angular flat-slab look, no resemblance to the reference, material lost after a cut, missing faces in Unity or a model that imports rotated. For organic forms (character, animal, rock) use blendwright:sculpt. Turkish: "sert yüzey", "silahı modelle", "aleti modelle", "referansa göre modelle", "kabza tahta gibi".
---

# Hard surface with code

> **Language:** reply in the language the user writes in. If that is Turkish, read [SKILL.tr.md](SKILL.tr.md) and `references/tr/` instead (same content) and stop here.

The model is a Python builder: dimension tables → volume from cross-sections → real cuts → bevels → fine detail. The same builder runs twice (near and far version). Rule: **do not build without measuring, do not move on without looking at the image.** The method passed user approval on 40 weapons of a game project; the user is the final judge.

## Getting started

Never touch a Blender window the user has open; work on a copy in the background. Files go into the project's own folder.

```bash
python "<skills>/hard-surface/scripts/blender_sira.py" --sure 900 --bekle 1500 -- --factory-startup --python-exit-code 1 -P is.py -- "C:/.../cikti"
```

`<skills>` is the folder that holds these skills. On Windows use `py -3` if `python` is missing. `blender_sira.py` looks for Blender in the `BLENDER_EXE` variable first, then on PATH, then in the usual folders; on Windows it queues the job (at most 3 at once, heavy 1), on macOS and Linux it runs directly.

- `scripts/ornek_klok19.py`: a pistol the user approved, start to finish. **Read it before starting a new job; copy its structure and take it as the quality bar.** Run it and look at its images.
- `scripts/sertyuzey.py`: the library. The description at its top shows usage.
- `scripts/foto.py`: measurements and overlay comparison from a photo (system Python).
- **If it goes to Unity** read `references/unity.md`; **if it is a weapon or attachment** read `references/silah.md`.

## Order

| Stage | What to do | Pass criterion |
|---|---|---|
| 1 Measure | Real length, reference, outline points with `foto.py izgara`; pivot, moving parts, triangle budget | Tables written down, scale verified with a known part |
| 2 Rough | Main volumes with `loft_y`, `secs`, `ylathe` | Overlaps the side reference |
| 3 Cuts | Holes, windows, slots: `cut`; then `bevel_sharp` | In the gray image the holes are real and edges catch light |
| 4 Detail | Grooves, knurling, screws, buttons: only under `if hi():` | No large empty surface left up close |
| 5 Far version | The same builder with `lod=1` | Ratio 30–40%, same silhouette |
| 6 Check | `denetle(..., hareket=...)`, `Studyo.hepsi()` | `SORUN YOK` (no problems) **and** the images are clean |

From stage 2 on, compare with the reference in every round, region by region and from both sides; do not leave comparison to the end. **Prefer a reference:** look for one the user supplied, or ask for one. A cordless drill built without a reference passed the checks cleanly but the user said it was not right; every approved weapon had a reference. If the user gives none, or the request is a casual one, do not get stuck: write down the dimensions, say that they are assumed, and go on.

## Which tool

| Wanted | Tool |
|---|---|
| Body, stock, handguard, casing | `loft_y` (top, bottom, width: `ctab` tables) |
| Hand-held grip | `secs` + `gsec` rings: for each z the front edge, back edge, width |
| Grip with a complex side profile (finger grooves, karambit) | `oval_plate` + `oval_prof` |
| Grip panel, rubber overlay | `dome_panel`; on a domed surface `x0=lambda y, z: gx(...) - 0.2` |
| Barrel, tube, chuck, button | `ylathe`, 32+ segments |
| Flat-sided, round-cornered section | `pill` (`sup` swells the sides) |
| Latch, lever, thin metal part | `plate(rnd(...))`, bevel ≤ 0.6 mm |
| Trigger | `plate(taper(crescent(...)))` |
| Hole, window, slot, channel | `cut`; `groove` for a thin straight groove |
| Curved magazine, pipe | a single arc of constant curvature; `sweep` |
| Cable, ring | `sweep`, `torus`, `flat_loop` |
| Screw, pin | `screw` |
| Moving or attachable part | `m.bone(...)` + `m.part('Kemik')` (`Kemik` = bone name) |
| Part that drops or detaches | `m.static(...)`: with the same geometry function |

## Rules

- **Everything held in the hand starts with an oval section.** A slab from the side profile + bevel looks like a "piece of wood"; in testing a karambit and a machete were rejected for this.
- **A slab cannot be a body.** `plate` only on thin parts. A body passes through at least three different sections.
- **Read the table with `ctab`;** linear `lerp_tab` leaves a kink on a grip.
- **Cut order:** big cut → `bevel_sharp` → fine grooves. Both cutter and target must be closed volumes. If cutters touch each other use `self_union=True`. The cutter goes at least 0.5 mm past the surface; do not make coplanar cutters.
- **Cut in the part, then add:** `g = m.sub()` → build, cut, bevel → `p.add(g)`. Do not cut many interpenetrating pieces in one go.
- **Sink raised details into the surface:** the base of the box sits 1 mm inside the surface; take its position from the surface function (`gx`, `ctab`), do not type x by hand.
- **The clearance of a moving part must be real:** trigger slot, slide channel. It is checked at half and full travel with the `HAREKET` (motion) dictionary. If the interpenetration is not visible from outside (slide–barrel), add the bone to `izin` (allowed) and note the reason next to it.
- **On the far version do not delete detail, thin it out:** 4 big slots instead of 5 slots. If all are deleted the ratio drops and the silhouette changes.
- **Gloss separates materials** (on an untextured model): metal roughness 0.3–0.4; polymer 0.7; wood 0.4. Inside of cavities `Black`.
- **Glass is a separate mesh**, not a part of the `Model`: `g = m.sub()` → build → `g.name = ...` → `cam = g.finish_w(col)`, then `disa_aktar(r, klasor, ek=[cam])`.
- When there are several `m.bone(...)` on one line, do not put `#` inside the line; the rest silently becomes a comment.

## Taking measurements

1. The photo should be a straight side profile at ≥ 2 pixels/mm; if not, tell the user it is weak.
2. Derive the scale **from a known part in the photo** (rail tooth 10.0 mm, screw, battery). Do not trust catalog length: the item in the photo may be another version (two weapons showed a 9–25% difference).
3. `foto.py kutu` → the box should sit tight on the object; a few pixels of slack shift the outline.
4. `foto.py izgara foto.png --uc sag --boy 200 -o izgara.png`; for a region `--kes y0 y1 z0 z1`. Read the points from here.
5. Once the model is built: `Studyo(...).kiyas_icin()`, then `foto.py karsilastir foto.png <klasör> <Ad> --uc sag -o kiyas.png` (`<klasör>` = folder, `<Ad>` = name).
6. Straighten a tilted photo first with `foto.py dondur`. From a perspective image take only ratios. In generated (e.g. Gemini) images the two sides do not have the same proportions: for measurements the right side rules.

## Budget

| Object | LOD0 triangles |
|---|---|
| Small attachment, button box | 1,000–3,000 |
| Knife, axe, baton | 4,000–8,000 |
| Pistol, drill-sized hand tool | 10,000–15,000 |
| Long object held with two hands | 18,000–28,000 |

These are for models held in first person. For items seen from a distance use the project's own budget. `denetle` prints the six most expensive parts; if over budget, cut there.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Grip looks like wood | Flat slab + bevel | `gsec` rings or `oval_plate` |
| Model looks like a box | A single section extruded | `loft_y`, rings tapering at the ends |
| `UYARI kesim ... hicbir sey degistirmedi` (the cut changed nothing) | Cutter does not touch the surface | Move the cutter's center closer to the surface |
| One side of the part is empty after a cut | Cutter bottoms coplanar or open volume | Shift the second cutter by 0.04 mm |
| Wavy edge on the grip panel | `x0` constant, surface domed | Give `x0` a function |
| Trigger broken, hooked | Drawn with `spline` | `taper(crescent(...))` |
| Curved magazine draws an S | Hand-entered points | A single arc |
| Thin strip looks like wire | Too much bevel | `plate` bevel ≤ 0.6 |
| Rail looks like a glued-on box | It has no base | `rail_saddle`, `rail_base`, `rail_clamp` |
| Matched in the comparison, skewed in reality | Scale shifted in the vertical view | Use `Studyo.cek` (`sensor_fit` set); verify a known measure by counting pixels |
| FBX "invalid UVs containing NaN" | Bevel modifier on a sharp-angled slab | `bevel=None`, give the bevel in geometry |
| Missing faces in Unity | Part turned inside out | `denetle` reports it; use `merge`, do not add faces by hand |
| White speckles on metal | Possible: thin faces left by a cutter grazing the surface | Deepen the cutter or remove it |

## Delivery

1. `denetle` output is `SORUN YOK`. This only sees what can be measured; it does not show the model is good: the rejected drill also got `SORUN YOK`; the images caught its uncut groove and wavy panel. **Open all images and write what you see for each.**
2. Send the user the side, front, back, far-version and motion images; say yourself where you find it weak.
3. FBX and Unity **after** user approval. If the user asked for the FBX from the start, deliver it together with the images and say that the model is not approved yet.
4. If you rebuild an approved model, compare the material face counts with the old ones; the difference must be only in the part you changed.
5. Add the user's correction as one row to the relevant table in this file.

## Limits

- This skill makes no UVs or textures; on its own it is for a flat-color palette. If the job wants textures, continue with blendwright:materials: `model_pisir` bakes a `Model` and keeps its rig, LODs, `denetle` and `disa_aktar`.
- No flexible parts: every vertex is bound to one bone.
- `oval_plate` can wrinkle at a concave corner (seen in testing); check that corner closely in the gray image.

## Script messages

| Turkish output | Meaning |
|---|---|
| `SORUN YOK` / `SORUNLAR:` | No problems / list of problems |
| `UYARI kesim ... parcayi tamamen yok etti` | The cut destroyed the whole part |
| `UYARI kesim ... hicbir sey degistirmedi: kesici yuzeye degmiyor ya da kapali degil` | The cut changed nothing: cutter does not touch the surface or is not closed |
| `LOD0 ... ucgen, butce` / `LOD1 orani ... hedef` | LOD0 triangles out of budget / LOD1 ratio off target |
| `acik kenar ... yuzey kapali degil` | Open edges: surface is not closed |
| `kose NaN: FBX yazilamaz` | NaN vertices: FBX cannot be written |
| `kapali parca ici disina donuk: Unity yuzleri atar` | Closed piece is inside out: Unity drops the faces |
| `boy ... gercek` | Length differs from the real one |
| `kemige bagli geometri yok` / `hareket: kemik yok` | Bone has no geometry / motion dictionary names a missing bone |
| `yolun %N noktasinda baska parcaya giriyor` | At N% of travel it enters another part |
| `sifir alanli yuz` / `kilcal yarik` / `ikiden cok yuz` | Zero-area faces / hairline crack / more than two faces on an edge |
| `eksenden kacik` | Off-axis |
| `MALZEME YUZLERI` / `KEMIKLER` / `EN PAHALI PARCALAR` | Faces per material / bones / most expensive parts |
| `Nesne fondan ayrilamadi; --kutu ver.` | Could not separate the object from the background; pass `--kutu` |
| `SIRA: ... yer ya da bellek acilmadi` | Queue: no free slot or memory in time; try again |
