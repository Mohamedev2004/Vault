---
aliases: []
tags: [roblox, vfx, texture, vfx-research]
type: reference
last_updated: 2026-11-10
status: complete
---
# Tex10 Smoke Ring

![[Tex10_SmokeRing.webp]]

File: `Tex10_SmokeRing.webp` (original copied unmodified from the supplied images). Category: **Smoke and Clouds**. Also fits: Impact Textures; Masks and Alpha Textures.

## Measured (PIL, 2026-11-10)
| Property | Value |
|---|---|
| Resolution | 1024x1024 RGBA (webp) |
| Alpha mean | 40/255 |
| Visible fraction | 0.26 |
| Mean luminance | 254 |
| Palette | Pure white, transparent center |

## Visual analysis (Seen)
Hollow donut-like smoke ring with a dark center. The RGB is near-neutral white/gray, so the shape is carried by alpha and the color comes from the emitter Color / ColorSequence.

## Usage
- Best for: Rings, portals, expanding shock ring, halo.
- PE / Beam / Trail / mesh: PE with Size growth 0 to large and fade; flat mesh version for ground rings. If Roblox rejects webp on upload (check current docs), convert to PNG first.
- Notes: The empty center gives depth: stack with a filled blob.

## Link to Studio assets
Which Studio texture id (if any) equals this image is **unknown / not verifiable**: Roblox asset ids cannot be viewed from here. Similar looks are listed in [[Texture-to-VFX Index]] as "possible", never as a match.

## Related
[[Texture Library]] · [[Texture-to-VFX Index]] · [[VFX Index]]
