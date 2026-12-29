# Ear

Runs with `scripts/kulak.py` (uses `scripts/hacim.py`); full example `scripts/ornek_kulak.py`. **Human and elf ears** only. For an animal ear use the `uzuv` / `cek` rows in SKILL.md.

```python
from kulak import *                    # also brings agiz, goz_cevresi, heykel and sahne
temiz(); h = kafa_kulaksiz()           # NOT kafa(): if the draft ear stays, two ears overlap
K = kulak_kur(h, "sade", don=30)       # type + any setting you want; both ears are built at once
A = agiz_kur(h, "sade"); S, N = goz_kur(h, "sade")
dudak_boya(h, A); kulak_boya(h, K)     # paints AFTER goz_kur
```

The order is fixed: `kulak_kur` → `agiz_kur` → `goz_kur` → paints. If a real nose is also wanted, `burun_kur` comes first. The ear rebuilds the head mesh; if mouth and eyes do not come after it, they break. When a setting changes, start from the head; do not call `kulak_kur` a second time on the same head. Do not `remesh` after `kulak_kur`: the thin edge and the ear canal close.

**If you use your own head**, the dimensions must match those in `goz.md` (chin z=−1, top z=+1, face −Y, X symmetric). The ear area must be empty and flat: neither a draft ear nor a hollow made for one. The ear measures the side surface of the head itself and embeds into it.

## Types and settings

Ready types: `sade`, `kepce` (protruding), `kucuk` (small), `buyuk` (large), `yapisik` (lobe attached to the cheek), `yasli`, `sivri` (elf). Start from the closest one. The unit is the head unit; 1 unit ≈ 11.5 cm.

| Setting | What it does | Plain | Tested range |
|---|---|---|---|
| `don` | how many degrees the back opens from the head (protrusion) | 25 | 25–46 |
| `egim` | how the top leans back, degrees | 11 | 11–16 |
| `boy`, `en` | overall size; width only | 1, 1 | .86–1.15, .96–1 |
| `lob` | lobe sag | 0 | −.012–.055 |
| `lob_yapisik` | 1: lobe attached to the cheek | 0 | 0 or 1 |
| `sivri` | 1: the top extends like an elf | 0 | 0 or 1 |
| `y_sirt` | height of the inner Y ridge (antihelix); lower on a protruding ear | .034 | .024–.034 |
| `oluk`, `kivrim` | groove inside the rim, thickness of the rim tube (helix) | .018, .0235 | .018–.022, .022–.0235 |
| `yer_y`, `yer_z` | position of the front root, height of the ear center | .045, −.135 | not changed |
| `kepce`, `kalin`, `ucgen`, `gom`, `yaslan` | bowl (concha) depth, thickness, upper triangular fossa, embedding | .082, .032, .026, .024, .55 | not changed |

Tested in-between value: for "slightly protruding", `sade` + `don=36, y_sirt=.029`. `lob=.028` only barely drops the lobe; if you want it to be seen, start at `.04` and above, check in gray. Half `sivri` and half `lob_yapisik` have not been tried. The ear alone does not read as age; for middle age the eye and mouth settings must change too.

## Position and proportion

- It starts just behind the side middle of the head. Its top is level with the brow, its bottom with the bottom of the nose, slightly tilted back.
- From the side a "9": wide at the top, narrow at the lobe. From above a triangle opening backward.
- **C:** the outer rim is born from inside the bowl, turns over the top, fades into the lobe. **Y:** the two arms of the inner ridge go under the rim, a triangular hollow remains between them.
- The bowl is the deepest place. The canal goes inward and forward, the tragus covers its front.

## Why it is built this way

- **Space first, then the ear.** A union fills the bowl of the ear with the head. So the space is cut out of the head first, then the ear is added.
- **The edge is cleaned by settling it back, not by smoothing.** The mesh is evened out, then pulled back to the wanted shape a few times. A final smoothing makes the edge jagged.
- **The filler at the back is on the head's axis.** If it were on the ear's axis, it would slide backward as the ear opens and make a lump.
- The canal enters short and steep, then curves forward. If it goes straight down it looks like rings, like an eye, from the side.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Two ears inside each other or a dark spot in front of the ear | Started with `kafa()` | Start with `kafa_kulaksiz()` |
| Lobe stands apart from the cheek | Side of the head very slanted or ear position changed | Return `yer_y`, `yer_z` to plain; increase `gom` a little |
| Jagged edge | `remesh` or general `yumusat` after the ear | Do neither after the ear |
| ".004 üstü oran" (ratio above .004) on the `BICIM` line above zero | Mesh did not settle to the wanted shape, something may be pierced | Revert the last change, render the `delik` (canal) view close up |
| `KeyError: key "Renk" not found` | `kulak_boya` called before `goz_kur` | Fix the order |

## Checks

1. **Gray** first, with `puruzsuz(h.o)`: from the side `(1,0,0)`, front diagonal `(.8,-.75,.05)`, from behind `(.45,1,.1)`. Target `(.75,.19,-.13)`, size `.31`. Canal close-up: direction `(1,.15,.1)`, target `(.62,.14,-.19)`, size `.10`.
2. `denetim(h.o)`: single piece, open edges 0. With the face ~1 million vertices.
3. One type takes ~1.5 minutes gray, ~2–4 in color. At most two Blenders at the same time; a third runs out of memory.

## Limits

- The two ears mirror each other; a single different ear is not possible.
- As the ear opens (`don` 36 and above) the filler at the back looks like a slightly angular swelling up close. If the back will be shot close up, say so.
- From a full side view and very close, a faint ring is visible in the canal; it is not visible diagonally.
- A small dark pit may remain under the lobe.
- The nose of `kafa_kulaksiz()` is a draft. If the whole face will be seen, build in the order in `burun.md` (`kafa_yalin` → `burun_kur` → `kulak_kur`).
- Earring hole, hair, matching a real person's ear have not been tried.
