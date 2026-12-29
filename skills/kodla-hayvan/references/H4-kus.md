# H4 — Bird: mesh, wing, motion

Files: `ornek/kus.py` (dense form), `kus_tur.py` (measures, color, feather table), `kus_poz.py` (pose functions), `kabuk.py` (separate part). For a new bird rewrite these tables. Pass criterion: all three of the `KUSPISIR`, `KUSRIG`, `KUSHAREKET` lines in `log.txt` say `SORUN YOK` (no problems) and `kus.mp4` has been watched.

## Mesh and wing

- **Edge angular up close:** before adding more rows, concentrate them toward the tips (`Kabuk(uc=…)`): feather 0.75, beak 0.55, crest 0.4. Do not exceed 0.12 on the wing blade; at 0.35 the closed wing sank 0.4 mm into the body.
- The eyelid texture is two half squares: upper lid in the head color (`KAP`), lower lid in the face color (`KAP2`).
- **The wing is a separate closed part:** one blade and 7 feathers, root buried 6 mm into the body. When it opens it only rotates; the body skin does not stretch and the armpit does not tear. Clearance is measured when closed.
- The closed wing is modeled on a guide surface lying flat on the body (`kilavuz`); since the body narrows toward the back, the guide narrows too (`ICE`, `KIS`). When opening, `kanat()` straightens the wrist, elbow and feathers, otherwise the tips droop.
- When the wing lifts more than 12° the shoulder slides outward (`kanat()` does it itself); if it does not slide, the blade enters the cheek by 10 mm.
- Head and body mesh is a **fan of rings**: it connects front and back profile points; neck weight is assigned by ring index.
- Before baking, the parts are spread far apart (`kabuk.dagit`) and then put back. Otherwise the areas under the wing and feathers get blotchy.
- The eye socket folds under the lid: `yuva_duz` makes a taut membrane, `is_kuspisir` paints its inside dark. If not painted it shows orange at the eye corner.

## Motion (30 fps)

- Flap 12 frames: 0-4 down (open, fast), 4-12 up (elbow and wrist bent, feathers gathered). The body bobs in opposite phase, the head stays still.
- Idle 90 frames: the head turns in 2-3 frames, then holds long; the blink coincides with a turn. A slow head turn makes the bird a mammal.
- **Walk** 20 frames, two steps, in place. For 60% of the step the foot is on the ground and moves back at constant speed; in Unity the code must move the bird forward at exactly this speed (the script prints it, 0.076 m/s on this bird), otherwise the feet slide. The head thrusts forward in 3 frames, then stays still in world space.
- **Takeoff** 33 frames: crouch, wait while the wing rises, launch on the same frame as the first downstroke. The last frame is the first frame of `Cirp` (flap). **Landing** 42 frames: starts from the first frame of `Cirp`, the body straightens up, the feet reach forward, touch down on frame 24, then it crouches and folds the wings.
- In takeoff and landing the displacement is on the `Root` bone; enable root motion in Unity. In flight and walking the code provides the movement.
- Write a new motion with `KP.uygula(arm, sözlük)` (`sözlük` = a dictionary of pose values): `KP.karis(a, b, w)` blends two motions, so the join is seamless. `kushareket` measures the joins, foot sliding and ground penetration; look for the `KUSHAREKET SORUN YOK` line in `log.txt`.
- Hop 24 frames, in place. In Unity the code pushes it forward; the feet are airborne only between frames 7-13.
