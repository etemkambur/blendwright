# A6 · Multiple clips, NLA, FBX, Unity

## Tested: `fbx_klipler`

One NLA track per action, one strip on the track. **The clip name in Unity is the strip name.** 13 clips in one FBX.

| Setting | Value | Why |
|---|---|---|
| `bake_anim_use_nla_strips` | True | clip = strip |
| `bake_anim_use_all_actions` | False | test actions must not get in |
| `bake_anim_simplify_factor` | 0 | the hit frame must not be rounded off |
| `bake_anim_force_startend_keying` | True | full clip length |
| axis, scale | -Z / Y, `FBX_SCALE_UNITS` | tested in Unity in blendwright:rig |

- **FBX carries no loop flag and no events.** A `.json` is written next to it: ad, dongu, kok, kare, fps, hiz, olay (name, loop, root, frames, fps, speed, events).
- Name: `Place_Kind_Loop`. A loop is `_Loop`, a loop whose root travels `_RM_`. Plain ASCII. Unity looks not at the name but at the `kok` flag in the `.json`: on if the root travels horizontally (`Dodge_L`), off if it only rises (`Jump`).
- If a strip comes out 0-1 frames long, the slot is empty; `nla_diz` stops and says so.
- **For a showcase video lay the strips one after another on a single track.** When they were put alternately on two tracks with `HOLD_FORWARD`, the last pose held on the upper track overrode the other clip (a standing man in the video instead of the punch). Compare one frame in each section directly with the action, and open a frame from the video too.
- `fbx_denetle` imports the file back and measures the clip count, length and the difference of every point. The latest result is in SKILL.md.
- Importing back into Blender does not prove Unity. For the Unity comparison `klip_kontrol.json` stores vertex positions at 4 frames per clip.

## Root motion

The `Root` bone is on the ground, unrotated; the whole skeleton is its child. With `kok=True` the travel is only on it; in-place and travelling versions come from the same table. Walk and run should be in place, lunge and dodge with root motion.

## Unity (tested: 6000.6, Generic and Humanoid)

- `scripts/unity/KlipAyar.cs` sets everything up from the `.json`: Loop Time, events, avatar, root bone. First it and the `.json`, then the FBX.
- 13 clips: frame count, loops and event frames exact; the mesh at most 0.12 mm from Blender.
- **Root motion goes the wrong way by itself.** In a Blender FBX the skeleton object is rotated -90°; Unity applies the `Root` motion without counting this rotation, and the character goes down into the ground instead of forward. `bakeAxisConversion` does not fix it (it only turns the face around). `KlipAyar` converts the root curve to the correct axis.
- If the root bone also travels, the body covers twice the distance; `KlipAyar` pins the bone.
- Root motion clip: Apply Root Motion on = the character travels (walk 3.900 m in 3 laps, dodge left 1.200 m; both as expected), off = plays in place. The other clips stay in place either way, the rise of the jump is kept.
- Push the in-place walk with `hiz` from code; a different speed slides the foot.
- Loop Pose off: the loop already closes.
- Measured with compression Off; Optimal not tried, look at the feet again.
- Humanoid: `Kacin_L` in the blendwright:rig example travelled exactly 1.200 m with Apply Root Motion, `KlipAyar` was not needed. All 21 clips also played in Humanoid. `Walk_RM` went 1.300 m, `Run_RM` 2.400 m, `Dodge_L` 1.200 m to the left.
- **Humanoid drops extra bones:** the motion of anything that is not a human bone (weapon, magazine, half bone, face bone) does not come through by default; the magazine did not come to the hand and stayed on the weapon (738 mm difference). `KlipAyar` opens these bones in the mask: difference 0.02 mm. It does not open above `Hips`, otherwise the root path would be counted twice (not tried, that is why it is closed).
- Half and twist bones: a Generic clip already carries their motion, no script is needed. In Humanoid keep it with `KlipAyar` (needs the `.json`) or use `YarimKemik.cs`.
- With `KlipAyar`, `YarimKemik.cs` is not needed on your own clips: the half bone plays its motion from Blender, and the mesh came out a bit closer (average 4.3 mm against 5.0 in the dodge). A clip retargeted from another character has no half bone curve, `YarimKemik` stays there.
- **Arm and leg twist in Humanoid:** Unity shifts half of the twist to the lower bone (Avatar setting 0.5); an arm lying on the ground slid 133 mm. `KlipAyar` leaves the twist on the upper bone (upper 1, lower 0; it does not touch values changed by hand). Giving the lower leg 1 slid it 91 mm.
- Where it slides with this setting (average per bone / at most): hand 1 / 3 mm, foot 1 / 4 mm, fingertip 17 / 24 mm, skin of the twist half bones (`…Half`) 24 / 34 mm. Use Generic if you need more precise finger contact.
- In a file switched from Generic to Humanoid the old root node remained and the character was offset 2 m and lay on its side; `KlipAyar` now cleans it.

## Mocap (NOT TRIED)

No file was downloaded, no retargeting was done. The method from the notes: take the first frame of the planted foot as the target, lock the following ones to it, blend in and out over 3-5 frames. `denetle` can be used for checking; write the `T.basan` list by hand.
