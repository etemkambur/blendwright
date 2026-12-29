# L1 · Studio lighting

Tried: body (1.6 m), pistol (18 cm), head (30 cm).

## Terms
- `S` = the longest side of the model. Light distance and size are multiplied by S; watts follow from the distance.
- Azimuth is relative to the camera: 0 is the camera direction, + is the camera's right, 180 is behind.
- Ratio (`oran`) = light falling on the surface. 1 = a gray card at exactly 0.18.

| Light | Power |
|---|---|
| Area | `9.87 × d² × oran` W |
| Point, Spot | `39.5 × d² × oran` W |
| Sun | `3.14 × oran` (independent of distance) |

**Tried:** on a gray sphere Sun 0.180; Area and Point 0.197–0.203 (expected 0.205 because the sphere is 10 cm closer). EEVEE and Cycles the same. The 18 cm and 1.6 m models got the same exposure in the same setup.

## Setups (`DUZEN`)
| Name | Key | Fill | Rim | Backdrop | What it gives |
|---|---|---|---|---|---|
| klasik | +45° / 40° | 0.2 | 1.5 on both sides | dark gray | form reads, fits every model |
| dramatik | +55° / 45°, small | 0.06 | 2 on the shadow side | near black | hard shadow, muscle and face |
| ters | +122° / 35°, large | 0.16 | the key is already behind | medium dark | front in shadow, atmosphere |
| urun | ceiling + two sides | — | 1 behind | light gray | clean catalog |
| kelebek | straight front 50° | 0.2 from below | 1.5 behind | dark gray | flat, clean face |

To change: `degis={'ana': dict(az=60, oran=1.4)}` (`ana` = key).

## Advice that did not hold up
- **If the rim light is not linked** it makes a patch brighter than the model on the ground behind. With `bagla` it was given to the model only, which fixed it.
- **A back key at 140°** was too thin, the model turned into a silhouette. 122° and 0.16 fill is good.
- **Strip strength 3** did not show on dark metal. 8–20 was needed; position ±62°.
- **A flat backdrop** swallowed the dark side. A separate soft light behind the backdrop (`fonisik`) was added.
- **In dramatik with the rim at −125°** half the face was drowned in white, no thin line was left. It was set to −142°.
- In dramatik 4500–4800 K drowned the skin in orange; use 5000 K.

## By material
- Dark metal, polymer: `serit=12`, klasik or urun backdrop. Without strips the slide comes out flat black.
- Light-colored model: darken the backdrop (`fon=(.04,.04,.045)`).
- Glass and liquid: `cam(...)` + Cycles (`scripts/ornek_cam.py`). If the shadow ray does not pass through transparently, glass casts a pitch-black shadow and the cork inside goes dark. In a dark setup `serit=12, fonisik=1.6`; on a light ground `serit=8, fonisik=.8`. Raising bounces from 8 to 24 made no visible difference.

## Check
`tek_tek(st, klasor)` renders each light separately. The key alone should describe the form, the rim should stay a thin line, the fill should not add a second shadow.
