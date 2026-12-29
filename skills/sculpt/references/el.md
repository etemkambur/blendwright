# Human hand

Runs with `scripts/el.py`; full example `scripts/ornek_el.py` (copy it, change the `TIP_`, `POZ_`, `EK` and `SOL` lines). Fingers, palm, wrist and a short forearm come out as one piece.

```python
from el import *
temiz(); h = el_kur("sade", "rahat")          # Heykel; h.o object, h.A settings
el_boya(h, DERI_TIP["sade"])                    # skin + nail color
sol_el(h)                                       # only if a left hand is wanted, last
```

Units are **centimeters**, right hand: +z toward the fingers, +x thumb side, +y back of the hand, −y palm; (0,0,0) is the middle of the wrist line. The plain hand (wrist line → middle fingertip) is about 19 cm long. Conversion: `× KAFA` (1/11.5) for head units, `× .01` (meters) for `vucut.py`. Fusing the hand to the wrist **has not been done yet**; if asked, say this up front.

## Types and poses

| Type | What kind of person |
|---|---|
| `sade` | average man, the starting point |
| `ince` | woman's hand: long, slim, faint knuckles and tendons, long nails |
| `kalin` | big, wide palm, thick fingers and wrist |
| `yasli` | swollen joints, prominent tendons and veins, creased skin, spotted |

| Pose | |
|---|---|
| `rahat` | open, fingers slightly curled. Approved on all four types |
| `yumruk` | thumb over the index and middle fingers (fist). Approved with `sade` |
| `isaret` | index finger straight, the others closed (pointing). Approved with `sade` |

Poses also work with the other types: `ince` + `yumruk` (left hand) and `yasli` + `isaret` were tried; both came out as one piece with no open edges. A user has not reviewed these two. Flaws seen: on the slim fist the thumb stands slightly away from the palm, leaving a dark hollow under it; on the old pointing hand there is a small swelling at the base of the index finger. For a new combination always look at the `_yakin` (close-up) render.

## Settings

`el_kur(tip, poz, **ek)`: a setting you do not write comes from the pose, then the type, then `E0`. The range is the values tested on the four approved types; if you go outside, look at the render.

| Setting | What it does | Tested range |
|---|---|---|
| `olcek` | the whole hand | .89–1.05 |
| `kalin`, `avuc_en`, `bilek` | finger thickness, palm width, wrist | .85–1.15, .88–1.11, .86–1.13 |
| `boy` | bone lengths of the four fingers (base, middle, tip) (cm) | see the `sade` and `ince` rows |
| `eklem`, `bogum` | finger joint swelling, knuckles | .55–1.55, .82–1.12 |
| `yag` | fullness of the finger pads | .86–1.02 |
| `tenar`, `hipotenar` | palm pads at the thumb base and under the little finger | .90–1.09, .92–1.09 |
| `ulna` | wrist bone on the little finger side | .25–1.35 |
| `kiris`, `damar` | tendons on the back of the hand, veins | .32–2, 0–1.9 |
| `cizgi`, `bogum_cizgi` | palm lines, joint creases | .85–1.25, .55–1.7 |
| `leke` | age spots (paint only) | 0–1 |
| `tirnak_boy`, `tirnak_en` | nail | .92–1.14, .95–1.03 |
| `yelpaze`, `bukum` | finger spread, (base, middle, tip) joint bend; degrees | the `POZ` and `yasli` rows |
| `bp_…` | thumb position, length, direction, bend | the `POZ` rows |
| `asama` | 1 rough, 2 form, 3 detail. While searching for the form, `asama=2, bolme=0` is much faster | 1–3 |

## How it works

It is not sculpted with brushes; the hand is a distance field, turned into a mesh with `openvdb`. Each bone is a part with its own cross-section along its axis: flat and bony on the back, padded underneath. Fingers blend softly into the palm but **do not blend into each other**; at least `ara` of gap stays between them; the skin web at the base is a separate part. In a closed pose it is the other way round: neighboring fingers rest against each other on a flat face. Tendons, veins, lines and nails are also inside the field, not drawn afterwards.

When searching for a new pose: first set base/middle/tip bends, look from eight directions with `asama=2, bolme=0`, then place the thumb. The thumb **must touch** the other fingers; a gap left between them looks like a hole from the back of the hand.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Fingers melted together | fingers were blended softly | there is no soft blend between fingers, there is the `ara` gap |
| Every joint swollen like a knot | blend width is the same in every direction | wide blend only on the inner (palm) corner, narrow on the sides and back |
| Hard edge at a bent joint | blend width jumps with the nearest bone | width must change continuously |
| Fine scratch on the surface | the field jumps somewhere: search margin smaller than blend width, or wrong nearest point on a bent tube | keep the margin larger than the largest blend; on a tube minimize (distance − radius), not distance |
| Line circling the fingertip | tip cap starts while the profile is narrowing | the cap starts parallel to the bone |
| Thin horizontal bands on a finger | profile table is piecewise linear | the table is read with a smooth curve (`_tablo`) |
| Square hollow or pit inside a finger on the fist | gap between base and tip bones | a closed finger is built with its own cross-section (`_kapali_parmak`): it fills until the palm faces touch |
| Dark hole between thumb and index | thumb is far from the fingers | move the thumb closer, add flesh with `bp_et` and `bp_dolgu` |
| On the fist a palm line runs over the fingers | line position was searched with the finger closed | the line is placed while middle and tip bones are hidden (`kisa`) |

## Checks

`denetim(o)`: `parca` 1, `acik_kenar` 0, `sifir_yuz` 0. `kirik_el(h)`: the hard edge at the nail border is normal. Outside the nails, near 0 on an open hand, may be around a hundred in closed poses; all of them must be in creases where fingers touch, not on flat surfaces. Errors hide on the palm side and between fingers: always look at the `_yakin` table of `ornek_el.py`.

## Limits

- Approved but not flawless: on the fist the middle knuckle of the little finger is a bit angular from the side, and the outline of the fist is square from a full side view; on the open hand, seen from the palm, there is a small pit under the little finger nail (mostly `yasli`).
- There are only three poses. Holding objects, flat palm, fingers pressed together have not been tried.
- If it goes into a game it needs retopology and baking.
