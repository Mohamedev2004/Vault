---
aliases: [VFX Index, VFX Research]
tags: [roblox, vfx, vfx-research, index]
type: index
last_updated: 2026-11-15
status: complete
---
# VFX Index (VFX Research hub)

Reverse-engineering of the place "VFX trying" (placeId 104869107043431), read-only, Measured 2026-11-10 with Studio MCP, plus 10 supplied textures.

## Effects
- [[AuraVFX]] · [[Sourcing Auras]] · [[Portal]] · [[Parry and Collide]] · [[Waterfall Variants]] · [[StylizedWaterfallController]]

## Analysis
- [[VFX Inventory]] · [[ParticleEmitter Analysis]] · [[Beam Analysis]] · [[Trail Analysis]] · [[Mesh Based Effects]]
- [[Color Palettes]] · [[Animation and Timing]] · [[Scripts and Implementation]]
- [[Visual References]] · [[Comparative Studies]]

## Textures
- [[Texture Library]] · [[Texture-to-VFX Index]]

## Tutorials
- [[VFX Tutorials]]

## Earlier VFX notes (kept in place)
[[VFX_Master_Project]] · [[VFX_Stage1_Audit]] · [[VFX_Demo2_CosmicAura]] · [[VFX_Demo3_SwordHit]] · [[VFX_Demo4_FireSpecial]]

## Limits
Texture assets known only by id; no Trails or meshes exist; Parry/Collide not screenshotted; Studio UI panels cannot be captured. See [[Visual References]].

## Reference VFX and settings (2026-11-12)
Reverse-engineering of `UNSORTED_OS_RESOURCES.rbxl`: 685 effects, 2,318 textures, every layer's settings. Start at [[reference vfx and settings]], then [[RVS Effect index]] and [[RVS Texture index]]. Thirteen water models built from these effects, on a white → azure → royal blue ramp: [[Water combo recreation]]. How the Tornado is built (scrolling beam rings + spinning disc particles, no scripts): [[Tornado breakdown]]. Five mesh-based tornado bursts recreated from a reference video, plus a green merged one, a green one made of line-art stroke meshes (Zeri's FXs), a mint whirlwind replicated from a second reference video and the rule for keeping overbright colours saturated: [[Tornado burst recreation]]. The mint whirlwind as a click-to-cast ability in the place "VFX" (server-checked remote, whirlwind travelling 25 studs, aura of sparkles, rings and a small wind cone, every setting and texture, the three scripts): [[Mint whirlwind cast]].

## Movement VFX through VFX Forge (2026-11-15)
Landing dust, slide trail and the four vault beats for a parkour game, fired on each client from the replicated animation tracks through the Forge `EmitModule` (`shared.vfx.emit`), with what the EmitModule does at runtime and how to capture bursts in Play: [[Movement dust and vault]].

## Resource assimilation (2026-11-10)
Texture packs, reference pages, showcase videos, mesh/particle/color guides: start at [[VFX Knowledge Index]] and [[VFX Complete Knowledge and Workflow Guide]].
