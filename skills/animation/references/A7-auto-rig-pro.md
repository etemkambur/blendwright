# A7 · Animation with Auto-Rig Pro (NOT TRIED)

This skill's tables write to blendwright:rig's flat skeleton. **None of it was tried** on an ARP rig. What follows is from the notes, and in the notes it was read from the add-on code.

- An operator called from code with `'EXEC_DEFAULT'` skips the window; the frame range can stay 0-10. Give the range explicitly.
- **Button name and operator name are reversed:** "Bake FK > IK (Arm)" = `pose.arp_bake_arm_ik_to_fk`.
- `ik_fk_switch`: 0 = IK, 1 = FK. Controls: root motion `c_traj`, whole body `c_root_master.x`, foot `c_foot_ik`, pole `c_leg_pole`, arm `c_arm_fk` / `c_forearm_fk`.
- Mixamo mapping: preset `mixamo_fbx_ik` (arms FK, legs IK). In `mixamo_fk` the spine is shifted by one.
- Redefine Rest Pose with Preserve on: done once, all clips benefit.
- On export, write `act['arp_export'] = False` on actions you do not want; an untagged one is exported.
- In NLA mode all layers become one clip; do not use it for multiple clips.

**If you want to carry the same table to ARP:** `Karakter.kur` gives the bone positions in armature space; instead of `yaz` you need a function that writes to the ARP controls. Measure the axis and rest pose difference on a single bone first.
