---
aliases: [StylizedWaterfallController]
tags: [roblox, vfx, vfx-research, script, luau]
type: reference
last_updated: 2026-11-10
status: complete
---
# StylizedWaterfallController

**Measured 2026-11-10.** LocalScript, 227 lines, `StarterPlayer.StarterPlayerScripts.StylizedWaterfallController`. Read-only analysis; not modified.

## Behavior
- Only drives Models tagged `StylizedWaterfall` that have a `Configuration` child. **0 tagged instances exist**, and WaterfallVariants are plain Parts, so it is currently inactive.
- Visual-only, no remotes, no DataStore, no server calls (safe: nothing to exploit).
- Animates Beams by attribute `AnimRole`: FlowA, FlowB, Strokes, Edge, Glint, Back.
- Motion = sum of non-commensurate sines (`wave()`), so the pattern doesn't loop visibly. Updates at 30 Hz (`ANIM_STEP = 1/30`).
- Distance LOD: `LODNear 160`, `LODFar 400` -> lod 1 / 0.5 / 0, re-checked every 0.5 s.
- Preloads assets with `ContentProvider:PreloadAsync`.

## Attributes
- Configuration: FlowSpeed, Distortion, TransparencyVariation, HighlightIntensity, EdgeMotion, Intensity, Density, SplashIntensity, LODNear, LODFar.
- Beam: BaseTransparency, FadeIn, FadeOut, BaseWidth, BaseCurve, BaseSpeed, BaseBrightness, Phase, AnimRole.
- PE: BaseRate, BaseBrightness, Group ("Splash").

## To activate (suggestion, not done)
Wrap one waterfall in a Model, add tag `StylizedWaterfall` and a `Configuration`. Not done: the place must stay unmodified.

## Related
[[Waterfall Variants]] · [[Scripts and Implementation]] · [[Animation and Timing]]
