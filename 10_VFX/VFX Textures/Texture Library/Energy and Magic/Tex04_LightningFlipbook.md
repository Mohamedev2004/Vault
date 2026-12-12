---
aliases: []
tags: [roblox, vfx, texture, vfx-research]
type: reference
last_updated: 2026-11-10
status: complete
---
# Tex04 Lightning Flipbook

![[Tex04_LightningFlipbook.png]]

File: `Tex04_LightningFlipbook.png` (original copied unmodified from the supplied images). Category: **Energy and Magic**. Also fits: Flipbooks.

## Measured (PIL, 2026-11-10)
| Property | Value |
|---|---|
| Resolution | 1024x1024 RGBA (png) |
| Alpha mean | 3/255 |
| Visible fraction | 0.03 |
| Mean luminance | 236 |
| Palette | Almost white (lum 236), very thin strokes |

## Visual analysis (Seen)
Thin zig-zag lightning bolts, about 4x4 frames, bolts thin out to a soft glow at the end. The RGB is near-neutral white/gray, so the shape is carried by alpha and the color comes from the emitter Color / ColorSequence.

## Usage
- Best for: Electric arcs, magic sparks, portal lightning.
- PE / Beam / Trail / mesh: PE Grid4x4 with short Life (0.3-0.45) and LightEmission 1 or higher; Beam only if one frame is cropped (not tileable).
- Notes: Very low coverage: needs Brightness above 1 or big Size to read. Matches the style of AuraVFX ElectricityHint (id unverified).

## Link to Studio assets
Which Studio texture id (if any) equals this image is **unknown / not verifiable**: Roblox asset ids cannot be viewed from here. Similar looks are listed in [[Texture-to-VFX Index]] as "possible", never as a match.

## Related
[[Texture Library]] · [[Texture-to-VFX Index]] · [[VFX Index]]
