---
aliases: []
tags: [roblox, vfx, texture, vfx-research]
type: reference
last_updated: 2026-11-10
status: complete
---
# Tex03 Smoke Crown Flipbook

![[Tex03_SmokeCrownFlipbook.png]]

File: `Tex03_SmokeCrownFlipbook.png` (original copied unmodified from the supplied images). Category: **Flipbooks**. Also fits: Smoke and Clouds; Impact Textures.

## Measured (PIL, 2026-11-10)
| Property | Value |
|---|---|
| Resolution | 1024x1024 RGBA (png) |
| Alpha mean | 20/255 |
| Visible fraction | 0.08 |
| Mean luminance | 191 |
| Palette | Light gray cel tones, near-neutral |

## Visual analysis (Seen)
Cel-shaped smoke 'crown' silhouette, about 3x3 frames, fragmenting as frames advance. The RGB is near-neutral white/gray, so the shape is carried by alpha and the color comes from the emitter Color / ColorSequence.

## Usage
- Best for: Stylized smoke bursts, impact dust crowns, spawn puffs.
- PE / Beam / Trail / mesh: PE Grid3x3 flipbook (check layout in Studio, 3x3 is an estimate from the image). Ground-plane use needs a flat mesh.
- Notes: Hand-painted edges, crisp silhouette; pair with a soft blob (Tex09) underneath for depth.

## Link to Studio assets
Which Studio texture id (if any) equals this image is **unknown / not verifiable**: Roblox asset ids cannot be viewed from here. Similar looks are listed in [[Texture-to-VFX Index]] as "possible", never as a match.

## Related
[[Texture Library]] · [[Texture-to-VFX Index]] · [[VFX Index]]
