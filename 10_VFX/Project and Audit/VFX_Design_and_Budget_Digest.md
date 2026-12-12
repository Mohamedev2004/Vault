---
aliases: []
tags: [roblox, vfx, design, performance, vfx-forge]
type: reference
last_updated: 2026-11-10
status: draft
---
# VFX Design and Budget Digest

Summary of existing community notes (VFX Design Playbook, VFX Performance Budgets and Culling, VFX Forge EmitModule Reference, the roblox-vfx skill), read on 2026-11-10. The "reference project" figures come from ONE production game and are **rules of thumb, not Roblox limits**. The Rate limit of 400/s (100 on mobile) is verified in the docs: [[Roblox_Particles_Beams_Trails]].

## Design
- Start with a layer table (role, texture, size, transparency, lifetime, brightness, ZOffset), then build.
- Six phases of a hit: anticipation, hot frame (<0.1 s, additive, positive ZOffset), body (0.2-0.4 s), secondaries (0.3-0.8 s), ground (0.3-0.7 s), tail (0.6-2 s). If it feels long, cut hard.
- White core, colored edge, dark edge. Every bright stack needs a dark non-additive layer, otherwise it becomes a white blob.
- Auras: slow layers that do not cover the character: a glow that "breathes" attached to the body, a ring at the feet, dots rising upward, a soft light pointing down. Nothing flashes.
- Scale effects by importance (written and verified tier ladder).

## Performance
- Costs: overdraw (screen area x layers), live particles (~Rate x Lifetime, or EmitCount), draw calls, instance churn, property writes every frame, lights/shadows.
- Build effects on the **client**; the server signals the event. Templates in `ReplicatedStorage`, pooled clones with a cap, `Clear()` on reuse, release after Lifetime.Max + delay.
- VFX lights without shadows; Highlight with a cap (client limit 255).
- Never cut gameplay effects (telegraphs): only simplify them.
- Measure on a real phone: MicroProfiler, Render Stats.
- Unconfirmed limit: whether the engine stops simulating off-screen emitters (the docs only talk about drawing).

## VFX Forge (v1.4.5, measured 2026-10-28 in the LihFolk vault)
- `vfx.init()` -> `shared.vfx`; `vfx.emit(root)` -> handle; `vfx.deinit()`.
- Timing in attributes: `EmitCount`, `EmitDelay`, `EmitDuration`, `TimeScale_*`; for beams `Duration`, `Width0/1`.
- Own emitters: `Enabled=false`, timing in attributes; clone under an invisible anchored Part in Workspace, then `emit`.

## Related
[[VFX_Master_Project]] · [[VFX_Stage1_Audit]] · [[Roblox_Particles_Beams_Trails]]
