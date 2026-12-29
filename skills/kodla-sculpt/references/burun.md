# Nose

Runs with `scripts/burun.py`; full example `scripts/ornek_burun.py` (copy it, change the `BURUN`, `KULAK`, `AGIZ`, `GOZ` lines at the top). **Human nose** only. If a whole face is wanted, start from `kafa.md`; `yuz_kur` there builds the nose too, and its settings are still here.

```python
from burun import *                    # also brings kulak, agiz, goz_cevresi, heykel and sahne
temiz(); h = kafa_yalin()              # NOT kafa(): draft nose and ears would overlap the new ones
B = burun_kur(h, "sade", kemer=.012)   # type + any setting you want
K = kulak_kur(h, "sade"); A = agiz_kur(h, "sade"); S, N = goz_kur(h, "sade")
dudak_boya(h, A); burun_boya(h, B); kulak_boya(h, K)
```

The face is not built stage by stage but with these single calls; the stage table and `kopya` in SKILL.md are not needed here. The second `BICIM` line belongs to the ear.

The order is fixed: `burun_kur` → `kulak_kur` → `agiz_kur` → `goz_kur` → paints. Since the head starts without ears, ears must be built too; their settings are in `kulak.md`. When a setting changes, start from the head; do not call `burun_kur` a second time on the same head. Do not `remesh` afterwards: the nostril closes.

`burun_kur` leaves a protection on the head, so `agiz_kur` does not touch the nose. If you write a new step that touches the nose area, multiply by `h.koru(points)` (1 face, 0 nose).

**If you use your own head**, the dimensions must match those in `goz.md` (chin z=−1, top z=+1, face −Y, X symmetric) and the nose area must be empty and flat.

## Types and settings

Ready types: `sade`, `kemerli` (hooked), `kartal` (hooked, tip down), `kalkik` (upturned), `genis` (wide), `ince` (thin), `yuvarlak` (round), `yasli` (old). Start from the closest one. The unit is the head unit; 1 unit ≈ 11.5 cm. "Range" means tested values; a value in between does not break things, but there is no guarantee it makes a visible difference. If you go outside, check in gray.

| Setting | What it does | Plain | Range |
|---|---|---|---|
| `kemer` | bony hump on the bridge | 0 | 0–.024 |
| `cukur` | inward curve of the bridge | 0 | 0–.014 |
| `uc_z` | tip height; larger (closer to zero) is more upturned | −.326 | −.350 – −.304 |
| `uc` | forward projection of the tip | 1.000 | .984–1.012 |
| `uc_en`, `uc_boy` | width and height of the tip | .053, .056 | .043–.068, .056–.066 |
| `kanat_en` | half spread of the wings (alae) | .146 | .128–.170 |
| `kanat_boy`, `kanat_kal` | wing length, thickness | .055, .033 | .050–.066, .029–.034 |
| `kok_en`, `kemik`, `bel`, `sirt_uc` | half width of the bridge, top to bottom | .056, .060, .050, .060 | .050–.064, .051–.072, .042–.064, .050–.078 |
| `alt` | distance from the tip center to the lower plane | .056 | .050–.060 |
| `taban_z`, `kanat_z` | height where the bottom of the nose turns into the lip, and of the wing | −.421, −.364 | −.421 – −.380, −.366 – −.330 |
| `dolgu`, `oluk`, `yay` | fullness between tip and wing; how the wing fuses into the body; how the side wall opens above the wing | .026, .054, .18 | .026–.028, .054–.068, .18–.28 |
| `kok` | forward projection of the root between the eyes | .848 | .838–.856 |
| `dip` | softness of the wing's blend into the face | .050 | .050–.066 |
| `delik` | nostril size | 1 | .82–1.08 |
| `vox` | fusing mesh | .0105 | .008–.0105 |

### How the types differ from plain

Check the type's own value before changing it; a small difference such as `genis` + `uc_z=-.340` is not visible.

| Type | Values |
|---|---|
| `kemerli` | kemer=.024, kok=.852, uc=1.005, kemik=.066 |
| `kartal` | kemer=.02, kok=.856, uc_z=-.35, uc=1.004, alt=.05, taban_z=-.414, uc_en=.048, kanat_z=-.366 |
| `kalkik` | cukur=.014, uc_z=-.304, uc=.985, alt=.058, kemik=.055, bel=.046, sirt_uc=.056, uc_en=.05, kanat_en=.138, delik=.95, vox=.008 |
| `genis` | kanat_en=.17, kanat_kal=.034, kanat_uz=.072, kanat_boy=.066, kanat_z=-.36, kanat_egim=10, kanat_don=42, kanat_yat=36, dolgu=.028, oluk=.068, dip=.066, yay=.28, kok_en=.064, kemik=.072, bel=.064, sirt_uc=.078, uc_en=.066, uc_boy=.062, uc_cift=.024, uc=.984, uc_z=-.33, kok=.838, delik=1.05 |
| `ince` | kanat_en=.128, kanat_kal=.029, kanat_boy=.05, kok_en=.05, kemik=.051, bel=.042, sirt_uc=.05, uc_en=.043, uc_cift=.018, uc=.992, direk=.021, delik=.82, vox=.008 |
| `yuvarlak` | uc_en=.068, uc_boy=.066, uc_cift=.024, uc=.995, kanat_en=.16, sirt_uc=.074, cukur=.008, alt=.06, dip=.06 |
| `yasli` | uc_z=-.35, uc=1.012, kemer=.012, kanat_boy=.06, kanat_en=.154, uc_en=.06, uc_boy=.06, taban_z=-.416, bel=.05, delik=1.08, dip=.06 |

### Mixing types

As the base choose **the type that holds the width** (wide, thin, round), and add bridge and tip with settings. Hump and tip are judged from the side; they are not visible from the front.

| Wanted | Setting to add | Status |
|---|---|---|
| slight hump | `kemer=.020` (.012 is almost invisible) | tested |
| clear hump | `kemer=.024` | value of the `kemerli` type |
| wide, slightly hooked, tip **a bit** down | `"genis", kemer=.020, uc=1.0, uc_z=-.350, alt=.054, taban_z=-.394, kanat_z=-.340` | tested, clean |
| wide, hooked, tip **clearly** down | `"genis", kemer=.022, uc=1.004, uc_z=-.350, alt=.056, taban_z=-.380, kanat_z=-.330, uc_en=.058` | tested, clean |
| plain, tip down | `"sade", uc_z=-.350, alt=.054, taban_z=-.388, kanat_z=-.338` | tested, clean |

**What makes the tip point down is not lowering the tip, but raising the base and the wing.** The underside of the tip must stay below the base. Do not take `uc_z` below −.350: the nose overflows the region it was built for and the columella tears (`KIRIK` comes out in the hundreds).

- **When widening**, do not only increase `kanat_en`: `dip`, `dolgu`, `oluk`, `yay` increase too. Start from the `genis` type.
- **With a small nostril** (`delik` below 1) or a narrow nose use `vox=.008`; a coarse mesh folds at the bottom of the nostril. `kalkik` and `ince` do this themselves.

## Position and proportion

- A triangular wedge from the side: root at eye level, tip most forward, base turns into the lip. Half of the wing sits buried in the face.
- The side wall ends quickly (~15 mm), the cheek starts there. A long slope reaching down to the cheek makes the nose look like a tent.
- The bridge is narrow and round, giving a single highlight line. A flat, wide bridge gives two parallel lines.
- From below: tip in front, wings at the sides, columella in the middle. Nostrils are not round but slanted beans.
- On a wide nose the bridge stays medium and opens toward the wings downward.

## Why it is built this way

- **First the flesh the nose sits on.** If the cheek falls back next to the nose, the nose looks glued on; `burun_kur` fills the cheek itself.
- **Wedge first, then swelling.** If tip and wings are added as separate balls you get "three balls".
- After fusing, the mesh is settled back to the wanted shape; a general smoothing ruins the wing edge.
- **If a step selects vertices by normal, it leaves a seam on a protruding part** (the front is pushed, the back stays). Selection must be by position and fade softly.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Jagged mark behind and under the wing | A step after the nose pushed only the front of the wing | Multiply that step by `h.koru` |
| `KIRIK` above zero, nothing visibly wrong | Nostril bottom folded | `vox=.008` |
| Ratio above zero on the `BICIM` line | Mesh did not settle to the shape, the wing may be pierced | Revert the last setting, render close from below |
| Gray ring inside the nostril | Paint not called, or called before `goz_kur` | Call `burun_boya` after `goz_kur` |
| Two noses inside each other | Started with `kafa()` or `kafa_kulaksiz()` | Start with `kafa_yalin()` |

## Checks

1. **Gray** first, with `puruzsuz(h.o)`. Errors are not visible from the front. For hump and tip a full side view is required: `YAN`, `(0,-.90,-.24)`, `.24`. For seams these four close angles are required (direction, target, size); on a long nose increase the size a little:
   - lower side `(.75,-.45,-.62)`, `(.13,-.86,-.38)`, `.085`
   - back `(.55,0,-.85)`, `(.15,-.84,-.40)`, `.06`
   - wing `(.95,-.55,-.05)`, `(.13,-.86,-.38)`, `.10`
   - from the bottom `(0,-.42,-.95)`, `(0,-.90,-.38)`, `.14`
   A round disk at the bottom of the nostril in the gray render is normal; paint covers it.
2. `kirik(h.o)` (any time after `agiz_kur`) 0, `denetim(h.o)` single piece and open edges 0.
3. One type, gray and color together, takes ~2–5 minutes; with `vox=.008` ~2.8 million vertices. At most two Blenders at the same time.

## Limits

- `kemerli` and `kartal` look alike from the front; the difference shows from the side.
- No crooked, broken or asymmetric nose; the two sides mirror each other.
- `kafa_yalin()` is a single, older, near-male head; for female, old or a different chin use `kafa.md`.
- Nose hair, piercing and matching a real person's nose have not been tried.
