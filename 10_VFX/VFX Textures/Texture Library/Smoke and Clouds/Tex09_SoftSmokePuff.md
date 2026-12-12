---
aliases: []
tags: [roblox, vfx, texture, vfx-research]
type: reference
last_updated: 2026-11-10
status: complete
---
# Tex09 Soft Smoke Puff

![[Tex09_SoftSmokePuff.png]]

File: `Tex09_SoftSmokePuff.png` (original copied unmodified from the supplied images). Category: **Smoke and Clouds**. Also fits: Particle Textures; Masks and Alpha Textures.

## Measured (PIL, 2026-11-10)
| Property | Value |
|---|---|
| Resolution | 1024x1024 RGBA (png) |
| Alpha mean | 38/255 |
| Visible fraction | 0.23 |
| Mean luminance | 254 |
| Palette | Pure white (lum 254), smooth alpha falloff |

## Visual analysis (Seen)
Soft smoke puff blob with feathered edge. The RGB is near-neutral white/gray, so the shape is carried by alpha and the color comes from the emitter Color / ColorSequence.

## Usage
- Best for: Base smoke, dust, glow body, aura fog.
- PE / Beam / Trail / mesh: Any PE, both additive and normal blend; best general base layer (Rotation 0-360, Size 0.1 to 2, long Life). Mesh-based: fine on a plane.
- Notes: Highest coverage group: watch overdraw (see Comparative Studies).

## Link to Studio assets
Which Studio texture id (if any) equals this image is **unknown / not verifiable**: Roblox asset ids cannot be viewed from here. Similar looks are listed in [[Texture-to-VFX Index]] as "possible", never as a match.

## Related
[[Texture Library]] · [[Texture-to-VFX Index]] · [[VFX Index]]
