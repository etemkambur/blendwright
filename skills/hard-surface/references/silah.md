# Weapons and attachments

The following is the core of a game project's weapon contract that also applies to other games.

## Bones

`Model(..., ek='Wpn_')`, pivot = center of the trigger hand's palm. Bone names contain no weapon name; the same names are used on all weapons.

| Bone | Note |
|---|---|
| `Slide` / `Pump` / `Bolt` / `Break` | Exactly one of them. The first three go back along local -Z; `Bolt` first rotates about Z; `Break` rotates about X at the hinge |
| `Mag` | +Y is the insertion direction, pulled toward -Y. The dropped magazine comes from the same function with `m.static` |
| `Trigger`, `Hammer`, `Selector` | Rotate about X |
| `SightFront`, `SightRear` | Scaled to zero when a sight is mounted |
| `Rail_Optic`, `Rail_Under` | Rail geometry is only here |
| `Socket_Optic`, `Socket_Muzzle`, `Socket_Mag`, `Socket_Under` | Mount points; `rot_x = 0` (except the magazine) |
| `Grip_R`, `Grip_L` | +Y is the axis the hand wraps |
| `Cover`, `Bipod`, `Stock` | Cover, bipod, folding stock; the rail and socket on a cover are children of `Cover` |

Melee: only `Root`, `Grip_R`, and `Grip_L` if needed; `rot_x=90` (+Y toward the tip, +Z toward the edge).

`HAREKET` example: `{'Slide': ((0, 0, -32), (0, 0, 0)), 'Trigger': ((0, 0, 0), (-14, 0, 0)), 'Mag': ((0, -85, 0), (0, 0, 0))}`

## Rail and attachments

- **Rail length follows from the attachment foot.** Forward / backward of the socket it must carry all feet; the socket need not be in the middle of the rail.
- Do not put a rail in the path of a moving part, or where a folding part or another attachment sits. Try a new rail position with **all** attachments (a bayonet collision showed up after approval).
- A rail that is always visible stays below the sight line: cast a ray from the eye to the top of the front sight. If that fails use a low rail (`rail(height=3)`), and if that fails too, hidden by default.
- The rear sight aperture and the top of the front sight are at the same height, above the rail.
- An attachment's pivot is on its mounting surface; it sits on the socket with zero offset.
- An attachment does not have to fit every weapon: do not force the one that does not fit, remove it from the compatibility table.
- Long magazine = a band repeated from the weapon's own magazine; do not stretch faces. On a curved magazine the translation is a rotation around the arc center.
- Scan the position of an attached part with the part's own vertices (`BVHTree.find_nearest`); a few hand-picked points miss the collision.

## Style (example project)

Between mid and high poly, not angular; no tape, rope or rust; no brand lettering or logos; no textures. In another project ask the user for the style.
