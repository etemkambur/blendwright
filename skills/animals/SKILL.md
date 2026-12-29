---
name: animals
description: Use when making a stylized animal or creature for a game in Blender with code (fox, wolf, dog, cat, bird, quadruped), modeling fur, feathers, mane, tail or paws, when a quadruped needs a walk or run cycle (walk cycle, gait, foot sliding), an animal needs facial bones (mouth open, blink, tongue) or a bird needs flapping, walking, takeoff or landing, or when the user says "make an animal", "make a fox", "make a bird", "make the bird fly", "make it open its mouth", "the fur looks bad", "the feet are sliding". Turkish: "hayvan yap", "tilki yap", "kuş yap", "kuşu uçur", "ağzı açılsın", "kürkü kötü", "ayağı kayıyor", "yürüyüş döngüsü".
---

# Stylized animals with code

> **Language:** reply in the language the user writes in. If that is Turkish, read [SKILL.tr.md](SKILL.tr.md) and `references/tr/` instead (same content) and stop here.

From a proportion table to an animal walking in Unity: form → sculpt and fur → game mesh → bake → skeleton → walk → FBX. Rule: **black silhouette first, surface second. Fur cannot save an animal with a bad silhouette.**

Status: a fox, a tabby cat (with facial bones) and a chubby bird were tested end to end.

## Getting started

Never touch a Blender window or Unity editor the user has open; work on a copy in the background. Run through the shared queue and **in the background** (on Windows the queue can make you wait 1-20 min); batch your tries into a single launch. First copy the **whole** `scripts/` folder into your work folder:

```bash
export HAYVAN_CIKTI="C:/.../cikti"; export HAYVAN_TUR=kedi      # tilki (fox) | kedi (cat) | your own species file
python "<skills>/animals/scripts/blender_sira.py" --agir --sure 900 --bekle 3400 -- --factory-startup --python-exit-code 1 \
  -P scripts/ornek/hepsi.py -- form:.006,.009,f1 ayrinti:t1 ag olc pisir:2048,1 rig:poz yuru:1,kos yuz:1 fbx video:Yuru,5
```

`<skills>` is the folder that holds these skills. On Windows use `py -3` if `python` is missing. `blender_sira.py` looks for Blender in the `BLENDER_EXE` variable first, then on PATH, then in the usual folders; on Windows it queues the job (at most 3 at once, heavy 1), on macOS and Linux it runs directly. Run `blender_sira.py` from the skill folder: the copied scripts find the other kodla skills through the `BLENDWRIGHT_SKILLS` variable it sets (if you launch some other way, set that variable yourself).

- **New quadruped:** write only two files: `ornek/<tür>.py` and `ornek/boya_<tür>.py` (`tür` = species; `boya` = paint). For a long-faced species copy `tilki.py`, for a short-faced one copy `kedi.py`. The `is_*.py` stages are shared; do not touch them.
- Stages run separately; rerun only the one you changed and those after it. While searching for the form, `form:.012,0,f1` is fast (saves nothing, gives a silhouette sheet).
- In the species file, in order: head pivot, scale `S`, eye, ear, tail, `kur()` (form), `HAT` and ring indices, joints `J`, `AG`, `KEMIK`, mouth, fur, head weight, tail sway.
- **Face (quadruped):** the `yuz` stage adds a mouth slit, tongue, jaw and eyelid bones to the finished, rigged mesh; walk and run stay the same. If you do not want it, leave the stage out. Read `references/H5-yuz.md` first.
- **Bird:** separate stages, separate files. Read `references/H4-kus.md` first.
  `HAYVAN_TUR=kus`, `hepsi.py -- kusag:.005,1 kuspisir:1024,1 kusrig:1 kushareket:1 kusvideo` (about 2 min if it does not wait in the queue).
- Library: `form.py` (masses), `kurk.py` (flat-lying fur), `oyun.py` (game mesh, tufts, color bake), `yuruyus.py` (steps), `bak.py` (preview images), `yuz.py` (mouth, tongue, lids), `kabuk.py` (separate closed parts such as wing, feather, beak).
- Required skills: blendwright:sculpt, blendwright:retopology, blendwright:rig. The mesh, bake and weight rules live there; only what is specific to animals is here.
- Notes: `references/H1-oran-kutle.md` (proportion table, style multiplier), `references/H2-kurk-tuy.md`, `references/H3-rig-hareket.md` (footfall timing), `references/H4-kus.md`, `references/H5-yuz.md`.

## Order

| Stage | What to do | Pass criterion |
|---|---|---|
| 1 Proportion | Write down the joint heights from the H1 table, choose the style multiplier | There is one main and one secondary exaggeration |
| 2 Form | `Alan` + `yumru`, `et`, `kulak`, `pati`, `goz_yeri` → `ag` | The species is recognizable in the side **silhouette**; 1 piece, 0 open edges |
| 3 Face | Eyes, lids, mouth, nose | Looked at close up from front and ¾ |
| 4 Fur | Separate `tutam` (tufts) on the silhouette, `dok` + `tutam_bas` on the surface | Flow runs from nose to tail; face, legs, belly left empty |
| 5 Game mesh | `Kafes` on the tuft-free "plain" form; a tuft with a free tip is welded into the body (`tutam_kaynak`, `kaynat`), a flat-lying tuft is embossed | `denetle`: 100% quads, 0 open edges; looked at the wireframe image of `hepsi.py -- kaynak` |
| 6 Bake, color | `pisir.hepsi`, `renk_pisir` | Color and close-up face images opened |
| 7 Rig | `iskelet`, `agirla`, weight of the tuft root | `sina` is clean, pose sheet opened |
| 8 Walk | `Bacaklar`, `yaz_dongu`, `kayma` | Sliding < 1 mm/frame, reach < 1, seam 0, **video watched** |
| 9 Export | `fbx`, `unity_kontrol` | Read-back difference < 0.1 mm |

## Proportion and mass

- Every measure is in units of **H = withers height = 1**. Head faces −Y, ground z = 0. Convert to game scale last (fox 0.5 m).
- Take joint heights from the table, do not invent them: elbow ~0.50, knee ~0.46-0.50, hock ~0.30, wrist ~0.23.
- **The hind leg draws a Z:** knee forward, hock back. A straight hind leg turns the animal into a table.
- The chest is deeper than the waist. The front leg root is not under the chest but at its side (scapula).
- Head: cheekbone as a separate mass, muzzle thick at the root (~0.11 H). If it starts thin it looks like a pipe.
- Exaggeration: one main (on the fox the tail, ~1.15 H), one secondary (ears). The rest stays plain.
- Eye tilt 8°. At 14° it looks angry.
- Do not enlarge the head piece by piece; scale it as a whole with one pivot and one multiplier (`KS`, `KP`, `KK`).
- Softness (`k`) per part: muscle ~0.06-0.08, fine work 0.01-0.02. A single value turns everything into soap.

## Easy mistakes in the species file

- **`HAT` (body rings):** the center of every ring must be **inside** the form; if it is outside, it prints `isin bosa gitti` and the nose folds. Density: dense on the face, sparse on the body. Keep at least one ring in front of the eye.
- **`GO, KU, BO, ON, AR`:** indices of the rings where the eye, ear, neck, front leg and hind leg sit. If one is off by one, the leg root folds and **no warning appears**; check the `DENE ... kotu yuz` count and the wireframe image.
- **`AG=None`:** 8 settings that shift the leg rings are tried and the one with the fewest folds is chosen. Write the setting from the `SECILDI` line in as `AG`.
- **Short face:** the eye ring presses against the center line and the area between nose and eye folds. `GOZ['dis']` and `AG['dis']` 1.2; `AG['duz']=200`, `AG['pay']=.3`. On a long face 1.36 / 0 / None.
- **Thin tail:** not `firca_kuyruk` but `et(KUY, KUR, n=60)`. On an upright tail Z rotation is invisible; pass `y` in `kuyruk_yuru`.
- **Vertical pupil:** `GOZ_ON=dict(..., dikey=True)` in the form, `boya_kedi.goz_rengi` in the texture.

## Fur

- Three ways: **separate closed tufts** on the silhouette, **stamp + normal bake** on the surface, **`firca_kuyruk`** for a thick tail. Hair cards and shell fur were not tried.
- Few and big: 35-40 stamps on the body and about 14 separate tufts were enough. Length/width ~2.5, angle variation ≤ 0.35.
- A tuft lies downward along the limb. If it points outward it becomes a spike.
- If the fur looks dented inward, **check face orientation first** (`disa_cevir`), then proportions.

## Game mesh

- Build the body on the tuft-free form; a mesh built on the tufted form folds. Then **weld the tuft into that same surface**: a tuft pushed in as a separate shell leaves a seam and a thin line of another color at its base.
- Choose the tuft type with `T(..., kip=)`. **By measurement, not by location:** the `olc` stage prints `disarida kalan pay` (share left outside) for every tuft.
  - share ≥ 0.38 → `kaynat` (weld): the tip is free. A hole is opened in the body and the tuft comes out of the hole.
  - share ≤ 0.30 → `kabart` (emboss): lies flat on the body. No hole; the body is pushed outward. If you weld this one, a face flips, a black hole appears in LOD1, and `acik kenar 0` (open edges) does **not catch** it.
  - In between: lengthen or shorten the tuft. The limit comes from the 14 tufts of the fox and the cat; the middle chest was `kaynat` on the fox (0.38) and `kabart` on the cat (0.05).
- In LOD1 the tuft stays a separate shell; its root is pulled 0.012 H inward with `kok_iceri`.
- The leg root rings **tilt gradually** toward the body (`tan` 50° → 5°). A horizontal ring folds at the groin.
- Paint a tuft in a single color; if the color border runs through the middle of a tuft it shows a fringe.
- Jag the leg sock border around the circumference of the leg; random noise leaves speckles.

## Rig

- At the bottom is `Root` (added by blendwright:rig `iskelet`): it stays on the ground and does not move during the walk. In your own keyframe code also write the `Hips` position (`if not b.bone.use_connect`); otherwise the body does not bob and the feet sink 15 mm into the ground.
- Spine Hips-Spine-Chest-Neck-Head; front leg 5 bones **including the scapula**, hind 4, tail 5, ear 2, eye 1.
- Compute weights on a copy of the body without tufts and with holes closed; give the tuft the average of its root: the tuft does not bend, it sways. A tuft on the center line gets equal shares from right and left.
- Head and cheek belong entirely to Head (`kafa_agirlik`). The neck transition is at the nape. Ear weight stops at the ear root, otherwise the face is dragged when the ear moves.
- Run `iskelet_denetle` on the tuft-free copy; with open shells present it raises false alarms.

## Walk

- Order: body pose → paw position (formula) → two-bone IK → keyframe. No constraints, so it goes to Unity as is.
- **Root speed = A / (DF × duration).** A planted paw moves back at this speed; the speed is stored in the action property `hiz_m_sn` (m/s).
- Footfall timing from the H3 table. Walk: left hind 0, left front .16, right hind .50, right front .66; stance .62.
- The weight shifts toward the planted hind foot (~2% H). The head is lowest when a front foot lands. Tail bones lag one after another.
- The animal walks in place. In Unity, drive the root at `hiz_m_sn`, otherwise the feet slide.

## Symptom → fix

| Symptom | Fix |
|---|---|
| The species is unclear | Go back to the silhouette: ear, muzzle, tail proportions |
| Fur looks like crumpled foil | Faces are flipped: `disa_cevir` |
| Cheek tuft looks like a fish fin | Three tiers instead of one wide one, leaf profile |
| Detached fragment | The tip does not fit into the voxel: `tek_parca` |
| Fold at the groin | Tilted ring; if needed drop the first two rings |
| Color bake is black | Do not change the color space of a generated image afterward; the pixels get zeroed |
| "BACAK YETİŞMİYOR" (leg cannot reach) | Reduce `A`, lower the body, move the front foot path back (`orta`). `is_yuru.py` searches this itself for the run |
| Seam or strip of foreign color at a tuft base | The tuft stayed a separate shell: `kip='kaynat'` |
| Folded square face, crack, black hole in LOD1 at a tuft | The tuft lies too flat on the body: `kip='kabart'` |
| Folding between nose and eye | Short-face settings: `dis` 1.2, `duz` 200, `pay` .3 |
| `isin bosa gitti` | The center of that `HAT` ring is outside the form |
| Cheek tuft looks like a collar | On a short-haired species shorten the lower tuft and give it the cheek color |
| Raised paw sticks to the neck | Reduce `kaldir` (front ≤ .09 H) |
| Paw slides on the ground | It means reach exceeds 1; fix that first |
| Normal map leaves blotches on the face | A 16-bit PNG was read as sRGB: `oku_im(..., veri=True)` |
| The tip of an open wing droops | The flattening amounts in `kanat()` (9°, 12°, 20°) |
| Closed wing stands off the body at the back | Increase `KIS` and `ICE`; see the `kanat parca paylari` (wing part clearances) line from `kusag` |
| Beak, feather or leaf tip is angular up close | Do not add rows, concentrate them toward the tip: `Kabuk(uc=…)` |
| Dark gap at the corner of a closed eye | Increase `KAPAK uz=(burun, şakak)` (toward nose, toward temple) |
| Large difference only at the lips in the Unity measurement | The mouth is closed in the first measured frame: `is_fbx.py` `agiz_once` |
| Walk looks lifeless | Body bobs (twice), pelvis rotates, chest counter-rotates, tail lags |

## Limits

**Tested (2026-12-24), without face:** fox end to end (LOD0 9,862, LOD1 3,338, eyes 480 triangles; 2048 texture; 46 bones, 12 of them intermediate bones), walk and gallop. The FBX went into Unity 6 (Generic, 46 bones, `blendwright:rig` `unity_dene.py`): walk and run are at most 0.01 mm away from Blender. **Tabby cat** (H 0.30 m) end to end with the same shared scripts: LOD0 9,548, LOD1 2,868 triangles, walk 0.28 and run 1.93 m/s, 15 poses clean; rebuilt with the `Root` bone (47 bones), motion unchanged; Unity: both are at most 0.01 mm away (Generic). The color texture was not tried in Unity.

**Face and bird (2026-12-24):** fox with face LOD0 11,182, LOD1 3,856; cat with face 10,670 / 3,336 triangles. Bird 10,108 / 2,424, eyes 480 triangles, 45 bones, 1024 texture, 6 motions. All three are at most 0.01 mm away from Blender in Unity 6 (Generic).

**Known flaws:**
- Cat: lower cheek tufts look like a collar, the edge of the cream chest is jagged, the tail tip is blunt, legs look like straight pipes from the front. 3 folded quads at the front leg root.
- An upright tail stays upright in the run too; `is_yuru.py` `kos_govde` does not change the tail per species.
- On the fox a thin dark line shows under the chin tuft very close up; not visible at game distance.
- Tuft count does not drop in LOD1; a quarter of the triangles goes to tufts.
- 8 folded quads on fox LOD0 (under the neck, leg root); not noticeable in normal view. In extreme front leg poses 8 vertices on the opposite side move slightly.
- Bird: a fold at the base of the tail when raised 25°, a thin dark line around the closed eye, wing covert feathers not very distinct, faint ring mark on the crown.
- Face: no tongue in the LOD1 mouth; a small brown blemish from the texture at the fox's inner eye corner. With the mouth open 11 edges fold on the fox and 21 on the cat; not noticeable in normal view.

**Not tried:** bird gliding, turning in the air, taking off while walking, a second bird species; takeoff and landing with real root motion in Unity, playing the face clip on a layer; fish, bear, horse, hooves, hair cards, shell fur, realistic animals, stand/turn/sit clips, trot, walking on slopes, LOD1 motion in Unity, how well the AG search holds for a third species.

**Do not:** leave the fox's numbers in another species; after copying a species file, rewrite every line from the H1 table and from the form. Do not make a very long-haired animal this way; it needs hair cards.

## Script messages

| Turkish output | Meaning |
|---|---|
| `SORUN YOK` (after `KUSAG`, `KUSPISIR`, `KUSRIG`, `KUSHAREKET`, `RIG`, `HAREKET`, `YUZ`) | No problems in that stage; otherwise a list of problems follows |
| `asama yok: <ad>` | No such stage |
| `isin bosa gitti, merkez formun disinda` | Rays missed: the ring center is outside the form |
| `DENE ... kotu yuz` | Trying an `AG` setting: bad (folded) face count; `HATA` = it failed |
| `SECILDI ... kotu yuz` | Chosen `AG` setting and its bad face count |
| `disarida kalan pay` | Share of the tuft left outside the body |
| `kabartilan nokta` / `kaynadi: acik/cok yuzlu kenar` | Vertices embossed / welded: open or non-manifold edge count |
| `tutam N govdeye degmiyor` | Tuft N does not touch the body |
| `kopuk parca silindi` / `yuzler disa cevrildi` | Loose piece deleted / faces flipped outward |
| `goz deliginden disari itilen nokta` | Vertices pushed out of the eye hole |
| `UCGEN` / `acik` / `ters` | Triangle count / open edges / flipped neighbors |
| `renk pismedi` / `doku bozuldu` | Color did not bake / texture got damaged |
| `hiz ... m/sn, en uzun bacak erisimi` | Speed in m/s, longest leg reach (must stay below 1) |
| `BACAK YETİŞMİYOR` | The leg cannot reach |
| `taban noktasi, kare basina kayma en cok` | Sole vertices, largest sliding per frame |
| `kayiyor` / `yere giriyor` | Slides / goes into the ground |
| `eski ... degisti` | An old clip changed after adding the face |
| `geri okuma ... en cok fark mm` | FBX read back: largest difference in mm |
| `SIRA: ... yer ya da bellek acilmadi` | Queue: no free slot or memory in time; try again |
