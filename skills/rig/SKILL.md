---
name: rig
description: Use when rigging, skinning or fixing deformation of a character, creature or animal in Blender by Python code - rig, armature, weight paint, automatic weights, IK/FK, control bones, face rig, Unity Humanoid avatar, rigged FBX - or the user says "rig this", "add a skeleton", "export it rigged to Unity", "the arm breaks when bent". Also for a web of skin at the groin, a spike in the armpit, thinning elbow or knee, candy-wrapper wrist twist, legs moving with the hands, heel lifting in a squat, knee bending backwards, "bone heat weighting failed". Turkish - "rigle", "iskelet kur", "ağırlık boya", "Unity'ye rigli çıkar", "kolu bükünce bozuluyor". For cleaning the mesh use blendwright:retopology; for sculpting the form use blendwright:sculpt.
---

# Rigging and weights by code

> **Language:** reply in the language the user writes in. If that is Turkish, read [SKILL.tr.md](SKILL.tr.md) and `references/tr/` instead (same content) and stop here.

From a clean game mesh to a character that bends correctly in Unity: a flat deform skeleton → automatic weights → leak masking, midline, half bones → pose tests → grab-and-pull control bones → FBX. Rule: **a model standing still proves nothing; bend every joint and check both the numbers and the images.**

## Getting started

Never touch a Blender window or a Unity editor the user has open; use a background process, only read the source, work on a copy.

```bash
blender -b -t 8 --factory-startup --python-exit-code 1 -P is.py -- girdi.blend "C:/.../cikti"
```

- `scripts/ornek_govde.py`: the tested and approved human body; its input is `examples/govde.blend` in the repository root. **For a biped, start by copying this**; it is the quality bar (~5 s). The `Govde.fbx` it writes holds only test clips (`Deneme`, `Kacin_L`) for checking the rig; it is not an animation deliverable.
- `scripts/ornek_dortayak.py`: horizontal spine, four legs, ears, tail; its input is `examples/kopek.blend`. **For a quadruped, copy this.** Not approved yet.
- **Other bodies (legless, chubby, bird):** start from `ornek_govde.py` and read "Other bodies" in `references/agirlik.md`.
- If other Blender work is running in the background, run the command through `scripts/blender_sira.py`: `python <skill>/scripts/blender_sira.py -- --factory-startup ...` (`-b` and `-t` are added automatically; on Windows at most 3 at once, heavy jobs 1; on macOS/Linux it runs directly). On Windows use `py -3` if `python` is missing. `blender_sira.py` looks for Blender in the `BLENDER_EXE` variable first, then PATH, then the usual folders.
- `scripts/rig.py`: the tools. The docstring at the top of the file gives the call order. Images come from `retopology/scripts/goruntu.py`.
- `scripts/yuz.py`: face bones, weights, poses, numeric tests. `scripts/kafa_ag.py`: a game mesh from a closed-mouth sculpted head (eye and mouth loops, mouth interior, teeth, tongue, eyeballs). Example: `-P ornek_yuz.py -- <kafa.blend> <önbellek.npz> <çıktı>` (head file, cache file, output folder); you must supply the input yourself: a dense sculpted head `.blend` with a closed mouth, and a path for the decimation cache `.npz` (written on the first run if the file does not exist). The `kafa.blend` written by `ornek_erkek_yuz.py` of blendwright:sculpt works as input. The script finds the lip line of the head by itself. **Look at the rest and open-mouth pictures even when the numbers are clean**; on that head it still reports up to 2 flipped triangles in a pose and an eyelid 0.26 mm into the eye.
- `scripts/unity_dene.py`: tests the FBX in an empty Unity project. Settings and problems: `references/unity.md`.
- Joint positions, transition widths, manual weights: `references/agirlik.md`. Auto-Rig Pro and Mixamo retargeting were not tried.

**Which route:** the default is this skill's flat skeleton. For a simple face (jaw, lips, lids, eyes, brows, cheeks) use `yuz.py`. If the user asks for Auto-Rig Pro, or a ready-made control panel is needed, use ARP; that route needs an open Blender window.

## Order

| Stage | What to do | Pass criterion |
|---|---|---|
| 1 Mesh | Scale and location applied, metres, faces -Y, its left is +X, x=0 symmetry, at least 3 loops at each joint, thighs separate | `agirla` raises no position error |
| 2 Skeleton | `iskelet` (adds `Root` at the bottom) → `iskelet_denetle` (for a human `insan=True`) | Joints inside the flesh, single root |
| 3 Weights | `agirla` → `giydir` for the far version and clothing, `rijit` for eyes/helmet/weapon | 0 unweighted, at most 4 bones, no "bone with an empty region" warning or a known reason for it |
| 4 Bending | Write poses, `sina`, `poz_sayfasi` | 0 direction errors, thinning ≥ 0.80; **close-up and LOD1 sheets opened** (`poz_sayfasi(G, o1, …)`) |
| 5 Controls | `kontrol` → `ik_denetle` | Rest pose deviation < 1 mm, knee bends the right way |
| 6 Export | `animasyon` (once per action), `fbx(klipler=…)`, `unity_kontrol`, `unity_dene.py` | At most 0.01 mm difference in Generic, correct clip count |

Do not judge the weights before stage 4. When you change a setting, run 3 and 4 again from the start; it takes seconds.

## Skeleton rules

- **A joint sits in the middle of the flesh, where the bending happens.** Shoulder: inside the deltoid, not in the middle of the bulge. Hip: ~47% of the half hip width to the side.
- **Keep the knee slightly forward and the elbow slightly back.** On a perfectly straight limb IK cannot know the direction; `kontrol` stops and says so.
- **Bend direction** (the last value in `K`): a +X rotation takes the bone tip there. Forearm forward, shin backward, finger toward the palm, spine forward, horizontal spine downward.
- Write only `.L`; `.R` is built automatically. Middle bones are at x=0. Every chain is connected to the root.
- **Use Unity names** (`Hips, Spine, Chest, UpperChest, Neck, Head, Shoulder, UpperArm, LowerArm, Hand, UpperLeg, LowerLeg, Foot, Toes, Thumb1…Little3`): Humanoid mapped all 52 bones by itself.
- **`Root` sits at the bottom** (`iskelet` adds it automatically): on the ground, no rotation, no weights. `Hips` and the control bones are its children. Do not write it into `K`. For an old rig use `kok_ekle(arm)`.
- **The character's travel goes on `Root`; the body's bobbing and leaning go on `Hips`.** Dodge: `it(arm, 'Root', (1.2, 0, 0))`; the foot targets move with it. In a crouch and a walk in place `Root` does not move. If you write the path on `Hips`, in Unity the character stays where it is and only its image slides.
- In your own keyframing code also write the `Hips` **location** (`if not b.bone.use_connect`). `if not b.parent` now finds only `Root`, and the crouch silently disappears.
- Rigify is not used as a game skeleton; its deform bones are tied to the control bones.

## Weight rules

`agirla` applies these in order; the reason for each one was seen in the body test:

| Setting | What it does | Value on the body |
|---|---|---|
| `ayri` | A hand cannot take a leg, a front leg cannot take a hind leg. Left-right separation is automatic | arm \| leg |
| `yum` | Removes the roughness of the heat method | 3 passes |
| `orta` | Reduces the leg share by distance from the midline. Without it, 86% of the midline went to the legs and the groin skin stretched 16.7 times | transition 0.13 m, 0.2 at the middle |
| `yarim.ust` | A **half bone** that rotates halfway at each joint, and the bones it takes its share from | shoulder, elbow, hip, knee |
| `yarim.guc` | Reduces the half bone in the armpit and groin. Full strength everywhere made the armpit spiky and creased the buttock | 0.1–1 and 0.15–1 |
| `yarim.ek` | Extra smoothing for the hip region only | 10 passes |
| `yarim.son` | Final smoothing after the half bone. On a short, thick limb it melts the elbow: 0.74 at 8, 0.78 at 4, 0.85 at 1 | 4 (dog and short arm 1–2) |
| `govde` | Cuts the arm share that spreads onto the torso and redistributes the torso along the spine (`uzuv_siniri`, `govde_ver`) | not used; needed on a chubby body |
| `burma` | `dict(kemik={'LowerArm': 'Hand'}, n=2)`: adds `LowerArmTwist1/2` to the forearm; they take 1/3 and 2/3 of the hand's rotation about its own axis. Not added unless you write it | on for human and ape-like hands; `n=1` drops the diameter to 0.80 at 150° |
| `tam` | Heel 100% to the foot. With 30% on the shin it slid 3 cm in a squat | z 0.045–0.095 m |

- **The metre values are for a 1.7 m human.** At another height scale by limb thickness: the `orta` transition ≈ 0.8 of the thigh diameter. `yum`, `son`, `ek` are ring passes: if the mesh is twice as dense, double the passes.
- The `yarim.guc` lower limit of 0.1 is for a muscular human. On a round body start from 0.5.
- **Preserve Volume is off during testing**; `yaz` sets it up that way. With it on, Blender shows a nice result that Unity will not.
- The half bone is a deform bone and goes into the FBX; the constraint that drives it does not. In Unity a Generic clip exported with `klipler` already carries its motion, so no script is needed. A Humanoid clip drops it: keep it with `blendwright:animation`'s `KlipAyar.cs` (needs the `.json` next to the FBX), or add `YarimKemik.cs` to the character. `YarimKemik.cs` is also the way for clips without that curve (retargeted from another character). Do not put half bones on a simple enemy that stays far away: `yarim=None`.
- If the thighs are not separate in the mesh up to the groin, use `kasik_ac`; the proper place for this is before the bake, in retopology.
- If the heat method fails (`agirliksiz nokta > 0`, i.e. unweighted vertices; separate parts, open ends): `agirla(..., vekil=.012)`. It weights a voxel copy and transfers to the real mesh; make the number smaller than the gap between two limbs. If the copy loses a part or fails, it stops and says so.
- Overlapping separate parts (arm tube, armor) pull apart at the joint; weights cannot hide this. Merge the parts or overlap them.

## Pose testing

- At minimum for a human: arm to the side, up, forward; elbow 90 and 135; wrist; fist; thigh forward, back, sideways; knee 90 and 135; squat; bend forward. For a quadruped: each leg forward and back, head, arched back, tail, sitting.
- **Give every pose a `YON`** (expected direction). Even when the arm went backwards, the volume and thinning numbers came out normal; the image caught the error.
- `uzakta`: movement 4 radii away from the moving limb. More than 2% of the body height counts as a leak (at most 1.6% on the approved body); this catches the belly or head being dragged when the arm is raised.
- `sina` and `poz_sayfasi` switch IK off temporarily. When posing by hand, first `ik(arm, kontrol, 0)`; while IK is on, a bone you rotate does not move.
- `don(arm, kemik, derece)` (bone, degrees) is the hinge; `'Y'` twists about the bone's own axis; an `X/Y/Z` vector is a world axis.
- Thinning is measured only on the outer side of the bend. Approved values: shoulder 0.82–0.97, elbow135 0.87, knee135 0.83, squat volume −4.9%.
- Open close framings: shoulder from front and back, elbow from the side, groin from the front and below, buttock from behind, fist.

## Motion and export

```python
animasyon(arm, 'Bekle_Loop', KARE1, dongu=True); animasyon(arm, 'Kacin_L', KARE2)
fbx(C + '/Kar.fbx', arm, [o, o1], klipler=['Bekle_Loop', 'Kacin_L'])      # one file, two clips; Kar.json next to it
unity_kontrol(C + '/unity_kontrol.json', o, 'Kar.fbx', {'Bekle_Loop': [0, 30], 'Kacin_L': [0, 6, 14, 24]}, insan=True)
```

- Without `klipler`, only the linked action is exported and a `NOT: … yalniz` line (note: only) is printed; when you see that line, stop and check whether something is missing.
- For real multi-frame game motion (walk, run, punch) use `blendwright:animation`. The `animasyon` here is for trying out the rig.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Web of skin at the groin | Midline weighted to the legs, or thighs stuck together | `orta`; `kasik_ac` on the mesh |
| Groin hangs in a point in a squat | `orta` floor is 0 | 0.2. At 0.5 a single leg stretches it again |
| Spiky armpit, creased buttock | Half bone at full strength there | Reduce with `yarim.guc`, smooth with `yarim.ek` |
| Elbow, knee crushed from outside | No half bone or too few loops | `yarim.ust`; 3 loops per joint in the mesh |
| Leg moves when the hand moves | Heat leaked into the neighbor | Add to the `ayri` group; keep the hand away from the thigh in the rest pose |
| Belly, back or head dragged when the arm is raised (`uzak yer surukleniyor`) | The arm's share spread onto the torso; `orta` does not solve this | `agirla(govde=dict(zincir=[…], sinir={'UpperArm': uzuv_siniri(omuz, bilek, r, gec)}))` |
| `bolgesi neredeyse bos kemik` | A neighboring bone took that place, or there is no mesh there | If it is a torso bone use `govde`; if there is no mesh (Head on a headless body) it is normal |
| Chin turns with the neck | Head has mixed weights | If it is one mesh, `tam=[('Neck','Head',f)]`; if a separate object, `rijit` |
| Hair, eyes, helmet stretch | Rigid part has mixed weights | `rijit` (writes the whole object to a single bone) |
| Heel lifts in a squat | Shin share in the heel | `tam=[('LowerLeg','Foot',…)]` |
| Candy wrapper when the wrist twists | A single bone carries the twist | `agirla(burma=…)`. Narrowest wrist diameter at 150° 0.29 → 0.91 |
| Forearm too twisted in Unity Humanoid | Unity's own `lowerArmTwist` share (0.5) adds to the twist bone | Set it to 0 (`KlipAyar.cs` and `Dene.cs` do) |
| Twist, half or face bone does not move in Humanoid | A Humanoid clip does not take what is not a human bone | `blendwright:animation`'s `KlipAyar.cs` (opens what is under `Hips` in the mask), or drive it by script |
| Lid pokes into the eye when it closes | The lid comes down flat | It rotates around the eye center, with the angle set column by column (`kapak_acilari`) |
| Open mouth looks like a diamond | Jaw share falls off linearly to the corner | The elliptical lip share in `yuz.py` |
| Skin under the chin tears when the mouth opens | Sharp edge between jaw and neck | Soft fill with `yay` |
| Closed eyelid is dark in Unity | The normal rotates with the bone, while the lid slides over the eye | `kapak_normali` + `sekil_json` + `KapakNormal.cs` (`references/unity.md`) |
| Hole at the eye corner in Unity | Face is flipped; Unity does not draw back faces, Blender shows them | Look at the Unity close-up, `serit(ters=…)` |
| `TERS YONE gidiyor` | The pose sign or the bone's bend direction is reversed | First the direction in `K`, then the sign of the degrees |
| `IK acilinca durus bozuluyor` | Limb is straight or the pole bone is wrong | Pull the joint 1–2 cm forward/back |
| Joint thinner in Unity than in Blender | Half bone does not move (Humanoid without `KlipAyar.cs`, or a clip without its curve), or Preserve Volume was left on | `KlipAyar.cs` or `YarimKemik.cs` |
| Hips do not move up and down, no crouch | No key written on the `Hips` location (the bone is now a child of `Root`) | Use `anahtarla`, or the `use_connect` check |
| Clip missing in Unity | `fbx` called without `klipler` | `klipler=[…]` or `'hepsi'` (all) |
| Character slides in Humanoid | Root motion split off from the clip | All three Bake Into Pose on, Original |

## Delivery

1. Even if it prints `TOPLAM SORUN YOK`, open the `ozet` and `yakin` (overview and close-up) images.
2. Send the user the pose sheet, the close-ups and the motion video if there is one; write down the remaining flaws.
3. Bring it into the real game project only **after** approval. Testing is done in the empty project of `unity_dene.py`.
4. Add the user's correction to the table above as one row.

## Limits

- Left on the approved body: a small dimple behind the shoulder with the arm fully up; a fold on the inner side of elbow and knee when fully closed (skin touches skin).
- Left on the legless chubby creature: a small fold above the shoulder with the arm fully up, a notch in the armpit.
- A model made of separate parts was tested only on a simple robot.
- The face was tried on only one human head (head not attached to the body; no LOD, UV, texture, wrinkles or corrective shapes). The face was not tried in a Humanoid avatar. On another head, `kapakAcisi` (lid angle) in `YarimKemik.cs` is entered by hand.
- `yuz_sina` reports 1-6 flipped triangles per pose on the tested head (lip and lid folds, out of 29 thousand triangles); they are not visible in the Unity close-up. If the number grows, check.
- The lid normal is corrected for blinking only: a deviation remains of 1.2° on average when half closed, 2.4° when angry, 4.2° when looking down; not visible to the eye.
- Mixamo and other ready-made animation, a real game project, birds, fish and six-legged creatures were not tried.

## Script messages

| Turkish output | Meaning |
|---|---|
| `SORUN YOK` / `SORUN:` | no problems / problem: |
| `TOPLAM` | total (final verdict of an example script) |
| `isi: agirliksiz nokta N` | heat weighting: N unweighted vertices |
| `UYARI: isi yontemi tutmadi` | warning: the heat method failed, try `vekil=.012` |
| `bolgesi neredeyse bos kemik` | bone whose region is almost empty |
| `uzak yer surukleniyor` | a distant area is being dragged (weight leak) |
| `TERS YONE gidiyor` | the bone moves in the opposite direction |
| `YON verilmemis, gozle bak` | no expected direction given, check by eye |
| `oteki yanda N nokta oynuyor` | N vertices move on the other side |
| `dumduz` | a limb is perfectly straight, pull the joint slightly |
| `IK acilinca durus ... bozuluyor` | the rest pose breaks when IK is switched on |
| `once konum/olcek uygula` | apply location/scale first |
| `NOT: N hareket var, yalniz ... gidiyor` | note: there are N actions, only one is exported |
| `SIRA: ...` | queue: no free slot or memory in time, try again |
| `iskelet: N kemik` | skeleton built with N bones |
| `sizinti temizlenen nokta N, en cok X` | leak cleanup: N vertices cleaned, the largest removed weight share X |
| `agirlik: agirliksiz N ...` | weights: N unweighted, total deviation, most bones per vertex, vertices per bone |
| pose line: `hacim` / `incelme`, `ort` / `uzakta N mm` | volume change / thinnest and average thickness ratio on the bend / a distant area moves N mm |
| `IK: durusta sapma N mm` | rest pose deviation with IK on |
| `ayak tabani en cok kayma N mm` | the sole slides at most N mm |
| `sirada N sn beklendi` | waited N seconds in the Blender queue (not an error) |
| `DUR: ...` | stop: `unity_dene.py` refuses (not its test project, or the project is open in Unity) |
