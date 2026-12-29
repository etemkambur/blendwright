# L4 · Environment: sky, fog, light shaft

Tried: cabin and forest scene (39 thousand faces), light shaft in a stone hall. `scripts/ornek_cevre.py` is the working example.

## Times of day (`SAAT`, `saat(ad, gunes_yon)`)
| Name | Sun | Sky | Haze | How it looks |
|---|---|---|---|---|
| gunduz | 42°, ratio 1.5, 5400 K | physical | 20–470 m, 0.72 | clear, cool shadows |
| gunbatimi | 8°, 1.7, 2700 K | physical, 2.5° | 16–316 m, 0.75 | warm horizon, long shadows |
| gece | moon 35°, 0.10, 9000 K | color gradient + stars | 12–212 m, 0.75 | blue night, one warm focus: window and lantern |
| puslu | 40°, 0.3, angle 25° | gray gradient | 3–98 m, 0.95 | shadowless, layer upon layer |

(`gunduz` = day, `gunbatimi` = sunset, `gece` = night, `puslu` = hazy.)

- `gunes_yon` (sun direction): 0 is opposite the camera (backlight), ±140 from behind the camera, ±90 from the side. With the camera looking from −Y to +Y.
- For day give **±140**: at ±105 the cabin's front face stayed in shadow and the picture flattened. Sunset 14: the horizon glows.
- At night the moon only separates the silhouette; the real light is `nokta()` (point light) and the window Area.

`saat` comes from `cevre` (`from cevre import *`), `kompozit` from `sunum` (`from sunum import *`).

## Haze (Mist pass)
1. `D = saat(...)`, then `kompozit(sis=D['mist'])`.
2. **Haze color = horizon color.** `saat` measures it itself from the camera direction; typing orange by hand did not match the sky.
3. The color measured while looking at the sun is very bright and saturated. A try without a cap drowned the whole forest in orange; with only a cap the mountain still stayed orange. `ufuk_rengi` now both limits (cap 0.5) and desaturates; the mountain sat into the sky.

A method that **did not hold up**: the mask "where mist < 1 is an object". A far mountain stayed without haze and the edge became jagged. Instead, transparent film + alpha + Environment pass is used; the sky's share is removed from edge pixels, otherwise a bright halo stays around the trees.

## Sun
- The disk in the physical sky and `gunes()` use the same direction (measured at 0, +40, −40).
- There was a suspicion that "the disk does not show in EEVEE": **it shows in 5.3.1**, with the same value as Cycles. Still use `disk=False` + `gunes()`; both together means two suns.

## Light shaft
`sis_kutusu` (fog box) + `huzme` (shaft) together. Fog density 0.06 in a room; visibility distance = 3.9 / density.
| Engine | Call | Result |
|---|---|---|
| Cycles | `huzme(...)` | parallel, even beam; the best |
| EEVEE | `huzme(..., spot=True)` | opens like a cone, but convincing |

In EEVEE an Area shaft did not reach the target, the statue stayed in the dark. `use_volumetric_shadows` did not change the image in this scene.

## Not tried
Height fog and noisy fog (the `H`, `gurultu` parameters exist), World Volume, HDRI, storm, water reflection. The transfer to Unity is calculation only: Linear Fog `start` = mist start, `end` = start + depth, `fogColor` = horizon color.
