# Facial expressions: expression, blink, mouth open

`scripts/mimik.py` adds adjustable expression keys (shape keys) to a **finished and saved** human head. It works on a copy of the face, the source file does not change. It was tested and approved on an `erkek_yuz` face.

```bash
S="<skill>/scripts"; SIRA="$S/blender_sira.py"
python "$SIRA" --sure 600 --bekle 1500 -- --factory-startup --python-exit-code 1 -P "$S/mimik.py" -- kafa.blend mimik.blend
python "$SIRA" --sure 600 --bekle 1500 -- --factory-startup --python-exit-code 1 -P "$S/mimik_denetim.py" -- mimik.blend temel
python "$SIRA" --sure 600 --bekle 1500 -- --factory-startup --python-exit-code 1 -P "$S/mimik_denetim.py" -- mimik.blend ifade
python "$SIRA" --sure 600 --bekle 1500 -- --factory-startup --python-exit-code 1 -P "$S/mimik_pano.py" -- mimik.blend <folder> pano
python "$S/mimik_pano_yaz.py" <folder> pano          # without Blender: writes the captions, <folder>/pano.png
```

Write full paths. Order: `mimik.py`, then the two checks and the board can run at the same time, `mimik_pano_yaz.py` last.

## Which head

The head must be built with `erkek_yuz.py` (`kafa.md`): the eyelid there is a separate ring and the tool reads the lid margin from the mesh structure. On faces built with `yuz_kur` the lid is not a ring; it was tried on the `kadin` face, the expressions worked but a dark line curling upward remained at the outer corner of the closed eye. The other `yuz_kur` types were not tried; look at the render.

The file is searched for: the `kafa` object (paint `Renk`, no keys, zero transform), `goz`, `goz_aki`, `iris`, `kornea`. If the names differ, `kafa=<name>` and `goz=name1,name2`. If the head changes later, run the expressions **from the start**; if the head file is newer than the landmark file, the face is measured again and the old measurement becomes `_eski.json`. To keep a landmark you corrected by hand, pass it with `isaret=<file>`.

**Head with hair and beard.** Order: face, then hair, brows, beard with `sac.md`, expressions **last**. `kas_sol`, `kas_sag`, `sakal` and `biyik` are bound automatically; the output shows a `BAGLI:` line for each. Hair is not bound, it stays in place.

## Settings (`name=value`, at the end of the command)

| Setting | What it does | Default |
|---|---|---|
| `cene` | jaw angle with the mouth fully open, degrees | 18 |
| `kapak` | lid clearance from the eyeball | .017 |
| `isaret` | hand-corrected landmark file | measured from the face, `<output>_isaret.json` is written |
| `n_<isaret>=x,y,z` | giving a single landmark by hand | |
| `bagli=ad1,ad2` | objects that move together with the head (brows, beard) | those with kas, kirpik, sakal, biyik in the name |
| `ad=arkit` | key names become ARKit names (`eyeBlink_L` ...) | Turkish names |

## Keys

`_L` is the character's left (+X), `_R` right. Value 0–1.

| Region | Key |
|---|---|
| Eye | `goz_kirp` (blink), `goz_ac` (widen), `goz_kis` (squint) |
| Brow | `kas_ic_kaldir` (inner up), `kas_dis_kaldir` (outer up), `kas_cat` (frown) |
| Mouth | `gulumse` (smile), `kose_indir` (corners down), `ust_dudak_kaldir` (upper lip up), `dudak_buz` (pucker), `dudak_sik` (lip press), `cene_ac` (jaw open; single, no left or right) |
| Nose | `burun_kiris` (nose wrinkle) |

`ara_*` and `duz_*` are correctives that run on drivers by themselves; do not move them by hand. Upper and lower teeth and a tongue are also added (`dis_ust`, `dis_alt`, `dil`).

**Ready expressions** are marked by name on the timeline every 20 frames: frame 0 neutral, then Gülümseme (smile), Kızgın (angry), Şaşkın (surprised), Üzgün (sad), İğrenme (disgust), Göz kırpma (blink). Their mixes are in the `IFADE` table inside `mimik.py`.

**Your own expression, as an image.** Write the mix to a JSON file and pass it to the board as the fifth value; it renders front and 3/4 and does not change the file:

```bash
echo '{"Smirk": {"kas_dis_kaldir_L": 1, "kas_ic_kaldir_L": 0.55, "kas_cat_R": 0.25, "gulumse_L": 0.6, "gulumse_R": 0.12, "goz_kis_L": 0.12, "goz_kis_R": 0.22}}' > ifadem.json
python "$SIRA" --sure 600 --bekle 1500 -- --factory-startup --python-exit-code 1 -P "$S/mimik_pano.py" -- mimik.blend <folder> kendi pano ifadem.json
python "$S/mimik_pano_yaz.py" <folder> kendi          # name in a mode other than pano: kendi_<mod>
```

The 3/4 view shows the character's left (`_L`); put a one-sided expression on that side.

**Your own expression, in code.** The saved timeline overrides values set by hand; turn it off first:

```python
KB = bpy.data.objects["kafa"].data.shape_keys
KB.animation_data.action = None                          # do not touch the drivers: animation_data_clear() deletes the correctives too
for k in KB.key_blocks:
    if not k.name.startswith(("Basis", "ara_", "duz_")): k.value = 0
for ad, x in dict(gulumse_L=.6, gulumse_R=.5, goz_kis_L=.2, goz_kis_R=.2, kas_dis_kaldir_R=.4).items(): KB.key_blocks[ad].value = x
bpy.context.view_layer.update()
```

A two-sided mix that looks natural: the two sides are not identical (5–10% difference between right and left; large in a smirk, .6 / .12), some `goz_kis` accompanies a smile, in surprise the jaw does not open fully (.75).

## Why it works this way

- **No vertex moves in the neutral pose.** Only the mouth line is split; the original vertices stay in place and in the same order.
- **The lid slides following the sphere.** If pulled straight down, the eyeball comes out of the skin; the inner pocket of the lid comes down with the margin.
- **The mouth corner is found from the groove depth.** On a face with steep cheeks and a wide mouth the depth never drops below the threshold; the search also stops when the decrease stops or the line jumps. Otherwise the mouth tears all the way to the cheek.
- **The lower tooth row is short and drops toward the back.** If long, the teeth of the far side look like a bar in the 3/4 view.

## Symptom → fix

| What you see | Cause | Fix |
|---|---|---|
| Skin is dragged very far in a blink | Lid margin in the wrong place | check the eye points in `_isaret.json`, give them with `n_...` |
| Mouth tears toward the cheek | Mouth corner slipped onto the cheek | give the mouth corner landmark by hand |
| Eyelid lifts instead of the brow | Light-colored brow not separated from the paint | give the brow landmarks by hand |
| Brow or beard stays in place | Object not bound | `bagli=ad1,ad2` |
| A value set by hand reverts | Timeline is on | `action = None` |

## Checks

`mimik_denetim.py` measures on the mesh Blender computes: `temel` the keys one by one, `ifade` the ready expressions, `ifadem.json` your mix. Expected: 0 differing vertices in neutral, 0 eye rays visible from outside on a closed eye, 0 interpenetrating lip vertices, 0 movement at the ears and nape. The `KAPAK ... kurenin arkasinda` line (lid behind the sphere) also counts the inner pocket of the lid; 400–650 vertices and around −25 mm are normal, the `KAPALI` line decides. Then **look at the board yourself**: front and 3/4, plus around the eyes with `mimik_pano.py ... yakin`. Board modes: `pano`, `yakin`, `gri`, `yakingri`, `yan`.

## Limits

- The closed eyelid stays slightly raised. The frontmost tooth of the lower row is a bit long in the 3/4 view.
- There are small faces around the eye that intersect each other (785 in neutral, 2,379 in a blink); they leave no visible trace, but take this into account when going down to a game model.
- No gaze direction (eye rotation) and no visemes. If it goes into a game it needs retopology first.
