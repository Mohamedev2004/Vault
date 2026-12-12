---
aliases: [Color Palettes]
tags: [roblox, vfx, vfx-research, color]
type: reference
last_updated: 2026-11-10
status: complete
---
# Color Palettes

**Measured 2026-11-10** (hex from ColorSequences; `a to b` = start to end).

| Effect | Palette | Notes |
|---|---|---|
| AuraVFX | `ff0059 ff0099 ff088c ff17ec ff00ea` pinks/magentas; `6d41ff c107ff aa00ff a200ff 8742ff 8000ff` violets; `0059ff 3c35ff 3c00ff 00a6ff` blues; black | hot pink to violet to blue, black for contrast |
| Portal | `7caeff to 3ac4ff` core, `2259b1` dark frame, black fill, white | cold blue-white energy |
| Parry | `ffdd1d`, `ffbc20`, white rainbow | gold |
| Collide | `ffe6a6`, `ffcb90` | pale gold |
| Sourcing | `c7d4ff` blue-white, `fff8a9` yellow, `8eff92` green, `e992ff` magenta | one hue per dummy |
| Waterfall G/B/D | teal-green, blue, gray-white (exact hex not recorded: unknown) | white overlays on all |

## Rules extracted
1. **3-stop gradient** hot to mid to cold (e.g. `ff0084 -> ca0ea5 -> 3c35ff`) gives volume.
2. **Always include a dark layer** (black or deep blue) so additive colors have something to contrast with.
3. **Negative LightEmission** keeps saturation: additive with LE>0 washes toward white.
4. **One accent hue** (blue in a pink aura, rainbow in gold impacts) per effect.
5. **Textures are white/gray**: all color is in Color/ColorSequence, so a single texture serves every palette ([[Texture Library]]).

## Related
[[VFX Index]] · [[ParticleEmitter Analysis]] · [[Comparative Studies]]
