---
aliases: [Parry, Collide]
tags: [roblox, vfx, vfx-research, impact, combat]
type: reference
last_updated: 2026-11-10
status: complete
---
# Parry and Collide (impact bursts)

**Measured 2026-11-10.** Two Parts with burst emitters, all `Enabled=false` and driven by attributes `EmitCount` and `TimeScale_Duration=0.1`.
- `Workspace.Parry` at (-53, 0.5, 3.2): 7 PEs, gold palette `ffdd1d / ffbc20`.
- `Workspace.Collide` at (-10, 0.5, -3.2): 9 PEs, pale gold `ffe6a6 / ffcb90`.

**Screenshots: not captured.** The emitters are disabled and emit only via EmitModule; a stage-and-freeze needs a temporary clone. Not done to keep the place unmodified; the layer structure below is from properties only.

## Parry
| Layer | Texture id | Key values |
|---|---|---|
| MainFlare | 85197623876652 | ffdd1d, Squash to -1.762, EmitCount 3 |
| BallFlare | 139538485144163 | Size 0.7 to 4, EmitCount 1 |
| Shard | 7016382152 | ffbc20, EmitCount 16, Speed 7-15, Accel (0,-5.686,0), VelocityParallel |
| ShardSmaller | 115794685178095 | unknown |
| Wisp | 71062251154567 | EmitCount 14 |
| BallFlare2 | 89350135063983 | EmitCount 3 |
| Rainbow | 125818113736006 | white, LE 0, Transparency 0.812 to 1 |

## Collide
| Layer | Texture id | Key values |
|---|---|---|
| MainFlare | 104982335244139 | palette ffe6a6 |
| BallFlare | 139538485144163 | LightInfluence 1 (same asset as Parry) |
| Shard | 99641878228511 | Squash 0.8 to 3, EmitCount 24, Speed 14-23 |
| ShardSmaller | 97343955876878 | Speed 16-40, Drag 15 |
| Wisp | 123109611510082 | ffcb90, Brightness 12 |
| BallFlare2 | 137126959384625 | unknown |
| Rainbow | 116649433650813 | unknown |
| Wind1 | 109234541985377 | EmitCount 5 |
| Wind2 | 117495855758577 | unknown |

## Anatomy of the impact (Inferred from property structure)
Flare (hot frame) -> ball flare (bloom) -> shards (fast directional, gravity) -> smaller shards (high drag, short) -> wisp (trailing) -> rainbow (prismatic accent, near-transparent) -> wind (shock puff, Collide only). Timing: all inside ~0.1-0.6 s.

## Related
[[VFX Index]] · [[VFX_Demo3_SwordHit]] · [[Animation and Timing]] · [[Comparative Studies]] · [[VFX Tutorials]]
