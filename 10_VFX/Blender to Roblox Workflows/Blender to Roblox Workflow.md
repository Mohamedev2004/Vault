---
aliases: [Blender to Roblox Workflow]
tags: [roblox, vfx, blender, export, import, workflow]
type: guide
last_updated: 2026-11-10
status: complete
---
# Blender → Roblox workflow for VFX meshes and textures

All steps are **my recommendation + general Roblox practice**; none was shown in a provided video. Verify in Studio before relying on exact limits.

1. **Model** the shape ([[VFX Mesh Modeling]]); unwrap UVs; apply transforms.
2. **Export** FBX or OBJ (Selected Objects, Apply Modifiers, forward -Z up Y per Roblox convention; check size by importing a test).
3. **Import**: Studio → Asset Manager → Bulk Import (or the 3D Importer) → creates `MeshPart`s. Check Triangle count in the importer preview; keep the mesh small.
4. **Textures**: export PNG, grayscale or white-on-transparent, square power-of-two (512 or 1024). Upload as Decal/Image through Asset Manager; copy the asset id into `MeshPart.TextureID` (or `SurfaceAppearance.ColorMap`) or into `ParticleEmitter.Texture`.
5. **MeshPart settings**: `Anchored = true`, `CanCollide = false`, `CanQuery = false`, `CanTouch = false`, `CastShadow = false`, `Material Neon` or `ForceField` for glow (Rec), `Transparency` animated.
6. **Animate in Luau** ([[Practical Implementation Guides]]): tween `Size`, `CFrame` rotation, `Transparency`; run on the client; Clean up with `Debris` or `:Destroy()`.
7. **Place in ReplicatedStorage** as a template; clone per hit (client templates under StreamingEnabled must live in ReplicatedStorage).

Common mistakes: forgetting to apply scale (mesh imports huge/tiny), flipped normals (invisible from one side: disable backface issues by double-sided geometry), unwrapped UVs flowing the wrong way, collisions left on, leaving meshes in Workspace after the effect.

Performance (Rec): pool MeshParts, cap simultaneous effects, avoid per-frame property writes on many parts, prefer ParticleEmitters for volume.

Related: [[Mesh Based Effects]] · [[Particle Systems]] · [[VFX Complete Knowledge and Workflow Guide]]
