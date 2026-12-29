# Human body

Runs with `scripts/vucut.py`; full example `scripts/ornek_vucut.py` (copy it, change the `TIP` and `EK` lines). Torso, arms, legs and feet come out as one piece. **There is no head and no hands:** neck and wrists are left as flat cuts. The arms are held out at 38°.

```python
from vucut import *
h = vucut_kur("kadin", 4, ad="vucut", kalca=1.12, bel=.82)     # Heykel; h.o object, h.A settings
vucut_boya(h)                                                   # skin + plain shorts, preview only
```

Units are **meters**: front −Y, up +Z, floor z=0. `boy` is the height including the head; the cut neck is at about `.86 × boy`. Link to head units (`kafa_yuz.py`, chin −1, top +1): `kafadan(p)` = `p × .115 + KAFA0`, at height 1.80. Fusing the head and hands to the body **has not been done yet**; if asked, say this up front.

## Fast preview first, then Blender

Do not open Blender while searching for settings. The command below gives a gray sheet and proportion measurements in 15–30 seconds (needs `numpy`, `scipy`, `numba`, `Pillow`):

```bash
python "<skill>/scripts/vucut_onizle.py" kadin out/a.png genel,govde 2 kalca=1.12 bel=.82
```

View sets: `genel` (overall), `govde` (torso), `omuz` (shoulder), `kol` (arm), `bacak` (leg), `diz` (knee), `ayak` (foot), `kasik` (groin). When the form is done, produce once with `ornek_vucut.py` (`M=4`, 2–5 min). Preview and final come from the same field; only the fineness differs.

## Types

| Type | What kind of person |
|---|---|
| `sade` | average man, the starting point |
| `kasli` | defined muscles and abs |
| `ince` | thin man; collarbones and sternum read |
| `kilolu` | belly, side fat, thick limbs, no muscle lines |
| `kadin` | narrow shoulders and waist, wide hips, height 1.68 |
| `yasli` | back bent forward, low shoulders, thin limbs, sagging chest and belly, height 1.72 |

Start from the closest type and change a few settings. A setting you do not write comes from the type (`TIPLER_VUCUT`); if not there either, it is 1 or 0 (`B0`).

## Settings

The range is the values tested on the six types; if you go outside, check in the preview first.

| Setting | What it does | Tested range |
|---|---|---|
| `boy` | height including head (m); proportions do not change, everything scales | 1.68–1.80 |
| `omuz` | shoulder width | .87–1.09 |
| `gogus`, `gogus_d` | rib cage width, depth | .86–1.18, .90–1.14 |
| `bel`, `bel_d` | waist width, depth | .86–1.44, .90–1.22 |
| `kalca`, `kalca_d` | hip width, depth | .92–1.22, .92–1.14 |
| `boyun`, `trapez`, `scm`, `girtlak` | neck thickness, shoulder muscle, side neck muscle, Adam's apple | .90–1.10, .80–1.12, .5–1.15, 0–1.15 |
| `kol`, `onkol`, `bilek` | upper arm, forearm, wrist thickness | .70–1.26, .68–1.20, .82–1.19 |
| `bacak`, `baldir`, `eklem`, `ayak` | thigh, calf, knee/elbow/ankle, foot size | .77–1.24, .80–1.18, .87–1.12, .94–1 |
| `popo` | fullness of the buttocks | .66–1.15 |
| `kas` | muscle thickness | .34–1.65 |
| `oluk` | depth of the lines between muscles | .12–1.45 |
| `kemik` | prominence of collarbone, elbow, knee, wrist | .3–1.25 |
| `yag` | subcutaneous layer, thickens everywhere equally (m) | 0–.004 |
| `gobek`, `yan_yag` | belly protrusion, love handles (m) | 0–.085, 0–.012 |
| `meme` | above .6 female breasts, below that fat or sag on a man | 0–.9 |
| `sark` | downward slide of belly and chest (m) | 0–.022 |
| `kambur`, `omuz_dus` | forward bend of the back, shoulder drop (m) | 0–.085, 0–.022 |
| `gogus_yay` | chest muscle becomes one broad slab. At 0, separate fibers; if `kas` is below .7 use this instead of the fibers | 0–1.05 |
| `omuz_in` | the end of the shoulder muscle finishes softly on the arm | 0–1 |
| `kemik_yuz` | collarbone hollows and sternum groove on a thin torso. Tested only with `gogus_yay` | 0–1 |
| `yum` | final smoothing; the larger, the more detail melts. Integer | 3–12 |
| `kol_aci`, `onkol_aci` | spread of upper arm and forearm (degrees). Only the default (38, 30) was tested | – |

## How it works

It is not sculpted with brushes. The body is a distance field (`alan.py`): each limb is a tube with a four-line cross-section (`Boru`), a muscle is either a separate volume (`Yumru`, `serit`) or surface relief (`Alan.kabart`, a negative value is a groove). Only the x≥0 half is computed, symmetry is exact. When adding a new muscle do not write its position by hand: `I.on(x,z)`, `I.arka(x,z)`, `I.kol.yuzey(t,angle)` give surface points, so it stays in place even when the type changes.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Ball-like pillows or strip marks on the chest | on a low-muscle type the fibers stand separately | `gogus_yay=1`; done by building the target cross-section of the front, not by adding height |
| On a thin torso the chest is flat like a board | collarbones and sternum do not read | `kemik_yuz=1`, `yum` 5 |
| Sternum like a scar | groove narrow and deep | keep it wide and shallow (radius .03, depth .0035 m); decide from a Blender render, not from `vucut_onizle.py`, the preview lighting hides hardness |
| A shiny horizontal pillow under a hollow | hollow narrow with steep walls | add a second wide, shallow hollow at the same place; let the lower edge fade broadly |
| Double dark fold under the armpit | the lower edge of the front shoulder muscle leaves a separate line on the arm | soft filling with `kabart` over the line (ready inside `omuz()`); increasing the blend width moves the line, does not erase it |
| Back of the armpit like a tear | shoulder and torso joined narrowly | increase the blend width at the back |
| Break or knot in the middle of the groin | the two legs meet hard at the mirror | the leg also blends softly with its own mirror (`vucut_F`) |
| Wavy edge at the cut neck | cut made before smoothing | move the cut to the very end |
| Small muscle detail not visible | `yum` melts it | lower `yum` first, not the height |
| Step at the front of the elbow | arm axis is angular | the axis turns along an arc (`Iskelet`); if you changed the angle look here |

## Checks

`denetim(o)`: `parca` 1, `acik_kenar` 0, `sifir_yuz` 0. `kirik(o)`: at most a few hard edges, all between the toes (z < .02); 0 elsewhere. Read the proportions from the `OLCU` lines of `vucut_onizle.py`. Errors hide in the overall view: look separately at chest, armpit (from front, below, behind), groin, knee and foot; `ornek_vucut.py` gives these in its `_yakin` table.

## Limits

- The body was built only for this standing pose; no other pose was tried.
- If it goes into a game it needs retopology and baking. The clothing and stylized body lessons have not been covered yet.
