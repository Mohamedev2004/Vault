---
aliases: [VFX Mesh Modeling, Mesh VFX Blender]
tags: [roblox, vfx, blender, mesh, modeling]
type: guide
last_updated: 2026-11-10
status: complete
---
# VFX mesh modeling (Blender → Roblox)

Evidence labels: **Source** = VFX Apprentice / ArtStation text; **Rec** = my recommendation (not demonstrated in any provided source; no source showed a Blender session step by step). Shannon Grosenbacher states the orb meshes were made in Blender (Source, [[ArtStation - Wispy Magical Orb]]).

## Which shapes (Source)
Spheres, cylinders (open tubes), spirals, stretched semicircles for swipes/slashes/shockwaves ([[VFX Apprentice - Textures Meshes Shaders]]). Video 6 shows rings and shards as meshes ([[Video Study - Cloudss Radar Showcases]]).

## Recipes (Rec)
| Mesh | Build in Blender | Why |
|---|---|---|
| Ring/shockwave | Add Circle (fill None), Extrude + scale for a flat annulus, 32 verts | UV = strip, ring texture maps radially |
| Slash arc | Circle arc segment, thin quad strip, bend with Simple Deform | one UV strip, texture scrolls along length |
| Cylinder tube | Cylinder with caps deleted, 16-24 verts, UV unwrap by seam | beam-like swirl/aura tube |
| Spiral | Curve with Screw/Array + extrude | tornado, vortex |
| Dome/sphere | UV sphere, 16x8, flip normals if viewed from inside | energy bubble |
| Shard | single elongated tri-pair | cheap spikes |

## Rules (Rec)
- Keep triangles low (tens to few hundred); effect meshes are many and short-lived.
- Clean UVs: 0-1 square, V along the long axis so TextureSpeed/offset flows correctly.
- Origin at the pivot you want to scale/rotate from; apply scale (Ctrl+A) before export; forward axis consistency.
- Single material slot; color/alpha handled in Roblox.
- Don't bake color into the texture; keep grayscale ([[VFX Color Theory]]).

Next: [[Blender to Roblox Workflow]] · [[Mesh Based Effects]] (measured meshes in the user's place).
