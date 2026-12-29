# A3 · Action: hit, taking a hit, dodge, death, weapon

## Tested: right straight punch (`yumruk(R)`, 40 frames)

| Frame | Moment | What happens |
|---|---|---|
| 0 | guard | side stance, knees bent, heel slightly raised |
| 9 | anticipation | hips and chest turn back (-53° / -64°), sinks |
| 10 | micro anticipation | the same pose a bit more |
| 13 | hips arrive | **hips 1 frame before the hand** |
| **14** | **hit** | chest +46°, arm 97% open. The longest travel is on the last frame |
| 14-20 | hold | 6 frames; the hand comes back ~4% |
| 38 | guard | last pose = first pose |

- Ratio: hit 1-4 frames, hold 5-8, recovery 15-20.
- Power comes from the ground: rear foot turns → hips → chest → shoulder → hand. If all arrive on the same frame it looks like a push.
- **Do not guess the hand target by hand.** `R.uzan(T, kare, 'R', hedef)` gives a place from the shoulder toward the target, according to arm length. `dunya` = 1: while the chest turns the hand stays on target.
- On the frame before the hit also give an in-between hand place with `uzan(..., .76)`. Otherwise the whole opening of the elbow is left to one frame.
- If the hand is closer than 20 cm to the shoulder, the elbow jumps to the other side in one frame (174° seen).
- The rear elbow must not go into the ribs in guard. On this body hand 15 cm to the side, 28 cm forward, elbow direction 25-40° came out clean; 12/24 cm went in (37 mm). The values are `yumruk(R, dirsek, disa, ileri)`.
- Anticipation means delay in a game. For a player attack lower it to 3-5 frames, for an enemy keep 9 or more (suggestion, not tried in a game).
- The hit frame `T.olay = {'vurus': 14}`; it is written to the `.json`.

## Tested: hit to the chest (`darbe(R)`, 38 frames)

0 contact: the motion starts at its fastest here, there is no anticipation. The chest is farthest back on frame 4, the hips 2 frames later, the head first whips forward (2) then back (7). The right foot steps back 4→10 to stop the fall, bottom at 13.5, returns 21→28. The arms come back and drop with the body; if they stay stretched forward it looks like a zombie.

## Tested: dodge left (`kacin(R, yol=1.2)`, 36 frames)

3 load (hips 5.5 cm the opposite way) · 4 left foot lifts · 8 right foot pushes and leaves · 12 left plants · 16 right plants · 18 bottom · 33 guard. 70% of the distance is done by frame 12. The body leans 27° toward where it goes. The root moves with `kok_x`, the feet stay in the world with `dunya_ayak`.

To the right (`kacin_sag`) is not a mirror: the guard stance is sideways, the foot order and rotation were written reversed. Back (`kacin_geri`, 1.1 m): the front foot pushes and leaves at 7, the rear foot plants at 12. With the front foot on the ground until 8 the knee locked (104%).

## Tested: death

- **On the back (`olum_geri`):** blow to the chest, the right foot tries to hold with a back step, the knee gives way, first the hips (21), then the back (27), last the hands (31) fall. The head hits 1-2 frames after the back.
- **Face down (`olum_one`):** blow to the belly, knees on the ground at 16, hangs for 10 frames, then falls. Without this wait it reads as toppling, not collapsing.
- Order: body and feet → `yere_koy` → hands. `yere_koy` measures the skin; because the knee also moves when the hips lift, it runs a few passes.
- On a lying hand `yere` is written per hand: on the back, left (forearm toward the head) -1, right (toward the feet) 1; face down left 1, right -1. When both got the same sign the right wrist twisted 177°; the mesh thins, hard to see in the strip.
- `yere` is automatically off while the forearm is upright, and takes over as it lies down.
- Death to the side (tried by an agent that had not seen the job, limited): `devir` + `gevsek`; the weakest spot was the right arm standing up in the air and toppling fast.
- The root stays put, the body goes with `Hips`. In the game the collision box does not follow the body; transition to ragdoll not tried.

## Tested: two-handed rifle (`silah.py`)

- The `Silah` bone is a child of `Hand.R`, the `Sarjor` (magazine) bone a child of `Silah`. The weapon channel (`sx sy sz syaw syat segim`) leads, both hands follow with IK; the right hand is on the weapon for the whole clip.
- `omuza(R, T, kare)` computes the place that seats the stock in the shoulder pocket; do not guess it by hand.
- Grip numbers: stock 30 cm behind the grip, left hand 28.5 cm in front, `kabza_egim` 12°, right elbow `dyon` 24. At `dyon` 55 the weapon went 44 mm into the body while firing; with a 27 cm stock and `dyon` 66 the wrist bent 90°. How the hand sits on the weapon is `Silah.ince` (place), how the fingers close is `Silah.el`; both are `tutus_uydur` output.
- **Recoil:** peak on frame 1 (2 cm, 2.4°), shoulder 2, chest 3, head 4, 10% overshoot at 6, settles at 11.
- **Magazine:** the same mesh comes out and becomes the new one at the belt. Going down to the belt the left elbow must stay back (`dile` -1.6), otherwise the wrist bends 110°. The magazine seats in one frame, the weapon jumps 4° on that frame.
- In Unity Humanoid `Silah` and `Sarjor` move only with `KlipAyar.cs` (A6).
- `silah_denetle`: limits of 3 mm hand slip, 75° wrist bend, 95° twist, 12 mm weapon into the body, 6 mm hand into the weapon (on every frame of the reload clip, transitions included). At most 5.5 mm in the example.
- **Fit the hand on another weapon:** first measure the `Silah(...)` numbers from the model (within 5 cm), then `tutus_uydur(R, S, aglar, 'sag')`, the same for `'sol'`, `'sarjorde'`, `'surguda'` (right, left, on the magazine, on the charging handle; each ~45 s, can run in separate processes). Write the output into `Silah.ince` and `Silah.el`, `ekle` after that. Tried only on the box rifle.
- **When the hand moves** it is first pulled away opposite the palm (`ac` 10 cm), then goes; going straight, the fingers passed 24 mm through the weapon. In an open hand the thumb stays next to the nearby grip, a finger that is straight in the grip does not curl; otherwise it goes in 9-16 mm on release.
- A second weapon cannot be set up with `ekle` in the same file (it stops): make a separate file, or bind its mesh rigidly to the same `Silah` bone.

## From the notes, NOT TRIED

- Combo: the end of one hit becomes the anticipation of the next. With a sword the hand is in front, the blade 1-2 frames behind.
- Passing the weapon between hands, picking up items, pistol, one-handed fire.
