# Environment and composition

Example: `scripts/ornek_cevre.py`.

## Setup
1. Eye height 1.65 m, fov 62. The horizon slightly below the frame; the figure's eyes meet the horizon, so scale reads.
2. Three planes: dark foreground frame, subject and path in the middle ground, light mountains behind.
3. The path goes to the subject in an S. The subject is on a third line (the tower on the right in testing).
4. The strongest light-dark and saturated color difference is at the subject: red roof and flag, open sky behind.

## Value
| Plane | L median (in testing) |
|---|---|
| Foreground frame | 15 |
| Middle | 63 |
| Back | 74 |

- Fog: `a=.72*(1-exp(-(z-13)/34))`, its color warm near the sun, blue far away. No black should remain far off.
- Drop the shadow of a tree outside the frame onto the foreground: it pushes the eye to the middle and fills the empty grass.

## Parts
- Terrain height function `yuk(x,z)`; every object sits on it with `koy`.
- Grass is not sprinkled evenly: shadow edge, path edge, base of rocks. Chosen from a probability map.
- Tree: branches layer by layer with `Hacim`, on top short `ressam` strokes oriented like leaves. 3 trees, multiplied with different heights and rotations.
- Rock: convex hull + noisy blotches. Left with flat faces only it looked like cardboard.
- Leaf clusters on the foreground branch: full at the base of the branch, sparse at the tip. Lined up one by one they looked like a necklace.

## Water, reflection, mist
Helper: `scripts/su_sis.py`. The water is the plane y=0 (`su_y`); the order is back to front.

```python
from su_sis import *                       # t: Tuval, K: level Kam, P: list of Parca
su_yuzeyi(t,K)                             # t already holds sky and far shore
yansima(t,K,P,Le,TARIF)                    # Le=ekranL(K,L3)
sis_bandi(t,K.ufuk()+4,17)                 # mist on the water, behind the objects
B=sahne(P,K,t.ss); C=boya_sahne(B,Le,TARIF,golge(B,L3),ao(B,.45))
C=derinlik_sisi(C,B,bas=12,uzak=26)
t.boya(B['var']*1.,C.astype(np.float32))
sis_bandi(t,K.ufuk()+58,16,guc=.6,tohum=41)   # front mist
```

- Camera level (eye and target at the same height), horizon inside the frame.
- The reflection of the 3D parts is true mirror geometry; the reflection of the painted backdrop is only a flip about the horizon row, right for far things.
- Land in the foreground is painted after the water. Mirrored parts carry no cast shadow, and the water gets no shadow from objects.
- Ripples are only sideways shifts: a calm lake. Waves, shore foam and clear shallow water are not covered.

## Test
With `kucuk` at 160 px gray: the tower and the figure must read. In the first try the light stone tower merged with the sky; once the stone was darkened it separated in gray. In two-value the tower still only half reads: if the subject is very important, lighten the sky behind it separately. Cover the figure: does the subject still hold?

## Missing
- Clouds and mountains come from noise, their shape is weak. If they matter, draw polygons by hand.
- The foreground tree trunk is like a flat blot; in a job that wants detail build a separate form.
- Interiors, cities and night were not tried. Water was tried on one calm lake scene only.
