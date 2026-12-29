# Joint positions and manual weights

Source: five videos and the body test. [video] the instructor said it, [frame] measured from a video frame, [added] suggestion. **None of the videos shows a solution for the shoulder, armpit and groin on a muscular body;** for those areas the tested settings in SKILL.md apply.

## Where the joints go

| Bone | Parent | Head (joint) position | Source |
|---|---|---|---|
| Hips | (root) | Midline, level with the hip joints or slightly above | [video] place, [added] level |
| Spine, Chest, UpperChest | chain | 4 parts between Hips and the base of the neck: 0.23/0.21/0.26/0.30; follows the spine curve in side view, slightly behind the middle of the cross section | [frame] shares, [added] curve |
| Neck | UpperChest | Base of the neck, C7 level | [frame] |
| Head | Neck | Height of the earlobe/jaw corner, ~54% of the head depth | [frame] |
| Shoulder.L | UpperChest | Inner end of the clavicle, next to the base of the neck | [frame] |
| UpperArm.L | Shoulder.L | ~0.77 of the half width at shoulder level; **inside** the deltoid, 2-3 cm below the acromion | [frame] ratio, [added] cm |
| LowerArm.L | UpperArm.L | Middle of the elbow cross section; slightly **back** (upper arm = forearm length) | [video]+[frame] |
| Hand.L | LowerArm.L | Middle of the narrowest wrist cross section; tip at the middle finger knuckle | [added] |
| Fingers ×5, 3 each | Hand.L | Knuckle centers: **below** the bump on the back, in the middle of the cross section. The first thumb joint is next to the wrist, inside the thenar | [video] volume center, [added] place |
| UpperLeg.L | Hips | ~0.47 of the half hip width to the side; at the height of the groin crease | [frame]+[added] |
| LowerLeg.L | UpperLeg.L | Middle of the cross section level with the kneecap center; ~0.03-0.05 of leg length **in front of** the hip-ankle line | [frame] |
| Foot.L | LowerLeg.L | Ankle bone (malleolus) level, ~0.08 of leg length above the ground; 25-30% of foot length from the heel | [frame] height, [added] depth |
| Toes.L | Foot.L | Ball of the foot (the line where the toes bend), ~70% of foot length | [added] |

- A joint is the middle of the cross section: the bounding box center of the slice near the joint. A vertex average drifts toward the dense area.
- Hip-knee-ankle is a straight line from the front [video]. Even if a muscular leg looks curved from outside, the bone is straight.
- Bind pose is an A-pose of ~45°. Hand away from the thigh, legs away from each other: leaks come from there [frame].
- Hair, tail, ear: the bone head is at the pivot point, child of the head or hips [video].

## Other bodies

Tested on a legless, chubby, short-armed creature:

- **Root** starts at the bottom of the body; the base stays on `Hips` so it does not slide on the ground. A spine of `Hips, Spine, Chest, Head` is enough.
- **A shoulder bone is not required.** On a body with no neck, removing it and moving the arm joint closer to the body surface lowered the stretching from 2.4 times to 1.4.
- **The `govde` setting is needed.** The heat method spreads the arm as far as the side of the belly. `uzuv_siniri(omuz, bilek, r, gec, once)`: `r` ≈ 1.3–1.5 times the arm radius, `gec` ≈ the arm radius, `once` ≈ how far the shoulder goes into the body. On the creature (height 0.93 m, arm radius ~0.06) `.085, .07, .05`.
- With no legs, do not pass `orta` or `ayri`.

## Transition widths (if weights are given by hand)

The heat method + `agirla` made these unnecessary on the approved body. Order for manual correction: `ad, W = agirla(…)` → change `W` (the `ad.index('Chest')` column) → `W = sinirla(yanlari_ayir(nokta(o), W, ad))` → `yaz(o, arm, ad, W)` → `denetle` → `giydir`. These are starting values for areas you have to do by hand. D = diameter at the joint, L = bone length, width = total distance from 1 to 0.

| Transition | Width | Note |
|---|---|---|
| Between spine bones | 0.3-0.5 L | Wide and soft |
| Hips ↔ UpperLeg | 1.0-1.3 D | The plane is **slanted along the groin crease** (outer hip high, inner groin low). Gluteus shared between Hips/UpperLeg, roughly 0.5 |
| UpperLeg.L ↔ UpperLeg.R | 0 | The opposite leg's share on the inner thigh is exactly zero; the midline belongs to Hips |
| Knee | 0.6-0.8 D | The kneecap should stay rigid in between (around 0.5/0.5); the fold behind is sharp |
| Ankle | 0.5-0.7 D | Heel 100% Foot |
| Ball of foot | 0.5 × foot thickness | Narrow on the sole, wide on top |
| UpperChest ↔ Shoulder ↔ UpperArm | 1.0-1.2 D | The plane is **slanted** from the top of the shoulder **to the armpit**. Outer chest/lat edge: mostly chest, 0.2-0.3 UpperArm. Trapezius: Shoulder up to 0.5. Upper scapula on UpperChest |
| Elbow | 0.6-0.8 D | Inner side (the fold) narrow, outer side wide; the olecranon follows the forearm |
| Wrist | 0.5 D + twist | C5 |
| Finger knuckle | 0.5 D | Zero leak into the neighboring finger |
| Neck ↔ Head | 0.5-0.8 neck diameters | Chin and ears **100% Head** [video: the chin error] |
| Eyes, teeth, tongue, hair, helmet | rigid | Head 100% [video] |

Share by the joint plane: `sm(((P - eklem) @ yon) / genislik + .5)` (joint, direction, width); `sm` and `yumusat` are in `rig.py`. Order: give the regions 1 → gradient at the joint → smooth → `sinirla`. Run `sinirla` again after smoothing, otherwise a fifth bone comes back.

## Twist

`agirla(burma=…)` sets it up. Smallest remaining diameter (rest pose = 1.00; inward / outward):

| | 90° forearm | 90° wrist | 150° forearm | 150° wrist |
|---|---|---|---|---|
| No twist bones | 0.83 / 0.82 | 0.72 / 0.71 | 0.64 / 0.63 | 0.29 / 0.29 |
| 1 bone | 0.92 / 0.92 | 0.92 / 0.92 | 0.80 / 0.79 | 0.80 / 0.79 |
| 2 bones | 0.96 / 0.95 | 0.96 / 0.96 | 0.89 / 0.87 | 0.91 / 0.91 |

Nothing slides above the elbow, hand bending does not pass to the twist bone, at most 4 bones per vertex. In Blender a constraint drives it; in Unity it is baked into the clip or driven by `YarimKemik.cs`.

## What breaks

| Pose | Deformation to look for |
|---|---|
| Arm 90° to the side, 160° up, fully down | Armpit collapse/web-like stretching, deltoid sinking into the chest, lat tearing away |
| Arm 90° forward + across inward | Chest folding, scapula |
| Elbow 90° and 140° | Loss of the outer elbow point, self-intersection in the inner fold, crushed biceps |
| Wrist ±80° twist, ±70° bend | Candy wrapper |
| Fist | Knuckle corner, neighboring finger moving |
| Thigh 100° forward, 60° sideways, 25° back | Groin collapse, hip swelling, **opposite thigh moving** |
| Knee 90°, 140° | Crushed kneecap, calf going into the thigh |
| Squat (hip+knee+ankle) | All of them at once |
| Each spine bone 20° forward/sideways/twist | A smooth curve instead of a broken line at the waist |
| Head 70° sideways, 40° down | **Does the chin stay on the neck**, neck thinning |
| Move the root | Vertices/bones left behind |
| FPS: weapon holding pose, camera at the eye | Elbow and wrist close-up; the cut end of the arm must not show |
