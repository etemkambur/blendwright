# G10 · Destruction, VAT, flipbook

**Tool:** `kir.py` (`kir_agaci`, `parcala`, `dusur`, `kemige`), `doku.py` (`vat_yaz`, `vat_sina`, `flipbook`). **Tried:** 28 pieces, total volume = wall (1.8 m³), all closed; bone error 0.0003 mm; VAT error 0.0047 mm / 0.031°. The same in Unity: bone 0.001 mm, VAT 0.0001 mm (48 frames, 325 vertices).

| Job | Way |
|---|---|
| The player will touch the debris | `parcala` → pieces as separate Rigidbody, convex collision, ≤ 20–40 pieces |
| Directed destruction, few copies | `dusur` → `kemige` → FBX animation |
| Cloth, bending shape, many copies | `vat_yaz` (point count constant) |
| Explosion, smoke | `flipbook` |

- The mesh to be fractured must be closed, with scale applied. Boolean solver MANIFOLD (EXACT is very slow).
- The corner normals of the outer face are saved before fracturing and carried to the pieces; otherwise cracks and shading blotches show on the intact wall.
- The inner face gets its own material slot, with UVs scaled in meters. Pivot at the center of mass.
- If adjacent pieces fly apart on frame 1, turn off the collision margin. Test without forces first.
- Force field: `bpy.ops.object.effector_add(type='FORCE')`. The `.field` of an empty object comes back `None`. The pieces are heavy (2400 kg/m³); a small force moves nothing.
- The debris should be at rest on the last frame; print the largest movement. (In the example the pieces were still sliding at frame 48; they stop at 96.)
- Delete the force object **before** `rigidbody.world_remove`, otherwise hundreds of dependency warnings flood the console.
- VAT: 16 bit PNG + JSON (min, range, frames, rows, fps). 8 bit jitters.

**VAT Unity setup (tried; shader ready: `scripts/unity/KodlaVat.shader` + `.hlsl`, `_Min` `_Aralik` `_KareSay` `_Satir` `_Fps` from the JSON):** format RGBA64, sRGB off, mipmaps off, Compression None, Filter Point, Wrap Clamp, Non Power of 2 None. Mesh Compression off on the model. Give the bounds in the JSON to `Renderer.localBounds`, otherwise it disappears when the camera turns. If you use it in Shader Graph, put `KodlaVat.hlsl` into a Custom Function so the shadow takes the same shape (this route was not tried).

**Not tried:** rigid VAT, roughness on the inner face, secondary fracture, flipbook with motion vectors.

**Destruction clip in Unity:** Rig Generic, Resample Curves off, Anim. Compression Off. A model imported without an Avatar has no Animator, add it yourself. The fracture arrives with two material slots (outer, inner). While falling a single piece goes 13 mm into the ground, and comes out when it stops.
