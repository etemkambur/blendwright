# G3 · Modeling from curves

**Tool:** `egri.py` → `cit_agaci`, `boru_agaci` (pipe + hanging cable), `ray_agaci`. **Tried:** 0 open edges, UV density ~1 (pipe 2), FBX read-back identical.

- In UV, V = curve **length** / tile. Do not use Factor, the texture stretches on a long curve.
- A closed profile breaks the UV seam: make the profile a 360° open arc (edges + 1 points), then Merge by Distance after the UVs are written. Corner UVs stay separate.
- `Set Curve Radius` does **not** affect Curve to Mesh; give the radius to the `Scale` input.
- Pipe elbow: Fillet Curve (Poly). The elbow radius must be larger than the pipe radius.
- Fence panel: divide the curve into a whole number of panel lengths, **scale** the panel between two posts; no gap is left. The post Z stays upright.
- A rail sinks into the soil on a side slope. Take the highest of the ground at left, middle and right and smooth it (in the script).
- Join caps and body with Merge by Distance; otherwise a mesh that looks closed stays open.
- Set Curve Normal: `Z Up` on terrain, `Minimum Twist` for a pipe going straight up.
- Boardwalk: each plank sits like a wedge between two division lines. At a 90° corner the planks overlap, use an arc. The posts do not read the ground; set `Direk boyu` (post length) by the deepest point.
- The host is an empty mesh, the curve comes from an object input. Since Object Info is `RELATIVE`, keep the host at the origin.

**Not tried:** rail seam on a closed (loop) curve, a pipe curling over itself, building/loft, custom chamfer profile.
