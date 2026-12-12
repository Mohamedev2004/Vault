---
aliases: [Waterfall Variants]
tags: [roblox, vfx, vfx-research, waterfall, beam, particle]
type: reference
last_updated: 2026-11-10
status: complete
---
# Waterfall variants (G, B, D)

**Measured 2026-11-10.** `Workspace.WaterfallVariants` Folder: 45 PE + 36 Beams. Three variants: **G** green-teal (x -84.6), **B** blue (x -110.7), **D** gray-white (x -58.6). Each is a Part 8x18x1 (T=1, anchored) at y 9.4, z -5.4, with children `FoamPart` 9.86x1x2, `StartPart` 8.5x1x2, `Around` 12x18x7.

![[WaterfallVariants_full.jpg]]
*Real screenshot (Edit mode): D at left, G center, B right (camera -85,10,-40).*

## Visual analysis (Seen)
Cel/toon waterfall: dark teal silhouette blobs, white vertical streaks, a wavy white highlight band at the lip, lighter spray at the base. G and B glow cyan at the top with small sparkle bursts; D is gray with visible splash droplets at the bottom.

## Beams (34 distinct signatures, Segments 14-28, FaceCamera false)
| Role | Texture id | Notes |
|---|---|---|
| Overlay | 18837316844 | TextureSpeed 2 and 5.993 |
| Chroma | 108170985018134 | color shift layer |
| WaterFoam | 92975138820880 | Curve 5 / -3, LE 1 |
| WaterEFoam | 127829067246309 | edge foam |
| Texturizing | 10528782340 | surface texture |
| OverlayWhite | 87145196029396 | white streaks |
| OverlayColor | 114117145348059 | tint layer |
| overlayblack | 122622024246943 | LE 0.5, dark streaks |
| WaterElement | 134062599548706 | element shapes |
| GradientLinear | 139870241672610 | vertical gradient |
| WavyGradient | 106409427691344 | wavy lip band |

## Particles
- Center: WaterCircle (15024914905), WaterCircle2 (76429231424218), Circle (11866455263, Grid4x4), Ring (82634208863762): VelocityPerpendicular, ZOffset 0.001-0.002 (flat on the surface).
- FoamPart: Water1 (95364728062846), Water2 (98438150181734), ParticleParticle (97302442702528), Foam (71442436964949).
- StartPart: singlefoam, water (124928124909034 Grid2x2; 13487538321 Grid8x8; 15814918201 Grid4x4). In D, `waterg` has Brightness 150.
- Around: Translucent (137099069932866), Edges (102613735172208), D only TGrayScale (117341891614516).

## Technique (Inferred)
Stack 10+ beams of different speeds and textures between two attachments: each moves at its own TextureSpeed, so the pattern never visibly repeats. Foam via flat PEs at the base.

## Variants P and L (Measured 2026-11-10)
`WaterfallP` (x -136.7, magenta highlights, indigo shadows) and `WaterfallL` (x -162.7, lava: orange highlights, crimson shadows) are clones of B with only `Color` changed: see [[Waterfall Recolor - WaterfallP]] for the rules, the colour tables and the full beam value table. Key finding: most textures are white masks tinted by `Color`; WaterElement, the 4x4 splash and Translucent have colour baked in and need a hand tint per variant.

## Controller
Meant to be driven by [[StylizedWaterfallController]], but 0 instances are tagged, so it is **not active** on these parts now.

## Related
[[VFX Index]] · [[Beam Analysis]] · [[StylizedWaterfallController]] · [[Comparative Studies]]
