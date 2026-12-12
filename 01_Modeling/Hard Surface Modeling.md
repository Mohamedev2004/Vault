# Hard Surface Modeling
Props, weapons, buildings, vehicles.

## Modifier stack (typical order)
1. Mirror
2. Boolean (Exact or Manifold solver)
3. Bevel (limit by angle ~30°, 2–3 segments, Harden Normals)
4. Weighted Normal (Keep Sharp)

## Tips
- Shade Auto Smooth / Smooth by Angle to fix shading.
- Use control loops or bevels, not subdivision, for low-poly game props.
- Cylinders: 8–16 sides for small props, 24–32 for hero props.
- Booleans make n-gons; triangulate or clean them before export.

See [[Modifiers Cheat Sheet]], [[Topology & Retopology]]
