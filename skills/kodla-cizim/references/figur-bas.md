# Figure and head

Example: `scripts/ornek_figur.py`, `ornek_bas.py`, `ornek_stilize.py`, `karakter.py`.

## Proportion (adult male, 1 unit = 1 head)
- Height 7.5 heads. The knee is at 71-73% of the height (from the top). "Half of the leg" would give 75%; 71-73% was used in testing and looked natural.
- `Iskelet` takes bone length from `olcu` (measures) and keeps it fixed in the pose; changing the pose does not break proportion.

## Stylized proportion
```python
i=Iskelet(olcu=dict(Iskelet.STILIZE, bacakb=.55))        # ready preset of 3.7 heads; override what you want
P,D=karakter(i, vox, yuz=dict(goz=1.34,burun=1.45,cene=1.12)); print(i.boyu())
```
- `bas`, `el`, `ayak` (head, hand, foot): size. `parmak`: finger thickness. `govdeb`, `kolb`, `bacakb`: bone length. `omuz`, `kol`, `bacak`...: width and thickness.
- Head 1.75×, hand 1.36, finger 1.28, leg 0.60 were tried. Enlarging only the hand is not enough; thicken the fingers too, otherwise the hand looks like a rake.
- Scale heights given relative to the ground: ankle `.36*i.o['ayak']`. Do not type bone length by hand, use `i.Lu, i.Lf, i.Lt, i.Ls`.
- Thicken the brows (`kalin(kas=...)`); at small size the expression reads from the brows.

## Hand
- Frame `(parmak yönü, on)` (finger direction, `on`); `on` is the side the thumb faces. To read from the front turn the back of the hand about 50 degrees toward the eye (`apoz()`).
- `kivrim` (curl) 0 open, .13 natural, .3 resting on the waist, .85 handle grip. Above .6 the thumb wraps over the handle.
- Separation, knuckle and nail lines are in the part's `.detay`; `hatlar` draws them itself.

## Pose
```python
i=Iskelet(leg=(yaw,pitch,roll), gogus=(...), bas=(...), kay=(.14,0,0))
i.ayak_koy(1,(x,.40,z),dizin_yonu,ayak_yonu); i.taban()
i.el_koy(1, i.P((.98,.34,.05)), dirsek_yonu, (parmak_yonu, on))
```
- s=+1 is the character's left, the right of the screen seen from the front.
- roll > 0 lifts the x > 0 side. Give shoulders and hips opposite signs (3 and 7 degrees were enough).
- The hips slide over the weight-bearing leg (`kay`).
- If the hand will hold something the order is: object first, then grip point, then wrist. `poz()` in `ornek_konsept.py` is a ready solution.

## Body
- The swellings on the two sides must not be at the same height: outer calf higher than the inner, outer thigh higher than the inner. This and the fusion amount removed most of the puppet feel.
- Clothing: inflate the same body by `kat` (offset), shorten with `kes`, add trim and belt with `kusak`.
- Folds: 2-4 at elbow, knee and wrist. Do not sprinkle them elsewhere.

## New outfit, new measures
Example: `ornek_demirci.py` (apron, rolled sleeve, strap, big beard).
- Measures come with `Iskelet(olcu=dict(...))`. Start from `Iskelet.STILIZE`, change three things: `bas`, `el`, `bacakb`. For stocky, `gog`, `bel`, `kol` 1.3-1.4.
- First look at the silhouette without clothes, then dress it; clothing does not hide wrong proportion.
- Shell garment (apron, cloak): wall at least .12 or 2.5 voxels. At 1.4 voxels the surface was full of holes.
- A part sitting on top (button, pocket, strap): find its position from the surface with `yuzey(o, d)`. On a hollow shell `disaridan=True`.
- Give details on the arm the `"kol"` tag; the armless side view drops them.

## Head (Loomis)
- Upward from the chin: mouth .19, bottom of nose .29, eye .50, brow .57, hairline at the start of the upper third.
- Sphere + cut at the sides + jaw. When the construction and the finished state are drawn one above the other, errors show at once.
- Eye spacing is defined as an angle on the sphere (`kapak()`): the outer corner wraps 80 degrees to the side. The triangular eye seen from the side comes from this; an almond drawn from the front disappeared in side view.
- In side view the iris turns up to 15 degrees toward the eye of the viewer (`goz_boya`): a deliberate artist's trick, otherwise the iris vanishes at small size. In a 3D model do not place the pupil this way.
- Eye: upper lid thick, lower lid thin, top of the pupil under the lid.
- Brow, eye, nose lines are set onto the surface with `vur`; they turn on their own at 3/4.
- Beard and hair are separate `Hacim`; few strand lines with thin ends.

## Traps: hip and collar
- `govde` plus two separate `bacak` leave a large gap at the hips when no coat or apron covers it. Use `pantolon()`: pelvis and both legs in one `Hacim`. Cut it for boots with `kes`.
- Do not make a collar with `kusak` at neck height: the slice also crosses the shoulders and leaves a flat shelf. Build the collar from its own `kon`, cut top and bottom.

```python
P.append(pantolon(i,vox,kat=.08).ag(ad='pantolon',mat='kaba'))   # beden.py
yk=Hacim(i.boy-1.2,i.boy+1.0,vox); yk.kon(i.C((0,.80,-.02)),i.C((0,1.10,-.04)),.37,.30,.02)
yk.kes(i.C((0,1.08,0)),i.Rc[1]); yk.kes(i.C((0,.86,0)),-i.Rc[1]); P.append(yk.ag(ad='yaka',mat='kazak'))
```

## Old age
Tried once, front view; it read mostly from the white hair and beard.
- Posture: negative pitch in `gogus` leans the chest forward (`gogus=(0,-9,-3)`), a slight roll, knees not locked. From the front the stoop hardly shows; check the side view.
- White hair, brows and beard: a light `sac` recipe (`sac('#dcd8ce',.2)`); thick brows as their own small `Hacim`.
- Wrinkles: a few short curves with `vur` on forehead, eye corners and beside the nose, thin (level about .34). `bas` has no age setting.

## Sketch look
`agirlik` → `cizgiler(..., kalem=.18)` on a paper-colored canvas, the colors mixed slightly into the paper (`C*.86+rk('#e6ddca')*.14`). This gives a tinted clean drawing, not a loose hand sketch.

## Did not hold or missing
- At 3/4 the far cheek sticks out a little and the mouth under the mustache stays slightly frowning.
- From the side the forehead and chin are a bit back; one profile type. At `burun=1.45` two short lines appear at the nose root.
- A hair strand path can zigzag when projected onto the surface; `telle` filters out the bad ones, so some spots stay empty.
- `KADIN` (female) measures and `kadin=True` were written, never drawn and looked at.
