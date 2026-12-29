# G5 · Motion and simulation

**Tool:** `hareket.py` → `bayrak_agaci` (formula, loop), `yayilma_agaci` (Simulation Zone). **Tried:** flag: difference between frame 1 and 49 is 0 mm; spreading: triangle count constant on all frames (6288).

- Try a formula first. Do not set up a simulation for a job a formula can do: no scrambled frame reads, cache or baking trouble.
- Seamless loop: `açı = fract((kare−1)/N)·2π` (angle from frame); walk the noise around a circle in 4D (cos, sin). Do not crossfade two noises, the motion dies in the middle. The clip is 1..N; if N+1 is played, one frame stutters.
- In a simulation the frames advance from 1 **in order** (`ilerlet`). If you jump straight to frame 30 it comes out nearly empty.
- Speed, growth and birth are multiplied by **Delta Time**.
- If state is to be kept per point, store it as an attribute; a single value makes all points the same age.
- `frame_end` is set before the simulation. `pisir_sim` before saving.
- Keep the point count constant when going to the game (required for VAT, bones, shape keys).

**Not tried:** spring/collision simulation, cloth, liquid, Alembic.
