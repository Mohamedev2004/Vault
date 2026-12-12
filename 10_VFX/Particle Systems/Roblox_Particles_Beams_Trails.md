---
aliases: []
tags: [roblox, vfx, particles]
type: reference
last_updated: 2026-11-10
status: complete
---
# Roblox Particles Beams Trails

Status: **verified** from official pages read on 2026-11-10. The reference pages publish almost no defaults, so none are invented here.

## ParticleEmitter
- Parent to an Attachment or BasePart. Attachment parent breaks Sphere/Cylinder shapes.
- **Rate**: max **400 particles/s** per emitter (**100 on mobile**). Keep it low. **Lifetime** capped at **20 s**.
- **Speed** (studs/s) is chosen at emission; changing it does not affect live particles. Acceleration, Drag, VelocityInheritance do.
- **Size / Transparency / Color** accept sequences over lifetime. Large Size costs GPU fill-rate; overlapping transparent layers cause overdraw.
- **LightEmission**: 0 normal blend, 1 additive (glow). For grayscale textures without alpha use LightEmission 1.
- **Orientation**: FacingCamera, FacingCameraWorldUp, VelocityParallel, VelocityPerpendicular. **Squash** stretches particles (rain streaks).
- **Shape** Box/Sphere/Cylinder/Disc, ShapeStyle Volume/Surface, ShapeInOut, ShapePartial.
- Methods: `Emit(count)` (default 16), `Clear()`.

## Flipbooks (texture sheets)
`FlipbookLayout`: None, Grid2x2 (4), Grid4x4 (16), Grid8x8 (64), Custom (FlipbookSizeX/Y). `FlipbookFramerate` max **30 fps**. `FlipbookMode`: Loop, OneShot, PingPong, Random. Leave padding between frames (mip filtering). Clients disable flipbooks when memory is low (older phones): reuse textures, keep them small.

## Beam
Texture between Attachment0 and Attachment1 (different objects). Width0/Width1, Color, Transparency sequences, `FaceCamera`, `Curve` via CurveSize0/1 (cubic Bezier). TextureLength/TextureMode: Wrap/Static repeat = length / TextureLength; Stretch repeats TextureLength times.

## Trail
Between two attachments as they move; attachment spacing = width. `Lifetime` (seconds), Color/Transparency, TextureLength/Mode, FaceCamera.

## Highlight
Adornee, FillColor/FillTransparency, OutlineColor/OutlineTransparency, DepthMode AlwaysOnTop or Occluded. No more detail on the page.

## Performance rules from the docs
Test at lowest and highest Editor Quality Level; lower Rate, Lifetime and covered area for mobile; avoid transparency values other than 0 and 1 where possible ([[Performance_and_Remote_Security_Notes]]).

## Open
Mesh-based VFX, Blender flipbook baking, subtle/UI effects: community sources found (DevForum mesh-flipbook threads) but not yet read. Doc conflict: ParticleEmitter reference comment calls LightEmission 1 "multiply" while the guide says additive; the guide is used here.

## Sources
- https://create.roblox.com/docs/effects/particle-emitters
- https://create.roblox.com/docs/effects/beams
- https://create.roblox.com/docs/effects/trails
- https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter
- https://create.roblox.com/docs/reference/engine/classes/Highlight
- 404: /docs/particles

## Related
[[Roblox_Mesh_Specs_and_Import]] · [[Roblox_UI_Implementation]] · [[Tutorial_Queue]] · [[Research_Index]] · [[Roblox_Dev_MOC]] · [[Research_Log]] · [[Server_Validation]] · [[Remote_Event_Overhead]] · [[StreamingEnabled]] · [[MicroProfiler]] · [[Memory_Categories]] · [[DataStore_Safety_Checklist]]
