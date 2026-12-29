# A2 · Idle, walk, run, jump

The numbers were tested on a 1.7 m body at 30 fps. Full table: `scripts/klipler.py`.

## Walk (30 frames, 1.3 m/s)

| Frame | Moment | Hips | Planted foot | Swinging foot |
|---|---|---|---|---|
| 0 | heel contact | -3.7 cm | toe +18° | heel up, behind |
| 3 | foot flat | | 0° | |
| 3.5 | **lowest** | -4.7 cm | 0° | leaving the ground |
| 8.5 | **highest** (passing) | -1.8 cm | 0° | toe down, knee ~68° |
| 14 | heel up | | -23° | reaching forward |
| 17 | toe-off | | -50° | |

Hip rotation 8°, chest 7° **opposite** and ~2.5 frames late. Tilt 4°. Sideways shift 2.2 cm. Arm +18/-22°, at the end 3 frames after contact. Elbow 13-33°.

## Run (20 frames, 3.6 m/s)

Contact 0 · lowest 2.5 · toe-off 5.3 · highest 8 · opposite contact 10. Elbow 75-100°, arm +38/-48°, torso 11-15° forward, swinging knee 126°. Both feet in the air: 8 frames per lap. The torso is not at its most forward lean at contact, it is at toe-off.

## Idle (120 frames = one breath)

Weight on one leg (hips 4 cm to the side, tilted 4.5°), the other foot 6 cm forward and 14° out. The two sides must not stand in the same pose. Arm 6-9, wrist 12-15 frames behind the breath.

## Crouch walk (32 frames, 0.9 m/s): `comel(R)`

Heel 0 · lowest 4 (-28 cm) · highest 10.5 (-24.5 cm) · toe-off 20. Long stance: double support 2 × 4 frames per lap. Torso 26-29° forward, head straightens (8°). The heel meets the ground with the toe at +9°. Knees 7°, toes 9° out; otherwise the knee goes into the chest. Hands in front of the chest, in chest space; they move only 6 cm back and forth with the step.

## Jump

Single piece 54 frames: bottom 9 · take-off 14 · top ~22 · landing 31 · bottom 36 · rest 54. For the game it is split into three: `Jump_Start`, `Jump_Air_Loop`, `Jump_Land`; pose difference at the seams 0.000 mm. The game code gives the height. Air time is computed from the height (0.40 m → 17 frames); do not choose it by hand, it turns into a moonwalk. The second foot lands 1 frame late, the right arm is 8% smaller.

## Speed rule

`v = hiz / fps`; the planted foot's `ay` channel is `LIN`, the toe-off value is `start - v * toe-off frame`. When you change the speed change the step too, otherwise the foot slides. Playback speed in the game = game speed / clip speed (`hiz` in the `.json`).

## Written in the notes but did not hold on this body

- **"Highest point 3 frames after passing, hips -0.8% of height":** the leg stretched 102%, the knee locked. The highest point was moved to the passing, the hips lowered, the heel lifted early.
- Walk 1.65 m/s and run 5 m/s: with the same step length the knee locked. It worked with 1.3 and 3.6. Faster needs a separate clip.
- Swinging ankle height of 0.34 body height in the run: the heel went into the hip, lowered to 29 cm.
- The notes' own angles are not written into the scene as they are; give the foot and hip targets, let IK find the knee.

**Not tried:** strafing and walking backwards, turning, leaning walk, start-stop transitions, stairs, slopes.
