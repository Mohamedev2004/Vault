---
aliases: [Texture Library]
tags: [roblox, vfx, texture, vfx-research]
type: hub
last_updated: 2026-11-10
status: complete
---
# Texture Library

10 supplied textures, copied **unmodified** (1024x1024 RGBA, near-neutral RGB, shape in alpha). Each lives in one category folder; other categories link to it (no duplicates).

| # | Texture | Folder | Also fits | Look |
|---|---|---|---|---|
| 2 | [[Tex02_EmberFlameFlipbook]] | Flipbooks | Particle Textures, Impact | cel flame/ember sheet 4x4 |
| 3 | [[Tex03_SmokeCrownFlipbook]] | Flipbooks | Smoke and Clouds | cel smoke crown 3x3 |
| 4 | [[Tex04_LightningFlipbook]] | Energy and Magic | Flipbooks | thin bolts 4x4 |
| 5 | [[Tex05_ArcSlashGlow]] | Trails and Streaks | Impact | arc + glow |
| 6 | [[Tex06_ArcSlashFlat]] | Trails and Streaks | Impact | arc, flat white |
| 7 | [[Tex07_RingShockwaveFlipbook]] | Impact Textures | Flipbooks | ring breaking up, 9 frames |
| 8 | [[Tex08_SquiggleDetailFlipbook]] | Noise and Distortion | Flipbooks | fine curls 4x4 |
| 9 | [[Tex09_SoftSmokePuff]] | Smoke and Clouds | Particle, Masks | soft blob |
| 10 | [[Tex10_SmokeRing]] | Smoke and Clouds | Impact, Masks | hollow ring |
| 11 | [[Tex11_SolidSmokeBlob]] | Smoke and Clouds | Particle | firm blob |

Empty categories (nothing supplied that fits): Gradients, Miscellaneous. The Studio place also uses gradient-style assets (e.g. `GradientLinear`, `WavyGradient` beam textures), but only by id and they could not be viewed.

## Measured stats (PIL, 2026-11-10)
| Tex | Alpha mean | Visible | Luminance |
|---|---|---|---|
| 2 | 19 | 0.08 | 165 |
| 3 | 20 | 0.08 | 191 |
| 4 | 3 | 0.03 | 236 |
| 5 | 13 | 0.09 | 147 |
| 6 | 10 | 0.04 | 227 |
| 7 | 14 | 0.06 | 212 |
| 8 | 7 | 0.04 | 255 |
| 9 | 38 | 0.23 | 254 |
| 10 | 40 | 0.26 | 254 |
| 11 | 45 | 0.24 | 254 |

Reading: the flipbooks (2, 3, 4, 7, 8) have low coverage because frames are small inside the sheet; the three smoke shapes (9-11) carry most of the visible area, so they are the "body" layers and the others are accents.

## Honest limits
- Roblox texture assets in the place are known **only by id**. Matching them to these 10 files is unverified.
- Contact sheets and stats come from the files themselves, not from Studio.

## Plugin textures (VFX Studio + easyVFX)
10,627 more textures from the VFX Studio and easyVFX plugin libraries, sorted into the same categories (plus Fire and Flames, Lightning and Electricity, Flares and Glows, Shapes and Rings, Water and Liquids, Debris and Ground, Text and Symbols). Each category folder has a `Plugin Textures/` subfolder. Index, method and inaccessible assets: [[Plugin Texture Index]].

## Related
[[Texture-to-VFX Index]] · [[VFX Index]] · [[Color Palettes]]

See also [[VFX Knowledge Index]] and [[Texture to VFX Reference Map]] for the Kenney, DAVFX and supplied flipbook packs.
