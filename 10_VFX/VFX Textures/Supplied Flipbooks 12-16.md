---
aliases: [Supplied Flipbooks 12-16]
tags: [roblox, vfx, texture, flipbook, stylized]
type: texture-analysis
last_updated: 2026-11-10
status: complete
---
# Supplied flipbooks 12-16 (attached by the user)

Originals: `VFX Textures/Supplied Images/12.webp, 13.png, 14.png, 15.png, 16.webp` (untouched copies). Preview: `Analysis Sheets/Supplied Flipbooks 12-16 - contact sheet.jpg`. Creator unknown.

![[Supplied Flipbooks 12-16 - contact sheet.jpg]]

All five: **1024x1024 RGBA, 4x4 grid (16 frames of 256 px)**, white/light-gray toon shapes on transparent, flat cel shading (two gray tones), no soft glow, hard edges. Measured: visible area 8-28 % of the sheet, so frames are small inside their cells (leave room to grow). Use `FlipbookLayout = Grid4x4`.

| # | Measured visible | Seen (frame content) | Best for |
|---|---|---|---|
| 12 | 18 % | thin curved flame tongues, 16 frames shrinking/morphing | rising fire licks, aura wisps, spirit flame |
| 13 | 18 % | wide puffs that tear into scraps with gray spots (cel smoke breaking up) | dissipating smoke, impact dust |
| 14 | 8 % | small hooked shards that fade to specks | sparks, embers, debris flecks |
| 15 | 13 % | comet-like blob with a trailing tail, then fragments | fireball/projectile heads, spark streaks |
| 16 | 28 % | large swirling toon cloud/flame mass, frames rotate and open up | main aura body, explosion cloud, fire burst |

Alpha: hard-edged (soft-edge fraction near zero in the shapes), so Transparency curves do the fading, not the texture. Color: neutral gray, tint with `Color`/ColorSequence (orange to red for fire, white to blue for energy). Technique matches the cel look in videos 1, 4, 5 ([[Video Study - Cloudss Radar Showcases]]).

Suggested config (my recommendation): `Grid4x4`, FlipbookMode OneShot for bursts / Loop for auras, `Lifetime` 0.4-0.8, `Size` NumberSequence 0 to 4 to 0, `LightEmission` 0.5-1 for fire, 0 for smoke, `Rotation` random 0-360, `Squash` slightly negative on 15 for streak feel. See [[Texture Animation]].

Related: [[Texture Library]] · [[Texture to VFX Reference Map]] · [[Source Tracking]]
