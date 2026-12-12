---
aliases: [Video Study]
tags: [roblox, vfx, video, reference-library, showcase]
type: reference
last_updated: 2026-11-10
status: complete
---
# Video study: 7 Roblox VFX showcase clips

Files in `C:\Users\justi\Downloads`, 23-48 s screen recordings with the watermark **"cloudss radar"** (Discord logo). Method (researched 2026-11-10): ffmpeg frames every 3 s tiled into contact sheets, saved in `VFX Reference Library/Video Frames/`; each frame viewed. **These are finished-effect showcases, not tutorials: no process (Blender, Studio panels, properties) is shown.** Audio tracks exist (mean -18 to -24 dB) but I cannot transcribe or listen to them, so nothing is claimed about narration or sound design.

Common format (Seen): two R6-style dummies, a lit grid floor for the first half then the same effect on a dark floor (compare how Brightness/LightEmission behave on dark vs lit ground).

| # | File | Length | Seen | Likely components (Inferred) |
|---|---|---|---|---|
| 1 | `2026-09-11 21-09-50.mp4` | 30.5 s | purple flame/electric aura on both dummies, thin circular slash arcs on the right dummy; lit 0-12 s, dark 15-27 s | flipbook flame PE, lightning PE, ring/arc meshes or beams |
| 2 | `2026-09-20 11-00-30.mp4` (+ identical `(1)`) | 38.7 s | white wispy smoke ring around the head, red ground glow, red hit marker on a limb; lit 0-21 s, dark 24-36 s | smoke-ring texture on a spinning ring, ground-glow PE, small target decal |
| 3 | `2026-09-20 12-02-29.mp4` | 30.9 s | purple aura + thin lightning filaments, purple ground glow; lit 0-9 s, dark 12-27 s | flipbook aura, spark/lightning streak PEs, floor glow |
| 4 | `2026-09-20 11-26-26.mp4` | 31.8 s | orange/gold fire aura with black soot particles, golden sparkles/stars, crescent slash trail; lit 0-12 s, dark 15-30 s | fire flipbook, dark smoke (negative emission), star sprites, trail/beam slash |
| 5 | `2026-09-24 22-48-44.mp4` | 48.4 s | black smoke/void aura, cracked-marble look on the limbs, white eye glow, white lightning bursts at ~9 s and ~39 s | dark smoke flipbook (alpha, not additive), lightning PE |
| 6 | `2026-10-28 21-14-50.mp4` | 23.2 s | red/black energy dome: rotating dark mesh rings with glowing red eye sockets, blade shards, red smoke, bright core | **mesh-based**: rings and shards as MeshParts, PEs for smoke |
| 7 | `2026-09-13 02-29-16.mp4` | 30.8 s | pink-red slash/shard burst: curved glowing arcs, thin black blades, small sparks, ground ripple; 10 distinct burst poses in 30 s | arc meshes/textures, sparks, shockwave ring |

## Takeaways (my analysis from the frames)
- Layer recipe repeats: body aura (flipbook) + sparks/stars + ground glow + one hero shape (ring, slash, mesh ring).
- Dark smoke is shown as *dark* particles on the character (V1, V4, V5): needs normal blend (LightEmission 0) or negative LightEmission, see [[Color Palettes]].
- Lighting changes the read: bright floor washes out additive glows; dark floor makes them pop (V1-V5 show both).
- Compare to the user's measured effects: [[AuraVFX]], [[Sourcing Auras]], [[Parry and Collide]], [[Portal]].

## Not covered
No timestamps of process steps exist because none are shown. Frame sheets are the "timestamp" evidence (3 s grid).

## Related
[[Source Tracking]] · [[VFX Complete Knowledge and Workflow Guide]] · [[Mesh Based Effects]]
