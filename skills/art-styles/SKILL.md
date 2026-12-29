---
name: art-styles
description: 'Use when a picture, model, scene, UI or game must be made in a specific visual art style, when picking an art style or art direction for a game or project, or when mixing two styles. Phrases like "draw it in this style", "which style fits", "mix these styles", "like Van Gogh", "Ghibli style", "PS1 look", "in the style of that game". Also when the result does not look like the style, looks like a mere filter, the style is half done, or two styles crush each other. Covers 128 styles: low-poly, hand-painted, cel shading, pixel art, comic book, anime, watercolor, clay, felt, stained glass, engraving, art nouveau, noir, VHS, synthwave and more. Not for drawing technique (use blendwright:drawing) or texture baking (use blendwright:materials). Turkish: "şu tarzda çiz", "hangi tarz uyar", "tarzları karıştır", "tarzlara bak", "Van Gogh gibi", "Ghibli gibi", "PS1 gibi", "şu oyunun tarzında".'
---

# Art styles

> **Language:** reply in the language the user writes in. If that is Turkish, read [SKILL.tr.md](SKILL.tr.md) and `references/tr/` instead (same content) and stop here.

Work with an archive of 128 styles. Rule: **a style is not a filter, it is a way of building.** In oil paint each stroke is laid one by one, in engraving the line wraps the form, in voxel there are real cubes, in stained glass there is glass separated by lead. Recolouring a finished picture and throwing a texture on top is not accepted.

Do not make a style from memory; read its page first. `[ölçüldü]` (measured) was measured on a real image, `[kaynaktan]` (from a source) is written in a source, and `[yorum]` (opinion) is the archive author's opinion: it can be changed.

## Tool

`S` = this skill's `scripts/tarz.py`, run with `python -B S ...` (on Windows use `py -3` if `python` is missing). Add `--en` for English output:

| Task | Command |
|---|---|
| Find a style (by name, description or game) | `bul watercolor --en` (or `search`) · `bul Disco Elysium --en` · `aile --en` · `aile 6 --en` |
| Short info when proposing candidates | `ozet 122 --kisa --en` |
| Read before making | `ozet 122 --2b --en` or `ozet 122 --3b --en` |
| Compare candidates | `kiyas 3 114 115 --en` |
| See the result next to the archive | `yan result.png 122 --en` (`--kit`: extra images) |
| Saturation, brightness, contrast, main colours | `olc result.png 122 --en` |

Archive: `<skill>/data` (`tarzlar/NNN-name/kart.md` and `kaynaklar.csv`).

- **The archive's reference images are not shipped because they are copyrighted.** `kaynaklar.csv` lists the source links where the user can view them. The measurements in the cards were taken from those images; image file names in the cards (`01-yuz.jpg`...) refer to them.
- If the user puts the images into `tarzlar/NNN-name/gorseller/` (extra images in `kit/`), `yan` and `ozet` use them.
- The full cards (`kart.md`) are written in Turkish. In English, `tarz.py ozet <no> --2b --en` (or `--3b`) prints the short card, the settings table and the colour, form, shadow, surface, line, build and missing sections, quoted from the full card with English headings: follow them and translate what you tell the user. Only the subject sections (face, body, object, place) have to be read in `kart.md` itself.
- **Read only.** If you see an error in a page, do not fix it; tell the user.

## Order

If the user is only asking (which one fits, give a recipe, how many pixels), answer with steps 1 and 2; do not produce files.

1. **Choose.** If the user named the style, use it. Otherwise propose 2-4 candidates: for each, one sentence on why it fits and what is hard. For a game, first read `references/oyun.md`. The user makes the choice.
2. **Read.** Read the whole `ozet` output (with `--2b` or `--3b`) and, for the parts that touch your subject, the full card. If there are images in the folder, open the ones listed with Read; also open one or two of the extra images closest to your subject (the object one if you draw a single object). If there are none, give the user the `kaynaklar.csv` links and work from what the card says. An image is for style only; do not take or copy parts of it.
3. **State your intent.** Three lines at the top of the script: which mark (stroke, line, pixel, fibre), which palette, light and ground.
4. **Build.** blendwright:drawing for 2D, the relevant blendwright skill for Blender gives the form; this skill gives the style. If they conflict, the style page wins on surface, line and colour. In outline-free flat-colour styles (poster, vector, paper, silhouette) skip blendwright:drawing's line and soft paint step: `scripts/ornek_duz.py` splits a 3D form into flat inks, copy it. In styles built from pieces or cells (stained glass, mosaic, pixel, ASCII, geometric pattern) do not go to blendwright:drawing at all; build the shape directly as a piece map.
5. **Look.** Every round, open the `yan` output with Read; if there are no archive images, open your own picture and compare it with the card's three features. Expect 3 rounds; if given a lower limit, obey it. Most flaws are not visible in the first round. In one round, enlarge the focus (face, joint).
6. **Test.** The three questions below.
7. **Show.** Give the user the image, the style number you relied on and the remaining flaw.

## Three questions before finishing

- If I remove the text and the colour, is it still clear which style it is? If **no**, the mark is missing; rebuild.
- Does it look like only a filter or a colour change? If **yes**, rebuild.
- Can all three must-have features be shown in the picture? Point to a place in the picture for each; what you cannot show is missing.

If the `olc` difference exceeds 15, find the reason. The archive number is the average of four different scenes; an empty background makes a picture look pale, a night scene looks dark; in examples shot on grey grounds or in a museum, such as stained glass, the archive itself is pale. The colour codes on the page come before this average. The eye has the last word.

Also check for accidental resemblance: if an abstract cut or reflection looks like a brand, a letter or another object, change it.

## Convert the measures to your own framing

- **Single object:** most pages describe figures and landscapes. Make the object larger than half the frame and put a clearly lighter or darker flat area behind it.
- **The "4-6 colours" limit** counts separate inks; steps of the same ink do not count, but more than three tones on an object looks like modern vector.
- **Line width** is written relative to full figure height. For a bust: `pixel = percent / 100 × head height (px) × height (in heads; if empty 7)`. The percent and the height ratio may come from different figures (so in 18: the formula says 8 px while the same figure's own ratio gives 11 px); check in the line section (`Çizgi`) which figure it is based on, treat the result as a start and adjust by eye. For a single object take its long side as the height. If the result is under 2 pixels, make it 2.
- **Stained glass, mosaic:** a single lead width swallows small pieces. Use a thick line outside and a line about half as thick inside; merge a piece narrower than twice the line into its neighbour.
- **Pixel, ASCII, grid:** choose the cell by the focus. In ASCII a 16×29 cell was not enough for a face, 12×22 was.
- Do not state a value marked `ÖLÇÜLMEDİ` / `NOT MEASURED` as if it came from the page; choose it yourself and say that you chose it.
- Brush mark length, glass and light-emitting objects are not described on most pages. Solve these by looking at the images.

## Mixing

**One style is the main one, the others do a single job.** In an equal mix none of them reads.

1. Choose the main style: form, surface and line come from it.
2. Give each added style one job: sky, water, palette, rim light, bleed and so on. Two additions are enough.
3. Find the conflicts with `kiyas`: outline yes/no, shadow steps/smooth, angular/round, light direction and hardness. The main style wins across the whole picture; an added style keeps its own rule only in its own region (in a felt owl's stained-glass eye the lead line stays, it does not spread to the body).
4. Before deciding, draw them in the same scene: same camera, same light. For an adjustable part (texture, saturation), draw three doses and start from the middle.

An example that looked good in testing: 3 as main, sky and clouds from 91, simple form and water from 114. A transition from one state to another in a game (e.g. dead world 28, reviving world 29) is not a mix but two separate styles: it shows the difference clearly but costs the work of two styles. For `olc` and `yan`, give the number of the main style.

If the user likes the mix but says "too realistic": thin out small detail, make the tufts bigger, remove blur and dew; leave the colour alone.

## Things that often go wrong (from portrait tests of the 128 styles)

| Symptom | Fix |
|---|---|
| The figure is a clean illustration, only the background is in the style | Build the figure with the same strokes, dots or cells; it must come from the same tool as the background |
| The face turned into an ordinary cartoon | Apply the page's eye, nose and chin rules one by one; do not use a stock cartoon face |
| The style is half done | Spread the mark over every part of the surface; leave no empty flat area inside the clothing (unless emptiness is part of the style) |
| A blotch or highlight breaks up the face | Make the mark smaller and lower contrast around eyes, nose and mouth |
| Hair is a row of equal spikes | One dark mass, a few light tufts of different lengths |
| The lower half of the face is pitch black | Add fill light; keep shadow only on the side cheek, under the nose and chin |
| Colours brighter than a photo | Tie the main colours to the `ozet` palette, then `olc` |
| Identical pattern looks like a stamped print (feathers, leaves, bricks) | Vary size, direction and blotch piece by piece; leave a few empty |
| Brush marks look like wicker | Vary mark length and direction with the form, let the colour below show between |

Each style's weak point is at the end of the Turkish `ozet` output under `Portre denemesi` (portrait test), from `references/deneme.csv` (Turkish); do not repeat the same flaw. Ones that need care: 87 (weak); 81, 100, 111, 114, 128 (left half done).

## Limits

- **Tested:** all 128 styles in 2D, one subject (bust portrait). A lantern in 12, 18 and 116; game scenes in 14 styles. From scratch with this skill: a teapot in 122, an owl in 77.
- **Not tested:** most Blender steps and all the Unity difficulty estimates. Tell the user these are "not tested".
- When working from a real person's photo, do not add jewellery, scars or weapons that are not in it; do not tear or distort the face. Let line, light, palette and ground carry the style.
- Do not put a signature, brand, logo or known character into the picture.
- Do not reopen the style the user chose for their project without being asked; a change in a game project needs separate approval.

## Script messages

Without `--en` the script prints Turkish.

| Turkish output | Meaning |
|---|---|
| `HATA:` | Error |
| `... numaralı tarz yok` | There is no style with that number |
| `eksik ya da yanlış argüman` | Missing or wrong argument |
| `Sonuç yok` | No result |
| `ÖLÇÜLMEDİ, uydurma` | Not measured, do not invent |
| `arşiv görselleri telif yüzünden dağıtılmaz` | Archive images are not shipped (copyright) |
| `Yan yana görsel üretilmedi` | No side-by-side picture was made |
| `arşiv / fark / <- bak` | Archive value / difference / <- check this |
| `deneme: tuttu`, `iyi` | Portrait test: worked, good |
| `deneme yok` | Not tested |
