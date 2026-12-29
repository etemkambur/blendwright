# G4 · Surface: snow, dust, moss

**Tool:** `yuzey.py` → `birikme_agaci()`. **Tried:** on a door model, 1584 triangles together with the cover, no problems; FBX read-back identical.

- It puts a **separate shell** on the top surface. The edge of the shell sinks below the surface; the visible line is the intersection, no triangle edges show.
- Covered spots are found with a ray cast upward (`Siper uzaklığı`, shelter distance).
- `Yön` (direction) (0,0,1) is snow; a sideways direction and large `Dağınıklık` (spread) become moss.
- `Col.R` = amount of accumulation; the body's material can read the same mask.
- `colors_type='LINEAR'` is required in FBX; if written as sRGB the mask shifts.
- Capture the field **before** offsetting, otherwise the color shifts along with the shape.
- The name of the Attribute node in the material must match `Col`. Unity URP Lit does not read vertex color; Shader Graph needs Vertex Color.
- If the cover is made from the body's own faces, detached lips and flat cuts appear on thin chamfer strips. `Eşit ağ` (even mesh, on by default) rebuilds the body with SDF at even spacing; `Karo` is the spacing. If the body is an open mesh, turn `Eşit ağ` off and use `Bölme` (subdivision).
- If the cover costs too many triangles, `disari.seyrelt`.

**Not tried:** edge wear, contact dirt, bending with a curve, vertex color in Unity.
