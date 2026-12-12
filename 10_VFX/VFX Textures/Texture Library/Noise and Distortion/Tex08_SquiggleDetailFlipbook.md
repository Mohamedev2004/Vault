---
aliases: []
tags: [roblox, vfx, texture, vfx-research]
type: reference
last_updated: 2026-11-10
status: complete
---
# Tex08 Squiggle Detail Flipbook

![[Tex08_SquiggleDetailFlipbook.png]]

File: `Tex08_SquiggleDetailFlipbook.png` (original copied unmodified from the supplied images). Category: **Noise and Distortion**. Also fits: Flipbooks; Particle Textures.

## Measured (PIL, 2026-11-10)
| Property | Value |
|---|---|
| Resolution | 1024x1024 RGBA (png) |
| Alpha mean | 7/255 |
| Visible fraction | 0.04 |
| Mean luminance | 255 |
| Palette | Pure white, very fine |

## Visual analysis (Seen)
Fine squiggle / caustic / curl detail pieces in a 4x4 flipbook. The RGB is near-neutral white/gray, so the shape is carried by alpha and the color comes from the emitter Color / ColorSequence.

## Usage
- Best for: Energy detail, water caustic sparks, wind curls.
- PE / Beam / Trail / mesh: PE Grid4x4 with VelocityPerpendicular or Wind-style emitters (cf. AuraVFX Wind). Could tile along a Beam only if tileable (untested).
- Notes: Thin lines vanish at distance; large Size or high Brightness needed.

## Link to Studio assets
Which Studio texture id (if any) equals this image is **unknown / not verifiable**: Roblox asset ids cannot be viewed from here. Similar looks are listed in [[Texture-to-VFX Index]] as "possible", never as a match.

## Related
[[Texture Library]] · [[Texture-to-VFX Index]] · [[VFX Index]]
