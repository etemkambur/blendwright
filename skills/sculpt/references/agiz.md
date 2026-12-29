# Mouth and lips

Runs with `scripts/agiz.py`; full example `scripts/ornek_agiz.py`. **Human mouth, closed** only. For an animal mouth use the `cizgi` + `kis` row in SKILL.md.

```python
from agiz import *                   # also brings goz_cevresi, heykel and sahne
temiz(); h = kafa()
A = agiz_kur(h, "sade", en=.210)     # type + any setting you want
S, N = goz_kur(h, "sade")            # eyes
dudak_boya(h, A)                     # AFTER goz_kur
Goruntu(CIK,900,760).cek("agiz", N, [("on",ON,(0,-.83,-.62),.19)], renkli=True)
```

The order is fixed: `agiz_kur` → `goz_kur` → `dudak_boya`. `goz_kur` paints the skin and also an old, fixed-position lip; `dudak_boya` removes it and applies the new one. The stage-by-stage writing rule is for the head itself; the mouth is a single call. When you change a setting, rerun starting from the head; do not call `agiz_kur` a second time on the same head.

**If you use your own head**, the dimensions must match those in `goz.md` (chin z=−1, top z=+1, face −Y). `agiz_kur` builds the mouth area at absolute positions: front of the dental arch y≈−.85, bottom of the nose z≈−.45, chin tip z≈−.86. If your face does not have these dimensions the mouth will not sit on it. If you use `goz_kur(..., boyali=False)`, paint the head yourself with `boya(...)` before `dudak_boya`; it errors if there is no `Renk` layer.

## Types and settings

Ready types: `sade`, `dolgun`, `ince`, `genis`, `gulen`, `asik`, `yasli` (plain, full, thin, wide, smiling, downturned, old). Start from the closest one and change a few settings. The unit is the head unit; 1 unit ≈ 11.5 cm.

**Mixing types:** take the type that gives the lip thickness as the base, add expression and age from the other.
- Expression: `en`, `kose_z`, `gulus`, `kose_kabar`, `cene_oluk`. For a slight smile, `kose_z` .02–.03.
- Age: `gulus_iz`, `kukla`, `ust_cizgi`, `burus`. Middle age is between `sade` and `yasli`.
- Example, a middle-aged thin-lipped slight smile (from a test run, not approved by a user): `agiz_kur(h,"ince",en=.236,ust=.032,alt=.047,ust_dol=.020,alt_dol=.022,kose_z=.029,kemer=2.1,gulus=.016,gulus_iz=.42,kose_kabar=.014,kukla=.001,ust_cizgi=.0001,cene_oluk=.007)`

| Setting | What it does | Plain | Tested range |
|---|---|---|---|
| `en` | mouth half-width | .218 | .206–.250; iris center is .275, do not pass it |
| `z` | height of the mouth line | −.612 | only −.612 |
| `ust`, `alt` | lip heights | .066, .090 | .032–.086, .047–.112 |
| `ust_dol`, `alt_dol` | forward protrusion of the lip | .034, .036 | .018–.044, .021–.048 |
| `kose_z` | + corner up (smiling), − down (downturned) | −.006 | −.036–.036 |
| `yay`, `tepe` | depth of the M (cupid's bow), distance of the peaks from center | .14, .20 | .06–.14, .17–.20 |
| `kemer` | how the corners turn backward | 2.0 | 2.0–2.15 |
| `on` | whole mouth area forward/back | 0 | −.012–.004 |
| `cizgi` | depth of the mouth line | .75 | .65–.75 |
| `filtrum` | philtrum (groove under the nose) | .0045 | .002–.0045 |
| `kose_cukur`, `kose_kabar` | corner pit, muscle swell outside it | .010, .009 | .010–.013, .009–.015 |
| `cene_oluk` | shadow under the lower lip | .010 | .006–.015 |
| `gulus`, `gulus_iz` | cheek lift, depth of the fold coming down from the nose | .006, .40 | .006–.017, .28–.62 |
| `kukla` | fold from the corner to the chin (marionette line) | 0 | 0–.006 |
| `kenar`, `tohum` | ridge at the upper lip border, random layout of fine lines | .0035, 3 | not changed |
| `burus`, `ust_cizgi` | fine lines on the lip, age lines above the upper lip | .00045, 0 | .00045–.0007, 0–.0006 |

Lip color: `dudak_boya(h, A, ust=(.35,.105,.088), alt=(.47,.170,.138))`, linear RGB. The upper lip stays darker than the lower.

## Position and proportion

- The mouth line is about one third of the way from the bottom of the nose to the chin. A plain mouth is ~50 mm; upper lip ~7.6 mm, lower ~10 mm.
- The corner does not go past the middle of the iris.
- From the side the upper lip is in front of the lower. From below the lips draw an arc, they are not flat.
- The M is gentle and is on the **upper edge** of the upper lip. The mouth line dips only a little in the middle, it does not become a V.
- The upper lip is made of the central tubercle and two sides, the lower lip of two cushions.

## Why it is built this way

- **Dental arch first.** The lip is not drawn on a flat face; it wraps a barrel-like bulged surface and the corners turn backward.
- **Grooves and folds are surface transitions, not lines.** In their first version the philtrum, smile fold and corner looked drawn with a ruler. On a young face do not deepen the fold, raise the cheek (`gulus` up, `gulus_iz` .28). A deep fold is only for an old face (.62).
- The smile fold starts at the nose wing, comes down in a curve outside the mouth and fades.
- The only place that stays sharp is the line where the two lips meet; it too melts at the corner.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Fold on the cheek like a scratch | `gulus_iz` too high for the age | Young .28, middle age ~.4, old .62; increase `gulus` |
| Scratches cutting the upper lip border | `ust_cizgi` too high for the age | At middle age ≤ .0001 |
| Bright dot at the corner tip | Corner pit narrow and steep | Do not narrow the corner widths inside `alan`; reduce `kose_cukur` |
| Jagged mouth line | Mesh sparse along the line | `agiz_kur` densifies twice; do not `remesh` afterwards |
| Vertical break down the middle of the face | `abs(x)` in the formula | Use `x*np.tanh(x/.016)` |
| Cut mark on the cheek | The added swell is not zero at the border of the selected region | Bring the field to zero at the border (last line of `iz`) |
| Old lip color shows through | `dudak_boya` not called | Call it after `goz_kur` |
| `KeyError: key "Renk" not found` | `dudak_boya` called before `goz_kur` or on an unpainted head | Fix the order or call `boya(...)` first |

## Checks

1. **Gray** first: front, 3/4, side, corner close-up. If you render before `goz_kur`, call `puruzsuz(h.o)`. Then in color and the whole face.
   Targets: mouth `(0,-.83,-.62),.19`; corner `(A['en'],-.75,A['z']+A['kose_z']),.05`; whole face `(0,0,-.12),.64`.
2. `denetim(h.o)`: single piece, open edges 0. Approved faces have ~910–940 thousand vertices.
3. At most three Blenders at the same time.

## Limits

- The mouth is closed; no open mouth, teeth or tongue.
- The mouth is symmetric. A smile with only one corner raised cannot be done with these settings.
- Age shows only around the mouth and eyes; no forehead, brow or eye-corner wrinkles.
- The nose is the draft nose of `kafa()`; for a real nose build in the order in `burun.md`. The horizontal ridge and notch under it come from there. As `gulus` and `gulus_iz` increase, a double ridge may appear next to the nose wing; check in gray.
- In a smiling mouth the eyes do not smile; raising the lower lid is a separate job, not tried.
- Matching a real person's mouth has not been tried.
