---
name: kodla-cizim
description: Use when making a 2D drawing with code (character concept, turnaround or model sheet, front/side/back reference for a 3D model, prop or weapon concept, environment sketch, hand-painted-looking stone or wood texture), or when the user says "draw", "draw a concept", "make a turnaround", "reference sheet", "rough sketch", "hand-painted texture". Also when a code-made drawing shows a puppet-like figure, front and side views that do not match, the same line weight everywhere, plastic-looking metal or a flat depthless environment. Not for diagrams, charts, UI or logos; not for 3D modeling in Blender. Turkish: "çiz", "konsept çiz", "turnaround yap", "referans sayfası", "taslak çıkar", "elle boyama doku", "figür kukla gibi".
---

# Drawing with code

> **Language:** reply in the language the user writes in. If that is Turkish, read [SKILL.tr.md](SKILL.tr.md) and `references/tr/` instead (same content) and stop here.

2D pictures with Python. Rule: **do not invent shapes from points; build the form in 3D, project it with a single camera, derive line and light from it.** Perspective, shadow and matching views then come for free. The user is the final judge.

## Getting started

Write your own script in your work folder; do not write output into the skill folder. Required: Python with the numpy, scipy, Pillow, numba and matplotlib packages (`pip install numpy scipy pillow numba matplotlib`). On Windows use `py -3` if `python` is missing. The code uses 4 threads. Blender is needed only to place a turnaround as reference (`blender_ref.py`); in that step `blender_sira.py` looks for Blender in the `BLENDER_EXE` variable first, then on PATH, then in the usual folders.

```python
import sys; sys.dont_write_bytecode=True
sys.path.insert(0, r"<skills>/kodla-cizim/scripts")
from malzeme import *      # cizim and form come with it
```

`<skills>` is the folder that holds these skills.

| Job | Example to copy | Read first |
|---|---|---|
| First try, simple prop | `ornek_ilk.py` | |
| Line only, single-tone shadow | `ornek_cizgi.py` (cannon carriage) | `references/form-cizgi.md` |
| Prop with materials, weapon | `ornek_balta.py` | `references/isik-malzeme.md` |
| Prop sheet: 3/4 + front + side; glass, inner light | `ornek_fener.py` | `references/isik-malzeme.md` |
| Standing figure, pose | `ornek_figur.py` | `references/figur-bas.md` |
| Head, face | `ornek_bas.py` | `references/figur-bas.md` |
| Turnaround, 3D reference | `ornek_turnaround.py`, `blender_ref.py` | `references/turnaround.md` |
| Environment sketch | `ornek_cevre.py` | `references/cevre-kompozisyon.md` |
| Colored character concept | `ornek_konsept.py` + `karakter.py` | the figure and light files |
| Stylized character (big head, big hands, short legs) | `ornek_stilize.py` | `references/figur-bas.md` |
| New outfit, your own body measures (stocky, big) | `ornek_demirci.py` | `references/figur-bas.md` |
| Tiling stone, wood texture | `doku.py` | `references/isik-malzeme.md` |

**Arguments** (`çıktı` = output, `voksel` = voxel size, `ss` = supersampling, `kare klasörü` = frame folder, `boy` = size): `ornek_ilk`, `ornek_balta`, `ornek_cevre`, `ornek_fener`: `[çıktı] [ss]`. `ornek_cizgi`: `[çıktı]`. `ornek_figur`, `ornek_bas`, `ornek_konsept`, `ornek_stilize`, `ornek_turnaround`, `ornek_demirci`: `[çıktı] [voksel] [ss]`. For the turnaround additionally `[kare klasörü] [stilize]`; if you want only the frames, output `-`. `doku.py`: `<klasör> [boy]`. The output can be a .png file or a folder; if a folder, the file is written inside it. A missing number is a draft setting.

Modules: `cizim.py` (canvas, stroke, brush mark, checks), `form.py` (camera, forms, outlines, shadow), `malzeme.py`, `beden.py` (skeleton, torso, hand, foot), `kafa.py`, `karakter.py` (clothed example character), `su_sis.py` (water, reflection, mist). Usage is in the file headers and function descriptions.

## Order

| Stage | What to do | Pass criterion |
|---|---|---|
| 1 Intent | What, seen from where, where the light is, where the eye will go: one sentence each | All four written down |
| 2 Rough form | Big parts, camera; for a figure skeleton and pose | The flat black silhouette is recognizable |
| 3 Secondary form | Belt, fold, bevel, wrapping | Parts separate in the gray state |
| 4 Line | `hatlar` → `agirlik` | Outline thick, inner lines thin; ends do not overshoot |
| 5 Value | `golge`, `ao`, light and shadow as separate families | The subject reads in a small gray version |
| 6 Color, material | `boya_sahne`, `kenar_isigi`, `ressam` | Materials separate even without color |
| 7 Final | Small voxel, `ss=2`, `denetim`, `kucuk` | No blotches or broken lines in a close crop |

At every stage produce an image, open it (with a tool that reads images, e.g. Read), write down the flaws, fix them. Expect **at least 2-3 rounds**: in testing every job took 3-5 rounds. Also crop the face, hands and joints and look at them 2× larger; most flaws did not show in the whole picture.

Keep drafts small (`ss=1`, coarse voxel, 6-30 s). The final takes 10-110 s. Run scripts one at a time. **Memory on a big sheet:** drawing 2800x1480 whole at `ss=2` took 7.4 GB. Open the sheet at `ss=1`, draw each view at `ss=2` inside `pencere(...)`, put it in place with `yapistir` (`ornek_fener.py`, `ornek_turnaround.py`).

## Flow

```python
B=sahne(P,K,s)                       # depth, id, normal
t.boya(B['var']*1., boya_sahne(B,L,TARIF,golge(B,L3),ao(B,.15)))
t.cizgiler(agirlik(hatlar(B,eps=.015,detay=D),4.5,isik=L[:2]),'#221a1e')
```

- Call signatures and axis or sign traps: `references/api.md`. Read it before opening the sources.
- Axes: x right, y up, z into the screen. The character faces -z. `P@R` is a row vector.
- There are two light directions: world (`golge`) and screen (`boya_sahne`, `agirlik`). Convert with `ekranL(K,L3)`.
- `eps`: hidden-line tolerance, about 1% of the scene. Too small and lines break, too big and lines behind come forward.
- `detay=[(noktalar, normal, ad)]` (points, normal, name): veins, stitches, face lines drawn onto the surface.
- `Hacim`: fusing organic form (body, cloth, fur). For hard parts `kutu`, `torna`, `levha`, `tup`; for a flat-faced slanted part `blok(alt, üst)`, for a many-sided body or roof `cokgen(prof, n)`. Join your own mesh with `kaynat`, otherwise the outline breaks.
- Between two parts with the same `ad` (name) no contact line appears; if they should look separate, change the name.

## Rules (tried, held)

1. **One form, many views.** Do not draw a turnaround view by view.
2. **Three line levels:** outer 1, silhouette .5-.6, inner .25-.35. Thinner on the light side, thicker on the shadow side.
3. **Light and shadow families do not mix:** the lightest spot in shadow stays darker than the darkest in light (`isikT`).
4. **Shadow is not black:** a cool, saturated dark tone. On the ground with `carp` mode (multiply).
5. **Metal reflects the environment:** without the dark horizon band metal looks like plastic.
6. **Edge highlight is broken:** only on edges facing the light, not pure white.
7. **Pose first on a figure:** S curve, shoulders and hips tilted opposite, weight on one leg. Calf, forearm and hip swell at different heights on the two sides.
8. **Far plane:** raise the black point (fog with `mix`), do not just paint it blue.
9. **Sparse detail:** about 70% of the surface empty; detail at the focus and on borders.
10. **Few brush marks on the face:** `ressam` ruins a face; turn it off on the face.

## Symptom → fix

| Symptom | Fix |
|---|---|
| Figure like a puppet | Give `Iskelet(leg, gogus)` roll values opposite; raise the fusion amount `k` of `Hacim` |
| Line end pokes out from inside the object in front | `hatlar(hale=2, hale_z=...)`, reduce `eps` |
| Short broken line crumbs | Raise `enaz` (7-10); separate touching parts a little |
| Striped lines in shadow | `golge(..., kapsam=P)`: do not put the ground into the shadow map; raise `pay` |
| Belt or trim on cloth detached from the surface | `h.kusak(...)` instead of a separate pipe |
| Under-layer garment pokes through the outer one | Remove the invisible part with `kes`, do not grow the offset |
| Coat fold is a broken line | Shorten the `kivrim` path, do not let it touch a sharp slit |
| Metal plate is a single color | If the face looks at the eye `metal(duz=.4)`; if turned 3/4 `yassi(metal(...))` |
| Glass invisible or inner light dim | `ornek_fener.py`: glass as a separate layer, light from inside, halo last |
| Arm seam floating in the armless view | Give the arm detail a fourth field `"kol"`, filter it in that view |
| Holes or grain on a hollow shell such as apron or cloak | Thickness at least .12 or 2.5 voxels; when searching the surface `yuzey(..., disaridan=True)` |
| Wood grain in the wrong direction or speckled | `ahsap(olcek=...)`: the big value is the axis along which the grain stretches |
| Grain slides on a round body (barrel, handle) | Give the part's `T` yourself: `T.x` length, `T.y` angle*radius (`ornek_ilk.py`); draw the gaps between boards with `detay` |
| Strip twists in a turned wrapping | Give the face direction with `tup(..., yuz=)` |
| Hand does not hold the object | Bring the palm center to the handle axis (`ornek_konsept.py` `poz()`), look up close |
| Fist like a mitten | `el(kivrim=.8-.9)` gives the separation line; turn the thumb toward the visible side (finger roots to the side, tips to the eye) |
| Hand resting on the waist closes into a ring | Open hand, not a fist: `kivrim=.3`, finger direction forward, `on=(0,1,.1)` |
| Line under a thin shell leaks out | Give that part a small `p.eps` (eye .004, hair .010) |
| A lone short silhouette line on face or body | `p.sus=[(merkez, yarıçap)]` (center, radius): no inner silhouette is drawn in that region |
| Grass behind is in front of the figure | `cizgiler(..., kes=1-figür maskesi)` (1 minus the figure mask) |
| Eyes big and startled | Reduce the white (`#d6cbbd`), `bas(kas=-.7)`, `kac=.1` |
| Forehead too bare | Lower the hairline (`kafa.py`, `sacli`) |
| Subject lost in the background | About 30 L difference between subject and ground; lighten behind it |

## When done

1. `denetim`: L distribution and saturation. Do not call it finished because the numbers are good; look with your eyes.
2. `kucuk`: 160 px color, gray and two-value versions. The subject must read clearly in the first two and roughly in two-value.
3. Face, hand, foot, grip: 2× crop.
4. For a turnaround the row, mirror and model tests (`references/turnaround.md`).
5. Show the user the whole image and the remaining flaws.

## Limits

**Tested:** each example in the table above, on one subject each. The turnaround was placed in Blender 5.3 and compared with the rough model.

**Still weak:**
- One style only: clean line + soft paint. A loose, sketch-like hand line does not come out; even gesture lines look smooth.
- Hands: open hand, fist, handle grip and hand on waist read. No individual finger poses.
- The blacksmith (new outfit) kept thin wrists and a flat nape.
- Stylized proportion holds but the face stays semi-realistic; no shape language beyond big eyes, nose, chin. A small island shadow can appear on the cheek: turn the light a little.
- Cloth folds are placed by hand, a bit mechanical. No self-falling cloth.
- One face type. Age, expression, likeness are limited.
- Clouds and distant mountains come from noise; their shape is weak up close.

**Not tried:** `sisir` (volume from a 2D shape), female measures (`KADIN`, `bas(kadin=True)`), children, proportions below 3 heads, animals, sitting or running poses, interiors, night light, one-point city, how the texture looks in Unity.

**Written in the notes but did not hold:** at the end of the `references/` files.

## Script messages

| Turkish output | Meaning |
|---|---|
| `Sayı bekleniyordu` | A number was expected |
| `L p5/25/50/75/95` / `S ortanca` / `S>70 alan` | Lightness percentiles / median saturation / area with saturation above 70 |
| `L ortanca` | Median lightness per plane (`ön` front, `orta` middle, `arka` back) |
| `ufuk ... çizgi` | Horizon row, number of lines |
| `tepe birimi` | Top unit of the stylized frame; pass it to `blender_ref.py` |
| `baş boyu` / `yarı en px/birim` | Height in heads / half width, pixels per unit |
| `üst/alt satır` / `zemin satırı` / `sutun` | Top and bottom row / ground row / columns |
| `ayna IoU` / `model/kare IoU` | Mirror overlap / model against frame overlap |
| `kaba gövde z ... parça` | Rough body z range and part count |
| `sirada ... beklendi` | Waited this long in the queue |
| `SIRA: ... yer ya da bellek acilmadi` | Queue: no free slot or memory in time; try again |
