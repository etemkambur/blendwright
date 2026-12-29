# Trunk, branches, roots

Abbreviations: H tree height, D diameter at the thinnest point of the trunk. **[D]** tested here, **[N]** only in the source notes.

## Proportions

| Species (`iskelet.TUR`) | D / H | First fork | Lean | Root spread / D | Status |
|---|---|---|---|---|---|
| `kahraman` | 0.080 | 0.33–0.52 staggered | 14° | 4.0 | [D] main tree |
| `kuru` | 0.095 | 0.30–0.54 | 13° | 3.2 | [D] old, crooked tree |
| `cam` | 0.060 | no branches, cards | 2° | 2.4 | [D] |
| `narin`, `bogumlu`, `tombul` | 0.055 / 0.165 / 0.115 | 0.42 / 0.45 / 0.33 | 4–6° | 4.1 / 2.0 / 2.3 | skeleton ready, visual not looked at |
| Oak, palm | 0.10–0.13 / 0.05 | 0.25–0.35 / no branches | 0–25° | – | [N] suggestion |

## Rules that worked [D]

- The trunk is not a pipe: base 2×, waist 1, fork 1.35× (`taban`, `cat`).
- Branches spread rotating by 137.5°, the lower ones flat, the upper ones upright. Looks full from the side too.
- Grooves and twist are in the geometry: 5 grooves, depth 0.12–0.15 of the radius, 220–260° along the trunk. They read in light and in the silhouette.
- A main branch is half as thick as the trunk (`oran` 0.50–0.56). 0.48 looked spindly under a full crown.
- A root starts 1.45 D above on the trunk and its tip goes down into the soil. A root starting horizontally looked like a horn.
- The root tip is buried, its back sticks out; lengths are unequal, the one opposite the lean is long.
- Fine bark detail does not go into the mesh; it comes from the tiling texture.

## Written in the note but did not hold [D]

| In the note | What happened | What was done |
|---|---|---|
| On the hero tree base flare 1.3 + root 2.6 | The base skirt swallowed the root, the root was not visible | `taban` 0.85, `kokR` 4.0 |
| Branch levels 3 | Side branch tips stayed like needles, invisible inside the crown | `kad=2` on leafy trees; 3 is good on the dry one |
| Low mesh: intersecting pipes | Intersection line at the fork | Pipes are fused with voxel, the fork softens, Decimate reduces |
| Pine branches as real mesh (22 branches) | Stays under the cards, triangles wasted | No branches, tiers of cards |

## What `Govde` does

1. Each path becomes a dense pipe with rounded ends (`boru`).
2. One piece with voxel D/26; smoothing is strong at forks (36 iterations), weak on flat areas; 54 more iterations at the root base, otherwise the roots come out stepped.
3. `dusuk(üçgen)` (`üçgen` = triangle count): Decimate, then the normal is taken from the **dense form**. 1500 triangles shade like the dense form, no separate bake needed.
4. UV is per face, by the nearest pipe: U around, V along. The texture follows the axis of the part; the pattern breaks where branches join, the darkening covers it.
5. Darkening is measured with rays and written to the A channel of the vertex color.

## If the hero tree is to go further [N]

For a single tree seen up close, sculpt the trunk with `blendwright:sculpt` (`sim=False` is required, otherwise it gets mirrored) and bake with `blendwright:retopology`. This combination was not tried.
