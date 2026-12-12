# PBR Basics
| Map | Color space | Notes |
|---|---|---|
| Base Color / Albedo | sRGB | no lighting or shadows painted in |
| Metallic | Non-Color | 0 or 1 (mostly) |
| Roughness | Non-Color | most important for realism |
| Normal | Non-Color | Normal Map node; OpenGL in Blender and Roblox |
| AO | Non-Color | often packed into ORM |

- Roblox uses **SurfaceAppearance**: ColorMap, NormalMap, RoughnessMap, MetalnessMap
- Texture sizes: 512 / 1024 for most game assets; 2048 for hero assets
