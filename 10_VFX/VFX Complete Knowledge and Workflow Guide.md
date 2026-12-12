---
aliases: [VFX Complete Guide, VFX Workflow Guide]
tags: [roblox, vfx, workflow, guide]
type: guide
last_updated: 2026-11-10
status: complete
---
# VFX complete knowledge and workflow guide

TEXTURES → MESHES → PARTICLE SYSTEMS → ANIMATION → COLOR → FINAL VFX. Labels: **Seen** (in a source), **Measured** (in the user's place, earlier work), **Rec** (my recommendation, untested). Hub: [[VFX Knowledge Index]].

## 1. Textures
Seen: flipbook, sprite sheet, tiling, noise and dissolve types, mostly black/white ([[VFX Apprentice - Textures Meshes Shaders]]); painted ring/flare/cloud sheets ([[ArtStation - Wispy Magical Orb]]); binary seamless water/foam ([[ArtStation - Stylized Waterfall VFX]]). Library: [[Supplied Flipbooks 12-16]], [[Kenney Particle Pack Analysis]], [[DAVFX Free Textures Analysis]], [[Kenney Foliage Sprites Analysis]]. Choose by effect with [[Texture to VFX Reference Map]]. Rec: grayscale, 512-1024 px, alpha.

## 2. Meshes
Seen: rings, cylinders, spirals, arcs, quads ([[VFX Mesh Modeling]]); video 6 uses ring meshes. Rec: low-poly, clean UV, then [[Blender to Roblox Workflow]].

## 3. Particle systems
[[Particle Systems]]: burst vs stream, `LightEmission`, Size/Transparency sequences, orientation. Measured baselines: [[Parry and Collide]], [[Portal]].

## 4. Animation
[[Texture Animation]] (flipbook, Beam `TextureSpeed`) and tweened meshes ([[Practical Implementation Guides]]); timing notes in [[Animation and Timing]].

## 5. Color
[[VFX Color Theory]]: one hue, hot core, color over life, dark vs additive.

## 6. Final VFX
Layer flash, core, ring, debris, smoke; stagger timings; test in Play on client; clean up. Examples to imitate: [[Video Study - Cloudss Radar Showcases]]. Optimization checklist in [[Practical Implementation Guides]].

Sources and gaps: [[Source Tracking]].
