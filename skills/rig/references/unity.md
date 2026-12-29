# Importing and testing in Unity

Tested in Unity 6000.6.10f1, in an empty project (`Root` and multiple clips too: human 2 clips, dog, fox, a file with 13 clips).

## Testing in an empty project

After `fbx(...)` and `unity_kontrol(...)` have written into the same folder:

```bash
python <skills>/rig/scripts/unity_dene.py "<klasör>" "<isteğe bağlı normal.png>"
```

(The arguments are the folder and an optional normal map.) 15–25 s. The project is `blendwright_unity_deneme` in the current folder by default (change with `--proje`); it is created if missing. If Unity is not found, pass it with `--unity`. Every clip in the measurement file is played separately; in the image every clip is one row. It never touches a Unity editor the user has open. It refuses to run in a project without `.blendwright-rig-deneme` inside; do not put that file in a game project.

| Output | Expected |
|---|---|
| Generic `pisirilmis` (baked) and `betikli` (scripted) | At most 0.01 mm. If more, the scale, axis or weight limit is broken |
| `N klip: …` | Number of clips in the file and their lengths. A `SORUN:` line names a missing clip |
| `avatar gecerli True insan True` | Humanoid was built (avatar valid, human) |
| `eslenen kemik` (mapped bones) | 52 with our names; if fewer, check the bone names |
| Humanoid `betikli` | 4–6 mm on average, at most ~46 mm. It is not zero because Humanoid goes through muscle space |
| `(kok hareketi acik)`, `karakter (x, y, z) m` | Root motion on: the travelling clip was played in Humanoid with Apply Root Motion; the sign of `x` is reversed in Unity (left = negative) |
| `ara kemik 0` | No half bone in the skeleton, or its name changed |

## Bringing it into the game project

- Rig: **Humanoid** for a character, Create From This Model. **Generic** for animals and props.
- Animation: Bake Into Pose on for all three of Root Transform Rotation, Position (Y), Position (XZ), Based Upon = Original. With it off, the crouch slid 36 cm. On a clip where `Root` travels (dodge, lunge) Rotation and XZ stay off, and Apply Root Motion is turned on in the Animator.
- **On a Generic rig root motion goes to the wrong axis by itself:** put `animation/scripts/unity/KlipAyar.cs` into `Assets/Editor`, and copy the `.json` written by `fbx(klipler=…)` before the FBX. No need for Humanoid.
- `scripts/unity/YarimKemik.cs` is copied into the project and added to the character's top object; it finds the `Half`, `Twist` bones and the `KapakNormal` shape by itself in the rest pose. A Generic clip already has these, so the script is not required. A Humanoid clip does not take what is not a human bone: use either this script or `blendwright:animation`'s `KlipAyar.cs` (it opens what is under `Hips` in the mask).
- **`KlipAyar.cs` is the best option in Humanoid** (body with twist bones): the largest deviation without the script dropped from 86 to 32 mm. It also leaves arm and leg twist on the upper bone. It can live together with `YarimKemik.cs`.
- The only face bones Humanoid knows are `LeftEye`, `RightEye`, `Jaw`; the others come through the mask (not tried on a face). `YarimKemik.cs` does not drive brows, lips or cheeks.
- The script runs in `LateUpdate`. If another script applies IK to the same limb, it must run after that one (Script Execution Order).
- Quality > Skin Weights: 4 Bones. At 2 the joints break.
- Control bones do not go into the FBX; the animation is baked onto the deform bones.
- If eyes, weapon or helmet are separate objects, they are placed under a bone, not merged into the skinned mesh.
- Unity may show a -90° X rotation on the mesh or on the `Iskelet` object (`r(270,0,0)`); the root is 0 and the scale 1. Harmless.
- If existing clips in the project come from another skeleton, they transfer only through Humanoid; not tried.

## Light on the closed lid (`KapakNormal.L/.R` shapes)

- The shape does not change positions, it only corrects the normal. Deviation on the closed eye 12.1° → 0.0° on average; difference on the open eye 0.
- **Order (Blender):** `yuz_sina` → `kapak_normali(o, arm, POZ, I)` → `animasyon` → `fbx(…, klipler=…)` → `sekil_json('<ad>.json', o)`. `fbx` rewrites the `.json` from scratch, so `sekil_json` always comes after.
- **Unity:** `scripts/unity/KapakNormal.cs` into `Assets/Editor`; the `.json` before the FBX, into the same folder, with the same name. The FBX alone is not enough: Unity 6000.6 read the shape normal in the FBX as 0. `Import Blend Shapes` on, scale 1. `KlipAyar.cs` reads the same `.json`; the two were tested together, no problems.
- **Driving (0-100):** closing angle of `LidUp` / full closing angle × 100. It is baked into the clip. On an eye driven by code `YarimKemik.cs` does it; put the "kapatma acisi ust" (upper closing angle) printed by `ornek_yuz.py` into the `kapakAcisi` field (40.7 on the tested head).
