# A4 · Secondary motion: hair, straps, tail

## Tested: `kemik_zinciri` + `yayla`

A spring-damper simulation runs frame by frame, the result becomes bone keys; no physics needed in Unity. Order: build the chain → bind the skin → `Karakter` → `pisir` → `yayla`. The spring comes **last**: baking the clip again erases the spring.

| | Loop | Action |
|---|---|---|
| hair `hz` (root to tip) | 4.5 · 4 · 3.5 · 3.5 | 6 · 5.5 · 5 · 5 |
| hair `sonum` (damping) | 0.65 | 0.75 |
| strap `hz` / `sonum` | 5 / 0.6 | 5 / 0.6 |
| `tavan` (limit, degrees) | 35-45 | 35-45 |
| `agirlik` | 0.3 | 0.3 |

- Loop closure: after a 4-lap pre-roll the difference between two laps is 0.0°.
- Largest swing: walk 4-8°, run 9-33°, punch and jump 32-45°. **In action it hits the limit**; if you want it calmer raise `hz`, do not lower the limit (the limit stops hard).
- `carpis` (collision) capsules are required: without them the hair goes into the back. Make the radius the half thickness of the body at that place.
- `hz` should decrease from root to tip; the tip arrives late.
- Delay without a spring (chest, shoulder, elbow, wrist, head) is in the table with `gec=`: hips 0, chest 1-2, upper arm 3, elbow 4-5.

**Written in the notes but did not hold:** 4 Hz and 0.5-0.7 damping were good for walking, whipped around in a punch.

**Not tried:** transferring a cloth simulation to bones, muscle jiggle, a real hair mesh (tried only with a tube), a runtime spring in Unity.
