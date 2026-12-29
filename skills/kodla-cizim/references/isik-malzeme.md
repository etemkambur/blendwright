# Light, material, texture

Example: `scripts/ornek_balta.py`, `malzeme.py`, `doku.py`.

## Light
- A single key light, from upper left front: world `(-.6,.8,-.6)`. Then cast shadow, occlusion, rim light last.
- `isikT`: lit side .62-1, shadow side 0-.38. The gap between separates the two families; do not narrow it.
- Occlusion at two scales: `ao(B,.25)*(.5+.5*ao(B,.07))`.
- Cool rim light on the side opposite the light, thin and weak (alpha .4).
- Ground: light behind the subject, dark corners.

## Material
| Material | What sets it apart | Setting |
|---|---|---|
| Steel | Dark horizon band, hard transition, blue sky | `metal(.14,.42)`; `duz` on a plate facing the eye, `yassi(metal(...))` on a face turned 3/4 |
| Brass | The same, in warm color | `metal(renk='#e8b45a',gok=(44,12,86),yer=(24,55,40))` |
| Wood | Lengthwise grain, weak shine | `ahsap(acik,koyu,olcek)` |
| Leather | Broad, soft shine; wear at the edge | `deri(renk,asinma=.5)` |
| Cloth | No shine, slight texture | `kumas(renk,golge)` |
| Glass | What is behind shows; slanted light band, darkening at the edge | `ornek_fener.py`: separate layer, weak alpha |
| Light source | Itself the lightest, warm around it; the halo falls on the ground and inside the glass | `ornek_fener.py` |
| Skin | Warm transition at the shadow edge, redness on the cheek | `ten` + `yuz_boya` |

New material: write `f(c)`, return an array of colors. `c.isik`, `c.ao`, `c.N`, `c.W` (world position), `c.T` (the part's own coordinate), `c.R` (reflection) are ready. Most of the time `rampa(c.isik*(.6+.4*c.ao), duraklar)` (`duraklar` = color stops) is enough.

- Keep saturation low; give one accent color. In the concept test only the scarf is red.
- Mix the `ressam`-painted version half and half with the flat one. Set the mix to zero on the face.
- Extend paint past the silhouette at the edge (fill with the nearest color), then mask; otherwise the ground color bleeds in at the edge.

## Hand-painted texture
```bash
python doku.py klasor 1024     # tas.png, ahsap.png (stone, wood); tiles in both directions
```
- Order: base → cool dark on the lower side → warm light on the upper side → brush marks → unlit edge → edge highlight → mortar joint.
- Tile 2x2 and look: no seam was visible. A single eye-catching stone gives away the repetition; change the seed or set `k` to 6.
- At the corner where three stones meet the joint gets too wide (known flaw).
- Do not paint side light onto a part that rotates in the game; `tas(isik=(0,-1))`. This setting and the look in Unity were not tried.

## Did not hold
- Shading metal like a sphere: a flat plate stayed a single color.
- Drawing the highlight line on every edge: looks like plastic.
- Sampling cloth noise parallel to the axis: it looked like a grid; the sampling was rotated.
