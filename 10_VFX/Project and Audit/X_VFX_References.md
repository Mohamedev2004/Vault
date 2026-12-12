---
aliases: [X VFX references, aura references]
tags: [vfx, aura, lightning, water, x-research]
type: reference
last_updated: 2026-11-10
status: draft
---
# X VFX References (auras, lightning, water, slashes)

Source: X searches "roblox vfx", "roblox aura / slash / explosion", viewed 2026-11-10. Palettes **measured** from a single video frame (approximate). Methods are **Inferred** from how the effect looks plus the vault's VFX notes ([[Roblox_Particles_Beams_Trails]], [[VFX_Design_and_Budget_Digest]], [[VFX_Demo2_CosmicAura]]); the authors rarely explain their setup. Check [[VFX_Master_Project]] before building so the user's VFX Forge / EmitModule flow is respected.

## Reference cards

### icydxmon: stylized lightning beam (Oct 2026, 342 likes)
- https://x.com/icedxmon1/status/2107181530837840122
- **Seen**: a vertical blue lightning column landing on a ground ring, bright white core, electric-blue glow, branching bolts curling at the base; dark tile floor, white sun.
- **Palette**: electric blue (#1f6bff range) + white core on dark floor (#141719, #2c2f2c).
- **Feedback in replies (useful)**: bolt ends cut off abruptly; **fade the bolt ends with transparency**. Also "needs SFX". Original-author dispute in replies (the author says it is original).
- **How I would do it**: stacked Beams (core: white, thin; glow: blue, wide, low transparency) with a ColorSequence and a NumberSequence for width; Texture with a lightning strip, TextureMode Stretch, TextureSpeed for flicker; ground ring as Neon part or ParticleEmitter with a ring texture; NumberSequence transparency ramps 0 -> 1 at the ends.

### vlm: stylized waterfall with color variants (May 2026, 1.7K)
- https://x.com/vlmm1992/status/2056050817006793023 (open source; open the place to read the setup)
- **Seen**: teal-cyan translucent column with white edge highlights, foam sphere at the base, droplets.
- **Palette**: #081728 bg, #2e8b95 teal, white foam. "Color variants" = the same rig with a color attribute swapped.
- **How**: beams for the water body + particles for foam/droplets + one color parameter driving all ColorSequences.

### DKEaterrr (DoorknobEater245): auras
- Galaxy aura https://x.com/DKEaterrr/status/1902438913794588730, Nightshade aura https://x.com/DKEaterrr/status/1986087056854933527. Frames sampled mostly black-navy: Galaxy #051a47 / #0e2551 / #0e2a6e; Nightshade #0d162f / #322c6c.
- **Seen (frame colors)**: deep blue/indigo base with lighter blue-violet accents; on black the glow reads strongly.
- **Method (Inferred, consistent with [[VFX_Demo2_CosmicAura]])**: layered ParticleEmitters (wisps rising, orbiting sparkles, ground ring), Beam arcs around the body, Neon accents, color ramps along lifetime, Bloom in the place.

### Other aura/VFX accounts
@MA_ABU (aura showcase, 94K views), @starfall_wav (body auras), @cloudssradar ("Stormfront" aura), @BeccauRblx (aura in 30 min), @CooKIRBLX (Sol's RNG aura), @dabeedfx (water), @aquifye_ (simple VFX), @doublecats1 (flower explosion, commissions), @LOLXCOOK (portal), @skt_iso (scenery), @DKEaterrr (surf board). Texture-pack sellers (e.g. @Atarek_VFX, UE-derived textures) are paid: use only as pattern reference.

## Common design patterns across these effects (Inferred)
1. **Dark ground, bright core**: effects are shown on near-black backgrounds; the same effect looks weaker on a bright map. Test in day lighting too.
2. **Two-layer color**: white/pale core + saturated colored glow.
3. **Fade every end**: Transparency NumberSequence ending at 1, and size shrink at the end of life.
4. **Texture does the style**: 4-6 well-drawn textures (wisp, ring, spark, streak, noise) reused with different colors.
5. **Timing**: anticipation (0.1-0.2 s), peak, long soft tail.
6. **Budget**: cap particle Rate and LifeTime; count emitters per aura before shipping ([[VFX_Design_and_Budget_Digest]]).

## Checklist
- Looks right on dark and bright backgrounds?
- Ends fade (no popping)? Color driven by one attribute? Lifetime/rate within the budget digest? SFX layered?

## Related
[[Roblox_Particles_Beams_Trails]] · [[VFX_Master_Project]] · [[VFX_Demo2_CosmicAura]] · [[VFX_Demo3_SwordHit]] · [[X_Creators_Index]] · [[Research_Index]]
