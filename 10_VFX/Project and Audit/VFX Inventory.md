---
aliases: [VFX Inventory]
tags: [roblox, vfx, vfx-research, inventory]
type: reference
last_updated: 2026-11-10
status: complete
---
# VFX Inventory

**Measured 2026-11-10** via Studio MCP (Edit mode), place "VFX trying" (placeId 104869107043431). Read-only.

## Totals
265 ParticleEmitters, 70 Beams, **0 Trails, 0 MeshParts, 0 Lights, 0 Sounds**, 5 SpecialMeshes (R6 head meshes, no ids).

## By container
| Container | Content | PE | Beam | Note |
|---|---|---|---|---|
| Workspace.AuraVFX | R6 dummy + VFXPart | 46 | 2 | [[AuraVFX]] |
| Workspace.sourcing | 4 TemplateR6 | 144 | 32 | [[Sourcing Auras]] |
| Workspace.WaterfallVariants | 3 waterfall Parts + children | 45 | 36 | [[Waterfall Variants]] |
| Workspace.portal | Part + 2 Attachments | 14 | 0 | [[Portal]] |
| Workspace.Parry | Part, disabled | 7 | 0 | [[Parry and Collide]] |
| Workspace.Collide | Part, disabled | 9 | 0 | [[Parry and Collide]] |
| Workspace.Baseplate / Terrain / Camera | scene | 0 | 0 | 371 Decals with empty Texture live in `DO_NOT_REMOVE_ForgeTextureCache` (Forge preload cache) |
| ReplicatedStorage | `EmitModule` (ModuleScript, 903 lines) | - | - | not modified |
| StarterPlayerScripts | `StylizedWaterfallController` (LocalScript, 227 lines) | - | - | [[StylizedWaterfallController]] |
| ServerStorage | checked: no VFX found | - | - | Unknown if empty of other content; not itemized |

Mesh content: the five SpecialMeshes are `Head` meshes (scale 1.25) in the R6 dummies. No mesh-based effects exist ([[Mesh Based Effects]]).

## Decal cache
371 Decals, all empty Texture, parent `DO_NOT_REMOVE_ForgeTextureCache` (360 on Terrain). Forge uses them to preload textures; only 3 unique textures.

## Sounds
0 found. If sounds exist outside the scanned containers: unknown.

## Related
[[VFX Index]] · [[Texture-to-VFX Index]] · [[Scripts and Implementation]]
