# A1 · Basics: timing, spacing, curves

**Timing** is which frame an event is on. **Spacing** is the distance covered between two frames, that is, the speed. Spacing gives weight.

## Tested (`scripts/top.py`, bouncing ball, 30 fps)

Distance per frame in the four frames before impact (cm):

| Curve | Distance | Result |
|---|---|---|
| Linear all the way | 12.5 · 12.5 · 12.5 · 12.5 | Robot; no hang at the top |
| Every key eased | 17 · 14 · 9.5 · 3.5 | It settles onto the ground, does not hit |
| Flat at the top, broken at the ground | 16.4 → 18.7, always increasing | Correct |

- **Do not ease into an impact.** Write `SERT` on the table key. Ball, punch, planted foot, a magazine seating are all like this.
- **The planted foot is `LIN`.** With an eased curve the foot slides.
- Everything else is automatic (`egri` = like Auto Clamped: flat at extremes, does not overshoot the target). If you want overshoot, write a **separate key**.
- Overshoot frame: in a motion that changes direction, 1-3 frames after the main pose the same pose a bit further. Tested on crouch, landing and anticipation; this gave the most weight.
- Not every channel reaching its target should stop on the same frame. Offset by 1-3 frames with `gec=`.

## Pose → breakdown → curve

1. Write only the key frames, look with `serit`. If the silhouette does not read, curves will not fix it.
2. Write the breakdown pose: **how** it goes from A to B (arc, leading part).
3. Last, delay, overshoot, asymmetry.

No "stepped" stage was needed in code: the table is already only key frames, and the strip looks exactly at those frames.

## Blender 5 pitfalls (all seen)

- There is no `action.fcurves`. `ata(arm, act)` returns the channelbag and also binds the slot. If the slot is empty there is no error, the motion just does not show.
- In a loop frame N = frame 0. Do not add Cycles to the curve; it does not go into the FBX.
- `use_cyclic` only states intent; it does not go into the FBX either.

**Not tried:** the NLA "Stepped" view, squash-stretch (no scaling in a game skeleton), the Noise modifier.
