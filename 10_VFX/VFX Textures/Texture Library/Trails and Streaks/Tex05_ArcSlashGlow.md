---
aliases: []
tags: [roblox, vfx, texture, vfx-research]
type: reference
last_updated: 2026-11-10
status: complete
---
# Tex05 Arc Slash Glow

![[Tex05_ArcSlashGlow.png]]

File: `Tex05_ArcSlashGlow.png` (original copied unmodified from the supplied images). Category: **Trails and Streaks**. Also fits: Impact Textures.

## Measured (PIL, 2026-11-10)
| Property | Value |
|---|---|
| Resolution | 1024x1024 RGBA (png) |
| Alpha mean | 13/255 |
| Visible fraction | 0.09 |
| Mean luminance | 147 |
| Palette | Gray core + white glow |

## Visual analysis (Seen)
Crescent arc slash with soft outer glow and gray cel shading inside. The RGB is near-neutral white/gray, so the shape is carried by alpha and the color comes from the emitter Color / ColorSequence.

## Usage
- Best for: Sword slashes, swipes, crescent waves.
- PE / Beam / Trail / mesh: PE with Squash/VelocityParallel or a flat mesh (SpecialMesh plane / MeshPart) rotated to the swing; Beam could carry it with Stretch if the arc is mapped along length (needs test).
- Notes: Soft glow halo adds readability without extra emitters; use two layers: glow additive, core normal blend.

## Link to Studio assets
Which Studio texture id (if any) equals this image is **unknown / not verifiable**: Roblox asset ids cannot be viewed from here. Similar looks are listed in [[Texture-to-VFX Index]] as "possible", never as a match.

## Related
[[Texture Library]] · [[Texture-to-VFX Index]] · [[VFX Index]]
