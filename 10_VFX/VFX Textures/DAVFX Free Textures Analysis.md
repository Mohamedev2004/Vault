---
aliases: [DAVFX Free Textures, Crom textures]
tags: [roblox, vfx, texture, pack, davfx, shockwave]
type: texture-analysis
last_updated: 2026-11-10
status: complete
---
# DAVFX Free Textures 1.1 (`T_Crom_*`)

Source: DAVFX Patreon "Free VFX Textures Collection" (https://www.patreon.com/DAVFX/posts/free-vfx-160940289). The zip has no license file; the post describes them as free to use and a secondary article says commercial use is allowed: **verify on the Patreon page before shipping**. Extracted to `Packs/DAVFX Free Textures 1.1/...` with `Black Background` and `Transparent Background` (39 + 39 PNG, all **2048x2048**). Sheet and metrics (coverage, soft edges): `Analysis Sheets/DAVFX Free Textures - contact sheet.jpg` / `- metrics.csv`.

![[DAVFX Free Textures - contact sheet.jpg]]

Style: radial, hand-detailed, mostly white/gray with a faint blue-orange chromatic fringe on edges (flash/shockwave), alpha-soft rims, ring-centered with empty middle.

| Family | Seen | Edge softness (measured) | Use |
|---|---|---|---|
| Crack_1-4 | radial cracks with bright fissures | soft 75-83 % | ground/wall impact cracks, decals |
| Flash_1-8 | star bursts: 1-3 dense bright rays, 4-8 sparser spikes | 62-95 % | impact flash, hit spark, slash end |
| Shockwave_1-12 | ring with ragged rim; 6-9 and 12 dense/bright, 3-5 faint thin | 51-92 % | shockwave rings on ground or mesh (UV ring) |
| Flipbook_Shock_1-2 | dot-ring sprite sheets (many tiny rings) | 76-78 % | animated expansion; layout not a plain 4x4: check frame grid before setting FlipbookLayout (unverified) |
| Sphere_1-2 | thin ring with dotted rim | 61-66 % | energy bubble outline |
| Swirl_1-9 | spirals: 1-3 smooth dark-core vortices, 4-6 bright cloudy spiral, 7-9 streaky fine | 60-85 % | vortex, portal, aura rotation, tornado |
| Trail_1-2 | horizontal white smoky streak | 56-65 % | Trail/Beam texture, smoke jet |

Roblox notes (my recommendation): 2048 is more than needed; downscale to 512-1024 copies for upload (originals stay in the vault). Use `Squash`/`ZOffset` for flat ground shockwaves, set `Orientation = FacingCameraWorldUp` or `VelocityPerpendicular` as in [[Waterfall Variants]] centers. Swirl_1-3 fit the dark "darkout"-style layer in [[Portal]]; Flash_* fit the MainFlare of [[Parry and Collide]]; Shockwave_* fit Collide's Wind layers.

Related: [[Texture Library]] · [[Texture to VFX Reference Map]] · [[Source Tracking]] · [[ArtStation - Impact Circle Tutorial]]
