# Channels and calls of `anim.py`

Lengths are metres for a 1.7 m human (multiplied by `R.s` on the rig). Angles are degrees. Directions are the character's own: forward +, up +, left +. `L`/`R` are the character's left and right; the character faces -Y. Write a channel with `T.koy(name, {frame: value}, yan=…)`.

## Spaces

| Name | Origin and axes | Used by |
|---|---|---|
| root space | on the ground under the character, moves with the `Root` bone; axes are the character's | `ex ey ez` with `dunya` = 1, the input of `gogse`, the output of `R.uzan` |
| chest space | origin at the start of the `UpperChest` bone; axes turn with `gyaw gyat gegim` (at rest the same as root space) | `ex ey ez` with `dunya` = 0, which is **the default**; `sx sy sz` |

In chest space `ez` is measured from the upper chest, not from the ground: a hand at shoulder height has a small `ez`.

## Body channels (one value)

| Channel | Meaning and sign |
|---|---|
| `kok_x kok_y kok_z kok_yaw` | root: left, forward, up, turn (+ left); only with `pisir(..., kok=True)` |
| `kx ky kz` | hips from rest: left, forward, up |
| `kyaw kyat kegim` | hips: turn + left, side lean + left, forward lean + |
| `gyaw gyat gegim` | chest, same signs; in character space, not relative to the hips |
| `byaw byat begim` | head, same signs |

## Side channels (`.L` and `.R`)

`yan='L'`, `'R'` or `'LR'`. In a loop, writing only `L` also gives the right side the same motion half a cycle later, so write `L` first, then `R`.

| Channel | Meaning and sign | If never written |
|---|---|---|
| `ax ay az` | foot: out from the body, forward, up | 0 |
| `aeg` | foot pitch: + toe up (turns on the heel), - heel up (turns on the ball) | 0 |
| `ayaw` / `diz` / `parmak` | toes out / knee out (degrees) / 1: toes stay flat when the heel lifts | 0 / 0 / 1 |
| `kol` / `yan` | upper arm without IK: forward + or back - from vertical / away from the body | 0 / 12 |
| `ic` / `dirsek` | without IK: forearm bend turned inward / elbow bend, 0 is straight | 15 / 18 |
| `bilek` | wrist toward the palm + | 0 |
| `bur` | hand twist about its own axis, **relative to the forearm**; 0 is the rest pose | 0 |
| `omuz` / `omuz_z` | collarbone forward + / up + | 0 |
| `yumruk` | 0 open hand, 1 fist | 0.25 |
| `isaret orta yuzuk serce basp` | index, middle, ring, little, thumb: -1 follows `yumruk`, 0 straight, 1 closed | -1 |
| `basyan` | thumb swung sideways at its base, degrees | 0 |
| `el` | hand IK weight: 0 uses `kol yan ic dirsek`, 1 puts the wrist on `ex ey ez` | 0 |
| `ex ey ez` | **wrist** target: out from the midline, forward, up | 0 |
| `dunya` | space of `ex ey ez`: 0 chest, 1 root; in between is a blend | 0 |
| `dyon` | elbow direction: 0 down, 90 out to the side | 20 |
| `dile` | forward share of the elbow direction: - back, + forward | -0.35 |
| `yere` | hand laid flat: 1 palm down, -1 palm up | 0 |
| `dizyat` / `gevsek` / `burun` | lying leg: knee turned out / 1: foot hangs from the shin / how far that foot points down | 0 / 0 / 35 |
| `tut sarj surgu` | rifle (`silah.py`): 1 puts the hand on the weapon / magazine / charging handle | 0 |

The rifle also has the one-value channels `sx sy sz` (weapon left, forward, up in chest space), `syaw syat segim` (muzzle left, top tilts left, muzzle down +; root space) and `mx my mz megim` (magazine from its well). The full list is `PARAM` in `anim.py`.

- `dyon` and `dile` turn with the chest yaw only, in both spaces.
- The wrist never reaches further than 98.5% of the arm length.
- The `bur` comment in `PARAM` says "+ palm down". Which way the palm ends up depends on where the arm is, so check it in the strip.

## Calls

| Call | What it does |
|---|---|
| `gogse(R, p, side, h)` | converts a root space point `h` = (out, forward, up) to chest space for the pose `p = T.kare(t)`; write the body channels first |
| `el(T, side, {frame: (out, forward, up)})` | writes `ex ey ez`; it does **not** set `el` or `dunya` |
| `dunya_el(R, T, side, t, h)` | the same as `gogse(R, T.kare(t), side, h)` |
| `R.uzan(T, t, side, target, oran_=.97)` | wrist place in root space toward `target`, with the arm opened by `oran_`; use it with `dunya` 1 |
| `serit(R, act, frames, path, ...)` | frame strip, one row per direction |

`serit(R, act, kareler, ad, yonler=('yan', 'on'), px=240, gen=2.05, z=.88, izle=True, ek=(), yol=())`:

| Argument | Meaning |
|---|---|
| `kareler` / `ad` | frame numbers / full path of the `.png` |
| `yonler` | rows, top to bottom: `on` front, `yan` from its left side, `yan_sag` from its right side, `arka` back, `ust` top, `capraz` front left; or a direction vector |
| `px` | size of one square tile, pixels |
| `gen` / `z` | width of the view / height of its centre, metres |
| `izle` | camera follows `Root`; `'Hips'` follows a falling body |
| `ek` | other meshes to draw |
| `yol` | bone names whose tip path is drawn, e.g. `['Hand.R']` |

The left side is blue, the right side orange. For a right arm gesture use `yan_sag`, not `yan`.

## Arm gestures (raised hand, wave)

`scripts/ornek_selam.py` is a tested right hand wave: a 72-frame loop on the idle of `klipler.bekleme`, 3 swings of 24 frames. **It looks mechanical**: the swings are identical sines, there is little follow-through, there is no lead-in, and the loop starts with the arm already up. It was tested in Blender on the headless body, not in Unity.

1. Start from a standing clip (`KL.bekleme`) and override only the gesture arm with `yan='R'`.
2. **Keep the elbow still.** Choose the shoulder-to-elbow direction `d` = (out, forward, up) = (0.80, 0.22, -0.52). Elbow place `E` = shoulder + `d` × upper arm length. The wrist goes around `E`: `E` + forearm direction × forearm length, forearm direction (sin a, 0.30, cos a), `a` = 14° ± 22° (+ is away from the head). Write a key every 2 frames. Then set `dyon` = atan2(out, -up) of `d` (57) and `dile` = forward / length of (out, up) (0.23). In a first try with the hand moved on a straight line, the elbow wandered.
3. Write the wrist places in chest space (`gogse`, `el`, `dunya` 0, `el` 1), so the arm rides on the breathing body.
4. **Face the palm.** The palm normal is the +Z axis of `Index1.R` at rest. The script tries `bur` in steps of 5° and keeps the value that turns the normal forward; on this rig and arm pose it was 20. A guess of -60 showed the hand edge-on and still passed `denetle`.
5. Small extras: `bilek` ±6 delayed 3 frames, `yumruk` 0.06 to 0.14 delayed 4 frames, `omuz_z` 8 to 10.

`denetle` does not check where the palm faces or whether the elbow wanders. Look at the strip from the front.
