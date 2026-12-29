# LOD, wind, scattering, FBX

**[D]** tested here, **[N]** only in the source notes, **[U]** written but not run in Unity.

## Triangle budget

| Asset | In the note (suggestion) | Produced [D] |
|---|---|---|
| Broadleaf tree 6 m | 2500 / 1000 / 300 | 3133 / 1046 / 477 |
| Pine 8 m | same | 1981 / 1071 / 317 |
| Old tree 5 m | same | 1805 / 801 / 318 |
| Weeping willow 7 m | – | 5668 / 1748 / 719 |
| Bush | 600 / 300 / 80 | 640–884 / 144–176 / 112–136 |
| Grass clump | 200 / 100 / 40 | 320 / 105 / 17 |
| Flower clump | 300 / 150 / 40 | 264–568 / 72–180 / 24–72 |
| Fern, broad leaf | – | 260 / 108 / 20 and 340 / 132 / 56 |

- The broadleaf tree exceeds the budget. To cut down, first `sik`, then `ucgen`; below that the inner ball shows.
- A LOD level deletes cards and enlarges the rest: the crown does not thin out.
- Weak far versions: bush LOD2 has oversized leaves, daisy LOD2 is left with a single stem; switch both in only at a distance.
- The stage after the last level (two crossed cards or an impostor) was not made [N].

### Long hanging strands [D]

The rule "delete cards, enlarge the rest" (`LOD_KART`) does not work on long strands: widening the near card makes the leaves giant. Instead, per level:

1. Keep fewer strands (100% / 36% / 17%) and fewer points along each (6 / 4 / 3).
2. Switch to a far texture that holds three strands, and widen the card (×2.3, ×3.4).
3. Keep the leaf size: draw each texture with its own `oran` (`references/yaprak.md`).
4. Compare the three levels from the same camera; strand tops on the far levels are still blunt.

## Vertex data

| Where | Meaning |
|---|---|
| Color.R | Bending: (height / tree height)², 0 at the root |
| Color.G | Card or blade phase |
| Color.B | Flutter: 1 at the card tip |
| Color.A | Darkening (AO) |
| UV0 | Atlas or bark |
| UV1 | x: tone variation, y: height on the card |

The color layouts of two source notes clashed; the color was taken from the wind note and the remaining data put in UV1. Color is written **linear** (`colors_type='LINEAR'`), otherwise bending breaks.

## Wind

The formula is the same in `bitki.ruzgar` (for measuring in Blender) and in `KodlaBitki.shader` [D formula, U shader].

| Measurement, four moments [D] | Tree (amplitude 0.35) | Grass (amplitude 0.12) |
|---|---|---|
| Base shift | ≤ 0.0001 m | 0 |
| Largest shift | 0.12 m | 0.07 m |
| Edge stretch | ≤ 1.6% | ≤ 7% |

- **Written in the note but did not hold:** the source note gives every card a separate phase. With card phase 0.5 on a tree the card separates 7 cm from the branch; at 0 it never separates. 0 on trees, 0.8 on grass.
- Length is preserved during displacement: the vertex stays at the same distance from the root, the tree does not stretch.

- Weeping willow (amplitude 0.35, `ornek_sogut.py`) [D]: base shift 0.0003 m, largest shift 0.13 m, largest edge stretch 4.6% (edges over 2 cm). Whether a strand separates from its limb was not measured; not tried in Unity.

## FBX [D export and read-back, U Unity]

- `<ad>_LOD0/1/2` in a single file (`ad` = name); pivot at the root. Below ground: 6–9 cm of root tips on trees, 23–41 cm of lower cards on the bush; on grass and flowers the base is z = 0.
- Axes: `bake_space_transform=True`, `FBX_SCALE_UNITS`, −Z forward, Y up. In Unity `bakeAxisConversion` is **off**.
- `fbx_denetle` reads **the numbers in the file**: position, normal, color, two UVs.
- Result: 16 species, 48 meshes. Position difference 0, normal difference at most 0.02°, color difference 0, two UVs on every mesh.
- **The normal is written as a vector directly to the `custom_normal` attribute** (tested in Blender 5.3). `normals_split_custom_set` sent near-zero normals to the FBX at 30 vertices on the thin branches of two trees; a few vertices also deviated on the daisy and the broad leaf.
- Check the file itself. Re-importing into Blender and looking is misleading: by default the importer treats vertex color as sRGB, and a 0.29 difference appears.

## Scattering [D]

- `dagit.py`: write a 0–1 mask onto the ground (path, slope), scatter with Poisson, keep instances. Output CSV: `tur,x,y,z,qx,qy,qz,qw,olcek` (type, position, rotation, scale; Unity axes).
- Scene: 13,356 grass instances, 2.54 million triangles in total (mixed LOD). In a game, LOD and distance culling are a must.
- The draft the note calls "not run" did work. `unity/BitkiSac.cs` places the CSV in a scene, but it was only compiled (against Unity 6000.6), **never run**; it assigns no materials and makes one object per instance (too heavy for thousands; use instancing).
- CSV `tur` (type): from a list, `koleksiyon` names are name + A, B, C; pass a dict `{FBX name: Ag}` to make `tur` equal the FBX file name (`ornek_sogut.py`).
- Sphere planet: this skill has no separate scatterer for it, not tried.

## Unity result [U] (2026-12-23, 6000.6.10, URP 17.6, Linear, empty project)

- The shader compiled without errors. All 16 species stand upright at 1:1 height; `LODGroup` was built automatically with three levels (0.25 / 0.13 / 0.01). Two UVs and vertex color are in place.
- Seen from behind, leaves do not go dark. In wind the crown moves and the trunk base stays; no torn card was seen.
- The rotations of the 13,356 instances in the CSV were read correctly (up direction at least 0.994).
- Material names inside the FBX are `Kabuk_*` and `Bitki_Atlas*`; assign materials by hand or by script (see the `BitkiDene.cs` example).
- Not measured: frame rate, Forward+/Deferred, phones, play mode.

`BitkiDene.cs` expects its own FBX names. For your plants change: the `hep.Add(Koy(...))` line, the `kc` array, the grass loop (`Cimen_A` / `Cimen_B`) and the LOD list (`Mese_A`, `Cam_A`). `Koy` picks the bark texture from the name (`Cam`, `Kuru`, otherwise `mese`; `Sogut` uses `mese`).

## What to check in a new project [U]

1. `unity/BitkiAktar.cs` → `Assets/.../Editor/`; FBX and texture → a folder with `/Bitki/` in its path.
2. Two materials, `Blendwright/Bitki`: bark (`_Cutoff` 0, normal map, `_Titreme` 0) and atlas (`_Cutoff` 0.5). A third for grass (`_KartFaz` 0.8).
3. Is the tree upright and at 1:1 height; was the LODGroup built.
4. Is the back of a leaf as bright as the front.
5. In wind, is the base fixed, does a card tear off the branch.
6. Is the color close to the Blender image (the project must be Linear).
7. **Static Batching off**: a batched mesh loses the pivot and the instance phase breaks [N].
