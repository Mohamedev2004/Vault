---
aliases: [VFX Color Theory]
tags: [roblox, vfx, color, palette]
type: guide
last_updated: 2026-11-10
status: complete
---
# VFX color theory

**Source:** textures are grayscale; color is applied in-engine ([[VFX Apprentice - Textures Meshes Shaders]]). **Seen** in the showcase videos: each aura is one dominant hue (purple, white/red, orange, black/white, pink) on a dark floor, with a hot near-white core ([[Video Study - Cloudss Radar Showcases]]). Everything below is **my recommendation**.

- One dominant hue + one accent + white-hot core.
- Color over life: hot→cool (white → yellow → orange → dark red → transparent) for fire; bright → saturated → dark for smoke.
- Additive glow (`LightEmission` 1) washes toward white; keep base color saturated and let overlap whiten.
- Dark effects (black void smoke) need normal blending (`LightEmission` 0) on a dark floor, with a bright accent such as white lightning.
- Contrast: lit floor needs saturated, mid-value colors; dark floor allows pale neon.
- Keep a shared palette per ability family; see [[Color Palettes]] for measured palettes in the place.

Related: [[Particle Systems]] · [[Animation and Timing]] · [[VFX Complete Knowledge and Workflow Guide]]
