# UV Unwrapping
1. Mark seams (Ctrl+E > Mark Seam) in hidden places.
2. U > Unwrap (Angle Based / Minimum Stretch) or Smart UV Project for props.
3. Check with a checker texture: squares should be even, with no stretching.
4. Pack islands (UV > Pack Islands) and leave a margin of 4–8 px at the target resolution.
5. Keep **texel density** consistent across assets in one scene.

## Tips
- Straighten long strips (Follow Active Quads).
- Mirrored parts can overlap UVs to save space (not when baking AO).
