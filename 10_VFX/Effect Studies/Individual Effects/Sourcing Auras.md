---
aliases: [Sourcing Auras]
tags: [roblox, vfx, vfx-research, aura, particle, beam]
type: reference
last_updated: 2026-11-10
status: complete
---
# Sourcing auras (4 colored TemplateR6)

**Measured 2026-11-10.** `Workspace.sourcing` Folder: 4 `TemplateR6` models (R6 layout like AuraVFX) at x = 10.7, 3.7, -3.5, -10.7, y about 10. Totals: **144 PE + 32 Beams**. Each model has 6 emitters per aura type (one per limb/body part) and 4 beams per limb group.

Colors: `c7d4ff` blue-white, `fff8a9` yellow, `8eff92` green, `e992ff` magenta.

![[Portal_and_sourcing_full.jpg]]
*Real screenshot: the four dummies at the right of the portal.*

## Emitter signatures (24 distinct; same set per color)
| Name | Texture id | Layout | Key values |
|---|---|---|---|
| aura | 105765146406000 | Grid4x4 | LE 1, Brightness 15, Life 0.7, Transparency 1, 0.706, 1 |
| aura2 | 15423959208 | Grid4x4 | Squash to 1.2, Life 1.3-2 |
| Smoke | 131197293037913 | Grid4x4 | Speed 0.98-2.5, Drag 5 |
| Star | 107878836348650 | single | Rate 7, Accel (0,1.5,0), Brightness 15 |
| SmallParticle | 14512182896 | Grid2x2 | ZOffset 1 |
| OtherSmoketype | 107225600155129 | Grid4x4 | Brightness 5 |

## Beams per limb
- `Attachment0.1st`: texture 132654576181466, Width 1 to 2, ZOffset 0.673, LE 1, Transparency 1, 0, 0.619, 1.
- `Attachment0.2nd`: texture 0 (untextured, solid color), Width 1 to 1.44.
- 4 colors x 4 limbs x 2 = 32 beams.

## Why it works (Inferred)
Same recipe in four hues = a reusable "aura kit": flipbook aura body + slow smoke + rising star + tiny glints, beams as soft limb ribbons. Swap Color only.

## Related
[[AuraVFX]] · [[VFX Index]] · [[ParticleEmitter Analysis]] · [[Beam Analysis]] · [[Color Palettes]]
