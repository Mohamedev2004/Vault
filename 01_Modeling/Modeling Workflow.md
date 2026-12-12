# Modeling Workflow
1. **Reference**: collect front/side/top views and set them up as reference images (Shift+A > Image > Reference).
2. **Scale first**: set the units before modeling (1 Blender unit = 1 m; a Roblox character is about 5 studs, roughly 1.4 m at default export).
3. **Blockout**: primitives only, focused on silhouette and proportions. Check from the game camera angle.
4. **Primary forms**: refine shapes and add supporting loops.
5. **Secondary/tertiary detail**: bevels, panels, small parts.
6. **Cleanup**: apply scale (Ctrl+A), recalculate normals (Shift+N), merge by distance, set the origin.
7. **UVs**, then [[UV Unwrapping]]
8. **Materials**, then [[PBR Basics]]
9. **Export check**, then [[Roblox Export Checklist]]

## Rules of thumb
- Silhouette is everything: if it reads in solid black, it works.
- Keep everything non-destructive (modifiers) until the end.
- Name objects as you go: `SM_Crate`, `SK_Chicken`.
