---
aliases: [Beam Analysis]
tags: [roblox, vfx, vfx-research, beam]
type: reference
last_updated: 2026-11-10
status: complete
---
# Beam Analysis

**Measured 2026-11-10**, 70 beams: 2 in AuraVFX, 32 in sourcing, 36 in waterfalls.

| Family | Count | Texture | Width | Curve | Segments | Notes |
|---|---|---|---|---|---|---|
| AuraVFX `.1`/`.2` | 2 | 113126525946677 | 1 to 8 | +-2.01 / 4.186 | 10 | ff0022 to 8800ff, T `0:0, 0.802:0.575, 1:1`, TextureSpeed 0.6, Length 0.7, Stretch, FaceCamera |
| sourcing `1st` | 16 | 132654576181466 | 1 to 2 | unknown | unknown | ZOffset 0.673, LE 1, T 1,0,0.619,1 |
| sourcing `2nd` | 16 | none (solid) | 1 to 1.44 | unknown | unknown | solid-color ribbon |
| Waterfall layers | 36 (34 signatures) | 11 roles, see [[Waterfall Variants]] | varied | 5/-3 on foam | 14-28 | FaceCamera false, TextureSpeed 2-5.993 |

## Lessons
- Waterfalls: FaceCamera false (beam stays a flat curtain), many layers at different speeds.
- Aura: FaceCamera true (ribbon always readable), strong Curve for a spiral feel, transparency fading both ends.
- Untextured beam = cheap solid ribbon.
- Controller attributes for beams are described in [[StylizedWaterfallController]].

## Related
[[VFX Index]] · [[Trail Analysis]] · [[Waterfall Variants]]
