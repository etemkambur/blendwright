# Technical tools

`scripts/arac.py` does what the `heykel.py` brushes cannot: region selection, shell extraction, panel, groove, flat trimming, defect filling, detail preservation. Working example `scripts/ornek_kask.py`.

```python
from arac import *        # also brings heykel and sahne
A = cokgen_alan([(0,-.5,.3),(0,.4,.3),(0,.4,-.2),(0,-.5,-.2)], (1,0,0))   # polygon drawn from the side
k = kabuk(h, A, kalin=.05, aralik=.02, dx=.01)                             # plate separate from the body
panel(k, B, .03, .035, ic); oluk(k, B, .03, .015, ic)                      # ic: center of the shell
```

A **field (`A`)** is a function: `A(p)` gives a positive distance inside, negative outside. All of them work with |x|, both sides are processed at once; do not use them on a model that is not symmetric in x. Union `np.maximum(A(p),B(p))`, intersection `np.minimum`, inverse `-A(p)`, shrink `A(p)-.06`.

## Which tool

| Wanted | Tool | Watch out |
|---|---|---|
| Shape selection (box, lasso) | `cokgen_alan(C, yon)` | to keep it off the back face: `derin=0` |
| Strip along a curve | `bant_alan(K, en)` | on a shell use `dis_yol` for `K` |
| Armor, helmet, clothing | `kabuk` | if ears and nose show up on the shell, `yum=.10` |
| Raised or sunken plate | `panel(h,A,t,pah,merkez)` | `t<0` sinks it; `pah` ≥ 3 × voxel |
| Line between panels | `oluk(h,A,en,der,merkez)` | carves the **border** of the field |
| Pressing one side flat | `yasla` | then `remesh` with the same voxel; on a very large part `kes_duz` |
| Removing a bump, scratch, pit | `dolgu(h, x)` | let `x` slightly exceed the defect; detail inside it is lost too |
| Working on only one part | `L=ada(h)`, `yalniz(h,L==1)`, when done `h.ac()` | the parts must not be fused |
| Fusing while still knowing the parts | `h,L=kaynat_no(parcalar,ad,vox)` | the next `remesh` breaks `L` |
| Changing the form without ruining detail | `K=ayir(h)`, pull the form, `geri(h,K)` | **no** `remesh` in between |
| Strengthening detail | `belirgin(h,guc)` | amplifies noise too |
| Pulling a single finger | `cek_bagli(h,c,delta,r)` | connectivity is searched within `r`; if `r` touches the palm the neighbor moves too |

## Order

Silhouette → fuse the parts → proportion → pose → dense voxel → panel and groove → detail → paint. After panel and groove, one `remesh` + `yumusat(tur=3)`; no remesh after detail.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Panel also comes out inside the shell | `merkez` not given | give `merkez=ic` |
| Line jumped to the inner face of the shell | `h.yol` finds the other face on a thin shell | `dis_yol(k,K,ic)` |
| Jagged panel edge | `pah` narrow for the voxel | `pah` ≥ 3 × voxel or reduce the voxel |
| Knot on the shell edge | The edge runs through a crease of the form under it (nape) | Move the polygon away from the crease |
| Shell goes into the head | `aralik` small or `yum` large | increase `aralik`; `KASK kafanin icinde` must be 0 |
| `remesh` scrambled the form | Mesh is open or self-intersecting | `denetim` first: open edges 0 |

## Checks

`denetim(k.o)`: pieces 1, open edges 0. On a shell the number of vertices left inside the body must also be 0 (`icinde` in `ornek_kask.py`). Look at the shell from below and from inside too.

## Limits

- The helmet example is sized for the head (chin −1, top +1). On another body write the polygons and sizes for that body.
- The example has a small roughness at the lower back edge, visible very close up.
- For flat, hard mechanical parts (weapons, buildings) use the `blendwright:hard-surface` skill.
