---
aliases: []
tags: [roblox, vfx, texture, vfx-research]
type: reference
last_updated: 2026-11-10
status: complete
---
# Tex07 Ring Shockwave Flipbook

![[Tex07_RingShockwaveFlipbook.png]]

File: `Tex07_RingShockwaveFlipbook.png` (original copied unmodified from the supplied images). Category: **Impact Textures**. Also fits: Flipbooks.

## Measured (PIL, 2026-11-10)
| Property | Value |
|---|---|
| Resolution | 1024x1024 RGBA (png) |
| Alpha mean | 14/255 |
| Visible fraction | 0.06 |
| Mean luminance | 212 |
| Palette | White (lum 212) |

## Visual analysis (Seen)
Ring shockwave, 4x4 grid, about 9 frames used: whole ring, then broken arcs, then fragments. The RGB is near-neutral white/gray, so the shape is carried by alpha and the color comes from the emitter Color / ColorSequence.

## Usage
- Best for: Ground shockwave, impact ring, portal pulses.
- PE / Beam / Trail / mesh: PE Grid4x4 OneShot with Size growing 0 to large, or a flat ring mesh facing up. Beam not suitable.
- Notes: Frames 10-16 are empty: set up OneShot or clamp frame rate so end is not blank.

## Link to Studio assets
Which Studio texture id (if any) equals this image is **unknown / not verifiable**: Roblox asset ids cannot be viewed from here. Similar looks are listed in [[Texture-to-VFX Index]] as "possible", never as a match.

## Related
[[Texture Library]] · [[Texture-to-VFX Index]] · [[VFX Index]]
