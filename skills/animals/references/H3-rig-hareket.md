# H3 summary · rig and motion

Source: 5 videos + 5 articles. The videos cover only walk and run; trot, pace and canter come from the articles. Bird flight and fish are the source note's suggestion, not tried.

## Footfall timing (fraction of the cycle, LH = 0)
| Gait | LH | LF | RH | RF | Stance (DF) | `yuruyus.py` |
|---|---|---|---|---|---|---|
| Walk | 0 | .16 | .50 | .66 | .62 | `yurume` |
| Trot (diagonal pair) | 0 | .50 | .50 | 0 | .40 | `tiris` |
| Pace (lateral pair) | 0 | .04 | .50 | .54 | .34 | none, enter by hand |
| Canter (left lead) | .32 | .59 | 0 | .32 | .35 | none, enter by hand |
| Gallop, rotary (dog, cat, fox) | 0 | .65 | .15 | .47 | .22-.25 | `dortnal` |
| Gallop, transverse (horse) | .20 | .66 | 0 | .37 | .28 | none, enter by hand |

## Duration (30 fps)
Dog: walk 24 frames, trot 14, gallop 12. Horse: 27 / 17 / 12. Big animals are slow (bear 40+), small ones fast.

**Sliding equation:** speed = A / (DF · duration). A = distance covered while planted: in the walk ≤ 0.9 H (0.55 is good), in the gallop ~0.85-1.05 H. Pick two of the three and compute the third; in Unity the root moves at this speed.

## Walk pose
| Where | Motion |
|---|---|
| Croup | goes down and up twice per cycle, ±1.4% H; lowest when a hind foot lands |
| Head | ±1% H; lowest when a **front** foot lands |
| Pelvis | yaw ±5° and roll ±3° toward the planted hind foot; shifts ~2% H toward the loaded side |
| Chest | opposite of the pelvis ±4°, late by the front/hind delay (.16) |
| Scapula | ±12-13°; rotates as the leg travels from front to back |
| Tail | lateral ±6° → ±12°, each bone a little later |
| Paw | heel first on lift-off, hangs back in the air, levels just before landing; lift height front .10-.12 H, hind .07-.09 H |

## Gallop pose
Extension ~42% (spine stretched), gathering ~93% (spine arched). Spine total −20° … +35°, body pitch ±10°, ears laid back.

## Bones
Spine Hips-Spine-Chest-Neck-Head; front leg **Shoulder** (scapula)-UpperArm-LowerArm-Hand-Fingers; hind UpperLeg-LowerLeg-Foot-Toes; tail 4-6; ear 2.

## Result (30 fps; fox H = 0.5 m, cat H = 0.30 m)
| | Frames | A | Speed | Reach | Sliding | Seam |
|---|---|---|---|---|---|---|
| Fox walk | 26 | .50 H | 0.47 m/s | .993 | at most 0.13 mm/frame | 0 |
| Fox gallop | 14 | .75 H | 3.21 m/s | .992 | at most 0.25 mm/frame | 0 |
| Cat walk | 26 | .50 H | 0.28 m/s | .993 | at most 0.05 mm/frame | 0 |
| Cat gallop | 14 | .75 H | 1.93 m/s | .985 | at most 0.12 mm/frame | 0 |

Sliding was measured on real mesh vertices on the paw sole, until the heel starts to lift (the first ~2/3 of stance).

## What held and what did not
- **Held:** walk footfall timing, the sliding equation, pelvis and chest counter-rotating, the tail lagging bone by bone, the head dropping with the front foot.
- **Did not hold:** lift height. The note's .10-.12 H glued the paw to the chest on a short-legged stylized animal; front .085, hind .07 is good.
- **Did not hold:** A = .85-1.05 H in the gallop. With A = .95 the leg could not reach (reach 1.33). A .75, front foot path −.05 H back, body .07 H lower: reach .992.
- **Added:** in the fast gait the speed of the airborne tip was limited to 1.25 A; otherwise the foot swings in the air to where the leg cannot reach.
- **Reduced:** spine flexion. The note says −20°…+35° total; on a chubby body I used about ±17°.
- **In the table, not tried:** trot (`tiris`). Pace, canter, transverse gallop, stopping, turning, transitions, bird flight and fish were never tried.
