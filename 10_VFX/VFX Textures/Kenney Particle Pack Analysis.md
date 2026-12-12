---
aliases: [Kenney Particle Pack]
tags: [roblox, vfx, texture, pack, cc0, kenney]
type: texture-analysis
last_updated: 2026-11-10
status: complete
---
# Kenney Particle Pack 1.1 (CC0)

Source: kenney.nl, "Particle Pack (1.1) by Kenney Vleugels", CC0. Extracted to `Packs/Kenney Particle Pack 1.1/` (original zip untouched in Downloads). 193 PNG = 80 transparent 512x512 + black-background copies + rotated sets. Sheet: `Analysis Sheets/Kenney Particle Pack - contact sheet.jpg`; full per-file metrics (coverage, bbox, soft-edge fraction, average RGB, centroid): `Analysis Sheets/Kenney Particle Pack - metrics.csv`.

![[Kenney Particle Pack - contact sheet.jpg]]

All are white/gray **single-image** sprites (not flipbooks), soft alpha, 512 px: ideal small PE textures; tint in Roblox.

| Family (files) | Shape / alpha (Seen) | Best use |
|---|---|---|
| circle_01-05 | thin rings and a soft disc, very soft edges | shockwave rings, hit pulse, glow base |
| dirt_01-03 | hard-edged debris speckle clusters | ground impact debris |
| fire_01-02, flame_01-06 | fire_*: bright puffy cores; flame_01-04 faint wispy; flame_05-06 teardrop tongues | fire, torches, muzzle fire |
| flare_01, star_01-09, magic_04-05 | point glints, 4-8 ray stars | sparkles, glints, bloom cores |
| light_01-03, magic_01-03 | glowing rings, rune circles, 4-point star in ring | magic circles, portals, buff rings |
| muzzle_01-05 | upward flame bursts | gun/spell muzzle, jets |
| scorch_01-03, smoke_01-10 | soft grayscale clouds (smoke_09-10 ring-shaped) | smoke, burn marks, puffs, smoke rings |
| slash_01-04, twirl_01-03, trace_01-07, scratch_01 | crescent arcs, spiral arcs, thin streaks | sword slashes, swooshes, motion lines |
| spark_01-07 | lightning forks and long vertical bolts | electricity, sparks, beams (spark_07 horizontal tileable-looking bolt) |
| symbol_01-02, window_01-04 | heart, shape, white window panels (graphic/UI-like) | UI-ish, not VFX-critical |

Effect suitability (my judgment): smoke/clouds 5-star (smoke_*), fire 4, energy 4 (spark, light), impacts 4 (circle, dirt, scorch), explosions 3 (no flipbooks), magic 5 (magic_*), trails/slashes 5 (slash/trace/twirl), sparks 5, distortion 1 (no normal/flow maps), environmental 2.
Limitation: no flipbooks; animate with Size/Transparency curves and Rotation.

Related: [[Texture Library]] · [[Texture to VFX Reference Map]] · [[Source Tracking]]
