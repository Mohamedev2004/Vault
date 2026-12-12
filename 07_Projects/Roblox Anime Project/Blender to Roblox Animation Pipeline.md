# Blender to Roblox Animation Pipeline
> [!warning] To verify
> Fill this in from **our own test in Level 0**. Settings marked ✅ have been tested by us.

## Toolchain
| Tool | Role | Status |
|---|---|---|
| Blender 5.3 + Blender MCP | Modeling, rigging, animation; Claude drives it live | ✅ |
| Roblox Studio + Studio MCP (`Roblox_Studio`) | Import, build the map, run Luau, playtest, save | ✅ registered |
| Python + numpy + Pillow | Texture generation (zone builder) | ✅ |
| roblox-biome-zones skill | 20-biome map | ✅ installed |

## Rig options
| Option | Pros | Cons |
|---|---|---|
| R15 (standard Roblox avatar) | Works with player avatars, many tools | Blocky limits, 15 parts |
| Custom skinned rig | Full anime proportions, hair/cloth bones | Needs custom character setup in game |

## Steps (draft)
1. Import the R15 rig into Blender (or use our custom rig).
2. Animate in Blender. Keep the root in place; frame rate 30 fps (Roblox runs at 30–60).
3. Bake the action (Pose > Animation > Bake Action, Visual Keying, Clear Constraints).
4. Export FBX: Selected, Armature + Mesh, Add Leaf Bones off, Bake Animation on.
5. In Studio: Animation Editor > Import > from FBX, onto the matching rig.
6. Set easing, priority (Action for attacks), loop flag; publish and get the AnimationId.
7. Test in game with hitstop and VFX.

## Sword on R15
- The sword is its own part, attached by a **Motor6D** (RightHand → Handle) so it can be animated independently (spins, sheathing, hand switching).
- In Blender the sword is a bone under the RightHand bone with the same name as the Motor6D.
- In game, the script creates the Motor6D when the sword is equipped.

## Known limits
- Bone **scale** is not supported in Roblox animations.
- Animation priority: Core < Idle < Movement < Action (Action1–4)
- Keep names identical between Blender bones and Roblox joints.

## Our tested settings
> [!warning] 2026-12-09: don't use Studio's FBX animation import for our clips
> It misread the rig's bone axes and units: joints came in 90–180° off and the hips moved 100× too far, so the walk played broken. It only looked fine on the wave because the wave barely moves.
>
> **Use `Desktop\bloxdev\R15\to_roblox.py` instead:**
> 1. `blender -b <clip>.blend --python to_roblox.py -- <Name> <loop 0|1> <Priority>`
> 2. It writes `<Name>_roblox.lua`. Run that with the Studio MCP and it builds the KeyframeSequence directly.
>
> **The maths:** Pose.CFrame is the child's rotation relative to its parent, in rest-pose world axes. Blender → Roblox axes: (−x, z, y).
>
> **Checking it:** compare limb *directions*, not part positions. Avatars have different proportions from the block rig.
>
> **Testing on the player:** use `KeyframeSequenceProvider:RegisterKeyframeSequence` for a temporary ID, set it on the `Animate` script's walk/run, then restart `Animate` (it only reads its IDs when it starts).

✅ 2026-12-09: R15 wave imported into Studio's Animation Editor (Import > From FBX Animation) and played correctly.
- **Rig:** `Desktop\bloxdev\R15\R15_Rig.blend`, built by `build_r15_rig.py` from Studio's R15 Block Rig.
  - Joints are read from the AnimationConstraint rig attachments (the new R15 has no Motor6Ds).
  - Bones are named exactly like the parts, with `HumanoidRootPart` as the root and `LowerTorso` under it.
- **Units:** 1 Blender unit = 1 stud. Front −Y, character right = −X. 30 fps.
- **Export (FBX):**
  - selected armature only
  - Add Leaf Bones **off**
  - Only Deform Bones off
  - Bake Animation on, with force start/end keys
  - no NLA, no all-actions
- **Bodily motion:** dip the hips with `LowerTorso` location, never `HumanoidRootPart`. Re-solve the legs **every frame** from the eased hip height, or the feet slide between keys.
- **Block clipping:** R15 arms pivot at the torso corner, so above about 110° the upper arm swings into the head. Keep raised arms at 100–105° and get the height from the forearm. `make_wave.py` has a per-frame overlap check (BVH arm vs head); copy it into every clip.
- **Example clip:** `make_wave.py` → `R15_Wave.fbx`, 60 frames. It uses anticipation, overshoot and settle, head/hand overlap (+2 frames) and a knee dip.
