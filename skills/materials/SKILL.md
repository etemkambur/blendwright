---
name: materials
description: >-
  Use when a game-bound model in Blender needs materials or textures by code (PBR material, metal, wood, leather, fabric, stone, skin, edge wear, dirt, dust, scratches, stylized hand-painted look, texture baking, atlas, palette texture, URP Lit mask map, texel density), or the user says "texture it", "give it a material", "paint it", "age it", "make it one material". Also when metal looks like plastic, wear is equal everywhere, scratches look like hair, metal bakes black, the baked texture is washed out or grainy, or everything is shiny or matte in Unity. For high-to-low normal baking use blendwright:retopology; scene lighting is blendwright:lighting. Turkish: dokusunu yap, malzeme ver, boyat, eskit, tek malzemeye indir, doku pişirme, kenar aşınması, elle boyanmış, metal plastik gibi, pişmiş doku soluk, Unity'de parlak.
---

# Materials and textures by code

> **Language:** reply in the language the user writes in. If that is Turkish, read [SKILL.tr.md](SKILL.tr.md) and `references/tr/` instead (same content) and stop here.

Order: UV → mesh maps (edge, cavity, AO) → layered material → 4 textures → compare the baked result with the procedural one → FBX. Rule: **bake the mask first, build the material from the mask.** A live edge/AO node is slow and grainy, and the baked result does not match it either.

## Start

Never touch a Blender window the user has open. Treat the source model as read-only, work on a copy. Run Blender from the shared queue (other agents may be working at the same time); `-b` and `-t` are added by themselves:

```bash
python "<skill>/scripts/blender_sira.py" --agir --bekle 1500 -- --factory-startup --python-exit-code 1 -P <skill>/scripts/ornek_klok.py -- <model.blend> <çıktı> 1024 640
```

`blender_sira.py` finds Blender through the `BLENDER_EXE` variable, then PATH, then the usual install folders. On Windows use `py -3` if `python` is missing. On Windows jobs queue (at most 3 at once, heavy 1); on macOS/Linux they run directly.

`<model.blend>` is a hard-surface model that you supply (`<çıktı>` = output folder). `ornek_klok.py` looks for an object whose name ends in `Klok19_LOD0` and for material slots whose last part is one of the names it knows (`GunMetal`, `GunPolymer`…); for your own model use these names or change the mapping in a copy of the script. The size (`boy=.185`) and the wear region coordinates in it are also specific to the sample pistol.

- `scripts/ornek_klok.py`: hard surface, realistic, the whole chain. **Copy this for weapons and machines.**
- `scripts/ornek_boyali.py`: a metal container with peeling paint, the whole chain. **Copy this for barrels, doors, tools, machine bodies.**
- `scripts/ornek_lamba.py`: glass, flame, rust, peeled paint on flat surfaces. **Copy this for gas lanterns, bottles, display cases, gauges.**
- `scripts/ornek_fener.py`: a hand flashlight from a `Model` to FBX: rig, button bone, two LODs, separate lens, worn paint. **Copy this for a hand flashlight, and whenever rig, LODs and textures are needed together.**
- `scripts/ornek_stilize.py`: three hand-painted objects, one atlas. **Copy this for stylized objects.**
- `scripts/ornek_cilt.py`: stylized skin on a body with UVs.
- `scripts/ornek_toplar.py`: sphere renders of 15 ready materials.
- `malzeme.py` material and layers, `pisir_malzeme.py` UV + baking, `atlas.py` atlas + palette + FBX, `sahne.py` neutral preview, `esya.py` test objects. If you built your own model with blendwright:hard-surface, call `esya.tek_ag(p, ad)` instead of `finish()`: give the parts `m0`, `m1`… slots, the order is kept. This route is for a single static object; if the model has a rig or LODs, see *A model with a rig and LODs*.
- **If it is going to Unity**, `references/unity.md` (`scripts/unity/MalzemeKur.cs` sets up the material in one click); **texture size, atlas, palette** `references/olcek.md`.
- It leans on the `blendwright:retopology` and (for the test objects) `blendwright:hard-surface` scripts; both must be installed.

In tests use 512–1024 textures and 480–640 renders; 2048 only for the final version you like. A 2048 texture + 1280 render alone takes 2 minutes, 5 minutes on a busy machine: give `--sure 600`.

## Order

| Stage | To do | Pass criterion |
|---|---|---|
| 1 Preparation | Scale applied, meters, a single object; material slots separated by part | `o.scale` 1 |
| 2 UV | Organic: blendwright:retopology. Hard: `uv_sert(o, px, az=gizli(o))`, `uv_denetle` | Overlap ~0; density measured and written down |
| 3 Mesh maps | `h = ag_haritasi(o, px, 64)`; 128 samples for skin | Edge white only where convex |
| 4 Base | `hazir(tür, ...)` or `stilize(palet, ...)`, `denetle(m)` | Empty list; materials separate side by side |
| 5 Layers | Wear → scratches → dirt → dust, in this order | Wear gathered in `bolge`, most of the surface clean |
| 6 Look | `Sahne.bak/cek`: front, back, close-up | The checklist below |
| 7 Bake | `pisir_hepsi(o, h, klasör, ad, px)` → `pismis(ad, klasör)` → `fark` | Object difference ≤ 3 / 255 |
| 8 Export | `fbx([...], yol)` | One slot, UVs present, size correct |

## A model with a rig and LODs

A model built with the `Model` class of blendwright:hard-surface keeps its rig and both LODs; do not rebuild it with `esya.tek_ag`.

```python
r = kur_lod(kur, 'Fener'); denetle(r, butce=(8000, 16000))
model_pisir(r, {'Boya': lambda ad, K: boya(ad, K), 'Celik': lambda ad, K: hazir('celik', ad, **K)}, klasor, 'Fener', 2048)
disa_aktar(r, klasor2, ek=[cam])
```

- `model_pisir` (in `pisir_malzeme.py`): the keys are the palette names of the model, each function returns a `Mal`. LOD0 and LOD1 get their own UVs and texture set (`Ad_*`, `Ad_LOD1_*`, LOD1 at `px // 4`, at least 512); the slots become one material `M_Ad` / `M_Ad_LOD1`.
- Call `denetle` first (it reports faces per material, which are merged by baking), `disa_aktar` last. The bones and weights stay.
- Glass is baked on its own with `pisir_hepsi`, then passed to `disa_aktar` with `ek` (see `scripts/ornek_fener.py`).
- Parts without a skeleton (`m.static`) are not baked.
- Textures are not embedded in the FBX; Unity settings for the rigged file are in blendwright:hard-surface `references/unity.md`, the material in `references/unity.md` of this skill.

## Base values (`TABLO`)

| Type | Color (sRGB) | Metal | Roughness (range) |
|---|---|---|---|
| steel | `#C5C6C8` | 1 | 0.30 (0.12–0.55) |
| dark steel (oxide, nitride coating) | `#67686C` | 1 | 0.40 (0.25–0.60) |
| gold / brass / copper | `#FFD06A` / `#C8AB62` / `#EDB397` | 1 | 0.16 / 0.36 / 0.32 |
| painted metal | wanted color | **0** | 0.42 (0.25–0.70) |
| polymer / rubber | `#2C2D30` / `#2E2D2C` | 0 | 0.58 / 0.82 |
| leather / fabric | `#6A4129` / `#50607A` | 0 | 0.52 / 0.90 |
| wood / concrete / stone | `#8A5F3A` / `#97948C` / `#7E7A72` | 0 | 0.62 / 0.88 / 0.82 |
| skin / glass | `#C08B72` / `#F6F9F8` | 0 | 0.48 / 0.05 |

- Metal is 0 or 1. Raw metal brightness ≥ 180 (brass ≥ 165); non-metal 30–243. The only exception is coated dark metal: 80–124, because the oxide's reflectance really is low.
- Paint is not metal. When paint peels, metal 1 shows underneath; dirt and dust pull metal to 0. The three channels change together (`ustune`).

## Layer rules

- **Give the wear a story.** With `bolge=[((x,y,z), radius)]` give the places rubbed by hand, holster or ground. Wear without regions comes out equal on every edge and looks artificial.
- **Sizes are real:** `boy` is the object's longest side (m), `yog` the measured pixels/m. The edge band is 0.65% of the size, at least 0.8 mm.
- **On painted metal give `astar`** (primer): a thin colored coat between paint and steel; it is what makes the wear convincing.
- **Peeling on a flat surface is a separate job:** `asinma()` only strips edges. For impact spots `soyul(bolge)`; give different radii, otherwise the blotches come out the same size.
- **Rust on steel:** `pas(g, bolge=...)`; two-tone and matte in the cavities and at the bottom.
- **Dirt comes from `oyuk` (cavity), dust from `yukari` (upward faces).** Both are broken up with noise.
- Strength between 0.2–0.6. New object 0.2; battle-worn 0.6.
- Narrow grooves and ridges and dark paint need more than that. Values tried on the flashlight (dark green `#43593C`):

| Wanted | Tried first | Looked right |
|---|---|---|
| Edge wear on ridges | `asinma(.55)`: hardly any | `asinma(.80, renk='#A3A29C', ruf=.40, astar='#6E3A28')` |
| Peeled spots | `soyul(g=.55)` with the default `#B9B8B6`: white stickers | `soyul(g=.38, renk='#8E8D88', astar='#6E3A28', boy=.006, ruf=.45)` |

- A scratch is straight and pointed at the ends. A noise threshold line curls like hair; do not use it.
- **Always write the Bump `Distance` by hand** (the 5.x default is 0.001). `s.bump(yük, derinlik_metre)` does this.

## Stylized

`stilize()` gathers all shading into one value (height gradient + upward face + brush blotches − cavity) and runs it through a four-color palette: dark, mid, light, rim light. The color shifts as it darkens; you do not get the mud that multiplying by black gives.

- **The dark end is not black,** but saturated and slightly cool or reddish. Palettes are in `BOYA`; a new one is four hex values.
- Form shading and cavity are painted; **cast shadow is not painted**, it conflicts with the game's light.
- `tahta=.1`: each plank in a different tone. `damar`: the axis along which the plank runs; planks in other directions need separate slots, otherwise curls appear on the side face.
- Skin: with `allik=(renk, güç, bölgeler)` (color, strength, regions) knees, elbows, hands, feet and shoulders redden.
- Output: Base + Mask, **no Normal**, Occlusion empty in Unity (the shading is already painted).
- Render with `gorunum='Standard'`; AgX washes out the palette.

## Glass and emissive surfaces

- **Glass is a separate object with a separate texture.** In one mesh with the body, the body also goes to the transparent material.
- Dirt on glass closes the transparency: `kir`, `toz`, `ustune` do this themselves. Put soot at the bottom and top, keep the middle clean.
- The baked look of sooty glass comes out **darker** than Blender's live look, and that is correct: Principled mixes soot and glass linearly and shows soot like a white haze, baking (`saydam_renk`) recovers the soot's own color. That is why `fark` comes out large on glass renders.
- Baking: `pisir_hepsi(..., normal=False, saydam=.04)`. In a thick-walled chimney two faces overlap: alpha 0.04–0.07. On single-layer glass 0.1–0.25. A flashlight lens in front of a mirror reflector needs much less: 0.045 (0.10 looked milky and hid the reflector).
- Flame, lamp, screen: `m.isik(color or ramp, guc=3)`. Baking produces `Ad_Isik.png`.
- The transparent state looks different from procedural glass (no refraction). Do not use the difference measure for glass.

## Baking

- Color, metal and roughness are baked with `EMIT`. `DIFFUSE` gives black on metal.
- The view setting (AgX, exposure) does not mix into the baked texture: with AgX + 2.5 exposure `#885E36` was read in the file as 136, 94, 54. Do not use `save_render`.
- Mask: R metal, G AO, B empty, A 1 − roughness. All Non-Color; only Base is sRGB.
- `pisir_tek` restores the sample count and denoising. If you bake by hand, restore them yourself, otherwise the next render comes out grainy.
- **Measure the difference:** `fark(yordamsal.png, pismis.png)` (procedural, baked) → (frame, object). The criterion is the object difference; empty background lowers the frame average.
- Thin wire, chain and cage make many UV islands and lower the fill (lamp: 198 islands, 29%). This is normal; if you need space, put the wire on a separate small texture.
- "Island spacing" in the UV check is measured coarsely on a 1024 frame; if it says ≥ 16 there is no problem.
- Hidden faces (`gizli`) get no place in the UVs. A face that opens when something moves (under the slide) also counts as hidden; if it must be visible, remove it from the list.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Metal like gray plastic | Color dark, roughness above 0.5, nothing to reflect | Color ≥ 180, roughness < 0.4, bright area in the scene |
| Metal blotchy, mottled | Too much roughness variation | ±0.03; long thin grinding direction |
| Edge mask white in concave corners too | The Bevel node does not tell the direction | Multiply by near AO (`kenar` does it) |
| No wear on round turns | Narrow Bevel radius | `kenar(genis=...)`, a second wide scan |
| The whole face of a part is worn | AO from inside is fooled on nested parts; Pointiness is fooled on low poly | Bevel + outer AO |
| Scratches look like hair or cracks | Noise threshold line | `cizik()` (Voronoi + plane) |
| Leather or polymer pattern lost | Pattern finer than 2.5 pixels | Measure and give `yog`; raise the texture size |
| Baked render grainy | Denoising left off | Restore the setting |
| Color washed out | Hex taken as linear | `hx()` |
| Half of the UV is tiny islands | Raised teeth, five islands each, hidden faces | `uv_sert(az=gizli(o))` |
| Atlas fill low, edges full of dots | Collapsed hidden faces counted as separate islands | If you repack the UVs, do not select the hidden ones, then `cokert(o)` (`atlas_uv` does it) |
| Dark line at edges from far away | Outside the islands is black, bleeds in mips | `doldur` (ready) |
| Everything shiny or matte in Unity | sRGB on, or Smoothness not 1 | `references/unity.md` |

## Checklist

- [ ] Seen in gray (no color), materials separate by brightness
- [ ] Wear is broken up and gathered on one side; the wide surface is clean
- [ ] No blank flat-colored faces on the back and underside
- [ ] In stylized, edges lighter than faces, cavities dark but not black
- [ ] Mask R, G, A opened one by one; no large gray area in R
- [ ] Procedural | baked side by side and the difference written as a number

## Limits

**Tried:** 15 spheres, Klok 19 (realistic, one texture set), barrel (peeling paint), crate + hammer + barrel (stylized, one atlas), gas lamp (glass, flame, rust, peeling paint), body (stylized skin), Klok LOD0 + LOD1 on one palette, reading the FBX back in Blender. Image difference between procedural and baked averages 0.2–1.3 / 255.

**Tried in Unity 6 URP:** Klok 19, palette Klok, crate, barrel, hammer, gas lamp (glass and flame), stylized and realistic skin; by eye the same as Blender (`references/unity.md`).

**Not tried:** a skin shader (face close-up), several layers of glass, trim sheet, UDIM, tiling textures, faces that slide into view on a moving model.

**Known flaws**
- `ornek_fener.py` was not tried in Unity. Its paint is flat, there are no dents, the peeled spots on the head still look speckled, and it was made without a reference.
- LOD1 has separate UVs; the worn texture does not transfer from LOD0 to it, it needs its own bake. The palette works on every LOD.
- The atlas packer leaves the inside of a frame-shaped island empty: with three objects the fill stayed at 28% (with hidden faces already removed). If you need space, split the frame into four pieces.
- On a 1024 texture a weapon edge is soft up close; use 2048 in first person (measured on Klok 19: 5232 pixels/m on the visible face).
- `tahta` and tone difference depend on parts: they have no effect on a single-piece model.
- Face, lips, eyebrows and tattoos are not painted; this route is only for general skin.

**Common recipes that did not hold up**
- Edge with the Bevel node alone: it lights up concave corners too, it had to be multiplied by near AO.
- Pointiness: on low poly it cannot find the corner.
- Direct baking with live AO/Bevel: grainy; this is why mesh maps exist.
- Single-palette painting draws every edge at the same thickness and does not separate iron from wood; that is why `stilize` uses a palette per part and broken edges.
- `DIFFUSE` read 0.000 at metal 1 and 0.537 at metal 0: `EMIT` is required on metal.

## Script messages

| Turkish output | Meaning |
|---|---|
| `tamam` | OK, `denetle` found no problem |
| `yogunluk` | texel density (pixels/m) |
| `gizli yuz` | hidden face count |
| `FARK ...: kare ... nesne` | difference: whole frame and object only, out of 255 |
| `ag haritasi ... px` | mesh maps baked, with the time |
| `pisti` | textures baked |
| `ATLAS doluluk ... binen piksel` | atlas fill percentage, overlapping pixels between objects |
| `PALET ... malzeme` | several materials reduced to one palette |
| `palette yer yok` | no room left in the palette |
| `metal ...: 0 ya da 1 olmali` | metal must be 0 or 1 |
| `ham metal parlakligi`, `kaplamali metal parlakligi` | raw / coated metal brightness out of range |
| `metal olmayan renk ... disinda` | non-metal color outside 30–243 |
| `puruz ... icin` | roughness outside the range for that type |
| `ekran karti` / `islemci` | rendering on GPU / CPU |
| `cekildi` | frame rendered |
| `SIRA: ... sure asildi` / `yer acilmadi` | queue: time limit exceeded, raise `--sure` / no free slot, retry later |
