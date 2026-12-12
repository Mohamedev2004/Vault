---
aliases: [Texture Reference Map]
tags: [roblox, vfx, texture, mapping, reference-library]
type: reference
last_updated: 2026-11-10
status: complete
---
# Texture ↔ VFX reference map

Which texture serves which component of the effects studied (the three reference pages, the 7 showcase videos, and the user's measured Studio effects). "Measured" rows come from the earlier Studio analysis; "Proposed" rows are **my recommendations**, untested.

## Reference pages
| Effect | Component | Texture (source) | Config | Status |
|---|---|---|---|---|
| Wispy Magical Orb | AOE ring | painted ring+swirl (`...paintedtextures...`) | PE or ring mesh, scale up, fade; white tint | Seen texture, config Proposed |
| | flare burst | starburst (same sheet) | PE, LE 1, life 0.2 s | Proposed |
| | residue | soft cloud (same sheet) | PE, normal blend, slow rotate | Proposed |
| | dissolve/offset | `...dissolvemap-and-offset...` | scrolled on mesh/beam (no shader in Roblox) | Proposed |
| Stylized Waterfall | water body | `...seemless-stylizedwater...` | Beam, Wrap, TextureSpeed 1 | Proposed; same idea Measured in [[Waterfall Variants]] |
| | foam/splash | `...tx-water-foam...` | Beam + flat PE at base | Proposed |
| Impact Circle (Margacz) | impact ring/decal | made in Substance Designer (video not watched) | PE `FacingCameraWorldUp` or decal | Not documented |

## Packs → effect type
| Effect | First choices |
|---|---|
| smoke / clouds | Kenney smoke_01-10; flipbooks 13, 16 ([[Supplied Flipbooks 12-16]]) |
| fire | flipbook 12, 16; Kenney flame_05-06, fire_01-02, muzzle_* |
| energy / lightning | Kenney spark_01-07; DAVFX Swirl_*, Sphere_* |
| impacts | DAVFX Flash_*, Crack_*, Shockwave_*; Kenney circle_*, dirt_*, scorch_* |
| explosions | flipbook 16 + DAVFX Shockwave + Kenney smoke_09/10 |
| magic / auras | Kenney magic_*, light_*, star_*; DAVFX Swirl |
| trails / slashes | Kenney slash_*, trace_*, twirl_*; DAVFX Trail_1-2 |
| sparks | Kenney star_*, spark_*, flipbook 14, 15 |
| distortion | none in the packs (no normal/flow maps) |
| radial / environmental | DAVFX Shockwave/Swirl; Kenney Foliage sprites |

## Measured Studio effects ↔ candidate textures
| Place effect | Layer | Candidate here | Notes |
|---|---|---|---|
| [[Parry and Collide]] | MainFlare | DAVFX Flash_1-3 | hot frame, squash |
| | Shard / ShardSmaller | Kenney trace_*, flipbook 14 | gravity, VelocityParallel |
| | Wind1/2 | DAVFX Shockwave_3-5 | faint rings |
| [[Portal]] | outline / swirl / darkout | Kenney light_*, DAVFX Swirl_1-6 | darkout = dark swirl at ZOffset -1.1 |
| [[Sourcing Auras]] | aura Grid4x4 | flipbooks 12/16 | tint per color |
| [[Waterfall Variants]] | beams | b5QVLg textures | binary masks |

See also [[Texture-to-VFX Index]] (the Studio texture library).

## Related
[[VFX Knowledge Index]] · [[Texture Library]] · [[Source Tracking]]
