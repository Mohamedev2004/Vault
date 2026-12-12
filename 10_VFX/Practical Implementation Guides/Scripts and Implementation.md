---
aliases: [Scripts and Implementation]
tags: [roblox, vfx, vfx-research, luau, script]
type: reference
last_updated: 2026-11-10
status: complete
---
# Scripts and Implementation

**Measured 2026-11-10.** Only two scripts in the place:

| Script | Type | Lines | Role |
|---|---|---|---|
| `ReplicatedStorage.EmitModule` | ModuleScript | 903 | Forge-generated: `shared.vfx` with `init`, `emit`, `deinit`. Reads timing attributes. **Not modified or reproduced.** |
| `StarterPlayer.StarterPlayerScripts.StylizedWaterfallController` | LocalScript | 227 | [[StylizedWaterfallController]] |

No Scripts inside any effect model, no remotes, no Sounds, no server-side logic. Security: nothing to validate; effects are client visuals.

## Usage pattern (from earlier demos, Measured)
Template as Attachment/Part in `ReplicatedStorage` (StreamingEnabled is on, client needs it there) -> clone to target -> `vfx.emit(clone)` -> destroy after the effect ends. Examples: [[VFX_Demo3_SwordHit]], [[VFX_Demo4_FireSpecial]].

## Related
[[VFX Index]] · [[Animation and Timing]] · [[VFX_Master_Project]]
