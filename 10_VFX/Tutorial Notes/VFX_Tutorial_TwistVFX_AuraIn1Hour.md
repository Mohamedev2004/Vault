---
aliases: [Twist VFX aura tutorial]
tags: [roblox, vfx, tutorial, aura, particles, beams, textures, video-notes]
type: reference
source: https://www.youtube.com/watch?v=u2o-wHKDlpw
last_updated: 2026-11-10
status: draft
---
# Tutorial notes: "How to Learn Roblox Aura VFX in 1 Hour" (Twist VFX, 41:46)

Beginner-to-intermediate walkthrough: first a tour of every ParticleEmitter property (0:00-8:20), then a full aura build (8:20-40:00) copied from an anime reference (a glowing blue spirit girl with floating light specks). Times in `[mm:ss]` are video times.

**Evidence quality:** notes come from the full auto-caption transcript plus 7 of 15 sampled frames (a 41 min video is sparsely covered). The presenter gives **no asset IDs** and says the textures come from a texture plugin. Frames show it is **ZonitoVisuals 3.11** (tabs: Artists, Beam/Trails, Flipbooks, Statics, Meshes, Properties, VFX, Scripts, Settings). Exact slider values are mostly not spoken; where a number is given it is listed, otherwise it is marked "by eye".

## 1. Tools seen on screen
- **ZonitoVisuals 3.11**: browse and insert textures; categories Flipbooks, Statics, Beam/Trails. Texture names seen: `Black Triangle Spec`, `BeamSmoke beam 3`, `Snowfall`, `Blurred Spec 9`, plus in the Explorer: `Blurred Spec 6/16`, `Smoke Debris`, `small ember specs`, `electric spec`, `OffCentered Spec 17`, `Mirrored Fading Noise`, `Seven Sided Circle`, `Slightly glowing`, `Shining Smoke Lens`, `Glowing Snowflake Spinning 4x4`, `Snowfall`, `Rainbow`, `Chromatic Shards 2`, `Unique Lens Flare 1`, `Glass Shard Spec`.
- **A VFX Forge style panel** (Emit, Resize, Retime, Copier, Shifter, Curve editor, Attributes) and the line `shared.vfx.emit(workspace.Model)`. The same flow as in [[VFX_Master_Project]]. He uses Resize/Retime so that "slowing down" rescales Lifetime, Rate and Speed together.
- Emission direction gizmo is a plugin too.
- Lighting objects present: Atmosphere, Sky, Bloom, ColorCorrection, DepthOfField, SunRays. He lowers `ClockTime` to darken the scene for showcasing.

## 2. ParticleEmitter property reference (his explanations)
| Property | What he says |
|---|---|
| LightEmission | Glow. Many textures have a black background: raise LightEmission to 1 and the black disappears. [01:22], [33:32] |
| LightInfluence | How much game lighting tints the particle. He usually sets it to 0. [01:43], [09:22] |
| Orientation | FaceCamera (default); FaceCameraWorldUp (faces you but flattens when viewed from above/below); VelocityParallel (aligned with velocity); VelocityPerpendicular (lies flat, used for ground effects) |
| Squash | Stretches the particle; fixes thick textures but not diagonal ones [25:39] |
| ZOffset | Moves the particle toward/away from the camera; a star buried underground reappears at ZOffset 5. For glows he uses 2-4 [12:07] |
| Rotation / RotSpeed | Accept a range typed with a comma: `-360, 360` randomizes each particle |
| Speed | **Never 0**: with perpendicular orientation it can vanish. Use `0.001` [03:49] |
| SpreadAngle | 40 gives a cone, up to 180 |
| Shape / ShapeInOut / ShapeStyle / ShapePartial | Cylinder, Disc, Sphere, Box; In/Out/Both; Volume vs Surface; ShapePartial turns a Disc into a ring (no emission in the centre) or a Cylinder into a cone [04:10-05:13] |
| FlipbookLayout | None, 2x2, 4x4, Custom (new). 4x4 = 16 frames [05:33] |
| FlipbookMode | Loop (needs frame rate), OneShot (once over lifetime), PingPong, Random. `Start Random` picks a random start frame [06:15] |
| Acceleration | Needs the emitter parented to an **Attachment** to be a point source; X/Y/Z direction |
| Drag | "Negative acceleration", slows particles |
| LockedToPart | On: follows a moving part; off: stays where emitted |
| TimeScale, VelocityInheritance, WindAffectsDrag | He never uses them |
| Number sequences | Right-click-style envelope: a "zero envelope" randomizes size inside a graph band [10:22] |

## 3. Aura build, layer by layer
Rig: an Attachment (or Part) on the character, emitters inside, scene darkened.

1. **Floating spirits** [08:59-10:45]: spec texture (`Blurred Spec`, `small ember specs`). Part set transparent. Lifetime short, Speed about 1-3, random direction (SpreadAngle high), LightInfluence 0. He prefers a **size fade over a transparency fade** for specs; size max about 2 with an envelope. Duplicate it with bigger size plus a transparency fade.
2. **Drifting embers** [11:05]: off-centre spec textures plus Rotation `-45, 45` so they float more naturally (also his fire trick).
3. **Body glow** [11:26-13:08]: PointLight (he always uses PointLight) plus an Attachment with a particle using a soft-edged glow texture ("fades out more"). ZOffset 2-4, size not too big (not 10). **Seamless looping trick**: two copies offset by half a lifetime with a V-shaped transparency graph (1 at ends, 0 in the middle) so their transparencies add to constant visibility. Lifetime = Rate = 1 can flicker, hence this. Too bright: raise brightness down; sometimes a dark big copy under a smaller one.
4. **Spec spam** [13:28-14:52]: RNG-aura-game style: many small dots. Set transparency 0 for most of the life and fade only the ends. **Always fade size or transparency**, otherwise particles pop in/out.
5. **Ambient smoke** [14:52-15:34]: tiny amount behind the effect; Shape set to Sphere so it stays near the centre.
6. **Ground effects** [16:15-20:03]: `VelocityPerpendicular`, `Speed 0.001`, then raise size. **ZOffset 0** on the ground (ZOffset moves half underground, clipping). Start with a **ring texture**; ember spec texture reused. Fade in at the start, glow once away from the body. Static colours: use **Brightness instead of transparency** to fade (LightEmission 1, darker colour = more transparent look). Ripples: size graph less than linear (grows fast first). Reuse the same few textures: "you settle into your own theme".
7. **Beams** [20:46-23:12]: spiral beams around the body. Curve size up, face camera, **Segments up** so it is not pixelated, textures that **reach both edges** (non-beam textures split and bunch). Duplicate with **negative curve** to mirror. Wind helps. (Beams are covered in his other videos; see [[Roblox_Particles_Beams_Trails]].)
8. **Lens flare** [23:53-26:20]: a particle with a flare/star texture, rotated 90 degrees, buried under the ground to hide the ugly part, kept very subtle. He uses stars more than flares.
9. **Magic circle on the ground** [26:40-27:00]: very slight, spec burst on top.
10. **Ground glow + spiky ring** [27:42-28:43]: bright glow texture then darkened; ring with spiky edges grows and fades.
11. **Splitting the rig** [29:04]: group (Model) with body parts and a separate "ground" group so ground size can change independently.
12. **Rising shards / snow** [29:45-35:17]:
    - Flipbook that is really a set of static images: **Loop, frame rate 0.01 (not 0), Start Random** = random static variant.
    - World-up lines: set `FaceCameraWorldUp`, flip, small Squash.
    - Final: **snowfall** from above the head: snow flipbook, LightEmission 1 to kill black outlines, Rotation about `-30`, size small, **fade in**, white colour, low glow. Shape **Disc** (a Box shows a square). Raise Rate.
13. **Check** [35:39]: **disable and re-enable everything** to see how it plays when all emitters start together. Adjust beams height, curve size 6.
14. **Character Highlight** [37:02-37:44]: a Highlight on the avatar adds glow without editing particles (outline thickness cannot be raised).
15. **Body particles** [38:04-39:06]: copies on the right arm etc., circle texture with transparency fade; copied across the whole body.
16. **Particle budget** [39:06-40:28]: check Rate vs Lifetime. Avoid roughly 50 alive from one emitter. High Rate with low Lifetime is fine. He lowered one Rate to 6 with little visual loss. No emitter in the 100s.

## 4. Rules and tips worth reusing
- Build with a **reference image**; without one, "just start making stuff".
- Showcase in dark lighting, but **build in normal lighting**: light-to-dark never breaks, dark-to-light often does (except dark/shadow effects).
- Always fade size or transparency.
- Randomize Lifetime and Speed slightly so particles do not move in lockstep.
- Name the objects; group the rig; attachments are relative to their parent.
- Different Enabled-at-different-times emitters desync; enable all at once.
- When out of ideas: specs.
- A particle texture with soft edge for glows; sharp edge needs a huge size.
- Gaps: no exact colours, sizes or rates are given for most layers (judge by eye); the full no-narration build is linked in the video description.

## 5. How this maps to our work
- Ground ring: the video's recipe (`VelocityPerpendicular`, Speed 0.001, ZOffset 0, ring texture) differs from my earlier failed flat-ring attempt in [[VFX_Demo4_FireSpecial]]. Worth retesting.
- Seamless glow: the two-emitter half-lifetime V-graph trick is not yet in our demos; useful for sustained auras ([[VFX_Demo1_BrainrotAura]], [[VFX_Demo2_CosmicAura]]).
- Static variant trick (Loop, 0.01, Start Random) fits our texture libraries with 2x2 sheets.
- His budget rule agrees with [[VFX_Design_and_Budget_Digest]].

## Related
[[VFX_Master_Project]] · [[Roblox_Particles_Beams_Trails]] · [[VFX_Demo2_CosmicAura]] · [[Research_Index]]
