# Ring counts and mesh flow

**[D]** tested on the approved body · **[V]** counted from the finished mesh in videos · **[S]** suggestion, not tried. Numbers are for the near (subdivided) version; build half of them in the cage.

## Torso and limbs

| Part | Around | Rings | |
|---|---|---|---|
| Torso | 32 | 12 from groin to shoulder | [D] |
| Neck | 32 | 4 | [D]; can be lowered |
| Arm, leg | 20 | 3 each at elbow and knee, 5–6 between | [D] |
| Finger | 8 | 2 per knuckle, tip a single face (4 after subdividing) | [D] |
| Thumb | 8 | comes out of a hole on the side of the palm | [D] |
| Toe | 8 | 3 | [D] |

Shoulder: a closed ring running slanted from the armpit to the top of the shoulder; the arm rings start from it. Groin: the inner ends of the leg root rings meet at a single vertex on the midline.

## Face (not built by code)

| Part | Around | Rows | |
|---|---|---|---|
| Eye opening | 16 (at least 10) | 3–4 | 16 and 10 [V]; rows [S] |
| Mouth | 16–22 | 3 per lip + 2–3 outside | 16 [V], the rest by eye |
| Nostril | 10 | 2–3 inward | [V] |
| Ear opening | 16 | 2 | [V] |

- First the eye and mouth loops, without connecting them to each other. Then the nose bridge–smile line–chin strip. The remaining gaps last.
- Equal edge counts on upper and lower lid, upper and lower lip.
- Places of 5-edge poles [V]: inner end of the brow, below the tear duct, cheekbone, temple, outer top and outer bottom of the mouth corner. 3-edge at the jaw angle.
- Do not put a pole on a fold; move it to a flat place that moves little. Do not build 6-edge poles. (The approved body has 30 of them at the finger bases, groin and soles; they caused no problem but it is not certain before bending.)
- Hold the lip edge and eyelid with `kilit`; relaxing ruins them.
- Eyes, teeth, tongue are separate objects; the form must be separated from them.

## Density reduction (3 edges to 1) [S]

Bottom edge `b0 b1 b2 b3`, top edge `t0 t1`, inside `i1 i2`:
`(b0,b1,i1,t0) (b1,b2,i2,i1) (b2,b3,t1,i2) (i1,i2,t1,t0)`

From 24 to 16: 3→1 in 4 places, 12 edges one to one. Place it in a region that does not bend: middle of the forearm, shin, back of the head. 2→1 cannot be closed with quads on its own; a gap to be filled with quads must have an even boundary.

## Props and ready-made routes

- Hard-edged prop: `blendwright:hard-surface` already builds a clean mesh; only UV and baking are needed here.
- Tube, strap: one lengthwise seam. Screw, rivet: unwrap one, copy the UV.
- Quad Remesher was not compared with this method. It can be used in a quick test; it does not guarantee the joint loop.
