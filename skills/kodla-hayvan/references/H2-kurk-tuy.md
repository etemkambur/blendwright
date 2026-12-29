# H2 summary · fur and feathers

Source: 5 videos. Wing feather rows, beak and claws are not in the videos; they are the source note's suggestion.

## Which method where
| Where | Method | Tool | Tested? |
|---|---|---|---|
| Clumps breaking the silhouette: cheek, chest, elbow, thigh | **separate tuft**, fused in the dense model, welded into the body in the game mesh | dense model `form.tutam`, game `oyun.tutam_kaynak` + `kaynat` | fox |
| Lying flat on the surface: nape, back, top of thigh | sculpt stamp + normal bake (0 extra triangles) | `kurk.dok` + `kurk.tutam_bas` | fox |
| Curled, thick tail | SDF tuft rows along a curve | `form.firca_kuyruk` | fox; flat stamps broke down at the tail tip |
| Wing, tail feathers | each feather a separate `form.tutam`, row by row | `ornek/kus.py` | bird (dense model only) |
| Fur cards, shell, hair curves | – | – | **not tried** |

## Measures
- Tuft length/width 2.5-2.9. Spacing 1.1-1.45 × width. Little angle variation (`oynat` 0.10-0.35).
- Length: nape 0.21 H, back 0.17 H, thigh 0.19 H. Emboss height 0.13-0.17 of the width. Short-haired cat: 0.17 / 0.15 / 0.15, emboss 0.09 on back and thigh.
- Count: 35-40 stamps on the body + about 14 separate tufts were enough. Face, legs, belly **empty**.
- Flow: back from the nose, back and down on the neck, toward the tail on the back, down on the thigh, toward the tip on the tail. Given with the `KY` guide list.
- Big to small; a tuft on the center line is not mirrored.
- Feather length/width: flight 5-7, covert 1.8-2.5, body ~2.

## Trap: flipped faces
The faces of the `openvdb` mesh pointed inward. The stamps pressed **inward** and the fur looked like "crumpled foil"; I blamed the proportions and changed them for nothing. After adding `form.disa_cevir` the note's proportions (2.5 / 1.1) turned out fine too.
Rule: if the fur looks bad, check the signed volume first (`disa_cevir` checks it by itself), then the proportions.

## What did not hold
- **A single wide tuft on the cheek** looked like a fish fin. A leaf profile + three length tiers is good.
- **A tuft on the side of the chest** looked like an arm; the middle clump is enough.
- **On the short-haired cat** a cream lower cheek tuft looked like a collar; elbow and thigh tufts were never needed.
- **Elbow and thigh tufts pointing outward** look like spikes; lay them down along the leg.
- **Stamps on a bird's chest** looked like scratches; leave it smooth.
- **If the sharp tip of a single tuft does not fit the voxel** it leaves a detached fragment: `tek_parca`.

## Symptom → fix
| Symptom | Fix |
|---|---|
| Fur dented, crumpled | faces flipped: `disa_cevir` |
| Tuft looks like a line | emboss below 0.13 of the width; increase it |
| Haystack | lower `oynat`, add a `KY` guide |
| Tail is a flat bag | `firca_kuyruk(tas=1.24, k=.02)` |
| Seam at the tuft base in the game mesh | weld into the body (`kip='kaynat'`); if it lies flat, `kabart` |
