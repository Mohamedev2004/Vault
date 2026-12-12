---
aliases: []
tags: [roblox, vfx, texture, vfx-research]
type: reference
last_updated: 2026-11-10
status: complete
---
# Tex06 Arc Slash Flat

![[Tex06_ArcSlashFlat.png]]

File: `Tex06_ArcSlashFlat.png` (original copied unmodified from the supplied images). Category: **Trails and Streaks**. Also fits: Impact Textures.

## Measured (PIL, 2026-11-10)
| Property | Value |
|---|---|
| Resolution | 1024x1024 RGBA (png) |
| Alpha mean | 10/255 |
| Visible fraction | 0.04 |
| Mean luminance | 227 |
| Palette | Pure white (lum 227), hard edge |

## Visual analysis (Seen)
Crescent arc slash, flat white, sharp edges. The RGB is near-neutral white/gray, so the shape is carried by alpha and the color comes from the emitter Color / ColorSequence.

## Usage
- Best for: Fast slash flash, shock arc highlights.
- PE / Beam / Trail / mesh: Same as Tex05; best as a one-frame flash (Life 0.1-0.2) over a glow layer.
- Notes: Hard edge alias at small size: scale up or add a soft layer.

## Link to Studio assets
Which Studio texture id (if any) equals this image is **unknown / not verifiable**: Roblox asset ids cannot be viewed from here. Similar looks are listed in [[Texture-to-VFX Index]] as "possible", never as a match.

## Related
[[Texture Library]] · [[Texture-to-VFX Index]] · [[VFX Index]]
