# Export to Unity

`disa_aktar(r, klasor)` writes two kinds of files. The settings were verified in Unity 6000.6 and Blender 5.3.1 with the weapons of a game project.

| | With skeleton `SK_<Ad>.fbx` | Without skeleton `SM_<Ad>_*.fbx` |
|---|---|---|
| Blender `bake_space_transform` | off | on |
| Unity Animation Type | **Generic**, Avatar None | None |
| Unity Bake Axis Conversion | **off** | off |
| Bone axis | Y / X, no leaf bones | – |

- **Direction:** Blender -Y → Unity +Z, Blender +X → Unity -X. Every bone's local +Z points forward, +Y up.
- If Bake Axis Conversion is on, the model turns 180°. If Animation Type is None, the bones are not bound.
- `_LOD0` / `_LOD1` names build the `LODGroup` automatically.
- Map materials to the project palette by name (`ModelImporter.AddRemap`). Give your project's prefix up front: `palet(on='MAT_Game_')`. After import look for unmapped materials.
- To hide a part, scale the bone to zero (magazine, sight).

**Extra meshes (glass):** `disa_aktar(r, klasor, ek=[cam])` puts them into the `SK_` file as children of the rig; an object without a parent is parented to the rig. A name without an LOD suffix stays outside the `LODGroup`, so it is drawn at every distance (not tried in Unity).

## Check after import

1. Root without rotation, scale 1; front end toward +Z. Print the world position and the `forward` / `up` direction of one socket.
2. Triangle count: Unity drops zero-area triangles, it can come out a few dozen short of Blender. Write the test against the Unity number.
3. If the FBX changed, scan the prefabs for `null`: a removed node leaves an empty entry in the `LODGroup`, a reparented bone leaves an empty script field.
4. Do not write directly over an approved FBX: export to a temporary folder, copy only what changed (`.meta` and GUID are kept).
5. Reopen the `.blend` right before committing and verify the triangle count; an open Blender may have saved its old state on top.

A scene with embedded textures or a deep hierarchy needs a different recipe; that recipe is not in this skill.
