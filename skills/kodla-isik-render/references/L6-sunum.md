# L6 · Compositor and presentation

All of it is in `scripts/sunum.py`.

## Compositor
Every `cek` after a `kompozit(...)` call is affected; an empty `kompozit()` removes everything.
| Job | Light (recommended) | Extreme that was tried |
|---|---|---|
| Bloom | `parlama=.15`, `esik=1` | 1 / 0.3: every edge glowed |
| Vignette | `.25–.35` | 1: corners black |
| Sharpness | `.2` | 0.8: edges sizzled |
| Grain | 0 | 0.6: like sand |
| Color | `golge=(.85,1,1.2), isikli=(1.06,1,.93)`: slightly cool shadows | |

- Order: haze → color → bloom → vignette → sharpness → grain.
- **Do not use Lift for color.** In linear light even a tiny blue tinted a dark picture navy all over. `kompozit` uses ASC-CDL (Power in the shadows, Slope in the highlights).
- **Do not use bloom on a transparent PNG.** Alpha does not change, the glowing color stays at alpha 0; the edge gets dirty when cut and pasted. Take transparent output without effects.
- 5.3 names: `scene.compositor_effects.new(ad).node_group`, `NodeGroupOutput`, Glare `inputs["Type"] = 'Bloom'`. There is no `scene.node_tree` and no Composite node.
- In ready groups the image input does not have the same name in every group; look at the type (`RGBA`), not the name.

## Passes
`gecis_kaydet(klasor, ['Normal','Mist',...])`, then `cek`. Written in EEVEE: Normal, Mist, AO, Diffuse Direct/Color, Glossy Direct, Emission.
- Used: Mist (haze), Emission (only eyes/runes glow: `yalniz_isiyan=True`, **not tried**), Normal and AO (inspection).
- In a PNG pass AgX is already applied; if you need numbers, `exr=True` (**not tried**).
- For a single-model presentation there is no need to recombine the passes.

## Turntable
```python
st = studyo(nes, 'klasik', az=0, el=10, serit=12, silindir=True, boyut=(640,480)); eevee()
dondur(nes, st, K + '/don', kare=48); video(K + '/don/don_*.png', K + '/don.mp4', fps=16)
```
- The model turns, light and camera stay: the light moves over the surface and the material reads.
- 48 frames 640×480 EEVEE **13.7 s**, MP4 0.8 s, 0.5 MB. If it stops halfway, the same call continues from the remaining frame; **if a setting changed, delete the old frames**.
- A long model looks very thin from straight front. On a sheet show the front frame smaller than the side frame.

## Sheet: front, side, back × texture, clay, wire
`gorunus(nes, 'doku'|'kil'|'tel')` + `dondur(..., kare=4)` + at the end `aslina(nes)` (restore). Lay the frames out with `pano.py`. (`doku` = texture, `kil` = clay, `tel` = wire.)
- Clay also erases the normal-map detail in the texture: muscles on the body went flat. Good for checking a sculpt, incomplete for presentation.
- The wire copy must turn with the model; `dondur` does this.

## Not tried
Cryptomatte, view layer/holdout, lens distortion, transparent video, multilayer EXR.
