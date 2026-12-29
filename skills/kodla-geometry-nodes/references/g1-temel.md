# G1 · Fields, domains, attributes

**Tried (5.3.1):** every item below is used in `scripts/gn.py`.

- A green link carries geometry; the other links carry **fields**: an instruction computed on the geometry of the node it is plugged into. The same `a.konum` gives two different results in two places.
- If the geometry is going to change, take the value first with `a.yakala(g, 'POINT', ad=('FLOAT', x))`. To read from another geometry use Sample Index / Sample Nearest Surface / Raycast. If it has to leave the tree, `a.yaz(...)`.
- A field cannot be plugged into an input that wants a single value (Count, Vertices X…). Blender does not warn, the result comes out empty. `denetle` inside `bitir()` catches it.
- A number is **averaged** when it changes domain; a true/false value grows from face → point and shrinks from point → face. If it must stay constant per face, store it on FACE or CORNER. Do not carry an ID number across a domain change.
- Data that will produce in-between values should be FLOAT/VECTOR; INT gets rounded.
- A UV is a UV only if it is `FLOAT2` + `CORNER` (`a.uv`). Color is `FLOAT_COLOR` + `CORNER`, named `Col` (`a.renk`).
- An instance is not a copy but a reference. Until it is realized, `new_from_object` gives 0 points and the FBX comes out empty.
- Named Attribute does not raise an error on a wrong name, it returns 0.

## Habits left over from 4.x → 5.3.1

| Old | New |
|---|---|
| `m["Socket_2"] = x` | `m.properties.inputs.Socket_2.value = x` → `girdi(ob, Ad=x)` |
| attribute binding `["Socket_2_use_attribute"]` | `.type='ATTRIBUTE'; .attribute_name='w'` |
| `t.inputs.new(...)` | `t.interface.new_socket(...)` |
| node property `.mode` (Resample, Fillet, Transform, Merge, Raycast…) | **menu socket**, the value is the UI text: `'Length'`, `'Count'`, `'Poly'`, `'Z Up'`, `'Minimum Twist'`, `'Matrix'` |
| Capture `.data_type` | `capture_items.new('VECTOR','ad')` |
| Transfer Attribute | Sample Index / Nearest / Nearest Surface, Raycast |
| Align Euler to Vector | Align Rotation to Vector (default axis Z) |
| Musgrave | Noise Texture `noise_type` |
| `mesh.use_auto_smooth` | Set Shade Smooth + sharp edges (`a.yumusak(g, açı)`) |

Still node properties: `domain`, `data_type`, `operation`, Extrude/Delete `.mode`, Distribute `.distribute_method`, Boolean `.solver`.

## Nested zones
When building a Repeat inside a For Each, the outer field (element, index) is given to the Repeat as an **input item**; if it is linked directly, the link becomes invalid and the result comes out empty. Example: `kir.py`.

**Not tried:** Bundle, Closure, List sockets.
