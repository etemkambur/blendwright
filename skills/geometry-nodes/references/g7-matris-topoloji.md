# G7 · Matrices, alignment, topology

**Tool:** `hizala.py` → `merdiven_agaci`, `panel_agaci`. **Tried:** spiral/straight stairs and a bolted panel (492 triangles), no problems.

- Stair placement: first step at the origin, width +X, climbing +Y; top of the last step = number of steps × height. The railing is only on the outer (+X) side.
- Chained layout (stairs, stacks, spine): Combine Transform → **Accumulate Field (Transform)** → `Trailing` → Separate Transform. Trailing is everything before it, Leading includes itself.
- Do not put scale into the matrix; as it accumulates it shrinks.
- `Multiply(A, B)`: B happens in A's local space. If it moves the wrong way, swap the inputs.
- An instance aligned to a single vector spins randomly around it. Give the second axis: Axes to Rotation (Z = normal, X = tangent/edge).
- To walk the corners of a face use **Offset Corner in Face**, not Index+1; Vertex of Corner → Evaluate at Index (Point).
- When reading from another geometry the domain must be right (`CORNER` for corners, `INSTANCE` for instances).
- With a mirrored matrix the faces flip: if determinant < 0, Flip Faces.
- Panel: inset the face, give the frame and bolt margins in **meters**; if you give a ratio of the face size, a large face gets giant bolts.

**Not tried:** corner margin on a concave face, shake simulation with matrices, Matrix SVD.
