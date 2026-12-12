---
aliases: [Texture Animation, Flipbooks and UV Scroll]
tags: [roblox, vfx, flipbook, uv-scroll, animation]
type: guide
last_updated: 2026-11-10
status: complete
---
# Texture animation

**Source (VFX Apprentice):** flipbooks play frames left→right, top→bottom; tiled textures can scroll; shaders do tiling/scroll/dissolve ([[VFX Apprentice - Textures Meshes Shaders]]). Roblox has no custom shaders, so the equivalents below are **my recommendation / Docs-General**.

| Technique | Roblox tool | Settings | Notes |
|---|---|---|---|
| Flipbook | `ParticleEmitter` | `FlipbookLayout` Grid2x2 / Grid4x4 / Grid8x8, `FlipbookMode` (Loop, OneShot, PingPong, Random), `FlipbookFramerate`, `FlipbookStartRandom` | Supplied sheets 12-16 are 4x4, 16 frames ([[Supplied Flipbooks 12-16]]). Measured use: Grid4x4 in [[Sourcing Auras]]. |
| Scrolling texture | `Beam` | `TextureSpeed`, `TextureMode` (Wrap/Static/Stretch), `TextureLength` | Seamless textures only ([[ArtStation - Stylized Waterfall VFX]]). Measured in [[Waterfall Variants]]. |
| Scrolling on mesh | `Texture` instance or `SurfaceAppearance` | tween `OffsetStudsU/V` on a `Texture` | Rec; no shader dissolve. |
| Dissolve | fade `Transparency` + scale | tween | Approximation of the dissolve-map idea in [[ArtStation - Wispy Magical Orb]]. |
| Rotation | PE `RotSpeed`, or CFrame tween on mesh | | |

Pitfall: frame count must match the grid (a 4x4 sheet with 12 frames shows blank frames). Check `FlipbookLayout` before setting framerate; DAVFX Flipbook_Shock grids are unverified ([[DAVFX Free Textures Analysis]]).

Related: [[Particle Systems]] · [[Animation and Timing]] · [[VFX Complete Knowledge and Workflow Guide]]
