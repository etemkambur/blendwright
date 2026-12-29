# Texture size, density, atlas, palette

## Texture size
`doku_boyu(o, hedef)` tells the number of pixels needed from the model's UVs: `yoğunluk = doku × kök(UV alanı / yüzey alanı)` (density = texture × sqrt(UV area / surface area)).

| Use | pixels/m (starting value; not measured, a suggestion) |
|---|---|
| Stylized, far camera | 128–256 |
| Stylized, near camera | 256–512 |
| Realistic, third person | 512 |
| First person, held in hand | 2000–4000 |

- In the same scene the difference should not exceed two times. Give small and hand-held objects more weight inside the atlas.
- **Smallest detail ≥ 2.5 pixels.** `Mal(yog=...)` enlarges the pattern accordingly. Finer detail goes to roughness, not to the normal.
- Measure the density **after** unwrapping and give it to `yog`; with a guessed density, fine patterns get lost.

## Padding
Margin is `doku / 256` pixels, at least 4. Between two islands twice that. The remaining empty space is painted with the nearest color by `doldur`; if it stays black, it bleeds into the edges in Unity's far mips.

## Atlas, palette or separate texture

| | When | Price |
|---|---|---|
| **Palette** (`palet_uv`) | Flat-colored model; a weapon or object with many materials | 64×64, no baking. No wear, gradients or patterns |
| **Atlas** (`atlas_uv`, `atlas_pisir`) | Small objects seen together | One texture set; when one changes all are rebaked |
| **Separate texture** | Hero object, character, hand-held | A material per object |
| Trim sheet | Modular building, long edge | **Not tried** |
