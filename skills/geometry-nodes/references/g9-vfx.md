# G9 · VFX meshes

**Tool:** `vfx.py` → `slash`, `halka` (ring), `kalkan` (shield), `girdap` (vortex), `patlama` (explosion) (`_agaci`), `mat_vfx`, `mat_patlama`. **Tried:** 144 / 192 / 476 / 400 / 5120 triangles; FBX read-back identical.

- A flat grid with 0–1 UVs **writes its UV first, then gets bent**. No unwrap needed.
- Convention: **U = flow direction, V = across**. One shader is enough for all of them.
- `Col` alpha is the fixed fade mask. The texture flows, the mask does not.
- On a closed mesh the tiling around the seam must be a **whole number**.
- A texture zigzags at a pointed tip: at least 3 segments across, do not take the tip down to zero.
- Pivot: slash at the swinger's axis, ring and vortex at the base, shield at the center. Forward is −Y.
- The explosion mesh (5120) does not go to the game as a mesh; it is baked to an atlas with `doku.flipbook`.
- On a particle mesh the axes must be baked, otherwise it lies on its side in Unity (`fbx_yaz` does this).

## Unity Shader Graph equivalent of mat_vfx (not tried in Unity)
Unlit, Transparent, Additive, Render Face Both.
1. UV0 → Tiling And Offset (Tiling = repeat, Offset.x = −Time × speed) → noise texture.
2. Noise ^ power × Vertex Color alpha = mask.
3. Color = Lerp(main color, core color, mask) × mask × intensity (HDR).
4. For the shield + Fresnel × edge. For an effect touching the ground, Soft Particles / Depth Fade.

**Not tried:** sword-trail simulation (from a real swing), lightning, tail, use in a Particle System.
