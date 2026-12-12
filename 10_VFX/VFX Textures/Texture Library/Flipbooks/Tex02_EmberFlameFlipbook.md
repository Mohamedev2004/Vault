---
aliases: []
tags: [roblox, vfx, texture, vfx-research]
type: reference
last_updated: 2026-11-10
status: complete
---
# Tex02 Ember Flame Flipbook

![[Tex02_EmberFlameFlipbook.png]]

File: `Tex02_EmberFlameFlipbook.png` (original copied unmodified from the supplied images). Category: **Flipbooks**. Also fits: Particle Textures; Impact Textures.

## Measured (PIL, 2026-11-10)
| Property | Value |
|---|---|
| Resolution | 1024x1024 RGBA (png) |
| Alpha mean | 19/255 |
| Visible fraction | 0.08 |
| Mean luminance | 165 |
| Palette | 2-3 flat gray tones, near-neutral RGB (tint comes from PE Color) |

## Visual analysis (Seen)
Hand-painted cel-shaded flame/ember sheet, about 4x4 frames. Embers shrink to tiny fragments over the sequence. The RGB is near-neutral white/gray, so the shape is carried by alpha and the color comes from the emitter Color / ColorSequence.

## Usage
- Best for: Fire, embers, ignition bursts, hit sparks.
- PE / Beam / Trail / mesh: ParticleEmitter with FlipbookLayout Grid4x4 (Loop or OneShot). Not suited to Beam (no tiling) or Trail.
- Notes: Mid density, hard cel edges, no soft gradient; works at small size, keep LightEmission 0-0.5 so cel tones stay readable.

## Link to Studio assets
Which Studio texture id (if any) equals this image is **unknown / not verifiable**: Roblox asset ids cannot be viewed from here. Similar looks are listed in [[Texture-to-VFX Index]] as "possible", never as a match.

## Related
[[Texture Library]] · [[Texture-to-VFX Index]] · [[VFX Index]]
