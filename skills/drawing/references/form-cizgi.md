# Form, perspective, line

Example: `scripts/ornek_cizgi.py`.

## Camera
- `Kam(W,H,goz,hedef,fov)` perspective, `Kam(W,H,goz,hedef,olcek=px/birim)` orthographic (`goz` eye, `hedef` target, `olcek` scale in px per unit).
- fov 24-35 for props. Wide angle (60 and up) only for environments.
- `K.sigdir(P,.08)` fits the object into the frame. `K.ufuk()` gives the horizon row: if it is outside the frame the camera looks from very high; no problem for a prop, a problem for an environment.

## Which form
| Part | Function |
|---|---|
| Crate, plate, block | `kutu` |
| Barrel, wheel, bottle, ring: anything with an axis | `torna(a, yön, [(yükseklik, yarıçap[,1=keskin])])` |
| Axe blade, knife, side plate: flat but free outline | `levha(p2, kalınlık, pah=, pahk=)` |
| Handle, rope, cable, wrapping | `tup(omurga, yarıçap)` |
| Body, cloth, fur, rock: fusing | `Hacim` + `kon`, `elips`, `zincir`, `kes`, `kusak`, `ag` |

On a round profile such as a belly give 15-20 points; with three points it is angular.

## Line
- Types: `dis` (nothing behind), `siluet`, `ic` (sharp edge), `temas` (contact), `detay`.
- Weight: outer 4-6.5 px on a 1000-1500 px picture. Inner line 25-35% of that.
- `derin=.45` thins distant lines. `isik_guc=.45-.7` thins the light side.
- Tapering only at an open end; where parts join it stays thick. `agirlik` does this.
- For the ground line a separate buffer `sahne(P+[zemin])`: derive lines only from the buffer of `P`.

## Did not hold
- Making a bevel by offsetting the polygon inward: at a sharp corner the surface flips. `levha` uses a distance field.
- Drawing a thick line with short pieces: the joints look like beads. `vurus` draws a single closed shape.
- On touching small objects (a pile of cannonballs) short broken lines still remain at the contact.
