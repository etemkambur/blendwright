# Turnaround and 3D reference

Example: `scripts/ornek_turnaround.py`, `blender_ref.py`.

## Construction
1. Build the character in a 40-degree A-pose with a symmetric skeleton (`apoz()`), draw the same model orthographically at yaw 0, 90, 90 armless, 180.
2. Add an armless side view: the arm hides the side line of the body.
3. Alignment lines come from joints (top, brow, chin, shoulder, elbow, waist, wrist, crotch, knee, ankle, ground), do not type them by hand.
4. The A-pose is wide (about 5.2 heads). Space the views accordingly; leave room for the labels on the left.
5. Look at an asymmetric part (fur, pouch, strap): in the back view it must move to the other side of the screen.

## Separate frames
```bash
python ornek_turnaround.py sayfa.png .03 1        # sheet, 35-50 s
python ornek_turnaround.py - .035 1 kareler       # on, yan, yan_kolsuz, arka, uc_ceyrek + kaba_govde.obj, 50-60 s
python ornek_turnaround.py - .035 1 kareler stilize   # with stylized proportion; note the "tepe birimi" it prints
```
`on` = front, `yan` = side, `yan_kolsuz` = armless side, `arka` = back, `uc_ceyrek` = three quarter, `kaba_govde` = rough body. 2560 px square, transparent background, 290 px/head, ground 100 px from the bottom. All at the same scale.

## Blender
```bash
python "<skill>/scripts/blender_sira.py" -- --factory-startup --python-exit-code 1 -P "<skill>/scripts/blender_ref.py" -- "<kareler>" "<cikti.blend>" 1.80
```
For stylized frames add the top unit at the end: `... "<cikti.blend>" 1.20 6.55`.
It puts the ground at z=0 and fits the height to the meters you give; the `REF_on`, `REF_yan`, `REF_arka` empties and the `KABA_GOVDE` collection are written into a separate .blend. Never touch a Blender window the user has open; the user opens the file. If the queue says "yer ya da bellek açılmadı" (no free slot or memory), add `--bekle 1500`. Use only in orthographic view.
`PX, PAY, N` must be the same in both files.

## Tests (do all of them)
| Test | Criterion | In testing |
|---|---|---|
| Rows: first and last filled row the same in every view | difference 0-2 px | 0 |
| Mirror: front against the mirrored back silhouette | IoU ≥ .98 | .985 |
| Model: rough body in Blender against the frame | IoU ≥ .97 | front .982, side .984, back .982; stylized .984, .986, .983 |

The difference in the model test is largely line width: the frame also contains the line. On thin places like fingers it spills out by a few pixels.

## Limits
- The rough body is a modeling guide, not a game mesh: 41 triangulated, interpenetrating parts.
- Light and shadow are baked into the frame. Do not use it as a texture source.
- The width table in the notes (one width per height) was not used; the model did the same job more accurately.
