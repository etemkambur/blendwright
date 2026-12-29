# Leaves, crown, small plants, normals

**[D]** tested here, **[N]** only in the source notes.

## The crown is four layers [D]

| Layer | What | Why |
|---|---|---|
| Clusters | 4–7 flattened spheres at branch tips, one clearly bigger (`kume_yeri`) | They build the silhouette and the light masses |
| Inner volume | An opaque ball at 0.76 of the cluster radius, covered with the dark leaf strip of the atlas (`ic_hacim`) | The crown does not look full of holes; only this casts shadow |
| Flat cards | Stuck to the surface, dark, single quad (`ort`) | So the inner volume does not look like a flat ball |
| Puffed cards | Base buried, tip 18–62° outward, rotated ±42° around its own axis | The silhouette shows leaf tips, not card edges |

- Card count is computed from area (`sik`), card size is 0.17 of the tree. A card that would end up inside a neighboring cluster is never generated.
- A tree with 6 clusters: ~345 cards, ~900 card triangles.

## Normals [D]

- Vertex normal = 70% the ellipsoid of its own cluster + 30% the whole crown. Written to the `custom_normal` attribute **last** (for the reason see `oyun.md`, FBX).
- Light wraps the crown roundly cluster by cluster; it reads even without texture. With card normals it becomes a pile of paper.
- Pine: normal outward + 0.62 upward. Grass: upward + 0.45 outward. Flower: direction of the head + outward.
- Where clusters meet is darkened (A channel). Without this the crown becomes a single green blob.
- **Back face:** Blender inverts a custom normal on the back face (measured in EEVEE and Cycles: +1 → −1). The material flips it back with `Backfacing`. The Unity shader does not flip it at all.
- Data Transfer and Normal Edit were not tried [N]; they were not needed because the volumes are known by formula.

## Texture [D]

- `doku.py` paints the leaves with numpy: two halves in separate tones, a light vein, a shadow cast on the one below, dark at the back and light in front.
- 15–20 big leaves per card. The branch comes out of the bottom middle of the card; it looks natural when the card tip faces outward.
- The RGB of empty areas is filled with the neighboring leaf color (`tasir`). No black edge appears in alpha clipping or in mips.
- Fill is 0.33–0.42: the note's target of 0.6 **did not hold**. Raising it merges the leaves and the card edge becomes a straight line. The cost is overdraw; on phones trim the card to the silhouette [N].
- The color palette is inside the atlas: grass, stems and flowers use the same material.

## Hanging crown (weeping willow) [D]

`scripts/sarkan.py`, example `scripts/ornek_sogut.py`. `iskelet.py` has no hanging species; the trunk is `kahraman` with its limb ends bent down.

| Part | How |
|---|---|
| Strand path | Arcs outward, then falls (`tel_yolu`); roots on the limbs and on a dome |
| Lobes | 9 lobes with unequal bottom heights (`lob`), strands lean toward the nearest one |
| Near texture | One strand with narrow leaves, slot `cam1` (`tel_karti`); the UV length follows the strand length, so leaf size stays constant |
| Far texture | Three strands, slot `cam0` (`uclu_karti`) |
| Wind weight | Color.R at the attached end = (height / tree height)², plus 0.35 × t^1.5 toward the tip; G = 0; B = 0.8 × t (`ruzgar_rengi`) |

- Honest faults: the strands are too regular; the lobes barely read; LOD0 is over the triangle budget; wind not tried in Unity.
- Your own card: `doku.atlas(D, ozel={'slot': card})` replaces the default card of one of the 8 slots (`palet` excluded); draw it with `tuval`, `yaprak_ciz`, `cizgi`, `kucult`. No monkeypatching needed.
- A card narrowed in the mesh must be drawn narrowed: `oran` = (world width per slot width) / (world length per slot height). A wrong value turns leaves into lines.

## Small plants [D]

| Species | How | Trap |
|---|---|---|
| Grass | 44–64 blades, 5 triangles per blade, no alpha | 34 blades looked sparse; the base color must not be detached from the ground |
| Bush | 1 big + 3–4 small clusters, all six sides carded | Leaving the bottom 20% empty (as in the note) exposed the dark ball; now the lower cards go 23–41 cm into the soil (wasted drawing) |
| Fern | Card strip folded down the middle, 13 fronds | The texture V is taken from the path length, otherwise the leaflet at the tip stretches |
| Broad leaf | Real mesh, 17 leaves, its own picture in the atlas | With a flat color it looked like plastic |
| Flower | Stem + petals + center, clump of 4–5 stems | On the daisy width/length 0.38 became a single disc; 0.27 |
| Spike | 10 small flowers stacked, each tier rotated 36° | Without rotation it becomes a stack of plates |

- A single-sided mesh (`ince=True`) falls into its own shadow and looks blotchy. In the preview an invisible copy shifted 3.5 cm back casts the shadow.

## Checks

- From the front: 3+ clusters read, one big; leaf tips at the edge, no card edges.
- From four sides: the lit area travels as one piece; the inner ball is not visible.
- Up close: no flat dark patch; branches go into the clusters, no cluster floating in the air.
