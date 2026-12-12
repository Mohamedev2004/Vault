---
aliases: [Comparative Studies]
tags: [roblox, vfx, vfx-research, comparison]
type: reference
last_updated: 2026-11-10
status: complete
---
# Comparative Studies

| | AuraVFX | Sourcing auras | Portal | Parry / Collide | Waterfalls |
|---|---|---|---|---|---|
| Emitters / beams | 46 / 2 | 144 / 32 | 14 / 0 | 7+9 / 0 | 45 / 36 |
| Motion | continuous | continuous | continuous, fast | bursts | continuous, beam-scrolled |
| Blend strategy | negative LE + high Brightness | LE 1, Brightness 5-15 | extreme Brightness (up to 250) | mostly additive, gold | beams LE 0-1, white overlays |
| Depth trick | dark+glow pair, ground swirl | smoke under stars | black oval fill, dark outer | flare + shards + wisp | many beam layers, flat foam |
| Palette | pink/violet/blue | 4 single hues | blue-white | gold | teal/blue/gray |
| Textures (unique ids, approx.) | ~15 | ~7 | 14 | ~14 | ~25 |

## Takeaways
1. Aura vs sourcing: AuraVFX is hand-tuned and layered; sourcing is a reusable single-recipe kit recolored four times.
2. Portal pushes Brightness extremes; AuraVFX pushes negative LightEmission: two routes to saturated, non-white energy.
3. Impacts spend their budget in <0.6 s with many tiny emitters; auras spend it over seconds with fewer, softer ones.
4. Waterfalls trade particles for beams: cheaper per layer, loops hidden by different TextureSpeeds.

## Flat-particle pitfall (what the place avoids)
Same-sized additive blobs at one spawn point blow out to white. Fixes seen: small birth size, transparency 1 at birth, negative LightEmission, dark base layer, ZOffset separation, mixed lifetimes.

## Related
[[VFX Index]] · [[ParticleEmitter Analysis]] · [[Color Palettes]]
