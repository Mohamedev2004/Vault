# Rigging Basics
## Steps
1. Apply scale/rotation on the mesh and the armature (Ctrl+A).
2. Build bones: Shift+A > Armature; extrude with E; name with .L/.R
3. Fix bone roll (Ctrl+R / Shift+N) so rotations are consistent.
4. Parent: select mesh, then armature, Ctrl+P > **With Automatic Weights**.
5. Test poses and fix weights in Weight Paint mode.
6. Add IK on legs/arms (IK constraint + pole target).

## Options
- **Rigify** for humanoid/animal control rigs
- **Simple custom rig** for props, creatures, Roblox exports
- **Roblox R15** naming if it needs to work with Roblox avatars

## Weight painting tips
- Normalize All, Clean, Limit Total (4 bones per vertex for games)
- Test extreme poses: knee/elbow at 120°, shoulders up
