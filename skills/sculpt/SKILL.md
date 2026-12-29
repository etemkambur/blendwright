---
name: sculpt
description: Use when sculpting an organic or stylized form in Blender with Python code - animal, creature, human body (muscular, thin, heavy, female, old), hand, fist, nails, head, face proportions, male/female/old face, facial expressions, smile, blink, shape keys, eyes, eyelids, lips, nose, nostrils, human or elf ears, sculpted hair, bun, ponytail, eyebrows, beard, mustache, helmet, armor, horns, scales, fins, shell, creases; when the user says "sculpt it"; or when code sculpting shows beaded strokes, coin-like scales, finger-like fins, jagged thin edges or blunt stroke ends. Rock, wood and cloth sculpting are not ready yet. Not for flat hard surfaces (weapons, buildings, furniture; use blendwright:hard-surface) or low-poly game models. Turkish: "sculpt'la", "sculpting yap", "yontarak yap", heykel gibi yont, insan kafası, yüz, mimik, göz kırpma, el, parmak, vücut, saç, sakal, göz, dudak, burun, kulak, boncuk boncuk çizgi.
---

# Sculpting by code

> **Language:** reply in the language the user writes in. If that is Turkish, read [SKILL.tr.md](SKILL.tr.md) and `references/tr/` instead (same content) and stop here.

Brushes that push the form with numpy, instead of dragging a brush by hand. Rule: **go from large to small, look at the render at every stage, do not move on until you are happy with it.** The user has the final say.

## Getting started

Never touch a Blender window the user has open; work on a copy in the background. Output and script go under `<work folder>/<job name>/`, or into the project folder if they belong to a project.

`<skill>` is this skill's folder (where this file lives). Commands are written with `python`; on Windows use `py -3` if `python` is missing.

```bash
blender -b --factory-startup -P job.py -- out
```

Start long jobs (face, body, hair, expressions) through the shared queue; too many Blenders at once run out of memory: `python "<skill>/scripts/blender_sira.py" --sure 600 --bekle 1500 -- --factory-startup --python-exit-code 1 -P job.py -- out`. The script finds Blender from the `BLENDER_EXE` variable, then PATH, then the usual install folders; on Windows it queues (at most 3, heavy jobs 1), on macOS and Linux it runs directly. If you copy an example script to another folder and run it without `blender_sira.py`, set the `BLENDWRIGHT_SKILLS` variable to the folder that holds the blendwright skills (in `ornek_erkek_yuz.py`, instead change the `sys.path` line as its comment says).

```python
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, r"<skill>/scripts")
from heykel import *; from sahne import *
```

- `scripts/heykel.py`: brushes (usage at the top of the file).
- `scripts/sahne.py`: rough model, material, paint, image sheet, mesh check.
- `scripts/kafa_yuz.py`: human head, proportions, face planes and a **whole face** in one call (female, angular, round, long, old). `scripts/erkek_yuz.py`: **male face**. **If you are going to make a human face or head, read `references/kafa.md` first**; examples are `scripts/ornek_erkek_yuz.py` and `scripts/ornek_kafa.py`.
- `scripts/mimik.py`: expression, blink and mouth-open keys for a finished male face. **If you are going to make facial expressions, read `references/mimik.md` first.**
- `scripts/goz_cevresi.py`: human eye and a plain head. **If you are going to make a human eye, read `references/goz.md` first**, example `scripts/ornek_goz.py`.
- `scripts/agiz.py`: human mouth and lips. **If you are going to make a human mouth, read `references/agiz.md` first**, example `scripts/ornek_agiz.py`.
- `scripts/kulak.py`: human and elf ear. **If you are going to make an ear, read `references/kulak.md` first**, example `scripts/ornek_kulak.py`.
- `scripts/burun.py`: human nose. **If you are going to make a nose, read `references/burun.md` first**, example `scripts/ornek_burun.py`.
- `scripts/sac.py`: human hair, eyebrows and beard, on top of a finished head. **If you are going to make hair, eyebrows or a beard, read `references/sac.md` first**, example `scripts/ornek_sac.py`.
- `scripts/vucut.py`: human body, without head and hands. **If you are going to make a body, read `references/vucut.md` first**, example `scripts/ornek_vucut.py`, fast preview without Blender `scripts/vucut_onizle.py`.
- `scripts/el.py`: human hand (open, fist, pointing), a separate part. **If you are going to make a hand, read `references/el.md` first**, example `scripts/ornek_el.py`.
- `scripts/arac.py`: region selection, shell (helmet, armor), panel, groove, defect filling, detail preservation. **If you need one of these, read `references/arac.md`**, example `scripts/ornek_kask.py`.
- `scripts/hacim.py`: building thin, curled parts that brushes cannot produce, as a volume field (ears and nose are made with it).
- `scripts/ornek_balik.py`: an example that runs from start to finish. **Read it before starting a new job**, copy its structure. For a human face copy `ornek_erkek_yuz.py` (male) or `ornek_kafa.py` (other types) instead: head, nose, ears, mouth and eyes are built in the right order.
- `scripts/ornek_kaplumbaga.py`: sea turtle with a tiled shell, flat flippers, cellular skin scales and paint (about 1 minute). **For an animal with a shell, plates or flippers, copy this.** Stylised, not approved by a user; the belly and the front rim plates are plain. Its game mesh: `scripts/ornek_kaplumbaga_oyun.py` of blendwright:retopology.
- The calls an example needs are listed in `references/api.md`. The curve helper `egri` is in `scripts/heykel.py`. `sahne.py` and blendwright:retopology's `goruntu.py` both have a `Goruntu` class and they are different: do not import both.

## Order

| Stage | What to do | Brush | Pass criterion |
|---|---|---|---|
| 1 Rough | Build parts separately, push them into each other, `birlestir` + `remesh`; cut for angular forms | `kesit_govde`, `kure`, `uzuv`, `yassi`, `kes`, `kes_duz` | Silhouette is recognizable from the side |
| 2 Proportion | Pull the tips, melt the joints, `remesh` again | `cek`, `uzat`, `yumusat` | Proportion is done, no going back |
| 3 Secondary | Eye socket, mouth, muscle/mass | `kil`, `ciz`, `sisir`, `kazi`, `sirt` | Face reads from the front and up close |
| 4 Detail | Scales, lines, wrinkles | `cizgi`, `keskin`, `kis`, `ortustur` | Clean in close-up |
| 5 Eyes and paint | Eye as a separate object; paint after the last remesh | `goz`, `maske`, `boya` | No blotches |

Write the script stage by stage: write the first, run it, open its render, then add the second. At every stage take `kopya(h,"n_name")` and produce **gray** renders with `Goruntu.cek`: three-quarter, side, front, close-up. Open the image with Read and compare with the reference. Color comes last; color hides form errors.

## Which brush

| Wanted | Brush |
|---|---|
| Round bump or hollow (cheekbone, eye socket) | `ciz` |
| Layered mass | `kil`, then `yumusat` |
| Plump, swollen area (lip, under the brow) | `sisir` |
| Arm, horn, branch growing out of the surface | at the rough stage `uzuv`; later `h.ekle([uzuv(...)], vox)` or `uzat` |
| Male face | `erkek_yuz`, see `references/kafa.md` |
| Human head, whole face (female, angular, round, long, old) | `yuz_kur`, see `references/kafa.md` |
| Expression: smile, angry, surprised, sad, disgust, blink, mouth open | `mimik.py`, see `references/mimik.md` |
| Human eye (open, closed, old, angry...) | `goz_kur`, see `references/goz.md` |
| Human mouth (closed, smiling, downturned, old...) | `agiz_kur`, see `references/agiz.md` |
| Human or elf ear (protruding, small, old...) | `kulak_kur`, see `references/kulak.md` |
| Human nose (hooked, upturned, wide, thin...) | `burun_kur`, see `references/burun.md` |
| Human hair, eyebrows, beard (short, side-combed, long, wavy, bun, ponytail; natural, thick, thin brows; stubble, full, mustache only) | `sac_kur`, `kas_kur`, `sakal_kur`, see `references/sac.md` |
| Human body (average, muscular, slim, heavy, female, old) | `vucut_kur`, see `references/vucut.md` |
| Human hand (plain, slim/female, thick, old; open, fist, pointing) | `el_kur`, see `references/el.md` |
| Helmet, armor, panel, groove; defect removal; changing form while keeping detail | `arac.py`, see `references/arac.md` |
| Animal or creature eyelid | recipe below |
| Drawing in a small area such as around the eye | `takim` |
| Soft crease | `kivrim` |
| Closed lip of an animal or creature, tight edge | `cizgi`, then `kis` |
| Sharp slit, crack | `keskin` |
| Breaking a flat surface (rock, wood, face plane) | `kazi` |
| Sharp edge | `sirt` |
| Edge wear | small `kazi` on the points from `kenar_bul` |
| Cutting a large piece, adding a flat shape | `kes_duz`, `kes` |
| Only one of two adjacent parts (lower/upper eyelid) | `kilitle` the part that stays, work on the other, `ac` |
| Pulling a part out of the surface (animal ear, neck) | `kilitle` the spot it will come from, `ters`, `cek`, `ac` |
| Raised pattern | `kilitle` the pattern, `ters`, `sisir`, `ac` |

**Animal and creature eyelid recipe** (order matters)
1. A shallow hollow with `ciz`, a light swell inside it with `kil`, `yumusat`.
2. Take **all the strokes now** (`takim`) for the lid fold and around the eye; once the hole is open, strokes fall into the hole.
3. Eye hole, with `T=takim(...)[0]` and eye radius R: `h.kil(T([(-.42*R,0),(.42*R,0)]),.48*R,-.65*R,.8)`. Anything wider leaves a slit on both sides of the lid.
4. Eye center is 0.87 × radius inside the surface. `L=kapaklar(merkez,R,N)`, `h.ekle(L+[aynala(x) for x in L],vox)`, light `yumusat`.
5. Place the sphere with `goz(merkez,R,bak,renk=...)`.

## Sizes

**Face (percent of head height).** If the head is joined to the body, count as head everything from the nose to the gill/neck line.

| Job | Radius | Height / depth |
|---|---|---|
| Eye socket | 20–30% | rim bump +3%, carve −8–15% |
| Eyeball | 15% | center 0.87 × radius inside |
| Mouth line | 6–8%, on top 4–5% | 3.5–5.5% + 2% |
| Lip clay | 5–12% | **0.8–1.5%** |
| Brow edge (`sirt`) | 7% | aci=30; if the brow is already raised |
| Cheekbone edge (`sirt`) | 6% | first raise 3% with `ciz`, then aci=17 |

**Body (percent of body or shell length)**

| Job | Radius | Height / depth |
|---|---|---|
| Back line (gill) | 3% | 1.2% |
| Scale (overlapping, `ortustur`) | 5% | 1% |
| Plate (abutting: shell, armor) | `kil` 9–13% in the middle | 1.5% |
| Plate border | `cizgi` 4%, `yumusat` tur=2, `cizgi` 1.9% | 1.2% + 0.9% |
| Fin line | 1.7% | 1% |
| Tip of a flat part | half thickness ≥ 2.7% | tip pull 4–6% |

Voxel: rough 0.8%, proportion 0.5%, face 0.4%, detail 0.3%. Start with few vertices and densify only when detail needs it: on a dense mesh pulling warps, smoothing has no effect, cutting becomes very slow. **The voxel must not exceed a quarter of the smallest brush radius you will use.**

## Brush habits

- Light `yumusat` (tur 5) after every `kil`. When melting a part joint use tur 30–60; the smaller the voxel, the more passes you need.
- Bury the center of a rough part **inside** the body. If it stays outside, a hollow remains under it and smoothing does not close it.
- Cut the bottom of a slanted part such as a neck with `kes_duz`, not with `taban`.
- Give strokes pen pressure: `bas=lambda t: np.sin(np.pi*np.clip(t,0,1))**.8`. Pressure also shrinks the brush size, so the stroke end tapers. Pressure that does not drop to zero at the end leaves a ring.
- The mesh of a pulled area is stretched; `remesh` with the same voxel before working on it.
- Do `kes` and `kes_duz` on a sparse mesh (1.5–2.5% of the body), then densify.
- `kazi(kip='doldur')` overflows on round surfaces; start with −0.05 for `pay`.
- Draw a crack as short straight segments; a single curve looks like a worm.
- Give repeated parts small randomness (position ±0.2%, size ±5%) and a half-step offset.
- Use `yon=(1,0,0)` for a stroke on the side surface; `yon=None` for a stroke that wraps around, like a mouth.
- After the form changes, set `h.bvh=None` before taking a new `yol`; otherwise the stroke sits on the old surface.
- When going through the same groove a second time, reuse the first `PN`. If you take `yol` again, the stroke sits on the edge of the groove instead of its bottom and you get a double line.
- Draw a `cizgi` where two parts of different color meet (neck–shell); the color border stays inside the line.
- `remesh` breaks vertex order; compute per-vertex arrays (`H`, mask) afterwards.

## Tiled plates

For a tortoise shell, scutes, segmented armour or paving. Taken from `scripts/ornek_kaplumbaga.py`.

1. Write the borders as a list of polylines in plan view (x ≥ 0, the brushes mirror them): the inner line of the rim, the zigzag beside the middle row, the cross lines, the short dividers of the rim plates.
2. Resample every polyline densely (a point each 1.2% of the shell length).
3. A dome per plate: `ciz` at each plate centre, radius about the half width of the plate, height 1.6%.
4. Borders, cast from above with `h.yol(..., (0,0,1))`: `cizgi` radius 2.8%, depth 1%; `yumusat` tur=2 on the top; `cizgi` again radius 1.2%, depth 0.6%. Set `h.bvh=None` before each pass.
5. Paint: for every vertex take the plan distance to the nearest border point and colour by it (dark seam, lighter middle, one thin growth ring).

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Beaded line | Stroke pressed onto points, or coarse mesh | Use `cizgi`/`kil`, do not write your own vertex loop; reduce the voxel |
| Scales like coins | Heights were added up | `ortustur` |
| Human lips | Too much lip clay | Go down to 0.8–1.5% of head height |
| Finger-like tip | Too much `cek` or radius too narrow | Tip pull 4–6%, radius ≥ 6% |
| Jagged thin edge | Edge is thin for the voxel | Thicken the tip, smooth lightly after remesh |
| Jagged mouth | Likely: remesh after the groove, or coarse mesh | Cut the mouth after the last and finest remesh |
| Horizontal step marks on the surface | Voxel marks | After remesh `h.yumusat(w=np.ones(len(h.v)),tur=4)` |
| Model is small in the frame | Long body | Give the view a target and `kat`: `("yan",YAN,(x,y,z),.72)` |
| Part of the model is cut off | `kat` too small or the target off | `kat` below 1 moves the camera closer: raise it and aim at the middle of what is missing, e.g. `("ust",(0,-.001,1),(0,-.03,0),.86)` for the top view of a long animal |
| Head like a bare ball | Secondary form skipped | `kil` for brow ridge, cheek, nape; `cizgi` for the neck crease |
| Stroke end blunt or ringed | Pressure is not zero at the end | The pattern above for `bas` |
| The neighboring part moves too | Brush touches both parts | `kilitle` the part that should stay |
| Brush does nothing | Lock was left on | `h.ac()` |
| Bottom of the groove is not painted | Stroke stayed on the old surface | `h.maske([(P-N*depth,N)],r)` |
| Stepped, chopped edge | `sirt` angle too large or the area is flat | First raise with `ciz`, lower the angle |
| Tear-like seam behind a protruding part | A step selected vertices by normal; front was pushed, back stayed | Select by position and fade softly |
| Bulging eye | Sphere not embedded enough | Center 0.87 × radius inside |
| Blotches in the paint | Paint is tied to the stroke | Tie it to the height returned by `ortustur` |
| Back of a thin part is ruined | The back face was pulled too | `kil`/`cizgi` push only the front face; `cek` pushes both faces |

## Delivery

1. `denetim(o)`: `parca` must be 1, `acik_kenar` 0. This count does not see torn seams or folds; look closely from below and behind at where parts join (on the nose `kirik(o)` must be 0).
2. Stage table: for each stage, one sentence on what you saw in the render and what you fixed.
3. Send the user the gray and color sheets, and point out the places you find weak yourself.
4. Add the rule you learned from their correction as one row to the matching table in this file.

## Limits

- The result is a sculpt with hundreds of thousands of vertices, not a game model; if it goes into a game it needs retopology and baking.
- This method has not been shown to work for a face that resembles a real person; tell the user up front.
- `ortustur` returns only the heights of that call; combine multiple calls with `np.maximum`. The `geri` direction is downward on the neck.
- Rock and wood were tried and postponed ("work to be done with textures"); the cloth lesson has not been covered yet. A new topic is added as `references/<topic>.md`. The rock form holds, but cracks and edge wear are not natural yet.
- `kazi` and `sirt` were written from the description in the Blender manual, not from a video.

## Script messages

The scripts print Turkish messages (without diacritics).

| Turkish output | Meaning |
|---|---|
| `DENETIM ... nokta, parca, acik_kenar, sifir_yuz` | mesh check: vertices, pieces, open (non-manifold) edges, zero-area faces |
| `BICIM ... en buyuk sapma, ... ustu oran` | shape check (nose, ear): largest deviation from the target shape, share of vertices above the threshold |
| `KIRIK` | number (and places) of broken, sharply folded edges |
| `DUDAK ters ... (0 olmali)` | flipped faces at the lip line (must be 0) |
| `PROFIL sifir yuz ... kalan` | zero-area faces before the fix, and `kalan` = remaining |
| `ACIK kenar ... bozuk` | open edges, non-manifold edges |
| `UYARI: halka ... aday` | warning: eyelid ring has fewer vertices than candidates |
| `KONTROL` with `kulak, goz, dudak, deri_acik, deri_nokta, kopuk` | hair check: vertices inside ear, eye, lip; scalp rays that miss the hair; rays tested; detached pieces |
| `KOPUK` | detached hair blobs and where they are |
| `boya yok, sade olcu` / `bulunamadi` / `basamak yok` | no paint / not found / no step: default sizes are used |
| `uzun sac icin Kafa alani kisa` | the `Kafa` volume is too short for long hair |
| `dalgali sacin boyu sabit` | wavy hair has a fixed length, do not pass `uc` |
| `kayit dosyasi kafa dosyasiyla ayni olamaz` | the save file must differ from the head file |
| `girdinin ustune yazilmaz` | the input file is never overwritten |
| `ISARET: ... olculdu / kullanildi` | face landmarks were measured from the face / an existing file was used |
| `BAGLI:` | object bound to the head shape keys (or why it could not be) |
| `KAPAK: basamak bulunamadi` | eyelid step not found, landmarks used as they are |
| `NOTR ... farkli` | neutral pose: number of vertices that differ |
| `KAPALI ... disaridan gorunen goz` | closed eye: eye visible from outside (rays) |
| `dudak giren`, `kulak/ense oynayan` | interpenetrating lip vertices, moving ear/nape vertices |
| `KASK kafanin icinde ... en yakin` | helmet vertices inside the head, nearest distance |
| `OLCU` | body measurements |
| `SIRA: ... sure asildi / yer acilmadi` | queue: time limit exceeded / no free slot |
| `sirada N sn beklendi / waited N s in the queue` | `blender_sira.py` waited for a free slot |
