# G6 · Export to the game

**Tool:** `disari.py`, `gn.pisir`. **Tried:** all produced FBX files were read back in the same Blender process and matched. `geri_oku` compares only the triangle count, the number of material slots, size, UV bounds and mean, and the mean vertex color; it does **not** compare material colors, shader nodes or textures. In Unity 6 URP size, orientation, UV, material slots and LOD Group arrived correctly.

Order: `pisir(ob, 'SM_Ad')` → `hazirla(o)` → `denetim(o)` → LOD (`seyrelt` or the tree's own input) → `carpisma(o)` → `fbx_yaz` → `geri_oku`.

- Leave no instances: `pisir` notices an unrealized result.
- Produce LODs with an input where possible (ring spacing, side count); Decimate breaks UVs. Keep the seed and the material slot order the same in every LOD.
- Set Material leaves an empty slot 0; `pisir` cleans it.
- The panel limit does not clamp a value written from Python. `girdi`/`uret` clamp; if you write by hand with `m.properties` it is not clamped.
- Write UVs before Merge and sampling.
- Collision: convex, ≤ 255 triangles, named `_COL`. Split a concave object into parts.
- FBX: axes baked (`bake_space_transform`), color LINEAR, scale 1.
- **Bake Axis Conversion OFF in Unity.** When it is on, a model on its own looks right, but the placement list shifts by 321 mm and the destruction bones by 4.7 m (measured). The `_LOD0…` names set up a LOD Group by themselves.
- A node tool needs the UI; there is no operator for it in background mode. Use a modifier for batch production.

**One mesh or a list:** a few parts that differ from each other → one mesh. Tens of the same part → a placement list with `unity_yaz`.

Unity axes (written already converted in the JSON): position `(-x, z, -y)`, quaternion `(x, -z, y, w)`, scale `(sx, sz, sy)`.
