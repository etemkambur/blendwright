# Human eye

Runs with `scripts/goz_cevresi.py`; full example `scripts/ornek_goz.py`. For animal and stylized creature eyes use the eyelid recipe in SKILL.md, not this.

```python
from goz_cevresi import *            # also brings heykel and sahne
temiz(); h = kafa()                  # or your own head
S, N = goz_kur(h, "sade", iris=(.10,.055,.025))
Goruntu(CIK,900,760).cek("goz", N, [("on",ON,(S['c'][0],S['c'][1]-S['R'],S['c'][2]),.17)], renkli=True)
```

`goz_kur(h, tip, iris, boyali, yer, **ayar)`: finds the position, densifies the mesh, wraps the lid, paints, places the eye objects. It is a single call; the stage-by-stage writing rule is for the head itself, for the eye you change a setting and rerun.

**Iris color** is Blender's linear RGB; a color picked from the screen comes out far too light. Tested: brown (.10,.055,.025), dark brown (.05,.022,.012), blue (.06,.16,.22), gray green (.14,.17,.13), green (.05,.16,.06), hazel (.16,.115,.035).

**If you use your own head**, first bring it to the same dimensions: chin z=−1, top z=+1, face looking to −Y, X symmetric. The eye socket and brow ridge must be ready; a lid is not wrapped onto a flat surface. `ten_boya` applies brows, lips and redness at fixed positions for these dimensions; if your face differs pass `boyali=False` and paint yourself. Brow and skin color are not settings of `goz_kur`; they are the `kas`, `ten` parameters of `ten_boya`. If the eye position does not fit, `yer=dict(x=..,z=..,R=..,yan=..)`.

## Types and settings

Ready types: `sade`, `genis`, `ortulu`, `yasli`, `kizgin`, `iri`, `kapali` (plain, wide, hooded, old, angry, large, closed). Start from the closest one and change a few settings. All sizes are ratios of the eye radius.

| Setting | What it does | Plain | Tested range |
|---|---|---|---|
| `acik` | openness; moves **both lids at once**. Below .5 the lower lid rises and the cornea pokes through it. 0 = closed eye (separate recipe) | 1 | .68–1.35 |
| `ust`, `alt` | (x,y) points of the lid lines, from the inner corner outward; do not change the x values and end points | `B0` | see below |
| `egim` | + outer corner up, − down | 0 | −.16–.10; for a clear droop −.10 is not enough |
| `katlanti` | height of the lid fold above the lid margin | .30 | .05–.44 |
| `kat_der` | fold depth | .075 | .02–.075 |
| `yag` | fullness under the brow | .10 | .08–.24 |
| `ust_dolgu` | overall forward stance under the brow | .50 | .50–.95 |
| `sarkma` | skin sagging over the lid | 0 | 0–.15 |
| `torba` | shape of the under-eye bag; no color, paint the darkness yourself | .04 | .04–.18 |
| `dolgu` | forward stance under the eye | .97 | only .97 |
| `kenar_sik` | strip along the lid margin where the mesh is split twice | (.14,.085) | do not change |
| `ic_uz`, `dis_dar` | inner corner extends toward the nose, outer corner comes in | .05, .23 | **both together** |

**Half-closed eye.** Do not narrow with `acik`, just lower the upper lid line. Tired eye example (from a test run, not approved by a user):

```python
S,N = goz_kur(h,"yasli",iris=(.16,.115,.035),acik=.68,egim=-.16,torba=.18,sarkma=.10,katlanti=.30,kat_der=.075,yag=.10,ust_dolgu=.60,
  ust=[(-1.30,-.20),(-1.02,-.078),(-.55,.101),(-.05,.180),(.45,.176),(.92,.098),(1.27,.01)])
```

Weak side: the fold protrudes like a ridge from the side, and there is a slight step where the cornea touches the lower lid. Since the brow stays arched the expression is not fully tired.

## Position and proportion

- The eyes are at the middle of the head height. Head width is 5 eyes, the gap between the eyes is one eye. From the front the eye is turned 14° outward.
- From the side the eye stays behind the line joining brow and cheekbone.
- **Eye width / iris diameter 2.3–2.45** (real photographs). 2.84 looked "wide" in testing, 2.43 was approved.
- Openness / iris diameter 0.7–1.0. The upper lid cuts the top of the iris; if it does not, the gaze looks startled.
- The distance between inner corners is ~31 mm in reality, ~36 mm on the approved eye. If closer is wanted, do not widen the eye, move the eyes closer with `yer=dict(x=...)` (not tried).

## Why it is built this way

- **The lid is a shell of fixed thickness wrapped around the sphere.** If you chase it with brushes it does not sit on the sphere everywhere.
- **The eye is layered:** a transparent cornea, right behind it an iris following its dome, a one-piece sclera. A flat iris looks like a gap from the side. If the sclera is built from pieces, their edges show as rings in a gray render.
- **The catchlight is not paint**, it is the light reflection on the cornea. The `goz_isigi` that sees only the cornea does this and `Goruntu` sets it up; if you move the file to another scene, set up the light and its link again.
- **A closed eye is not an open eye that was closed.** The fold and the brow fat open out, the lid becomes a one-piece dome. The only sharp place is the line where the two lids meet; it is slightly curved and its end melts away.
- The only places to stay sharp are the lid margin and the middle of the fold. The end of the fold, the outer corner and under the eye transition softly; do not put dark paint on top of the same line.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Notch in the lid margin | Densification border cuts the lid, or mesh sparse at the margin | `siklastir(son=.74)`, `kenar_sik`; do not smooth the margin, the notch gets longer |
| Notch in the lower lid, a shiny bulge coming out of it | `acik` too low, the cornea pierces the lid | `acik` ≥ .68, lower the upper lid with `ust` |
| Faint line on the closed eye | Some fold or fat is left | `kat_der=0`, `yag=0` |
| Eye too wide | Inner corner extended, outer corner unchanged | increase `dis_dar` |
| Pit at the inner corner, cut-off sclera | `insan_gozu` did not get the corner surface | pass `cevre=S` (`goz_kur` passes it) |
| Horizontal step at the outer corner | The thickness of the two lids ends separately | `kuyruk_yum=1` |
| Sharp edge in the skin at the corner | Flesh follows the sharp lid line | `et_yum=.09` |
| Lower lid like a bag | Under it not filled | increase `dolgu` |
| Jagged shadow on the sclera | EEVEE shadow setting | `golge_ince()` |
| Whole face shines | `goz_isigi` set up without a receiver | Do not set up the light on a closed eye |

## Checks

1. **Gray** first and close up: front, 3/4, inner corner, outer corner. A color render hides corner errors; most of the spots that needed fixing showed up in gray.
2. `denetim(h.o)`: single piece, open edges 0.
3. Run at most three color renders at once; four choke the graphics card and hang.

## Limits

- A head with open eyes is ~630 thousand vertices, large eyes ~1 million.
- No lashes or skin texture, the lash line is paint only.
- The corners of the open and closed eye are not exactly in the same place; not ready for a blink animation.
- Matching a real person's eye has not been tried.
