---
aliases: [Wispy Magical Orb]
tags: [roblox, vfx, texture, dissolve, orb, reference-library]
type: reference
last_updated: 2026-11-10
status: complete
---
# ArtStation: Wispy Magical Orb (Shannon Grosenbacher)

Source: https://www.artstation.com/artwork/DAVzKy, posted 2022-06-15, researched 2026-11-10. Meshes made in **Blender**, textures **hand-painted in Photoshop**, rendered in **Unreal** (software icons on the page). Based on VFX Apprentice's "Wispy Cloud" exercise. The page has no text breakdown beyond that; no download links.

Saved originals (`ArtStation Images/DAVzKy_WispyMagicalOrb/`, original filenames):
1. `shannon-grosenbacher-wispy-orb-shannongrosenbacher.jpg` final presentation
2. `shannon-grosenbacher-wispy-nether-concept-exploration.jpg` concept
3. `shannon-grosenbacher-paintedtextures-wispyorb-sg.jpg` painted textures
4. `shannon-grosenbacher-dissolvemap-and-offset-sg.jpg` dissolve + offset map

## Textures seen (judged from the images)
- **Painted textures sheet**: three grayscale-on-black shapes. (a) Thin bright twisted ring with soft wispy swirl halo = AOE ring; (b) multi-ray starburst flare with a hot white core = flare burst; (c) soft mid-gray irregular cloud blob, no hard edge = dissipation residue. All soft, low-frequency, black background (so additive/alpha-from-luminance).
- **Dissolve + offset map**: left, a seamless tile of swirling vortex cells with dark centers and bright cell borders (an offset/flow texture); right, big soft white blobs on a lighter ground (a dissolve/erosion gradient map). Smooth gradients = clean dissolve thresholds. Tiling horizontally; dark band at top/bottom = fades at mesh ends.

## Technique (Seen vs Inferred)
- Seen: ring, flare and cloud are separate textures layered on one orb; dissolve and offset maps are separate.
- Inferred: ring texture on a flat mesh/billboard that scales up and fades; flare on a billboard for the pop; the cloud on a sphere/billboard drifting; the dissolve map scrolled/thresholded over a mesh to erode it.

## Roblox translation (my recommendation, untested here)
- Ring: ParticleEmitter, 1 particle, Size 2 to 10, Transparency 0 to 1; or MeshPart ring scaled by tween.
- Flare: ParticleEmitter, Brightness high, LightEmission 1, short Lifetime (0.2 s).
- Cloud: 4x4 flipbook or slow rotation, Transparency 0.4 to 1.
- Dissolve: no shader; use Transparency tween or Beam with `TextureSpeed` on the swirl map.
- Similar structure measured in the user's place: [[Portal]] (swirl + outline + dark outer layer).

## Related
[[Source Tracking]] · [[Texture to VFX Reference Map]] · [[Texture Animation]] · [[Mesh Based Effects]]
