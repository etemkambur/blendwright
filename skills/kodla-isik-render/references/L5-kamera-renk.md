# L5 · Camera and color

Tried: head at 24/50/85/135 mm, depth of field, 8 view transforms.

## Camera
| Job | mm | az / el | Aperture |
|---|---|---|---|
| Face | 85–135 | 20–35 / 0 | none or 5.6 |
| Full body | 85 | 25 / 3 | none |
| Powerful stance | 35 | 20 / −9 (from below) | none |
| Object | 85–100 | 30–60 / 12 | none |
| Outdoors | 24–35, eye 1.7 m | by hand | none |
| Game preview | the game's FOV; the output prints `Unity dikey FOV` (vertical FOV) | | none |

- `kadraj` computes from the real vertex points, not the bounding box; the margin ratios hold.
- **24 mm** shot the head from 15 cm: the nose swelled, the ear ran away. For faces do not go below 85.
- **Depth of field depends on scale.** On a 30 cm head f/5.6 is light, f/1.8 melts the shoulder while the eye stays sharp. On an 18 cm pistol f/5.6 blurred the barrel; turn it off for objects.
- Focus on the **near eye**, not the center: give it with `odak=`.
- Room for text: `sol=.42` pushes the model to the right; for a cover image.

## Views (same render, only the transform; `gorunum_kaydet`)
| View | Seen in the test | Use |
|---|---|---|
| AgX + Medium High | balanced, soft highlights; yellow a bit dull | general |
| AgX Punchy, +0.5 | darker and harder | dramatic |
| Khronos PBR Neutral | red, yellow, blue closest to the input; emissive orange turned pink | texture and object catalog |
| Standard | vivid color but emissive orange turned **yellow**, light ground blew out | toon, flat color |
| ACES 2.0, +0.75 | close to AgX, blue darker | worth a try |
| Filmic | yellow shifted to green | do not use |
| False Color | gray/green/yellow correct, orange only in highlights | exposure check |

- First `view_transform`, then `look`; the wrong order raises an error. `renk()` does this.
- Adjust exposure with `renk(ev=)`, not with the lights; the light ratios stay intact.
- Textures: color sRGB, normal/roughness/AO Non-Color.
- Matching Unity tonemapping was **not tried**.
