---
aliases: []
tags: [roblox, vfx, texture, vfx-research]
type: reference
last_updated: 2026-11-10
status: complete
---
# Tex11 Solid Smoke Blob

![[Tex11_SolidSmokeBlob.png]]

File: `Tex11_SolidSmokeBlob.png` (original copied unmodified from the supplied images). Category: **Smoke and Clouds**. Also fits: Particle Textures.

## Measured (PIL, 2026-11-10)
| Property | Value |
|---|---|
| Resolution | 1024x1024 RGBA (png) |
| Alpha mean | 45/255 |
| Visible fraction | 0.24 |
| Mean luminance | 254 |
| Palette | Pure white, firm edge |

## Visual analysis (Seen)
Solid bright smoke blob with a sharper silhouette than Tex09. The RGB is near-neutral white/gray, so the shape is carried by alpha and the color comes from the emitter Color / ColorSequence.

## Usage
- Best for: Heavy smoke, cartoon puff, mass layer.
- PE / Beam / Trail / mesh: PE normal blend for opaque-looking puffs; with dark Color to make a shadow layer.
- Notes: Fewer soft pixels: reads as hand-drawn, may look stamped if every particle is the same size.

## Link to Studio assets
Which Studio texture id (if any) equals this image is **unknown / not verifiable**: Roblox asset ids cannot be viewed from here. Similar looks are listed in [[Texture-to-VFX Index]] as "possible", never as a match.

## Related
[[Texture Library]] · [[Texture-to-VFX Index]] · [[VFX Index]]
