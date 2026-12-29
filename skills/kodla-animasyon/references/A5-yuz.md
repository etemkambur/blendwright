# A5 · Face

**Not tried on a real face** (the body has no head). The code in the notes was run on a sphere with 4 simple shape keys.

## Tested (sphere, "merhaba" (hello) and one blink, 24 fps)

- `viseme_izi`, `kirpma`, `iz_yaz`, `sekil_ekle`: ran without errors. Jaw 0 on the `m` and `b` frames.
- The `4a(1-a)` driver for the halfway shape of the blink gave the correct value.
- FBX, single clip route (both NLA options off): 4 shapes went through, the face clip came out.
- **FBX, an NLA strip placed only on the Key block: no clip came out.** If the face is to be a separate clip, give it its own FBX.

## Bug found in the code from the notes

`iz_yaz`, called from inside `driver_pisir`, makes **all** curves `LINEAR`; the blink and jaw curves changed by up to 0.09. When baking, change the type only of the driven channels, or bake to every frame at the start.

## Numbers from the notes (not tried on a face)

| Event | Frames (24 fps) |
|---|---|
| Blink | 2 close · 1-2 hold · 4 open |
| Eye saccade | 1, then hold |
| Mouth shape | one every 2-4 frames |
| p, b, m | lips fully closed for at least 1 frame |
| Jaw | 1-2 big peaks per sentence, the rest 0.15-0.4 |

Order: expression → blink → gaze → jaw → letters. Shapes at half value.

**Not tried:** ARKit 52, automatic lip sync from an audio file, corrective shapes, export together with a body clip, `blendShape` in Unity.
