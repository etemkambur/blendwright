---
name: kodla-agac-bitki
description: Use when making a stylized tree, pine, bush, grass, flower, fern or other plant for a game in Blender; when leaf cards, foliage, vegetation, a crown, trunk, roots, bark, wind vertex colors, plant LODs, a plant FBX or plant scattering are needed; or when the user says "make a tree", "make a forest", "add grass", "scatter plants". Also when the crown looks like a ball, leaves look like scattered cards, leaf backs come out pitch black, the crown shows holes or flat dark patches, or cards tear off the branch in wind. Not for rocks or wooden objects; to hand-sculpt a single hero trunk use kodla-sculpt. Turkish: "ağaç yap", "orman yap", "çimen koy", "bitki saç", "yaprak kartı", "taç top gibi".
---

# Trees and plants with code

> **Language:** reply in the language the user writes in. If that is Turkish, read [SKILL.tr.md](SKILL.tr.md) and `references/tr/` instead (same content) and stop here.

Skeleton → fused trunk → leaf clusters → volume normal → LOD → wind data → FBX. Rule: **silhouette and light masses first, leaves second.** If the crown does not read as 3–6 soft masses from a distance, leaf texture will not save it.

**Status:** tested in Blender 5.3.1. Also tested in an empty Unity 6000.6 + URP 17.6 project: import, LOD, shadows and wind work (end of `references/oyun.md`). Game performance was not measured.

## Getting started

Never touch a Blender window or Unity editor the user has open; work on a copy in the background:

```bash
python "<skills>/kodla-agac-bitki/scripts/blender_sira.py" --sure 240 --bekle 1500 -- --factory-startup --python-exit-code 1 -P is.py -- "C:/.../cikti"
```

`<skills>` is the folder that holds these skills. On Windows use `py -3` if `python` is missing. `blender_sira.py` looks for Blender in the `BLENDER_EXE` variable first, then on PATH, then in the usual folders; on Windows it queues the job (at most 3 at once, heavy 1), on macOS and Linux it runs directly.

- `scripts/ornek.py`: texture, tree, pine, bush, grass, daisy, check image, FBX. **Copy this for a single plant.**
- `scripts/ornek_sahne.py [sonbahar]` (`sonbahar` = autumn): two trees, clumped flowers, bush, grass, path, CSV. **Copy this for scattering and scenes.**
- `scripts/ornek_sogut.py`: weeping willow with grass and flowers under it, check image, wind measurement, CSV, FBX, `.blend`. **Copy this for a hanging crown.** `scripts/sarkan.py`: hanging strands (`references/yaprak.md`).
- `scripts/bitki.py`: generators, material, FBX, wind test. `iskelet.py`: tree species. `doku.py`: atlas and bark. `sahne.py`: light, camera, contact sheet. `dagit.py`: scattering and CSV.
- `scripts/unity/`: shader, import settings and a test script for an empty project (`BitkiDene.cs`), a CSV placer (`BitkiSac.cs`, **not tried in Unity**).
- Details: trunk `references/govde.md`, leaves and small plants `references/yaprak.md`, LOD, wind, FBX `references/oyun.md`.

| Wanted | Call |
|---|---|
| Broadleaf tree | `agac_kur('kahraman', boy=6, tohum=5)` |
| Weeping willow (hanging crown) | `Y = sarkan.atlas(D)`, `sarkan.salkim_kur(boy=7, tohum=3)` |
| Old, crooked tree | `agac_kur('kuru', 5, 6, kume=dict(r=(.13,.18), en_az=.62, yassi=.5, topla=0, kaldir=.1), sik=2.4)` |
| Pine | `cam_kur(8, tohum=1)`; narrow or wide: `en=.24–.31` |
| Bush | `cali(.8, tohum=5, meyve=18)` |
| Grass, dry grass | `cimen(tohum=1)`, `cimen(.60, 44, .2, 3, 'cimen_kuru', .018, .7)` |
| Broad leaf, fern | `genis_yaprak(.5)`, `egrelti(.75)` |
| Flower | `cicek('papatya' / 'lale' / 'sari' / 'basak', boy, sap, tohum)` |
| Autumn | `doku.atlas(D, **doku.SONBAHAR)`; your own color: `atlas(D, yaprak=(base, tip), ic=..., renk={'cimen': ...}, cam=...)` |

`boy` is the height of the finished tree in meters. All return `[LOD0, LOD1, LOD2]`. For grass, broad leaf, fern and flowers pass `nesne(..., ince=True)` (`ince` = single-sided thin mesh).

## Order

| Stage | What to do | Pass criterion |
|---|---|---|
| 1. Texture | `doku.atlas`, `doku.kabuk` | No "UYARI" (warning): no leaf is cut off at the card edge |
| 2. Skeleton | `tohumlar(M, 'tohum.png', 'kahraman', 6)`: six seeds, trunk on top, crown below. Split into threes, the time limit is not enough otherwise | Full from all four sides; branches are not in one plane like a fan |
| 3. Crown | Build the clusters, look from far away first | 3–6 masses read, one of them big; sky between them |
| 4. Light | Render from three directions | Light and shadow are each one piece; no dark patches or inner ball |
| 5. Close-up | Trunk base and underside of the crown | Roots go into the soil; branches go into the clusters; bark is not stretched |
| 6. LOD | Three levels side by side, same camera | Silhouette and color are the same; budget in `references/oyun.md` |
| 7. Wind | Four moments with `ruzgar` | Base shift 0; no card tears off |
| 8. FBX | `fbx`, `fbx_denetle` | "SORUN YOK" (no problems) |
| 9. Scene | `maske_yaz`, `koleksiyon`, `sac`, `noktalari_yaz`; the ground must be subdivided. Unity has no tried CSV reader (`references/oyun.md`) | Species grow in clumps; path and clearing are empty |

At every stage **open the image and look**. The crown can still be ugly while the numbers are right. Count on at least three rounds for a tree.

## Rules

1. **Pick a seed, do not repair.** Do not try to rescue a bad skeleton with settings; render six seeds side by side and pick one.
2. **The card puffs outward.** Base buried in the cluster, tip out. A randomly rotated card looks messy.
3. **The normal comes from the cluster, not the card.** It is written last.
4. **The inner volume casts the shadow, the cards do not.** Card shadows speckle the crown. This holds in the Blender preview and in the Unity shader (`_KartGolge` 0). A hanging crown is the exception: it has little inner volume, so add `sarkan.golge_kopya` in Blender (see the symptom table).
5. **Flip the normal back on the back face.** Blender inverts a custom normal on the back face.
6. **Do not type a number into the shader's Normal input, plug in a node.** A value typed into an empty Normal input is silently ignored.
7. **One atlas.** Grass, stems and flowers also use the atlas's color corner; a tree has two materials, a small plant one.
8. **Card phase 0 on trees, 0.8 on grass.** Card phase on a tree tears the card off the branch.
9. **Do not repeat the same tree.** At least two seeds per species; vary rotation and height (±15%).
10. **Species clump.** Do not scatter flowers evenly; clumps of 5–12 with empty space between.

## Symptom → fix

| Symptom | Cause | Fix |
|---|---|---|
| Crown is a single green ball | Too few clusters or equal sizes | Lower `en_az`, widen the `r` range; check the darkening between clusters |
| Messy pile of cards | Card normals or random rotation | Cluster normal; `rulo` ≤ 42 |
| Flat dark patch in the crown | Inner volume is a flat color | Dark leaf strip with `doku.ic_uv`; then increase `sik` |
| Half of the leaf is always dark | Back-face normal inverted | Rules 5 and 6 |
| Flower is blue-gray | It falls into its own shadow | `ince=True` |
| Roots not visible | The base flare swallows the root | `taban` .85, `kokR` 4 |
| Roots like horns or steps | Root starts horizontal, too little smoothing | Start higher on the trunk, extra smoothing at the base (`references/govde.md`) |
| Crown bloats and the inner ball shows in the far version | Cards deleted, inner volume stayed | `LOD_KART` last level `.32, 1.55` |
| A few black vertices in the FBX | Normal dropped to zero | Write directly to the `custom_normal` attribute (`Ag.nesne` does this) |
| Color differs in an FBX re-imported into Blender | The importer treats the color as sRGB | `fbx_denetle` reads the file; if importing by hand, `colors_type='LINEAR'` |
| Blurry patch on the bark | UV taken from a nearby branch | Give the trunk priority with `en_yakin(..., oncelik)` |
| Bare trunk between pine tiers | Tier spacing wide, cards lying flat | Lower `ara`, increase `sarkma` |
| Pine is dark | Inner cone in front of the cards | Make the cone smaller and lower |
| Grass looks detached from the ground | Base color differs from the ground | Match the ground color to the grass base |
| Black line at the leaf edge | Empty atlas area is black | `doku.tasir` |
| Yellow or orange leaf turns olive green in shadow | Shadow color is blue | `bitki.GOLGE = (.54, .50, .60)`, in Unity the material's `_Golge` color |
| Tree shadow on the ground is a flat circle | Inner volume is a perfect sphere | Widen the `ic_hacim(puruz=)` range |
| Scattered grass and flowers cast no shadow | `ince=True` turns shadows off | `dagit.sac` builds its own shadow copy; when scattering by hand use `_golge` |
| A hanging crown leaves only a few blobs of shadow | Cards cast no shadow, only the inner volume does | Blender preview: `sarkan.golge_kopya(o, Y)` (camera-invisible alpha copy). Unity: `_KartGolge` 1 on that atlas material (not tried) |
| `fbx` says "sahnede zaten var" | An object with the same name exists | Delete it; if the name gets `.001`, Unity does not build the LODGroup |
| Cards fly in the wind | Card phase in the main sway | `_KartFaz` 0 on trees |

## Limits

- Not a hero tree up close: trunk 1000–1500 triangles, detail from the texture. For a single tree the camera gets close to, use kodla-sculpt + kodla-retopoloji (the combination was not tried).
- Weeping willow: the strands are too regular (they read like ears of wheat in one curtain, not 3–6 masses); LOD1/2 have blunt, jagged strand tops; LOD0 is more than twice the tree budget; only `boy=7` was run; wind measured with `ruzgar` only, **not tried in Unity**. Other hanging species (vines, wisteria) were not tried.
- The leaf texture is drawn by code; it does not look hand painted, it is regular and repeats.
- Atlas fill is 0.33–0.42: overdraw is expensive. For a phone target trim the cards.
- The broadleaf tree goes a bit over the triangle budget (3133; target 2500). The far version of the pine is a bit narrow and dark.
- The top cluster reads like a ball on some seeds; pick another seed. On the last level of the bush and the tree the leaves get visibly bigger. Up close the roots read like separate cones.
- Impostor, winter and spring colors, breaking, vines, palm, the `narin` / `bogumlu` / `tombul` species were not tried.
- In Unity light and color are close to Blender by eye; not measured in numbers. On the pine the dark inner cone shows from under the skirt, and in the far version the tiers open apart.
- On a fruiting bush, fruit outside the crown's shadow drops separate little shadows on the ground; if that sticks out in close-up, reduce the fruit.

## Script messages

| Turkish output | Meaning |
|---|---|
| `UYARI: yaprak yuvanin kenarinda kesiliyor, boy ya da dali kucult` | Warning: a leaf is cut at the slot edge; reduce the leaf or branch size |
| `doku ...` / `doluluk` | Texture written / atlas fill ratio |
| `boy ... m, N kume, N kart, ucgen` | Height, clusters, cards, triangles |
| `salkim: N tel, boy, ucgen` | Willow: strand count, height, triangles |
| `RUZGAR dip kaymasi / en cok / kenar uzamasi` | Wind: base shift / largest shift / largest edge stretch |
| `ozel: yuva adi ... ya da kart boyu yanlis` | Own card: wrong slot name or card size |
| `sahnede zaten ... var: once onu sil ya da adini degistir` | It already exists in the scene: delete or rename it first |
| `yer / normal / renk / UV katmani / olcek / taban z` | FBX check: position, normal, color, UV layers, scale, base height |
| `FBX SORUN YOK` / `FBX SORUN` | FBX has no problems / has problems |
| `TOPLAM SORUN YOK` | Overall: no problems |
| `hic ornek yok: sac() sonucunu ver (zemini degil), maske bos olmasin` | No instances: pass the result of `sac()` (not the ground), and the mask must not be empty |
| `BITTI` | Done |
