# Head and whole face

| Wanted | Use | Example |
|---|---|---|
| **Male face** (general, adult) | `erkek_yuz()`, `scripts/erkek_yuz.py` | `ornek_erkek_yuz.py` |
| Female, angular, round, long, old; mixed type; study head | `yuz_kur(tip)`, `scripts/kafa_yuz.py` | `ornek_kafa.py` |
| A face that will need expressions (smile, blink...) | `erkek_yuz()`, then `mimik.md` | |

`erkek_yuz` is newer: brow ridge, cheekbones and eyelids were built to real head measurements. The settings of the two paths are separate and cannot be passed to each other.

## Male face (`erkek_yuz`)

```python
from erkek_yuz import *
temiz()
o, N, c = erkek_yuz()                  # o: head object, N: head + eye objects, c: eye center
o, N, c = erkek_yuz(govde=dict(sakal=.2, burun=dict(kemer=.022), parca=dict(elmacik=.045), boya=dict(kas=(.10,.06,.035))),
                    goz=dict(iris=(.06,.16,.22)), asim=1)
```

`govde` and `goz` change only the settings you write. No need to write stage by stage, one call finishes the face; look at it in gray. When a setting changes, run again from the start; `goz_tak` renews the head mesh, do not use the old `Heykel` afterwards.

| `govde` setting | What it does | Default |
|---|---|---|
| `gx`, `gz`, `korn` | sideways and vertical position of the eye; how far the cornea sits behind the front of the brow | .28, .045, .094 |
| `kok`, `uc`, `kemer` | forward projection of the nose root and tip, hump | .838, 1.025, .012 |
| `kanat_en`, `burun_alt`, `dz`, `uc_yuk` | nose wing width, bottom; height of nose and tip | .136, .049, .056, .008 |
| `az`, `ust_dol` | mouth height, upper lip fullness | −.558, .042 |
| `boyun`, `sakal` | neck thickness; gray stubble shadow (0 none) | 1.06, .5 |
| `burun`, `kulak`, `agiz` | settings of those modules (`burun.md`, `kulak.md`, `agiz.md`) | |
| `parca` | amounts of the skull parts, + outward: `kas_ic`, `kas_dis`, `sakak`, `elmacik`, `yanak_cukuru`, `cigneme`, `cene_ucu`, `cene_yani`, `cene_dar`... (`PARCA` table) | as in the table |
| `boya` | `ten`, `kas` (brow color), `kas_en` | |

`goz`: `iris` color; `ust`, `alt` lid openness (.80, .96; smaller = narrowed); the other names are the lid shape (`GOZ` table), do not touch. `asim=0` makes the face fully symmetric.

Tested colors (linear RGB; renders lighter and more vivid than what you type, start dark): brow light brown `(.23,.105,.045)`, brown `(.10,.06,.035)`; eye green `(.055,.115,.045)`, blue `(.06,.16,.22)`. Almost no stubble shadow: `sakal=.06`. The brow here is paint; for a close-up or a raised brow use `kas_kur` in `sac.md`.

The default values are the face that was approved in testing. Changes tried: `sakal`, `burun` hump, `elmacik`, brow and eye color. If you change anything else, check in gray.

**Why it is built this way**
- **The head is a single surface.** Front, side and back are three curves plus named parts giving one distance table. A head built by intersecting front and side surfaces looked like a box.
- **Nose and mouth are added as relief on top of the underlying face**, they do not impose their own depth. Otherwise the area around the mouth sinks like a bowl and a shelf is left under the nose.
- **The eyelid is a separate ring**: it wraps the sphere, has a thick margin, and its outer edge is stitched to the opening skin. With a lid carved into the surface the margin stayed thin and jagged.
- **The brow edge is settled back in the last step**; the smoothing done while adding parts erases it.

| What you see | Cause | Fix |
|---|---|---|
| Dark gap at the outer eye corner | Sphere too far back | reduce `korn` |
| Nose looks glued on | Wing groove narrow and deep | `burun=dict(oluk=.040, kanat_kal=.029)`; keep it shallow and wide |
| Gray band above the lip | Too much stubble shadow | `sakal` .5 or below |

## Other types (`yuz_kur`)

Runs with `scripts/kafa_yuz.py`; full example `scripts/ornek_kafa.py` (copy it, change the `TIP` and `EK` lines). Nose, ears, mouth and eyes are not arranged one by one; `yuz_kur` builds all of them in the right order. Everything from here down (types, `kafa` and `sekil` settings, symptoms) applies only to `yuz_kur`; **Proportion** and **Checks** apply to both.

```python
from kafa_yuz import *                 # also brings burun, kulak, agiz, goz_cevresi, heykel and sahne
temiz()
h, N = yuz_kur("kadin")                # h: Heykel, N: head + eye objects
h, N = yuz_kur("koseli", burun=("kemerli", dict(kemer=.020)), agiz="ince", goz=dict(acik=.9),
               kafa=dict(yanak=.9), sekil=dict(cene=1.05), iris=(.06,.16,.22), kas=(.10,.06,.035))
```

`burun`, `kulak`, `agiz`, `goz` are given in three forms: `"type"`, `("type", {setting})` or just `{setting}` (added to the type's own part). `kafa` and `sekil` are also added on top of the type's values: only the setting you write changes, the others come from the type. Part settings are in their own files: `burun.md`, `kulak.md`, `agiz.md`, `goz.md`. The remaining free settings go to `ten_boya` (`ten`, `kas`, `kas_en`, `kirpik`). `yuz_kur` builds the head itself; do not put `kafa()` or `kafa_yalin()` before it. When a setting changes, run again from the start. The stage-by-stage writing and the stage table in SKILL.md are not required here; `yuz_kur` is a single call.

`kas` is a different thing in two places: `kafa=dict(kas=1.3)` is the brow **bone**, `yuz_kur(..., kas=(r,g,b))` is the brow **color**.

### Types

| Type | What kind of person | Parts |
|---|---|---|
| `erkek` | old general male; for new work use `erkek_yuz` | all plain |
| `koseli` | strong jaw, pronounced brow | hooked nose, thin mouth, angry eyes |
| `kadin` | narrow jaw, full cheeks, large eyes | thin nose, small ears, full mouth, wide eyes |
| `yuvarlak` | heavy, double chin, no sharp jawline | round nose |
| `uzun` | narrow, long face | eagle nose, wide mouth, hooded eyes |
| `yasli` | sagging cheeks, wrinkles, gray brows | all four old |

For a new person start from the closest type. **Head and shape first, then parts:** putting a different nose on the same head gives sibling faces.

**The types' own values** (everything not written is default; source `TIPLER_KAFA`):

| Type | `kafa` | `sekil` |
|---|---|---|
| `koseli` | boyun 1.06, scm 1.05, trapez 1.12, cene_kose 1.25, kas 1.35, elmacik 1.1, duzlem .6 | cene 1.07, cene_ucu 1.16, cene_ileri .02, alt 1.05, kas_ileri .012 |
| `kadin` | arka .85, boyun .90, scm .34, trapez .80, girtlak .5, cene_kose .6, kas .25, elmacik .8, yanak 1.25, sakak .6, duzlem .12 | cene .90, cene_ucu .82, alt .93, goz 1.10, burun .82, agiz .95, alin_egim −.02 |
| `yuvarlak` | boyun 1.10, scm .25, trapez 1.10, girtlak 0, cene_kose .75, yanak 1.45, gidi 1, elmacik .75, sakak .4, kas .6, duzlem .08 | en 1.05, elma 1.06, cene 1.05, alt .94, goz .95 |
| `uzun` | boyun .92, cene_kose .8, yanak .85, elmacik 1.05, duzlem .45 | en .94, alin 1.03, orta 1.05, alt 1.10, cene .95, cene_ucu .95 |
| `yasli` | boyun .92, scm 1.15, trapez .9, girtlak 1.15, yanak .45, elmacik 1.2, sakak 1.7, sarkik 1, yas 1, duzlem .4 | alt .95, cene 1.02 |

**Mixing types.** Take the body from the closest type, add only the parts of the other type and a few `kafa` settings. Tested example, a heavy old man:

```python
h, N = yuz_kur("yuvarlak",
    kafa=dict(yas=.7, bant=.25, cukur=0, gidi=.7, cene_kose=.6, sakak=.8, duzlem=.12),
    burun=("yasli", dict(kemer=.020)), kulak="yasli", agiz=("yasli", dict(gulus_iz=.45, kukla=.003)), goz="yasli",
    sekil=dict(en=1.03, elma=1.04, cene=.94, cene_ucu=.84, alt=.94), iris=(.06,.16,.22), kas=(.20,.155,.12))
```

Do not stack the `kafa` values of two types as they are: `sarkik` conflicts with `yanak`, `bant` with `gidi` (Symptom table). With `yas` on, lowering `gidi` to .35 produced layered folds under the chin; at .7 they disappeared.

## `kafa` settings (form; when building from scratch)

The range is the values tested on the six types; if you go outside, check in gray.

| Setting | What it does | Default | Range |
|---|---|---|---|
| `arka` | length of the skull toward the back | .865 | .85–.865 |
| `boyun` | neck thickness | 1 | .90–1.10 |
| `scm`, `trapez`, `girtlak` | side neck muscle, shoulder muscle, Adam's apple | 1 | .25–1.15, .8–1.12, 0–1.15 |
| `cene_kose` | jaw corner (masseter) | 1 | .6–1.25 |
| `elmacik`, `kas`, `sakak` | cheekbone, brow bone, temple hollow | 1 | .75–1.2, .25–1.35, .4–1.7 |
| `yanak` | fullness under the cheekbone | .6 | .45–1.45 |
| `gidi`, `sarkik` | double chin; jowl sagging over the jawline | 0 | gidi 0, .7, 1; sarkik 0 or 1 |
| `yas` | forehead lines, frown lines, eye corners, neck bands; proportional | 0 | 0, .7, 1 |
| `bant` | ratio of the neck bands when `yas` is on; lower it on a neck with a double chin | 1 | .25–1 |
| `cukur` | fixed hollow on the cheek; 0 for a full cheek | 1 | 0 or 1 |
| `duzlem` | pulling the face toward flat planes | .35 | .08 (soft)–.6 (hard) |

## `sekil` settings (at the very end; skin and eyes deform together)

| Setting | What it does | Default | Range |
|---|---|---|---|
| `alin`, `orta`, `alt` | height of the three parts of the face | 1 | 1–1.03, 1–1.05, .93–1.10 |
| `en`, `elma` | face width; width at cheekbone level | 1 | .94–1.05, 1–1.06 |
| `cene`, `cene_ucu`, `cene_ileri` | jaw width, chin tip width, forward projection | 1, 1, 0 | .90–1.07, .82–1.16, 0–.02 |
| `kas_ileri`, `alin_egim` | brow forward, forehead backward (+) | 0 | 0–.012, −.02–0 |
| `goz`, `burun`, `agiz` | scaling a part in place | 1 | .95–1.10, .82–1, .95–1 |
| `goz_ara`, `goz_z` | spreading, raising the eyes | 0 | not tried |

`en`, `elma` and `cene` stack up in the same place. If the excess of `en` + `cene` at chin level passes .10 in total, the face becomes boxy.

## Proportion (chin −1, top +1)

- Eyes exactly in the middle (z=0), brow +.14, bottom of the nose −.43, mouth −.62. Hairline to brow, brow to bottom of nose, bottom of nose to chin are three equal parts.
- Width/height about .67. The widest place is the upper back of the skull, not the face.
- Seen from the side the ear is behind the middle of the head, between brow and bottom of nose.
- The neck leans forward and enters under the skull spreading wide. A straight cylinder looks like a pipe.
- Side plane: the line from temple to chin separates the front of the face from the side. If this line does not read, the head looks like an egg.

## Why it is built this way

- **The masses are blended as volume** (skull, face, neck, muscles), then become one mesh. A mass added with a brush leaves a joint.
- **The planes are given with a cage:** ~45 named face points are joined into flat triangles and the skin is pulled toward them. Its effect is reduced on the skull, otherwise corners remain on a bald head.
- **The mouth module brings the surface to a fixed depth.** When cheek fullness changes, a hook-like fold remains at its border; `agiza_hazirla` before the mouth and `yanak_erit` after it remove it. If the cheek fold on a smiling mouth gets erased too, lower it, e.g. `erit=.4` (not tried).
- **The deformation is applied to the eyes too.** If only the skin deforms, the sclera sticks out of the skin and a pink strip appears at the inner corner.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Hook line next to the mouth | Cheek and mouth depths differ | use `yuz_kur`; if arranging by hand, `agiza_hazirla` and `yanak_erit` |
| Pink strip at the inner eye corner | Eye objects not deformed | pass `N`, not `[h.o]`, to `yuz_sekli` |
| Lumpy area under the chin | Double chin and jawline are separate masses | use `gidi`, do not add balls by hand |
| Corner mark on the skull | `duzlem` at full strength in the hair region | `duzlemle(..., sac=.35)` |
| Faces look like siblings | Only parts changed | change `kafa` and `sekil` |
| Notch between cheek and jaw | `sarkik` with a high `yanak` | On a full face `sarkik=0`, use `gidi` instead |
| Two notches under the chin | Neck band runs into the double chin | `bant=.25` |
| `yanak` raised, cheek still hollow | Fixed hollow and the mouth's smile fold | `cukur=0`, on the mouth `gulus_iz` .45 |
| Layered folds under the chin | `yas` on, `gidi` low | `gidi` .7–1 |
| Face like a box, square chin | `en`, `cene`, `cene_kose` stacked | `cene` .94, `cene_kose` .6, `cene_ucu` .84 |
| Gray brow looks blue | neutral gray drifts to blue next to warm skin | warm, dark gray: `kas=(.20,.155,.12)` |
| Looks tired, not old | Only wrinkles added | `sarkik`, low `yanak`, high `sakak`, gray brow color together |

## Study head (Asaro)

`TIP="etut"`: a study head without a nose, with flat planes. For seeing where light breaks; it is not a finished face.

## Checks

1. 8 gray angles: silhouette, nape, under the chin. Then color: inner eye corner, side of the mouth, under the nose. If the nose hump changed, also render the close side frame in `burun.md`.
2. `KIRIK` 0, `denetim` single piece, open edges 0, `sifir_yuz` 0. On the `PROFIL sifir yuz` line the number to look at is `kalan`; the first is the count before the fix. `DUDAK ters` must be 0: a flipped face at the mouth line looks like a tear. Also look at the `agiz_alttan` frame (mouth from below).
3. `yuz_kur` is 1.8–3.1 million vertices, 3–7 minutes; `erkek_yuz` 1.2 million vertices, 2–3 minutes. Do not start if free memory is below 4 GB. On Windows the shared queue waits for this by itself: `python "<skill>/scripts/blender_sira.py" --sure 900 --bekle 1500 -- --factory-startup -P <betik> -- ...`.

## Limits

- The skull is almost the same in all six types; the difference is in the lower half of the face.
- On `kadin` the jaw corner stays a bit wide.
- No hair; the head comes out bald. The brow is paint, not strands. The `yuz_kur` face is symmetric, `erkek_yuz` slightly asymmetric. No child face. Likeness of a real person is not approved.
- The `erkek_yuz` measurements were tuned to a single head: for a general male. Versions of the other five types built this way are not approved yet and are not in the skill; they are built with `yuz_kur`.
- `erkek_yuz` leaves small faces that intersect each other around the eye (785); no visible trace.
