---
aliases: [ParticleEmitter Analysis]
tags: [roblox, vfx, vfx-research, particle]
type: reference
last_updated: 2026-11-10
status: complete
---
# ParticleEmitter Analysis

**Measured 2026-11-10**, 265 emitters across 6 effects, grouped by purpose.

## Patterns found
1. **Dark + glow pair** with the same texture: black/negative-LightEmission body under a violet/pink additive body ([[AuraVFX]] MainSmoke / Smoke2). Depth without extra assets.
2. **Negative LightEmission + high Brightness** (LE -1..-5, Brightness 5-250): a saturated hot core. Used in AuraVFX Things/Spec/Eye Fire, Portal debris. Brightness is a Studio property that multiplies color; values this high only work because LE is negative.
3. **Born small/invisible, grow, fade**: sizes like `0.044 -> 0.875 -> 1.837`, transparency starts 0.64 or 1 and ends 1. Prevents overlap blobs at the spawn point (also noted in [[VFX_Demo2_CosmicAura]]).
4. **Squash for streaks**: Squash +-1.5..3 with VelocityParallel/short Life makes flashes and shards (Portal shardwisp, AuraVFX 1/2, Parry/Collide Shard).
5. **ZOffset layering**: -1.1 (back) to +2 (front) controls draw order inside one effect.
6. **Flat ground layers**: ZOffset 0.001-0.002 + VelocityPerpendicular (waterfall base rings).
7. **Flipbooks**: Grid2x2 / 4x4 / 8x8 layouts used for aura (4x4), splash (2x2, 4x4, 8x8) and SmallParticle (2x2).
8. **Attribute-driven timing** (EmitCount/EmitDelay/EmitDuration/TimeScale_*): effects stay `Enabled=false` and EmitModule emits them. See [[Animation and Timing]].
9. **LightInfluence 0** everywhere except a few wind/flare emitters (1): effects glow regardless of lighting.
10. **Locked=true** on AuraVFX: emitters move with the part, not left behind in world space.

## Ranges seen
| Property | Range |
|---|---|
| Rate | 4 to 300 |
| Life | 0.05 to 2 s |
| Size peak | 0.36 to 32.6 |
| Speed | 0 to 171 |
| Drag | 5 to 15 |
| RotSpeed | +-420 to +-774 |
| Brightness | 3.5 to 250 |
| LightEmission | -5 to 1 |

## Flipbook use vs supplied textures
The supplied images are flipbooks/blobs of this style; see [[Texture Library]].

## Related
[[VFX Index]] · [[Color Palettes]] · [[Comparative Studies]] · [[Texture-to-VFX Index]]
