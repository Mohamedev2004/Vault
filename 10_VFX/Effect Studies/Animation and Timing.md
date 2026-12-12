---
aliases: [Animation and Timing]
tags: [roblox, vfx, vfx-research, timing]
type: reference
last_updated: 2026-11-10
status: complete
---
# Animation and Timing

**Measured 2026-11-10.**

## Continuous vs burst
- AuraVFX: continuous (Rate 4-50) with timed extras: `WindUpper3` EmitCount 15 / EmitDelay 7; `SomethingElseWind` EmitDuration 7; `Spec` EmitCount 15; `ThingGround` EmitCount 3.
- Parry/Collide: bursts, `Enabled=false`, EmitCount 1-24, `TimeScale_Duration 0.1`.
- Portal: continuous high rate (58-300), lives 0.25-1 s (flicker).
- Waterfalls: beams animate by TextureSpeed (0.6-5.993) and by [[StylizedWaterfallController]] at 30 Hz.

## Forge attributes
`EmitCount`, `EmitDelay`, `EmitDuration`, `TimeScale_Start`, `TimeScale_End`, `TimeScale_Duration`, `Size_BezierHandles`, `Transparency_BezierHandles`, `_vfxEditorGraphSize`. EmitModule reads them; the model contains no script.

## Lifetime scale
Flash 0.05-0.1 s; hit sparks 0.3-0.6 s; aura puffs 0.5-2 s; ground swirl 0.3-0.5 s (portal) .

## Rules
- Hot frame first (<0.15 s), then spread, then fade: see [[Parry and Collide]].
- Stagger layers with EmitDelay instead of separate scripts.
- Capturing bursts: stage-and-freeze with `TimeScale = 0` on a temporary clone (see [[VFX_Demo3_SwordHit]]).

## Related
[[VFX Index]] · [[Scripts and Implementation]] · [[VFX Tutorials]]
