# H1 summary · proportion and mass

Source: 5 videos (the bear and cat rows are not in the videos; they are suggestions).
Scale: **H = withers (top of shoulder) = 1.** Head −Y, up +Z, ground z = 0.

## Proportions (H = 1)
| Measure | Dog | Deer | Horse | Cat* | Bear* | **What I used on the fox** |
|---|---|---|---|---|---|---|
| Body length | 1.10 | 0.91 | 0.98 | 1.20 | 1.30 | ~0.80 (short = cute) |
| Chest depth | 0.52 | 0.45 | 0.45 | 0.42 | 0.60 | ~0.45 |
| Belly → ground | 0.57 | 0.57 | 0.55 | 0.60 | 0.40 | ~0.57 |
| Head length | 0.37 | 0.33 | 0.35 | 0.32 | 0.40 | ~0.60 (after enlarging ×1.16) |
| Elbow z | 0.50 | 0.56 | 0.55 | 0.53 | 0.48 | 0.50 |
| Knee z (hind) | 0.46 | 0.55 | 0.61 | 0.50 | 0.42 | 0.50 |
| Hock z | 0.33 | 0.40 | 0.37 | 0.30 | 0.10 | 0.29 |
| Wrist z | 0.23 | 0.29 | 0.33 | 0.23 | 0.18 | 0.235 |
| Leg thick → thin | 0.18→0.09 | 0.12→0.06 | 0.14→0.06 | 0.12→0.07 | 0.24→0.18 | close to the dog |
| Tail | 0.45 | 0.12 | 0.65 | 0.9 | 0.08 | ~1.15 (main exaggeration) |

\* not in the videos; compare with a real side photo.

**Bird** (body length L = 1): depth 0.5, axis tilted ~12° toward the tail, leg root 0.35-0.48 L behind the chest. On a small songbird the head is 0.40-0.45 L, almost no neck.

## What I used on the cat (H = 1, tabby, measured from the form)
| Measure | Value | Measure | Value |
|---|---|---|---|
| Nose → rump | 1.44 | Elbow / knee / hock / wrist z | 0.53 / 0.50 / 0.295 / 0.235 |
| Belly → ground (chest / waist) | 0.55 / 0.62 | Front leg thick → thin | 0.17 → 0.095 |
| Waist depth | 0.36 | Hind leg thick → thin | 0.19 → 0.09 |
| Width: chest / waist / croup | 0.38 / 0.29 / 0.39 | Tail length / radius | 1.23 / 0.05, tip 0.026 |
| Head length / width | ~0.58 / 0.63 (`KS` 1.16) | Eye R / center x / tilt | 0.089 / 0.137 / 8° |
| Head top / ear tip z | 1.42 / 1.61 | Fur | 3 cheek + 2 chest tufts |

What separates it from the fox: short muzzle, round and wide head, long thin body, thin upright tail, croup level with the back.

## Style multiplier
| | Cute | Neutral | Threatening |
|---|---|---|---|
| Head | ×1.5-1.8 | ×1.15-1.3 | ×1, held low |
| Eye | ×2-3 | ×1.3-1.5 | ×0.8 |
| Muzzle length | ×0.4-0.65 | ×0.85 | ×1.2 |
| Leg length | ×0.55-0.8 | ×1 | ×1, folded |
| Paw | ×1.4-1.7 | ×1.25 | ×1.3 |
| Ear | ×1.3-2 | ×1.2 | small |

**One-exaggeration rule:** pick one main (tail) and one secondary (ears). The rest stays plain.

## Eye direction (angle from forward to the side)
Cat 10-15° (I used 18°), dog and bear 20-30°, horse and deer 60-70°, bird 60-80° (owl 15°), fish 80-90°.

## What held and what did not
- **Held:** joint heights, the Z of the hind leg (knee forward, hock back), chest > waist, the one-exaggeration rule, looking at the black silhouette.
- **Not enough:** the note's muzzle radius (0.085 → 0.06) became a thin pipe on the fox. Make it ~0.11 at the root, with the cheekbone as a separate mass.
- **Not enough:** eye tilt. 14° looked angry, 8° is good.
- **Not used:** the `kesit_govde` + `birlestir` + remesh route. Instead an SDF with separate softness per part (`form.py`): it fuses in one pass and no remesh hole appears at the groin.
- **Not tried:** bear, horse, deer, fish, threatening style.
