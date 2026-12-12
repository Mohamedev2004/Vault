---
aliases: [VFX Apprentice Basics]
tags: [roblox, vfx, texture, mesh, shader, tutorial-notes]
type: reference
last_updated: 2026-11-10
status: complete
---
# VFX Apprentice: Textures, Meshes, Shaders (VFX basics)

Source: https://www.vfxapprentice.com/blog/textures-meshes-shaders-vfx-basics (dated Jun 19 2026, no author). Researched 2026-11-10. One article, no video, no Roblox-specific settings. Everything in "Source says" is from the article; "Roblox mapping" is **my recommendation**.

## Source says
- A real-time effect = **textures + meshes + shaders + particle system**.
- **Textures** are mostly black and white; color and opacity are applied in the particle system/shader. Kinds: non-tiling (core flash, soft glow), **flipbooks** (frames play left to right, top to bottom), sprite sheets (any layout), tiled/seamless, noise, erosion/dissolve maps.
- **Meshes**: spheres, cylinders, spirals, stretched semicircles for swipes, slashes and shockwaves; need good UVs; quads are camera-facing billboards; tools Maya, 3ds Max, Blender.
- **Shaders** = math + logic; the material is the interface. Uses: UV panning, scaling, tiling, color over time, distortion, dissolve/erosion, vertex offset.

## Roblox mapping (my recommendation)
| Concept | Roblox tool |
|---|---|
| texture on billboard | `ParticleEmitter.Texture` (+ `Color`, `Transparency` curves) |
| flipbook | `FlipbookLayout` Grid2x2/4x4/8x8, `FlipbookMode`, `FlipbookFramerate` ([[Texture Animation]]) |
| mesh shapes | `MeshPart` + tween/`CFrame` loops ([[Mesh Based Effects]], [[VFX Mesh Modeling]]) |
| UV panning shader | `Beam.TextureSpeed`, `Trail.TextureLength`; no custom shaders in Roblox |
| dissolve | animate `Transparency` or use SurfaceAppearance/alpha cutoff on a mesh (approximation) |

## Common mistakes (from source, plus mine)
- Source: coloring the texture itself instead of in the particle system.
- Mine: unwanted soft black fringe from non-premultiplied edges; using 2048 textures for 0.3 s sparks.

## Related
[[VFX Complete Knowledge and Workflow Guide]] · [[Source Tracking]] · [[Texture Library]] · [[ParticleEmitter Analysis]]
