---
name: lighting
description: >-
  Use when a model or scene in Blender needs to be lit, given a camera and rendered by code (studio lighting, three-point light, EEVEE, Cycles, toon/cel shading, sky, fog, god rays, AgX, depth of field, compositor, bloom, turntable, model sheet), or the user says "render it", "make it look good", "presentation shot", "set up lights", "make a sunset", "spinning video". Also when a render is flat, dark, noisy or blown out, the model blends into the background, metal looks black, a horizon line stays, colors are washed out or wrong, or Cycles is slow. To build the model use blendwright:hard-surface or blendwright:sculpt; to bake game textures use blendwright:retopology. Turkish: render al, güzel göster, sunum görseli, ışık kur, stüdyo ışığı, gün batımı yap, dönen video çıkar, render karanlık, kumlu, metal siyah, renkler soluk.
---

# Lighting and rendering by code

> **Language:** reply in the language the user writes in. If that is Turkish, read [SKILL.tr.md](SKILL.tr.md) and `references/tr/` instead (same content) and stop here.

Model → light, backdrop and camera set up to its size → small test frames → one large final frame. Rule: **open and look at every frame; finish light and framing on a small frame, render the large one once.**

## Start

Never touch a Blender window or a Unity editor the user has open; use a background process. Only read the source .blend, do not save it. Run Blender from the shared queue (low priority; `-b -t 4` added by itself):

```bash
python "<skill>/scripts/blender_sira.py" --sure 240 --bekle 2400 -- --factory-startup --python-exit-code 1 -P is.py -- arg...
```

Add `--agir` for Cycles (1 at a time). The queue can make you wait half an hour; if it says `SIRA: … yer acilmadi` (no free slot), retry: **take several frames in one launch.** `blender_sira.py` finds Blender through the `BLENDER_EXE` variable, then PATH, then the usual install folders. On Windows use `py -3` if `python` is missing. On Windows jobs queue (at most 3 at once, heavy 1); on macOS/Linux they run directly.

```python
import sys; sys.path.insert(0, r'<skill>/scripts'); from isikrender import *
bpy.ops.wm.open_mainfile(filepath='C:/.../model.blend', load_ui=False); nes = [bpy.data.objects['Kilic']]
studyo(nes, 'klasik', az=35, el=8, mm=85, boyut=(480, 600)); eevee('deneme'); cek('C:/.../a.png')
```

If you build the model by code, first delete the factory cube, light and camera: `[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]`.

- `scripts/ornek_studyo.py`: five setups + toon + game preview. Give your own model with `--blend x.blend --nesne Ad1,Ad2`. **Run this first and pick a setup by eye.**
- `scripts/ornek_cam.py`: corked potion bottle, light and dark setup. Start from this for glass.
- `scripts/ornek_cevre.py`: cabin and forest; day, sunset, night, hazy. Start from this for outdoors.
- `scripts/isikrender.py` light, camera, engine · `cevre.py` sky, fog, light shafts · `sunum.py` compositor, turntable, sheet · `pano.py` lays frames out in one labeled image (system Python, no Blender).

## Which setup for which job

| Job | Call | Engine |
|---|---|---|
| Introduce, inspect a model | `studyo(nes, 'klasik')` | EEVEE |
| Dark metal, weapon | `studyo(nes, 'klasik', az=60, el=12, mm=100, serit=12)` | Cycles |
| Character or face, harsh mood | `studyo(nes, 'dramatik', az=25, mm=100)` | Cycles |
| Mysterious, backlit | `studyo(nes, 'ters')` | EEVEE |
| Catalog, light ground | `studyo(nes, 'urun')` + `renk('Khronos PBR Neutral', 'None')` | EEVEE |
| Glass, liquid, bottle | material `cam(...)`; `studyo(nes, 'urun', serit=8, fonisik=.8)` or `'dramatik', serit=12, fonisik=1.6` | **Cycles only** |
| Flat, clean face | `studyo(nes, 'kelebek', az=0)` | EEVEE |
| Powerful stance | `studyo(nes, 'dramatik', az=20, el=-9, mm=35)` | EEVEE |
| Cartoon look | `toon(nes)` | EEVEE |
| Roughly how it looks in Unity | `oyun_isik(nes); oyun()` | EEVEE |
| Outdoors | `kamera_elle` → `saat(ad, gunes_yon)` → `kompozit(sis=…)` | EEVEE |
| Indoor light shaft | `sis_kutusu` + `huzme` | Cycles |
| Spinning video | `studyo(…, silindir=True)` → `dondur` → `video` | EEVEE |
| Transparent PNG | `studyo(…, saydam=True)`, no bloom | both |

Imports for the outdoor and video rows: `saat`, `sis_kutusu`, `huzme` come from `cevre`; `kompozit`, `dondur`, `video` from `sunum`: `from isikrender import *; from cevre import *; from sunum import *`.

## Order

| Stage | To do | Pass criterion |
|---|---|---|
| 1 Model | Only the requested objects, texture paths intact, normal/AO Non-Color | No black patches, no pink material |
| 2 Setup | 2–3 setups at 480–640 pixels | One is clearly ahead |
| 3 Light | `tek_tek(st, klasor)` | Key alone tells the form, rim is a thin line, no second shadow |
| 4 Framing | `az`, `el`, `mm`; `degis` if needed | No limb cut off, silhouette separates from the backdrop |
| 5 Color | `renk(ev=…)`, `False Color` if in doubt | Orange/red only in small highlights |
| 6 Effects | `kompozit(parlama=.15, vinyet=.3)` | Little difference when turned off |
| 7 Final | 1280–1920, `cycles('sunum')` or `eevee('son')` | No grain, blotches or jaggies at 100% zoom |

## Rules

- **Do not write watts, write ratios.** `oran=1` makes a gray card 0.18; watts are computed from the distance. An 18 cm pistol and a 1.6 m body came out at the same brightness with the same call.
- **The rim light hits only the model** (`bagla`). If it is not linked it brightens the ground behind and the model stays dark.
- **Metal shows the reflection, not the light.** On dark metal `serit=8–20`; without strips it is flat black.
- The backdrop should be a bit lighter than the model's dark side and darker than its lit side. `fonisik` provides this.
- For faces do not go below 85 mm. Turn depth of field off on small objects.
- Adjust exposure with `renk(ev=)`; the ratios between lights stay intact.
- General look AgX Medium High. To keep texture colors faithful: Khronos. Toon: Standard.
- The haze color is the horizon color; `saat` measures it, do not type it. Call `saat` **after** the camera.
- Call `cycles()` **after** the lights. If there are linked lights it turns the light tree off; left on, 5.3.1 made the scene 77% too bright (`references/L3-cycles.md`).
- If `cycles()` returns `CPU`, stop; the same frame gets 14 times slower.
- Each new setup deletes the previous one with `temizle()`; it does not touch the model. The only exception is `oyun()`: it hides back faces in the materials, call it last.

## Symptom → fix

| Symptom | Fix |
|---|---|
| Flat, no volume | cut the fill: `degis={'dolgu': dict(oran=.1)}`; move the key to the side (`az=60`) |
| Model blends into the backdrop | raise `fonisik` or change the `fon` color |
| Ground brighter than the model | check that the rim light is linked; darken `fon` |
| Metal pitch black | `serit=12`, rotate the camera 5–10° |
| Rim line thick and white | `degis={'kenar_L': dict(oran=.8)}` |
| Skin orange | key light `K=5500` |
| Patchy black AO | the texture belongs to another UV; find the right version |
| Nose swollen, face narrow | `mm=85` or above |
| Barrel or back blurry | `f=None` |
| Bright color turns yellow or pink | drop Standard and Khronos, AgX |
| Everything washed out | Punchy look or `ev=.3`; effects after that |
| Line at the horizon, mountain cut off | haze color typed by hand; use what `saat` measured |
| Horizon line still there on perfectly flat terrain | put a mountain far away: `from ornek_cevre import dag`; it covers only the +Y side, so turn it with `yon=90` (towards +X) or use `tam=True` |
| Glass casts a pitch-black shadow, inside is dark | use `cam()`, not a plain Principled |
| Liquid inside the glass missing | EEVEE; switch to Cycles |
| Bright halo at tree edges | use `kompozit(sis=)`; do not build your own mist mask |
| Everything is the haze color | push the mist start farther, lower the maximum |
| World pitch black | `film_transparent` left on; `temizle()` |
| Light shaft does not reach the target | `spot=True` in EEVEE, or Cycles |
| Worm-like blotches on a dark wall | the denoiser has too little information: `sc().cycles.samples=600`, threshold 0.01 |
| Toon eye empty or black | take the transparent cornea object out of the list |
| Old frames in the turntable | empty the folder; `dondur` skips existing frames |

## Time and quality

RTX 5060 laptop, queue wait excluded. The first frame of a job takes 1–3 s longer.

| Frame | EEVEE test | EEVEE final | Cycles presentation |
|---|---|---|---|
| Studio 480×600 | 0.3–0.9 s | 1–2 s | 1–1.5 s |
| Face 1280×1600 | | | 3.3 s |
| Weapon 1600×1280 | | | 3.7 s |
| Outdoors 1280×720 | | 1.3–1.7 s | |
| Foggy light shaft 1600×1066 | | | 7 s (192 samples), 26 s (600) |
| Turntable 48 frames, 640×480 | 13.7 s | | |

## Limits

- **Tried:** headless human body, pistol, stylized head, cabin and forest, stone hall, test monkey, glass bottle and liquid (Cycles), a village built by code.
- **Not tried:** hair cards, subsurface scattering, HDRI, clouds, water reflection, animation of a rigged character.
- The game preview was not compared with a real Unity frame; it gives only a rough idea. Unity decisions are made in Unity.
- `toon()` does not use the normal map; detail is lost if it is not in the mesh.
- The hazy, stylized environment is at "game cover" level, not realistic nature.

## Sources

`references/`: `references/L1-studyo.md` light formula and setups · `references/L2-eevee.md` EEVEE, toon, game · `references/L3-cycles.md` measurements · `references/L4-cevre.md` sky, fog, light shaft · `references/L5-kamera-renk.md` lens, depth of field, view transform · `references/L6-sunum.md` compositor, passes, video · `references/api.md` function names, arguments, modules.

## Script messages

| Turkish output | Meaning |
|---|---|
| `STUDYO ..., S =` | studio built; setup name, model size, watts per light |
| `KAMERA ... uzaklik` | camera: focal length, distance, Unity vertical FOV |
| `SAAT ..., ufuk rengi` | time of day set, measured horizon color |
| `CEKTI` | frame rendered, with the time |
| `AYGIT` | render device |
| `PANO` | contact sheet written |
| `UYARI gecis bu motorda yok` | warning: this pass does not exist in this engine |
| `SIRA: ... sure asildi` / `yer acilmadi` | queue: time limit exceeded, raise `--sure` / no free slot, retry later |
