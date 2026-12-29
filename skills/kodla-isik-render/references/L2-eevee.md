# L2 · EEVEE and toon

## Ready presets
| Call | What | 480×600 time |
|---|---|---|
| `eevee('deneme')` | 24 samples, half-resolution ray tracing | 0.1–1 s |
| `eevee('son')` | 64 samples, full resolution, shadow 2 rays / 12 steps | 1–2 s |
| `oyun_isik()` + `oyun()` | single sun, no screen reflections, hard shadow | 0.2–0.6 s |
| `toon(nesneler, ...)` | copy + three steps + inverted-hull outline | 0.2–1.3 s |

The first frame takes 1–3 s longer because of shader compilation.

**In a test:** the difference between `deneme` (test) and `son` (final) is small: the shadow bands on the calf and the grain in the soft shadow were gone. `deneme` is enough to decide.

## Used in old code, no longer exists
`use_bloom`, `use_gtao`, `use_ssr`, `use_soft_shadows`, `BLENDER_EEVEE_NEXT`. Bloom is in the compositor: `kompozit(parlama=)`.

## Toon
- `toon()` does not touch the model, it builds a copy. It takes color from the old material: flat color, texture, vertex color.
- View `Standard`, ray tracing off, sun angle 0. World light 0; otherwise the shadow step disappears.
- Outline: `kalin=.0035` (3.5 thousandths of S). The same idea in Unity needs a separate shader.
- Thresholds `(.06, .42)`: lower = more lit area.
- On a near-black model (pistol) the steps do not show and look like blotches. Lighten the color for toon.
- **The normal map does not enter toon;** muscle detail stays flat. If wanted, the detail must be in the mesh.
- Eyes: do not put the transparent cornea object in the list, give the rest `cizgisiz=('goz','iris')` (no outline; `goz` = eye). With the cornea the eye came out white or black.
- The copy carries the model's modifiers (Subsurf, Bevel, Armature). **Not tried** on an animated rig.
- The per-light toon nodes of 5.3 (Light Evaluation, Light Accumulation) were **not tried**.

## Game preview
- Metal looks dark and dead in this setup: there is nothing to reflect. It is the same in Unity without a reflection probe; not an error, a warning.
- **Not compared** with a real Unity frame.
