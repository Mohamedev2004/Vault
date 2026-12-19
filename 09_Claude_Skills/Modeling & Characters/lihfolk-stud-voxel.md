---
area: Modeling & Characters
source: "Pack: LihFolk Stud Voxel Pack (Downloads, 2026-12-15)"
slash: "/lihfolk-stud-voxel"
tags: [claude-skill]
---
# lihfolk-stud-voxel
**Area:** [[Skills MOC#🧱 Modeling & Characters|Modeling & Characters]] · **Source:** [[LihFolk Stud Voxel Pack]]

## What it does
Builds stud/LEGO-style voxel models for Roblox in headless Blender.
- **Box rig**, for cute critters and pets: bones plus clips exported to Luau.
- **Brick pipeline**, for bosses, mobs, machines, vehicles, buildings, props and terrain: a skinned `.glb`, each piece under 20k triangles.

It ships 25 examples that rebuild exactly, each boss with its concept sheet.

## How to use it
- Ask in plain words, for example "make a stud voxel capybara pet like the fox" or "make a lava komodo boss like the rhino".
- Or type `/lihfolk-stud-voxel` once it's installed.
- It always copies the closest example. Name one if you know it.

## File
`~/Documents/vault/08_Resource_Packs/LihFolk Stud Voxel Pack/lihfolk-stud-voxel/SKILL.md` (vault copy). **Installed** at `~/.claude/skills/lihfolk-stud-voxel` on 2026-12-15 from Downloads "lihfolk-stud-voxel 2" (the newer copy with INSTALL.md); the install test rendered the Oak prop with RIG_OK.

## My notes
- **Install (2026-12-15):** Downloads had two folders, "lihfolk-stud-voxel" and "lihfolk-stud-voxel 2". They are the same skill (same name, same SKILL.md, scripts and Roblox modules); "2" is the newer superset (adds INSTALL.md, built `out_*` prop examples, a refreshed stud image). Only one can be installed, so "2" is the one at `~/.claude/skills/lihfolk-stud-voxel`. Requirements on this Mac: Blender 5.3.1, numpy 2.0.2, Pillow 11.3.0, all OK.
- **macOS runner:** the pack's `.ps1` scripts are Windows-only. Box rig: `~/Documents/Animals/build2.sh`. Brick pipeline: `~/Documents/Animals/brick/run_brick.sh <model.py> [views]` (same steps as `run_brick.ps1`: Blender render, `post_glow.py`, `brick_sheet.py`). The rhino example rebuilds on the Mac in ~85 s (70k bricks, 15 bones, 27k tris).
- **Copying a brick example outside the skill:** fix its `sys.path.insert(...)` to `~/.claude/skills/lihfolk-stud-voxel/scripts` and set `STUD_PNG` to the absolute `assets/roblox_square_studs.png`; both are relative to the example's own folder otherwise.
- **Box rig vs brick pipeline (Slash for Animals):** zones 1-3 v3 animals use the box rig (plain Parts, SmoothPlastic, Motor6D clips, no uploads). The brick pipeline gives far more detail: fine bricks, a real square stud on every brick, sculpted anatomy (sd_ell + smin), fur/feather textures, toes. Costs: output is a skinned `.glb` that must be imported with Studio's 3D Importer (uploads mesh assets to the account, moderation), the animator must drive Bones instead of Motor6Ds, and builds take longer. Small animals gain less than big ones.
- **Scale:** the brick export is fixed at 2.5 studs per brick; size the model in Studio (Model:ScaleTo) to the v3 target height. Our rule: height_bricks = clamp(5 x target studs, 28, 70).
- **For pets, drop the boss rules:** no glow, no menacing styling; natural colours, real proportions (see [[Gameplay Reference - Animal Sizes]]).
- 2026-12-15: the user chose to rebuild all 20 zone 1-2 animals with the brick pipeline. See [[Brick Pipeline Animals]].
- This is the method for the [[Animal Roster Proposal]] (Slash for Animals).

Back to [[Skills MOC]]
