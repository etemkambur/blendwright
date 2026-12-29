# L3 · Cycles

Measurement: RTX 5060 (8 GB), OPTIX, body in the klasik setup at 480×600. "Difference" = distance to the 1024-sample frame; smaller is better. The table was measured with the light tree on; `sunum` with the tree off is 1.0–1.1 s.

| Setting | Time | Difference | Result |
|---|---|---|---|
| CPU, 32 samples | 11.4 s | — | the same setting on GPU 0.8 s: **14 times** |
| `deneme` (32, threshold 0.1) | 0.8 s | 0.012 | light and framing decisions |
| **`sunum` (128, threshold 0.03)** | 1.4 s | 0.010 | default |
| `son` (256, threshold 0.01) | 2.1 s | 0.009 | only the large final frame |
| `sunum`, threshold 0.01 | 3.1 s | 0.010 | 2 times the time, no visible gain |
| 32 samples, no denoise | 0.9 s | 0.066 | very noisy |
| 128 samples, no denoise | 1.2 s | 0.030 | noisy; worse than 32 with denoise |
| Denoise on CPU | 3.3 s | 0.010 | 1.4 on GPU: keep `denoising_use_gpu` on |
| 12 bounces (instead of 8) | 1.3 s | 0.010 | no difference in the studio |
| Fast GI | 1.2 s | 0.013 | little gain, not needed |
| Caustics on (pistol) | 0.9 s | 0.003 | time and image the same |

Times are on the small frame; the ones measured at 1600 pixels are in SKILL.md. The first frame is slow because of preparation.

## EEVEE or Cycles
In the studio their times came out close: body 2.3 vs 1.4 s, pistol 0.7 vs 0.9, head 0.9 vs 1.1. The image decides, not the time.
- **Cycles:** final frame, light shaft, soft shadow, bounced light.
- **EEVEE:** while searching for light, outdoors, toon, turntable, game preview.

## Light tree (`use_light_tree`)
**In 5.3.1 it gives wrong results together with light linking.** Test: lights were rendered one by one and summed, then all rendered together. The two must be equal.

| Linked lights | Tree | Sum (model) | All together |
|---|---|---|---|
| yes | off | 0.0996 | 0.0996 |
| yes | **on** | 0.0996 | **0.1768** |
| no | on | 0.1010 | 0.1008 |

The common advice says "keep it on with many lights"; in a studio that uses `bagla` it **did not hold up**: the model got 77% too bright. `cycles()` turns the tree off if it sees linked lights, otherwise on. That is why `cycles()` is called **after** the lights. With it off the difference to EEVEE shrank (EEVEE on the same sphere 0.0906, 9% darker than Cycles).

## Rules
- `--factory-startup` erases the GPU preference. `cycles()` turns it on again and returns the device; if it returns `CPU`, stop and look for the reason.
- The `HIPEW initialization failed` warning is for AMD, harmless.
- Persistent data off: leave the memory to other programs. Turning it on for a long sequence was **not tried**.
- Denoise blotches remain on a dark flat wall (light shaft frame). Raise samples and resolution; give the wall a texture.

## Not tried
Portals, path guiding, subsurface scattering (SSS), a glass-and-caustics product, hair cards, OptiX denoise, tile size, animation denoise.
