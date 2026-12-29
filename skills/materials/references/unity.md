# Unity 6 · URP Lit mapping

**Tried in an empty Unity 6000.6 + URP 17.6 project** (`scripts/unity/MalzemeDene.cs`; Linear, one sun, one fill light, sky reflection). Klok, palette Klok and the crate look by eye from four sides like in Blender: metal, wear, roughness and texture direction correct; size and rotation 1:1. File settings were applied by an `AssetPostprocessor` using the table below. The gas lamp (transparent glass, flame map; day and night) and the body (stylized and realistic skin) were also tried. Not tried: Forward+/Deferred, game speed, several layers of glass.

**Short way:** put `scripts/unity/MalzemeKur.cs` into an `Editor` folder in the project, select `Ad_Base.png`, *Assets > Kodla > Dokudan malzeme kur* (build material from texture). It applies the two tables below itself and recognizes glass from the alpha of Base. From code: `MalzemeKur.Kur(yol, isik, puruzsuz)` (path, emission, smoothness).

## Texture import

| File | Texture Type | sRGB | Note |
|---|---|---|---|
| `Ad_Base.png` | Default | **on** | 8 bit RGB |
| `Ad_Normal.png` | **Normal map** | – | 16 bit, OpenGL +Y. Flip Green off |
| `Ad_Maske.png` | Default | **off** | 8 bit RGBA. Alpha Source: Input Texture Alpha, *Alpha Is Transparency* off |
| `Ad_Isik.png` | Default | **on** | if `isik()` was used |
| `Ad_AO.png` | Default | off | Same data as Mask G; not needed if the Mask is used |
| Palette (`Base`, `Maske`) | Default | as above | Filter **Point**, mipmaps off, no compression |

(`Ad` = asset name, `Maske` = mask, `Isik` = emission.)

## Material (Universal Render Pipeline/Lit)

| URP Lit field | Code name | Value |
|---|---|---|
| Workflow | `_WorkflowMode` | Metallic (1) |
| Surface Type | `_Surface` | Opaque; Transparent for glass |
| Base Map / color | `_BaseMap`, `_BaseColor` | `Ad_Base`, color **white** |
| Metallic Map | `_MetallicGlossMap` | `Ad_Maske` (R metal, A smoothness) |
| Smoothness | `_Smoothness` | **1**: with a map this number is multiplied by A |
| Source | `_SmoothnessTextureChannel` | Metallic Alpha (0) |
| Normal Map | `_BumpMap`, `_BumpScale` | `Ad_Normal`, 1 |
| Occlusion Map | `_OcclusionMap`, `_OcclusionStrength` | `Ad_Maske` (G is read), 1. On a stylized texture **leave empty** |
| Emission | `_EmissionMap`, `_EmissionColor` | `Ad_Isik`, color = white × 1; otherwise off. See *Emissive surfaces* below |

If it is set up from code, the keywords are enabled too: `_NORMALMAP`, `_METALLICSPECGLOSSMAP`, `_OCCLUSIONMAP`, `_EMISSION`.

## What does not carry over

| Blender | In Unity |
|---|---|
| Sheen (fabric), Subsurface (skin) | Not in Lit; does not go into the baked texture. On stylized skin the warmth is painted into the color with `allik`, it looked the same in Unity as in Blender. **On realistic skin set Smoothness 0.7**: at 1 the chest and shoulders shine as if wet. There is no reddish transition at the shadow edge; a face close-up needs a skin shader (not tried) |
| Transmission (glass) | Separate object, Lit Transparent. Alpha comes inside `Ad_Base` (thick chimney 0.04–0.07, single layer 0.1–0.25, flashlight lens 0.045; dirty spots opaque), `_BaseColor` alpha 1, Smoothness 1, Preserve Specular on. No refraction |
| Coat | Complex Lit |

## Emissive surfaces (flame, screen, lamp)
- With `_EmissionColor` at 1 the color is as in Blender. At 3 an orange flame turns yellow, and fades with Neutral or ACES tonemapping. For bloom 2 is enough.
- The map only makes itself glow, it does not light the surroundings: put a **Point Light** inside.
- That light burns the glass and body pure white from a few centimeters. Set up two lights: the one lighting the ground (0.35) does not see the lamp's layer in its Culling Mask; the second, which sees only the lamp, is very dim (0.012). The numbers are for a 30 cm lantern.
- If bloom does not show: Post Processing on the camera and Post Process Data in the Renderer Data must be filled.

## If metal stays black
Metal has no color of its own, it reflects the surroundings. Put a Reflection Probe or a sky in the scene; check this before polishing the material.
