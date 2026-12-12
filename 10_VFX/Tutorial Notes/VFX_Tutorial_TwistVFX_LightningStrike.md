---
aliases: [Twist VFX lightning strike tutorial]
tags: [roblox, vfx, tutorial, lightning, particles, trails, textures, video-notes]
type: reference
source: https://www.youtube.com/watch?v=GlDhWYsR05s
author: Twist VFX
published: 2026-05-31
last_updated: 2026-11-11
status: Measured 2026-11-11
---
# Tutorial notes: "How to Make a Lightning Strike Effect | Roblox Studio" (Twist VFX, 45:17)

A blue lightning strike built from about 25 ParticleEmitters, a Trail, and flying debris rocks, then triggered by a mouse click through a RemoteEvent. Chapters: 0:00 Intro, 0:11 Particles, 27:51 Scripting, 45:07 Outro. Times in `[mm:ss]` are video times.

Related: [[VFX_Tutorial_TwistVFX_AuraIn1Hour]] (same author and plugin set), [[Texture Library]], [[Plugin Texture Index]].

## How this was measured (2026-11-11)
- **Settings seen** come from the 4K (3840x2160) video. I read the Studio Properties panel and the Attributes window (Emit Count / Delay / Duration) one frame at a time, at the last stable selection of each emitter (37 selection clusters found by an automatic scan of the whole Particles chapter).
- **Settings spoken** come from the full auto-caption transcript (355 segments). They were not checked on screen and are marked *spoken*.
- The Properties panel is tall, so only part of it shows at once. A value that was scrolled off, hidden by the cursor or by a popup is written **not visible**. Nothing was guessed.
- The presenter gives no asset IDs out loud. Every ID below was **read from the Texture field** on screen.
- Times are the frame label of each capture (the value shown at that moment, often the final one for that emitter).

## Tools seen on screen
- **ZoniteVisuals [EARLY ACCESS 2]**: texture browser plugin. It names each inserted emitter after its texture (for example `Lightning30`, `Impact13`, `Star113`, `Beam115`). `rainbow flare` comes from its Personal Textures. The aura note spells an older version "ZonitoVisuals 3.11".
- **VFX Forge style windows**: Emit, Resize, Rotate, Color, Shifter, Curve editor, Attributes. The Attributes window sets `EmitCount`, `EmitDelay` and `EmitDuration` for each emitter, which the script below reads.
- A **Screen Effect** attribute window was open at [26:28]: Enabled, Part, Distance, Scale, Offset, Position, Rotation.
- Also loaded: Moon Animator, Lunar Sound V2.

## Hierarchy (Explorer at [27:43])
`Part` (4, 1, 2, Plastic, Medium stone grey) holds the attachments `bolt`, `impact`, `ground`, another `Attachment` with a child `Trail`, and the emitters below. Seen in the Explorer at the end: `rainbow flare`, `Impact23`, `Bright Thin Prong Star`, `realistic smoke 3`, `2x2 Smoke Grey`, `Part > Attachment > Beam115`, `Attachment`, `Bezier Lightning`, `Light Grey Lightning`.

Attachment `ground` [08:26]: Position 0, 0.119, 0, Orientation 0, 0, 0.

## Emitters (values seen on screen)
Common to almost every emitter: `LightInfluence` 0, `EmissionDirection` Top, `Enabled` off at the end (the script turns them on), and **Emit Delay 0**. *NS* = NumberSequence (curve, values not shown in the field). *CS* = ColorSequence.

| Time | Emitter | Parent | Texture | Brightness | Color | LightEmission | Orientation | Size | Squash | Transparency | ZOffset | Lifetime | Emit Count / Duration | Other values seen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [01:41] | Lightning Tower (renamed from Lightning14) | Attachment | `70391591954811` | 4 | 90, 142, 255 | 0 | FacingCameraWorldUp | 10 | 0 | 0 | 0 | 0.5 | 1 / 0 | |
| [03:17] | Lightning30 | Attachment | `17005865240` | 7 | 90, 142, 255 | 0 | FacingCameraWorldUp | 13.5 | 0 | 0 | 1 | 0.5 | 1 / 0 | |
| [05:20] | Lightning12 | bolt | `17005511675` (last digits partly under the cursor; check before using) | 2 | 90, 142, 255 | 0 | FacingCameraWorldUp | 13.5 | -0.25 | 0 | 1 | 0.5 | 1 / 0 | |
| [06:15] | rainbow flare | Attachment | `109806158272032` | 0.2 | 90, 142, 255 | 1 | FacingCamera | 25 | 0 | NS | 8 | 1 | 1 / 0 | |
| [09:43] | ParticleEmitter | Part | `rbxasset://textures/particles/sparkles_main.dds` (built-in, field shows `…s/particles/sparkles_main.dds`) | 7 | 90, 142, 255 | 0 | FacingCamera | 5 | 0 | 0 | 2 | 0.3 | 0 / 2 | |
| [10:43] | Diamond Burst | Part | not visible | not visible | not visible | not visible | not visible | not visible | not visible | 0 | 7 | 0.1 | 0 / 1 | Enabled on at this point; Rate 4; Rotation -360, 360; RotSpeed 0; Speed 0.001; SpreadAngle 0, 0; Shape Disc; ShapeInOut Outward; ShapePartial 1. Earlier [10:31]: Lifetime 0.2, 0.3, Rate 2; [10:38]: Rate 5 |
| [10:49] | High Glow Lightning | Part | `14197139100` | 7 | 90, 142, 255 | 0 | FacingCamera | 5 | 0 | 0 | 7 | 0.1 | 0 / 1 | Enabled on |
| [12:11] | realistic smoke | Part | `133046905616495` | 15 | 255, 255, 255 | 0 | FacingCameraWorldUp | 5 | 0 | 0 | 2 | 0.5, 1 | 5 / 0 | At [11:38] it was still blue, ZOffset 7, Lifetime 0.1, Duration 0.7 |
| [13:05] | realistic smoke (second copy, name ends with a space) | Part | `73151107154076` | 0 | 255, 255, 255 | 0 | FacingCamera | NS | 0 | NS | 4 (label half hidden by the curve editor) | 0.5, 1 | 5 / 0 | |
| [13:24] | 2x2 Smoke Grey | Part | `13975873083` | 5 | 255, 255, 255 | 1 | FacingCamera | NS | 0 | NS | 3.5 | 0.5, 1 | 3 / 0 | |
| [14:02] | Edited expansion | ground | `16940431172` | 5 | 90, 142, 255 | 0 | VelocityPerpendicular | NS | 0 | NS | 0 | 0.2 | 1 / 0 | |
| [14:42] | CirclesFlipBook6 | ground | `132233428079987` | 10 | 90, 142, 255 | 0 | VelocityPerpendicular | NS | 0 | 0 | 0 | 0.3 | 1 / 0 | |
| [16:50] | sun ray | impact | `129922860680208` | 1 | 90, 142, 255 | 1 | FacingCamera | NS | 0.5 | NS | 0 | 0.3 | 3 / 0 | |
| [17:37] | sharp circle impact | ground | `71260831432005` | 5 | 90, 142, 255 | 0 | VelocityPerpendicular | NS | 0 | NS | 0 | 0.15 | 1 / 0 | |
| [18:40] | lens flare spec | Part | `127173330487485` | not visible | not visible | not visible | not visible | NS | 0 | NS | 7 | 1 | 2 / 0 | Rate 3; Rotation -360, 360; RotSpeed 0; Speed 0.001; SpreadAngle 0, 0 |
| [19:28] | Glowing Spec 20 | Part | `11201546023` | 3 | 90, 142, 255 | 0 | FacingCamera | NS | 0 | 0 | 7 | 1 | 3 / 0 | |
| [20:55] | Bright Thin Prong Star | Part | not visible | not visible | not visible | not visible | not visible | not visible | not visible | 0 | 7 | 0.3, 0.7 | 5 / 0 | Rate 3; Rotation -360, 360; RotSpeed 0; Speed 60, 100; SpreadAngle 90, 90; Disc, Outward, ShapePartial 1 |
| [21:28] | Star flare | Part | `132319674217267` | 10 | CS (blue) | 0 | FacingCamera | NS | 0 | 0 | 7 | 1, 1.25 | 2 / 0 | |
| [21:51] | Lightning Spark 4x4 | Part | not visible | not visible | not visible | not visible | not visible | not visible | not visible | not visible | not visible | 0.3, 0.6 | 3 / 0 | Rate 3; Rotation -360, 360; RotSpeed 0; Speed 60, 100; SpreadAngle 90, 90; Disc, Outward, ShapePartial 1, ShapeStyle Volume; FlipbookLayout Grid4x4 |
| [22:57] | Glow 2 | impact | `6673021984` | not visible | not visible | not visible | not visible | 35 | 0 | NS | 15 | 0.9 | 1 / 0 | Rate 20; Rotation 0; RotSpeed 0; Speed 0.003; SpreadAngle 0, 0 |
| [23:17] | Ground23 | ground | `118883496017040` | 0 | 255, 255, 255 | 0 | VelocityPerpendicular | NS | 0 | NS | 0 | 1 | 1 / 0 | Curve editor open on Transparency |
| [24:32] | Breaking Apart Dark | Part | `86661686280797` | 2 | CS (blue) | 1 | FacingCameraWorldUp | 5 | 0 | 0 | 0 | 0.4 | 0 / 0.7 | |
| [24:39] | Impact13 | impact | `16892226410` | 10 | 90, 142, 255 | 0 | FacingCamera | NS | 0 | NS | 4 | 0.05 | 1 / 0 | |
| [25:09] | Star113 | impact | `14590086212` | 0.5 | 90, 142, 255 | 1 | FacingCamera | NS | 0 | NS | -2 | 0.2 | 1 / 0 | |
| [26:15] | realistic smoke 3 | Part | not visible | not visible | not visible | not visible | not visible | not visible | not visible | not visible | not visible | 0.5, 1 | 7 / 0 | Rate 4; Rotation -90; RotSpeed 0; Speed 140; SpreadAngle 0, 180; Shape Box, Outward, Volume; FlipbookLayout None; Acceleration 0, 0, 0; Drag 15; LockedToPart off; TimeScale 1; VelocityInheritance 0; WindAffectsDrag off |
| [27:47] | Bezier Lightning + Light Grey Lightning (2 selected) | Part | mixed | mixed | CS | 0 | mixed | 1.92308 | 0 | 0 | 2 | not visible | 0 / 0.7 | Enabled on. At [27:43] ZOffset was 7 |
| [10:21] | 2 emitters selected (names not shown) | Part | mixed | not visible | not visible | 0 | FacingCamera | 5 | 0 | 0 | 7 | being typed (`.2, `) | 0 / 1 | Enabled on; Rotation -360, 360; RotSpeed 0 |

### Trail (`Part > Attachment > Trail`, [26:50] and [26:58])
TextureLength 1, TextureMode Stretch, Transparency 0, Attachment0 and Attachment1 = Attachment, Enabled on, Lifetime 2, MaxLength 0, MinLength 0.1, WidthScale 1 at [26:50], then a NumberSequence at [26:58]. **Texture: not visible** (scrolled off the top). At [27:14] the panel title read `Trail "Beam115"` while switching selection, so `Beam115` (the ZoniteVisuals texture name) is most likely this kind of Trail; its own settings were never shown.

## Settings spoken in the transcript (not checked on screen)
- Lightning bolts: Orientation FaceCameraWorldUp; size about 10, later 7; ZOffset used to keep them in front.
- Impact flash: Lifetime 0.05 (matches Impact13 above).
- Ground ring: VelocityPerpendicular with SpreadAngle 180; a second ring with emit count about 150 and Drag.
- Glow impact: Lifetime 1, constant size, Transparency fade in and out. Glow lifetime range 0.8-1.25.
- Rainbow flare: kept at low Brightness (0.2 on screen).
- Ground pieces: VelocityPerpendicular, about 15, Brightness 10.
- One emitter with VFX Forge EmitDuration about 2 s, Shape Disc; he notes that ZOffset was left at 20 by mistake.
- Arc lightning on the ground: Lifetime 1, changed to 0.5.
- Smoke: "realistic smoke" texture, FaceCamera, ZOffset 4, dark/black colour, LightEmission raised.
- Sun ray: negative ZOffset, Rotation from -120 to 45 / 90, squashed.
- Specks: tiny, dark blue, Drag, emit up to about 1,600, colour gradient of blue shades.
- Slower lightning: Rate 1.5, then 4.
- Debris rock: a Trail with width 1, with the lightning emitter pasted onto it (Ctrl+Shift+V = paste into).

## Textures and the Texture Library
20 distinct asset IDs were read on screen, plus one built-in engine texture. 8 are already in [[Texture Library]] (originals stored); 12 are not in the library and were **not downloaded or inspected** in this pass.

| Asset ID | Used by | In the library | Category / plugin source |
|---|---|---|---|
| `70391591954811` | Lightning Tower | yes, original | Lightning and Electricity · VFX Studio Lightning `Images/up_ray_00000` (4x4) · easyVFX Flipbooks/Bursts/4x4 |
| `14197139100` | High Glow Lightning | yes, original | Lightning and Electricity · VFX Studio Lightning `Images/0003` (8x8) · easyVFX Flipbooks/Debris/8x8 |
| `13975873083` | 2x2 Smoke Grey | yes, original (user account) | Smoke and Clouds · VFX Studio Smoke `a` (2x2) · easyVFX Flipbooks/Fog/2x2 |
| `16940431172` | Edited expansion | yes, original (user account) | Impact Textures · VFX Studio Impact `Images/waterflip` (4x4) · easyVFX Flipbooks/Bursts/4x4 |
| `11201546023` | Glowing Spec 20 | yes, original (user account) | Particle Textures · VFX Studio Spec `Images/cool shard` · easyVFX Static/Debris |
| `6673021984` | Glow 2 | yes, original (user account) | Particle Textures · VFX Studio Spec `Glow particle` · easyVFX Static/Fog |
| `86661686280797` | Breaking Apart Dark | yes, original (user account) | Debris and Ground · easyVFX Flipbooks/Debris/4x4 |
| `14590086212` | Star113 | yes, original | Flares and Glows · VFX Studio Flare `Images/sparkel` · easyVFX Static/Shines |
| `17005865240` | Lightning30 | no | - |
| `17005511675` | Lightning12 | no (ID partly under the cursor) | - |
| `109806158272032` | rainbow flare | no | ZoniteVisuals Personal Texture |
| `133046905616495` | realistic smoke | no | - |
| `73151107154076` | realistic smoke (copy) | no | - |
| `132233428079987` | CirclesFlipBook6 | no | - |
| `129922860680208` | sun ray | no | - |
| `71260831432005` | sharp circle impact | no | - |
| `127173330487485` | lens flare spec | no | - |
| `132319674217267` | Star flare | no | - |
| `118883496017040` | Ground23 | no | - |
| `16892226410` | Impact13 | no | - |
| `rbxasset://textures/particles/sparkles_main.dds` | ParticleEmitter [09:43] | built-in engine texture, no asset ID | listed by easyVFX as a built-in |

Textures whose ID was never on screen: Diamond Burst, Bright Thin Prong Star, Lightning Spark 4x4, realistic smoke 3, Impact23, Bezier Lightning, Light Grey Lightning, the Trail and Beam115.

## Scripting section [27:51-45:07]
- A `RemoteEvent` in ReplicatedStorage. A LocalScript fires it with `mouse.Hit` on `Button1Up`.
- Server `OnServerEvent`: clones the VFX model from ReplicatedStorage to the clicked CFrame, raised slightly on Y, and calls `Debris:AddItem(clone, 1.5)`.
- It loops over the descendants: if the `EmitCount` attribute is above 0 it calls `:Emit(EmitCount)`, otherwise it sets `Enabled = true` and turns it off again after the `EmitDuration` attribute. A short `task.wait()` was needed before emitting, or the first burst was lost.
- Debris: 5 parts, CanCollide on, not anchored, `SetNetworkOwner(player)`, random `AssemblyLinearVelocity` (±20 outward, Y 50-70 in the final version), size 0.75-1.5 then 0.5-2.5, SmoothPlastic, random Orientation, colour matched to the baseplate.
- Security note (mine, not from the video): the server trusts the client's `mouse.Hit`. In a real game, check the distance from the player and rate-limit the remote before spawning. Giving network ownership of the debris to the clicking player is fine for cosmetic parts only.

## Final product reference (Measured 2026-11-11)
Frames of the finished effect, cut from the video's intro showcase (0:00-0:11, the effect fired 6 times on a baseplate) and from the final play test with a character [45:02]. Source quality: **640x360 only** (the only stream that could be downloaded; 1080p was not available to the downloader), so these are for timing and composition, not for reading textures. Files are in `Reference Frames/TwistVFX LightningStrike/`.

**One strike, one frame every 0.1 s** (intro 7.35-8.45 s, left to right, top to bottom):

![[lightning_strike_timeline_0.1s.jpg]]

What happens over time (read from the frames above):

| Time after impact | What is on screen | Emitters that most likely make it |
|---|---|---|
| 0.0 s | Huge white-blue flash filling the area, star-shaped glints, a bright flat ring on the ground with spiky edges, a short bolt above it | Glow 2, Star flare, Impact13, High Glow Lightning, sharp circle impact / Edited expansion, rainbow flare |
| 0.1 s | Tall jagged bolt standing on the impact point, dark scorch ring and smoke appear | Lightning Tower, Lightning30, Lightning12, 2x2 Smoke Grey, Ground23 |
| 0.2-0.3 s | Bolt shrinks into curling arcs at ground level; grey rocks fly up and out; dark smoke spreads | Bezier / Light Grey Lightning, debris parts (script), realistic smoke |
| 0.4-0.6 s | Thin blue arcs and streaks along the rock paths (the trail on each rock), smoke fading | Trail (Beam115), Lightning Spark 4x4, Bright Thin Prong Star |
| 0.7-1.0 s | Only small sparks and specks left | Glowing Spec 20, lens flare spec, Star113 |
| about 1.1 s | Clear: nothing left but the rocks on the ground | - |

The "most likely" column is my match between the look and the emitter settings in the table above (lifetimes, orientations, textures). It was **not** confirmed by toggling emitters.

Key frames (full 640x360):

| Flash (impact) | Bolt + ground ring | Debris + smoke | Fading arcs |
|---|---|---|---|
| ![[lightning_strike_intro_7.4s.jpg]] | ![[lightning_strike_intro_7.5s.jpg]] | ![[lightning_strike_intro_7.7s.jpg]] | ![[lightning_strike_intro_8.0s.jpg]] |

Final play test, triggered by a click in game [45:02]: the flash, the ground ring and a rock flying out with its blue trail.

![[lightning_strike_playtest_45m02s.jpg]]

Look to aim for when rebuilding it: one colour family (blue 90, 142, 255 tinted to white at the core), a very short white flash, then a dark smoke and scorch layer that makes the blue arcs read, and debris that keeps the effect alive for about 1 s after the 0.1 s bolt.

## Known limits
- Rate, Speed, SpreadAngle, Shape, Flipbook and Motion values are known only for the emitters whose panel was scrolled down on screen (Diamond Burst, lens flare spec, Bright Thin Prong Star, Lightning Spark 4x4, Glow 2, realistic smoke 3).
- NumberSequence and ColorSequence keypoints (Size and Transparency curves, the blue gradients) were never opened on screen in a readable way.
- The 0:30 and 1:12 frames and the Beam115 settings were not read.
- The 12 missing textures could be added to the library later with the same anonymous / user-account download flow used for the plugin archive.
