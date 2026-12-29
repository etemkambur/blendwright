# G2 · Scattering

**Tool:** `dagit.py` → `dagit_agaci()`. **Tried:** 441 instances, 0 overlapping pairs, narrowest gap 0.018 m, 0 inside the house, 0 on the path.

Order: large → medium → small. Each layer knows the positions and radii of the earlier ones. Candidate points are thrown with Poisson, then deleted **per point**.

- The radius is the real radius of the source on the ground; the spacing comes from it. A wrong radius means overlap or gaps.
- Do not tie the mask to density: it is computed at the corners and interpolated, and stray plants are left on the path. For a hard border use Delete Geometry on points.
- For Poisson to fill tightly, density = 5–10 / spacing² (6 in the script). The old "0.7 / spacing²" rule fills only half.
- Proximity does not know what is inside. For building interiors, cast a ray upward (the `Yasak` (excluded) collection does this).
- A layer left empty takes no space. `Yol` (path) accepts a single curve; put other obstacles such as fences into the `Yasak` collection.
- The source models do not need to be linked to the scene; being in the collection is enough.
- Source models: real size, scale 1, origin at the bottom. The collection is sorted by name.
- Thinning is done with clumped noise; a flat random distribution looks artificial.
- So that Blender does not freeze, the tree measures the area and caps the candidate count at about 60 thousand. Split very large ground into pieces.

**For the game:** if there are many of the same part, do not realize. `disari.unity_yaz` writes a position/rotation/scale list (JSON); the models become FBX once. Reconstruction error at 445 points is 0.00008.

**Not tried:** planet (sphere) surface, 100 thousand+ points, mask image.

**Tried in Unity:** 445 instances, difference from the Blender positions at most 0.23 mm, average 0.06 mm. Reading code: `Dagit` in `scripts/unity/DugumDene.cs`.
