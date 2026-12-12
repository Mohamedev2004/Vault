# Game Optimization & Budgets
| Asset | Tris (Roblox/mobile) |
|---|---|
| Small prop | 100–1,000 |
| Medium prop | 1k–5k |
| Character | 3k–10k |
| Hero/boss | 10k–20k |
| Building piece | 200–3k |

- Fewer materials = fewer draw calls; use atlases and trim sheets.
- Decimate (Collapse) for props; keep the silhouette edges.
- Reuse meshes (same MeshId = cheaper in Roblox).
- Make LODs or let the engine do it where possible.
