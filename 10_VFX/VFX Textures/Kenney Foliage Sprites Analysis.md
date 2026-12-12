---
aliases: [Kenney Foliage Sprites]
tags: [roblox, vfx, texture, pack, cc0, kenney, foliage]
type: texture-analysis
last_updated: 2026-11-10
status: complete
---
# Kenney Foliage Sprites (CC0)

Source: kenney.nl, created 2020-02-08, CC0 (License.txt in the pack). Extracted to `Packs/Kenney Foliage Sprites/`: `PNG/Flat` (50 sprites, 1024x1024, pure white silhouettes with hard alpha), `PNG/Shaded` (shaded versions), `Vector`. 102 PNG total. Sheet and metrics in `Analysis Sheets/`.

![[Kenney Foliage Sprites - contact sheet.jpg]]

Seen: sprite_0001-0025 grass blades/tufts and flowers; 0026-0030 mushrooms and single blades/leaves; 0031-0040 leaves (maple, oak-like, round); 0041-0044 twigs; 0045-0048 radial leaf rosettes; 0049-0050 scattered leaf/seed bits. Hard edges (soft-edge fraction about 1 %), centroid low in the frame (roots at the bottom for grass).

Use in Roblox VFX (my recommendation, not shown in any source):
- Falling leaves/petals: 0030-0040 as PE texture, Rotation random, RotSpeed +-90, Acceleration (0,-4,0), gentle Drag; tint green/orange.
- Wind-blown debris: 0049-0050 with `VelocityParallel`.
- Grass burst on ground impact: 0001-0006 with Squash.
- Radial leaf rosettes 0045-0048: nature magic ring / spinning leaf circle.
- Flat white = tintable; Shaded variant = already colored, so don't tint.
Not for smoke, fire or energy.

Related: [[Texture Library]] · [[Texture to VFX Reference Map]] · [[Source Tracking]]
