---
aliases: [Particle Systems, ParticleEmitter Config Guide]
tags: [roblox, vfx, particleemitter, config]
type: guide
last_updated: 2026-11-10
status: complete
---
# Particle systems: ParticleEmitter configuration

Source idea (VFX Apprentice): textures are mostly black/white; **color and opacity are set in the particle system**. Property list below is Roblox's `ParticleEmitter` API (Docs-General); the choices per effect are **my recommendation** and untested. Measured real-effect settings live in [[ParticleEmitter Analysis]].

| Goal | Properties |
|---|---|
| Burst, not stream | `Rate = 0`, call `:Emit(n)`; `Lifetime` 0.2-1 |
| Glow | `LightEmission` 1, `Brightness` > 1 (Rec), white-ish `Color` |
| Color change | `Color` ColorSequence over life ([[VFX Color Theory]]) |
| Fade | `Transparency` NumberSequence ending at 1 |
| Grow/shrink | `Size` NumberSequence; `Squash` stretches |
| Flat ground ring | `Orientation = FacingCameraWorldUp`, `ZOffset`, speed 0 |
| Streak along motion | `Orientation = VelocityParallel`, `Speed`, `Drag` |
| Always behind others | negative `ZOffset` (Measured: Portal darkout -1.1) |
| Animated sprite | Flipbook ([[Texture Animation]]) |
| Local-space follow | `LockedToPart = true` |

Layering recipe (Rec, based on the layers seen in the showcases): flash (0.1 s, bright star) + core (soft cloud, LE 1) + ring (shockwave texture) + debris (shards/sparks with gravity) + smoke (normal blend, slow). See [[Video Study - Cloudss Radar Showcases]] for the layered looks and [[Parry and Collide]] for measured layers.

Mistakes: huge `Rate` with long lifetime; color baked in texture then tinted; forgetting `Enabled=false` after bursts; overlapping low-alpha sprites (overdraw).

Related: [[Texture to VFX Reference Map]] · [[Practical Implementation Guides]] · [[Roblox_Particles_Beams_Trails]]
