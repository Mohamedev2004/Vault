# Roblox Export Checklist
- [ ] Scale applied (Ctrl+A > All Transforms)
- [ ] Origin in the right place (feet/bottom center for characters)
- [ ] Normals facing out (Overlay > Face Orientation: blue)
- [ ] No loose verts, doubles merged
- [ ] Triangle count under budget (MeshPart limit is 20k tris)
- [ ] UVs present; textures saved and packed or next to the file
- [ ] Rig: bones named, 4 influences max per vertex, rest pose clean
- [ ] Animations baked; one clip per action or the timeline range set
- [ ] FBX export: Selected Objects, Apply Transform, Forward -Z, Up Y, Add Leaf Bones **off**, Bake Animation on
- [ ] Import in Studio with 3D Importer; check scale, rig and animation

## Scale
- Studio's importer can rescale; keep units consistent across all assets
