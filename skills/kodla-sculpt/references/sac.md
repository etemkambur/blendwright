# Hair, eyebrows and beard

Runs with `scripts/sac.py`; full example `scripts/ornek_sac.py` (copy it, change the `SAC_`, `KAS_` and `SAKAL_` lines). Built as separate objects **on top of a finished human head**. It is solid, closed, clump-by-clump sculpted hair; not strand-by-strand realistic hair.

```python
from sac import *
bpy.ops.wm.open_mainfile(filepath=KAFA, load_ui=False); kafa = bpy.data.objects["kafa"]
Y = Kafa(kafa)                                   # reads the surface once (~10 s), pass this to all of them
N = sac_kur(Y, "kisa", renk="kahve")             # returns a LIST of objects
N += kas_kur(Y, "dogal", renk="koyu")             # two objects: kas_sol, kas_sag; removes the painted brow on the head
N += sakal_kur(Y, "tam", renk="kahve")           # beard and mustache are two separate objects
for o in N: denetim(o)
gozler = [o for o in bpy.data.objects if o.name.split(".")[0] == "goz"]
kontrol(Y, N, gozler)                            # everything except deri_nokta must be 0
```

The head is first built with `kafa.md` and saved as `.blend`; hair opens that file and adds on top. The head dimensions must be the same: chin z=−1, top z=+1, face −Y, X symmetric. The hairline reads the ear position from the head and settles by itself; when the head changes, **rebuild the hair**, do not move the old one.

The stage table in SKILL.md, `kopya`, `remesh` and `ornek_balik.py` are not needed here; no stage table is asked at delivery either. Run the script through the shared queue (`kafa.md`, Checks 3).

## Types

| Call | Look |
|---|---|
| `sac_kur(Y,"kisa")` | short, combed forward, crown whorl, sides and nape short |
| `sac_kur(Y,"yana")` | parted on the left side, combed sideways and back, high on top |
| `sac_kur(Y,"uzun")` | center parting, straight, reaches the shoulders; for longer use `uc` |
| `sac_kur(Y,"dalgali")` | wavy, ends at nape and chin level, combed back from the forehead, slightly parted; covers the ears |
| `sac_kur(Y,"topuz")` | gathered back, a bun behind the crown; fine strands at the temples |
| `sac_kur(Y,"atkuyrugu")` | gathered back, ponytail reaching the shoulders behind |
| `kas_kur(Y,"dogal")` | medium-thickness male brow |
| `kas_kur(Y,"kalin")` | wide, raised brow |
| `kas_kur(Y,"ince")` | thin, arched brow |
| `sakal_kur(Y,"kisa")` | stubble, with mustache |
| `sakal_kur(Y,"tam")` | full beard extending below the chin, with mustache |
| `sakal_kur(Y,"biyik")` | no beard, mustache only; its ends taper down from the mouth corner |

`renk`: `siyah koyu kahve kumral sari kizil kir` (black, dark, brown, light brown, blond, red, gray) or `(r,g,b)`; `kir` is flat gray hair, not salt-and-pepper. The color of a painted brow does not change: with light or gray hair either put a sculpted brow with `kas_kur(..., renk=...)` or give `kas=(r,g,b)` when building the head. A brow is usually one tone darker than the hair (`kumral` brows for blond hair). `tohum`: a different clump arrangement of the same type. Neither breaks the shape.

## Settings

`sac_kur(Y, tip, **ayar)`. For the beard they are given per part: `sakal_kur(Y,"tam", sakal=dict(...), biyik=dict(...))`. A given setting replaces the type's value, it is not added on top.

| Setting | What it does | kisa · yana · uzun |
|---|---|---|
| `kal` | thickness points: row `(x,y,z,thickness)`, same on both sides | table; to scale up all at once `SAC["kisa"]["kal"]*[1,1,1,1.2]` |
| `cizgi` | hairline points, right half from front to back | `ERKEK` · `ERKEK` · `KADIN` |
| `akis` | combing direction points `(x,y,z,dx,dy,dz)` | table |
| `ayrim` | parting line `(x, width[, depth])` | none · (−.36,.05) · (0,.032,.55) |
| `girdap` | crown whorl `(x,y,z,diameter,strength)` | (.09,.60,.80,.32,1.0) · none · none |
| `W`, `L`, `H` | clump width, length, puffiness (min, max) | table |
| `daginik` | how much clumps stray from the path | .12 · .12 · .05 |
| `tasma` | front tips spilling onto the forehead | .085 · .026 · none |
| `uc` | z where long hair ends. Give only this, body and clump length follow. −1.45 just above the shoulders, −1.60 below the shoulders; the bust ends at −1.72, anything longer than −1.60 comes out under it | none · none · −1.45 |
| `can` | body cross-sections of long hair `(z, half width, front y, back y)`; only if the body shape is to change | none · none · `CAN_UZUN` |
| `dx` | mesh density | .0050 · .0052 · .0063 |

For `topuz` and `atkuyrugu` also: `merkez=(0,y,z)` position of the tie (bun (0,.62,.86), ponytail (0,.84,.62)), `topuz` radius of the ball (.25), `renk`. In these two types hairline, thickness and edge strands are tuned to each other; do not change `cizgi`, `kal`, `cizgi_ek`, `yama` one by one.

For `dalgali` give only `renk` and `tohum`. Its length is fixed, it stops if `uc` is given; `can`, `kal`, `on_tel` and `uc_kume` are tuned to each other, do not change them one by one. `_on_tel` reweaves the forehead area: the height of the mass is measured and flattened, goes to zero at the hairline, and long clumps running back from the line lie on top.

Brow settings: `yol` center line of the brow as `(x,z)` points, `en` half width at those points, `kal` raise. The brow adapts to the face width by itself: it measures the painted brow (`KAS en` line); on an unpainted head give it by hand such as `oran=1.05`. `boya_sil=False` keeps the painted brow.

If `uc` is below −1.45 the head volume must extend too: `Kafa(kafa, lo=(-1.2,-1.35,uc-.45))`. The example script does this itself.

Location of the `kal` rows (index starts at 0; `k=SAC["uzun"]["kal"].copy(); k[1,3]=.06`, then `kal=k`):

| Region | `kisa`, `yana` | `uzun` |
|---|---|---|
| top | 0, 4 | 0 |
| forehead | 1, 2, 3 | 1, 2 |
| upper side, side | 5, 6, 7 | 3, 4, 5 |
| temple, in front of ear | 8, 9 | 6, 7 |
| back, nape | 10, 11, 12 | 8, 9, 10 |
| back side | 13, 14 | 11, 12 |

The beard finds the mouth position itself from the lip paint (writes an `AGIZ` line): the mustache settles to the upper lip, the upper edge of the beard to the lower lip. If the head is unpainted or the result is wrong, give it by hand: `agiz=(half width, z, half height, lower lip offset)`; a plain male mouth is `(.20, −.540, .058)`, where z is not the middle of the lips but slightly above. Also pass what you gave by hand to the `kontrol(..., agiz=...)` call. `burun=(half width, bottom z)` is the bottom of the nose; it too is measured from the head surface (`BURUN` line), no paint needed.

## Why it is built this way

- **Order:** mass → hairline → flow → large clumps → small clumps → grooves → fusing. First there is a hat-like mass, the clumps lie on it.
- **The middle of the clump is planted, not the root.** From there the flow is walked backward to find the root; otherwise the parting, whorl and forehead line stay bare.
- **The edge is buried in the skin.** At the border the mass goes under the skin. If it ends on top it looks like a helmet.
- **A clump approaching the border gets thinner and narrower.** A wide clump spills onto the forehead like a scale.
- **There are two layers:** a low, dense under-layer closes gaps, big clumps come on top.
- **Long hair is a single bell-shaped body.** If side and back are built separately a slit remains between them.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| `deri_acik` above zero on the `kontrol` line | the head shows between clumps | increase `kal` in that region or increase `W` |
| A drop separate from the hair on the forehead, `kopuk` above zero | a clump enters the forehead and comes out again lower | `sac_kur` hides this itself and writes its location on the `KOPUK` line; if it still remains, call `ada_sil(Y,sac)`, then look at the close-up |
| `kulak` above zero | hair inside the ear | reduce the `kal` rows around the ear |
| `dudak` above zero | mustache goes into the mouth | increase the `agiz` size |
| Like a helmet or cap | thickness starts all at once at the forehead line | lower the forehead `kal` rows to .055–.06; softens it, does not fully remove it |
| Like tree bark | clumps heavily stacked | raise both ends of `W`, lower both ends of `H`; changing only the lower end was not enough |
| Needle-like tip coming out of the face | flow points contradict each other | turn the `akis` rows there to the same direction as their neighbors |
| Arch above the ear | on long hair the side thickness competes with the body | halve the temple and ear-front `kal` rows (6, 7); 4, 5, 6 are already halved in the code |
| Wavy hair's forehead like wool or dough | too many fine strands piled on the crushed old wave | do not add strands; flatten the base and weave wide, long clumps running back from the line (`_on_tel`) |
| Bare strip between mustache and lip | mouth position read wrong | look at the `AGIZ` line, give `agiz` by hand |
| Mustache hairs climbing under the nose | bottom of nose measured wrong | look at the `BURUN` line, give it by hand with `burun=(.18, z)`; z −.420 on a plain nose, −.455 on a long face |
| Tips splaying like claws on the shoulder | hair ends where it touches the shoulder | keep `uc` at −1.45 or make it −1.60; in between hits the shoulder |

## Checks

1. **Gray**, eight angles: front, two three-quarters, side, back, back three-quarter, **top**, **three-quarter from below**. The view from below shows gaps inside the hair, the top view shows bare spots in the parting.
2. Close-ups: forehead line, temple, in front of and behind the ear, nape, top. For a beard the view from below is required too.
3. `denetim`: each object single piece, open edges 0, zero faces 0. `kontrol`: numbers other than `deri_nokta` are 0.
4. **Clean numbers do not mean it is finished.** Numbers do not catch a wrong length, a bare strip under the mustache, a tip stabbing into the shoulder or a pit at the mouth edge; compare with the wanted length and with close frames.

## Limits

- Known small flaws: on `uzun` some tips go into the shoulder; the cheek edge of the `tam` beard is a bit straight, small pit at the mouth edges, a seam between sideburn and beard; mustache tips are blunt; on short hair a wide open arc above the ear; on the ponytail the temple line looks like comb teeth, on the bun there is a dark band at the nape; the outer half of the `dogal` brow is flat; on `dalgali` the forehead line is a bit straight from the front, a slightly shaded fold at the temple corner, a small hole at one nape tip.
- Hair is about half a million vertices, the beard a quarter million. For a game it needs retopology or hair cards; no motion or wind.
