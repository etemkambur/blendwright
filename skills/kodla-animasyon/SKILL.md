---
name: kodla-animasyon
description: Use when making or fixing game animation by Python code on a rigged character in Blender - idle, walk or run cycle, jump, punch, attack, hit reaction, dodge, death, rifle aim/fire/reload, crouch, root motion, NLA, multiple clips, animated FBX, swaying hair or straps - or the user says "make it walk", "make it run", "animate this", "bring it to life", "export the clips to Unity". Also for foot sliding, locked knees, loop hitches, robotic motion, a weak-looking punch, an action assigned but nothing moving, clips missing or one frame long in FBX. Turkish - "yürüt", "koştur", "animasyon yap", "canlandır", "Unity'ye klipleri çıkar". For skeleton and weights use kodla-rig.
---

# Animation by code

> **Language:** reply in the language the user writes in. If that is Turkish, read [SKILL.tr.md](SKILL.tr.md) and `references/tr/` instead (same content) and stop here.

From a rigged character to clips that go into the game: number table → pose → check → frame strip → fix → one FBX. Rule: **a clean check does not mean natural. Open the strip, look, fix, shoot again; at least 3 rounds on an important clip.**

## Getting started

Never touch a Blender window or a Unity editor the user has open; work in the background, on a copy.

```bash
python <skill>/scripts/blender_sira.py --sure 400 --bekle 3400 -- --factory-startup --python-exit-code 1 -P scripts/ornek_klipler.py -- govde_rig.blend "C:/.../cikti"
```

On Windows use `py -3` if `python` is missing. `blender_sira.py` looks for Blender in the `BLENDER_EXE` variable first, then PATH, then the usual folders. If you are not running the command from the `<skill>` folder, give the full path of the script. The Blender queue can be long: run the command **in the background**, you are notified when it ends. If `--bekle` (longest wait for a slot) is too short, the job drops before it gets in.

- **Input:** a rig like the output of `kodla-rig/scripts/ornek_govde.py`: metres, faces -Y, its left is +X, Unity bone names, `AyakTut`/`ElTut` IK controls. If there are no controls, first run kodla-rig's `kontrol` step. For your own skeleton see "Other rigs".
- `scripts/klipler.py`: the tested tables. **Start a new clip by copying the closest one.**
- `scripts/anim.py`: the library. Channels, signs, spaces and `serit` arguments: `references/kanallar.md`.
- `scripts/silah.py`: two-handed rifle: weapon bone, grip, four clips, grip check. Its example is `scripts/ornek_silah.py`.
- `scripts/ornek_yeni.py`: **copy this for a new clip** (one clip, check, strip, FBX with every LOD, `.blend`; ~20 s). It also works from another folder.
- `scripts/ornek_selam.py`: a looping hello wave; start here for arm gestures, recipe in `references/kanallar.md`. It looks mechanical; not tried in Unity.
- `scripts/ornek_klipler.py`: all 17 clips, seam check, one FBX. The clip names inside depend on each other; do not copy it as a template.
- `scripts/top.py`: the smallest example of timing (a bouncing ball).

```python
R = Karakter(arm, o)                       # Root kemiği yoksa ekler, ayak derisini ölçer
T = Tablo(30, dongu=True); T.hiz = 1.3; T.basan['L'] = [(0, 17)]
T.koy('kz', {0: -.037, 3.5: -.047, 8.5: -.018}, 1)      # 1: ikinci yarı aynı; -1: ters işaretli
T.koy('ay', {0: (.255, LIN), 17: -.48, 28: .28})        # yalnız sol; sağ yarım döngü sonra
act = R.pisir('Walk_Loop', T); denetle(R, act, T); serit(R, act, range(0, 30, 4), 'C:/.../serit.png')
```

(`Karakter` adds the `Root` bone if missing and measures the foot skin; in `koy`, `1` means the second half is the same, `-1` sign-flipped; only the left side is written, the right follows half a cycle later.)

## Order

| Stage | What to do | Pass criterion |
|---|---|---|
| 1 Events | Write the frames: contact, lowest point, push-off, hit. 30 fps | The frame of every event is known |
| 2 Feet and hips | `basan`, `ay az aeg`, `kz kx` | Aim for sliding < 1 mm/frame, leg < 99%, sinking < 5 mm (`denetle` only stops at 3 and 12 mm) |
| 3 Body | `kyaw kyat kegim`, `gyaw` in the opposite direction | The silhouette reads in the strip |
| 4 Arms and head | `kol dirsek yan` or the hand target `ex ey ez` | The hand does not go into the body |
| 5 Timing | `gec=`, overshoot frame, asymmetry, `SERT` | Not everything stops on the same frame |
| 6 Looking | `serit` from the side, front; if in doubt from the top, diagonally | Passed the list, at least 3 rounds |
| 7 Secondary | `yayla` (hair, straps, tail) | Difference between laps < 0.5° |
| 8 Export | `fbx_klipler`, `fbx_denetle` | Clip count and length complete, difference < 0.5 mm |

Do not move on to the arms before the feet and hips are done; when the hips change, everything changes.

## Timing (30 fps, tested on a 1.7 m body)

| Clip | Frames | Events |
|---|---|---|
| Idle | 120 | breath peak 60; arm 6-9, wrist 12-15 frames late |
| Walk 1.3 m/s | 30 | heel 0 · **lowest 3-4** · passing and highest 8-9 · toe-off 17 |
| Run 3.6 m/s | 20 | contact 0 · **lowest 2-3** · toe-off 5 · highest 8 · opposite contact 10 |
| Jump 0.40 m | 54 | crouch bottom 9 · take-off 14 · landing 31 (other foot 32) · bottom 36 · rest 54 |
| Punch | 40 | anticipation 9, micro 10 · hips 13 · **hit 14** · hold 20 · guard 38 |
| Crouch walk 0.9 m/s | 32 | heel 0 · lowest 4 · highest 10.5 · toe-off 20 |
| Hit to the chest | 38 | contact 0 · chest farthest back 4-5.5 · hips 6 · back step 4→10 · bottom 13.5 · return step 21→28 · guard 35 |
| Dodge left 1.2 m | 36 | load 3 · left lifts 4 · right pushes, leaves 8 · left plants 12 · right plants 16 · bottom 18 · guard 33 |
| Dodge right 1.2 m | 36 | frames of the left dodge, foot order reversed |
| Dodge back 1.1 m | 36 | front foot pushes, leaves 7 · rear foot plants 12 · front foot plants 16 · bottom 18 |
| Death on the back | 66 | blow 0 · back step 3→9 · knee gives way 12 · hips on the ground 21 · **back on the ground 27** · hands 31 · still 45 |
| Death face down | 74 | blow 0 · **knees on the ground 16** · hangs until 26 · hand 36 · **chest on the ground 38** · still 50 |
| Rifle aim | 90 | one breath, muzzle on target |
| Single shot | 14 | **peak 1** · shoulder 2 · chest 3 · head 4 · overshoot 6 · settle 11 |
| Reload | 66 | tilt 6 · hand on magazine 13 · pull out 17 · belt 28 · align 41 · **45 seats in one frame** · charging handle 52 · aim 63 |

Ratio: hit 1-4 frames, hold 5-8, recovery 15-20.

## Poses

| | Walk | Run | Idle | Jump bottom | Punch hit |
|---|---|---|---|---|---|
| Hips up and down | 3 cm | 6.5 cm | 1.3 cm | -33 cm | -12 cm |
| Hips / chest rotation | 8° / 7° opposite | 9° / 14° opposite | 4° / 4° | 0 | 18° / 46° |
| Torso forward | 3-6° | 11-15° | 0-5° | 44° | 18° |
| Knee | 17-68° | 18-126° | 19-32° | 106° | 51-68° |
| Arm forward / back | 18° / 22° | 38° / 48° | — | 58° back | 97% extended |

| | Crouch walk | Hit to the chest | Dodge left |
|---|---|---|---|
| Hip height (relative to rest) | -24.5 / -28 cm | -9.5 → -19 | -9.5 → -20.5 · flight -12.5 · bottom -27.5 |
| Hips / chest rotation | 9° / 8° opposite | -35 → -49° / -38 → -74° | -35 → -22° / -38 → -24° |
| Chest lean | 26-29° forward | 25° back, then 19° forward | 27° left + 24° forward, 31° forward at the bottom |
| Other | step `ay` +0.27 → -0.33 · knees 7°, toes 9° out | hips 22.5 cm back · right foot -0.26 → -0.52 | root: 0.40 at 8 · 0.84 at 12 · 1.17 at 20 · 1.20 m at 25 |

## Rules

- **The planted foot goes back at constant speed** (`LIN`); the speed is `T.hiz / 30`. The sideways position of the foot is also constant through the stance.
- **When the heel lifts the foot rotates at the ball of the toes.** If the ankle is held still, the toe slides. `aeg` does this.
- **The lowest point is not the contact, it is a few frames later.** The arms also reach their end after the contact.
- **A striking thing does not slow down:** `SERT`. Soft in anticipation and recovery.
- **Never make the knee perfectly straight.** If `pisir` says "DIZ KILITLENIR" (knee locks), lower the hips or lift the heel earlier; smoothing the curve does not solve it.
- **An overshoot frame where the direction changes:** 1-3 frames later the same pose a bit deeper.
- **Chain order:** foot → hips → chest → shoulder → hand. In a hit the hips arrive 1 frame before the hand.
- **Left and right must not be twins:** second foot 1 frame late, one arm 8% smaller, weight on one leg.
- **Root motion only on the `Root` bone** (`kok_x` left, `kok_y` forward, `pisir(..., kok=True)`). Walk and run in place; lunge and dodge with root motion. `T.hiz` and `kok_y` are not given together. While the root goes sideways, `dunya_ayak` keeps the planted foot in place.
- **Fight clips start and end in the `klipler.guard` stance**; so they chain together (difference under 1 mm, the example checks it).
- **Give leaning while the body is turned with `yatir`; if it exceeds 30°, `devir`** (`yatir` is off by 7° at 60°, 20° at 90°). `gegim`/`gyat` are in the turned body's own axes; with the chest turned 70°, `gegim` leans it sideways, not back.
- **`SERT` is for arrivals.** A body taking a hit is fastest on the first frame: give the first key an outgoing slope, `{0: (-38, (0, -13)), 4: -72}`.
- **When the chest turns a lot the arm goes inside.** Elbow direction `dyon` 58-72, hand 17-27 cm out.
- **If the two sides are written separately in a loop, first `yan='L'`, then `yan='R'`.** Writing `L` alone also fills the right; if the order is reversed `koy` stops.
- **Do not lower the hips by hand on a falling body:** first the body and foot channels, then `yere_koy(R, T, ilk, yat)`, **hands last** (`dunya_el`). Hands written first slide with the body and go into the ground.
- **A hand touching the ground is written on every frame:** while the body is still coming down, the hand goes into the ground between two keys. `{t: dunya_el(...) for t in range(36, 47)}`.
- **The palm direction of a lying hand depends on the arm:** if the forearm points to the feet and the body lies on its back, palm down (`yere` 1), if face down, up (-1); if the forearm points to the head, the reverse. Choosing wrong twists the wrist 170°, `denetle` says so. Wrist height: palm down 5-6 cm and fingers open (`yumruk` under 0.1), palm up 3-4 cm.
- **On a leg of a side-lying body `gevsek` 1:** otherwise the sole of the raised foot stays parallel to the ground. Lying fully on the side, if `kyaw` is close to 0 the knee direction flips; turn the hips to -20° or beyond.
- **On a lying leg lay the knee over to the side** (`dizyat`) and open the leg almost fully; a bent knee holds the hips in the air.
- **The weapon leads, the hands follow** (`tut` = 1): move the weapon, not the hands. When the weapon changes, measure the `Silah(...)` numbers from the model; the clip tables stay the same.
- **Weapon clips start and end on the first frame of the aim**; `ornek_silah.py` checks it.
- **Fix in the table.** The clip has a key on every frame; a frame fixed by hand is erased at the next bake.

## Looking checklist

- **From the side:** is the front knee almost straight at contact; is the lowest point after contact; are both feet in the air when running; is the hand path a smooth arc (`yol=['Hand.R']`).
- **From the front:** do the hips shift over the planted foot; is the swinging side a bit lower; do the hands cross the midline; are the two sides twins.
- **From the top (`ust`):** do the shoulder and hip lines form an X. Look at it in hits and dodges too; if the striking arm is the right one, `yan_sag`.
- **Loop:** watch 3 laps in a row; is there a hitch at the seam.
- **From the game camera:** does the motion read at that distance. The strip does not show small jitter, watch the video.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| No motion at all | the action's slot is empty | `ata(arm, act)` |
| Foot slides | `ay` eased, or `hiz` does not match | `LIN`; toe-off = start - hiz/30 × frames |
| Foot sinks into the ground | the skin drops when the heel lifts (18 mm on this body) | `Karakter` measures and compensates; if the mesh changed, build it again |
| Knee pops, jitters | leg 100% extended | lower the hips, shorten the step, lift the heel early |
| Like a duck | hips do not go up and down | `kz` |
| Like a robot | no counter-rotation or delay | `gyaw` opposite, `gec` 1-3 |
| Weak punch | slows down on the last frame | `SERT`, longest travel on the last frame |
| A still pose in the video instead of the clip | the last pose held on the other NLA track | lay all strips on one track |
| Elbow turns in one frame | hand too close to the shoulder, or the whole opening in one frame | keep the hand more than 20 cm away, on the previous frame `uzan(..., .76)` |
| Hand or arm goes into the ribs in guard | elbow glued to the body, hand too close | `yumruk(dirsek=, disa=, ileri=)`; `R.dal` gives which frame and where |
| Weak hit reaction | the body starts slowly, the hands do not go with the body | outgoing slope on the first frame; hand in chest space (`gogse`, `el`) |
| Arms stretched forward in a hit | the hand stayed put while the chest went back | pull the hands back 20-26 cm on frames 4-10 |
| `BAK: kare … hizi birden degisiyor` | sudden speed on a frame with no event | look at that frame in the strip; if it is a hit, write it into `T.olay` |
| Weightless landing | no overshoot frame | a bit deeper 2 frames after the bottom |
| Face-down body in the air, resting on knees and hands | feet close to the hips, knees bent | move the foot back, `dizyat` 25-35 |
| Hand stands up while lying, elbow turns in one frame | elbow direction is set for standing | `yere` ±1 and `dile` ±1.2-1.6 |
| `bilek … derece burulmus` | the palm of a lying hand faces the wrong way | flip the sign of `yere`, or move the elbow to the other side with `dile` |
| Finger goes through the weapon | the grip is not fitted to this weapon | `silah.py` `tutus_uydur`; by hand: `isaret` `orta` `yuzuk` `serce` `basp` (0-1, -1 = same as `yumruk`), `basyan` ±45 |
| Wrist bent more than 75° (on a weapon) | elbow too far out, grip too slanted, stock too short | `dyon` 20-55, `kabza_egim` 10-15, stock 30 cm from the grip |
| Jump like a moonwalk | air time does not match the height | `ziplama(yuk=)` computes the time |
| Hair like a whip | spring too loose | `hz` 5-6, `sonum` 0.75 |
| None inside `view_layer.objects` | object deleted, layer not refreshed | `bpy.context.view_layer.update()` |

## Other rigs

- If the height differs, the table scales by leg length (`R.s`); **not tried** at another height, look again if arm and torso proportions differ.
- If bone names differ, map the names in `Karakter.kur`; on a rig with different bone orientation first give a single channel and see the direction in the strip.
- Quadrupeds are outside this skill. Auto-Rig Pro: `references/A7-auto-rig-pro.md` (not tried).

## Delivery

`.blend` (every clip a separate action), one FBX, `.json` (loop, speed, events), the strip of every clip, a short video (loops 3 laps). FBX carries no loop flag; in Unity it is set up from the `.json` (`scripts/unity/KlipAyar.cs`; put it in an Editor folder inside Assets, copy the `.json` before the FBX).

`Govde.fbx` written by `kodla-rig/scripts/ornek_govde.py` holds only the rig test clips (`Deneme`, `Kacin_L`); it is not the animation you deliver.

## Limits

- **Tested:** on a headless human body idle, walk, run, jump, straight punch, crouch walk, hit to the chest, dodges in three directions, death on the back and face down, aim, fire, reload and aimed walk with a rifle made of boxes; spring chain; reading back the FBX with 17 and 4 clips into Blender (frame counts exact, largest difference 0.011 mm). Unity 6000.6 URP, Generic rig: 17 clips and the 4 rifle clips, loops, event frames, forward and sideways root motion (dodge exactly 1.200 m); at most 0.12 mm from Blender.
- **Tested in Humanoid:** all 21 clips play; weapon and magazine 0.02 mm, hands at most 3 mm, fingertips at most 24 mm away (`references/A6-klip-fbx.md`). `KlipAyar.cs` is required for extra bones like the weapon, otherwise the magazine does not come to the hand. Retargeting to another skeleton was not tried.
- **Not tried:** a real weapon model, pistol (an agent that had not seen the job made one, not tried in Unity), transition to ragdoll, mocap and retargeting, turning and strafing, hits from other directions, head motion (the body has no head), Auto-Rig Pro. On the face only the code was tested, not a real face.
- Motion that comes from code is clean but a bit regular. For the final touch on a hero clip you need the user's eye or mocap.

Topics: `references/` A1 basics · A2 loops · A3 action · A4 secondary · A5 face · A6 clips and FBX · A7 Auto-Rig Pro · `kanallar.md` channels and arm gestures.

## Script messages

| Turkish output | Meaning |
|---|---|
| `SORUN YOK` / `SORUN:` | no problems / problem: |
| `TOPLAM` | total (final verdict of an example script) |
| `DENETIM` | check report of a clip |
| `BAK: kare N ... hizi birden degisiyor` | look: a bone's speed changes suddenly on frame N, where there is no event |
| `DIZ KILITLENIR` | the knee locks: lower the hips, shorten the step or lift the heel earlier |
| `ayak kayiyor` | foot is sliding |
| `yere N mm batiyor` | sinks N mm into the ground |
| `... ters bukuluyor` / `dumduz kilitli` / `fazla kapaniyor` | knee or elbow bends backwards / locked straight / closes too far |
| `bilek N derece bukuk` / `burulmus` | wrist bent / twisted N degrees |
| `ani hiz sicramasi` / `tek karelik titreme` | sudden speed jump / one-frame jitter |
| `dongu kapanmiyor` | the loop does not close |
| `el govdeye N mm giriyor` | the hand goes N mm into the body |
| `agirlik merkezi ayaklarin N mm disinda` | the center of mass is N mm outside the feet |
| `GERI OKUMA` | FBX read-back check |
| `sirada N sn beklendi` | waited N seconds in the Blender queue (not an error) |
| `ayak derisi yere batma (mm)` | how far the foot skin sinks at each foot pitch; `Karakter` compensates it |
| `... N kare, bacak en cok %X uzuyor (kare K)` | clip of N frames; the leg is at most X% extended, on frame K |
| `TUTUS` / `SILAH` | grip fitting / weapon check |
