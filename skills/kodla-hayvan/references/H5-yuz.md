# H5 — Facial bones on a quadruped

## Stage and species lines

- The `yuz:<no>` stage runs between `yuru` and `fbx`. It adds a mouth slit, dark pocket, tongue, `Jaw` and eyelid bones to the finished, rigged mesh. Old vertices do not move; the old walk and run stay the same. Only three lines are species specific: `AGIZ` (the same points as the mouth hollow in the form), `CENE` (jaw), `KAPAK` (lid).
  - `CENE dolgu=(kalınlık, yarıçap)` (thickness, radius): fills out a thin lower jaw before the mouth is slit; it fades toward the tip, and if it does not fade the chin tip crumples. Old vertices move only inside the fill area.
  - `KAPAK uz=(burun, şakak)` (toward nose, toward temple): extends the lid to the eye corners. When given with `don`, the temple end is kept under the skin while rotating; if `koyu(nokta)` is true, the closed lid also covers that painted dark corner.
  Optionally `HAYVAN_GIRDI` (another `ag` folder) and `HAYVAN_ESKI` (the approved .blend to compare against) can be set.

Example values are in the last lines of `ornek/tilki.py` (long face) and `ornek/kedi.py` (short face). Pass criterion: `YUZ SORUN YOK` in `log.txt`, and `gorsel/yuz_<no>.png` opened and looked at.

## Rules

- Mouth at most 22°. When the lid closes, 0% of the eyeball must be visible; a clearance must remain between lid and eyeball (fox 1.4, cat 0.8 mm).
- In Unity play the face clip on a **masked or additive layer**; played alone, the body stops.
- `sinirla` rewrites all weights; when adding the face apply it only to the new vertices.
- For the Unity measurement the first frame must have the **mouth open**. With the mouth closed the upper and lower lip vertices coincide, the matching gets confused and reports a false 27-78 mm difference (`is_fbx.py` `agiz_once`).
