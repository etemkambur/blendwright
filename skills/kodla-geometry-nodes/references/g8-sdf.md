# G8 · SDF and volume

**Tool:** `sdf.py` → `kaynastir_agaci`, `kaya_agaci`, `oyuna`. **Tried:** fuse 17132 → 900 triangles; rock came down to 700 and 220 triangles (LOD0/1); no problems. Small jags remain on the lower edge of a flat rock (raise `Yumuşatma`, smoothing).

- Voxel = longest dimension / Resolution (`Çözünürlük`). Try with 40, finish with 80–120. Twice that ≈ 4 times the points; with offset 5–7 times the time.
- Fill inner corners: offset **+r, then −r**. Round outer corners: **−q, then +q**. The second also erases the stair steps on a rotated box.
- If `Dış köşe` (outer corner) exceeds half the thickness of the part the shape vanishes; the tree warns and skips that step.
- Limit r to 14 voxels (in the script); a large offset takes very long.
- Once Math touches an SDF grid it no longer counts as SDF; a following Offset/Fillet gives an empty mesh. Order: SDF nodes first, then Math.
- Input meshes must be **closed**. With an open mesh the result is empty or a shell.
- The rock's `Boy` (size) is close to the half size: (1.15 0.85 0.8) → 2.9 × 1.5 × 1.3 m. Start from half the size you want, measure, correct.
- A rock made only with noise looks like a potato. The intersection of random planes (15 cuts), very little roughness and a narrow smoothing angle (28°) give broken faces.
- SDF output does not go straight to the game: `oyuna(ob, üçgen, ad)` decimates and unwraps.

**Not tried:** reading smoke/VDB, clouds, caves, branching roots.
