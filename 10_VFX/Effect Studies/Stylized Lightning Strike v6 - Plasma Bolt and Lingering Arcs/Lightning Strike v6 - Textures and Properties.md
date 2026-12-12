---
aliases: [Lightning Strike v6, Plasma Bolt and Lingering Arcs, StylizedLightningStrikes_v6]
tags: [roblox, vfx, particles, lightning, dust, impact, effect-study]
type: reference
last_updated: 2026-11-11
status: complete
---

# Lightning Strike v6 - Textures and Properties

Five one-shot ground strikes built on 2026-11-11 in the place "VFX" as `Workspace.StylizedLightningStrikes_v6` (row at z = -64, x = -40 to 40, 20 studs apart; Q5 at x = 40, Q1 at x = -40). Each model is more detailed than the one before it. Status: presented, waiting for the owner's approval.

Later the same day the row (and the v5 row) was no longer in the place: the owner kept Q5 as `ReplicatedStorage["Lighting VFX"].lighting` (one invisible 1x1x1 part, 18 emitters), with their own tuning and one added bolt emitter (`117165901479515`). The values in this note describe the row as built; `build_lightning_models_v6.luau` recreates it. The click-to-strike scripts below play the owner's `lighting` part.

Changes from [[Lightning Strike v5 - Textures and Properties|v5]], all asked for by the owner:

- The plasma sheet Lightning30 is the main bolt; the thin bolt sheet `9178507829` is gone.
- The bold Beam115 bolt stays, but more transparent.
- Impact13 is the impact; the lens flare and the rainbow flare are semi-transparent and tinted the bolt colour; Glow 2 is the glow.
- More glints, smaller.
- No sparks, no debris, no thrown arcs. One lingering arc layer (Bezier Lightning + Light Grey Lightning) stays on the ground for about 1 s after the strike.
- Ground30 is a semi-transparent crater.
- Dust is thinner and stays low.

Machine-readable copy (every value below comes from it): `build_lightning_models_v6.luau` in this folder.

![[comparison_v6.jpg]]

## Structure

```
Workspace.StylizedLightningStrikes_v6            Folder
├── PreviewLoop_v6_DeleteMe   Script (RunContext Client), temporary: fires each model in turn
├── Q1_PlasmaStrike   11 emitters, 11 textures  gain 1     bolt h 16
├── Q2_RingImpact     13 emitters, 13 textures  gain 0.95  bolt h 16
├── Q3_DoubleStrike   16 emitters, 14 textures  gain 0.9   bolt h 18
├── Q4_GroundBreak    18 emitters, 15 textures  gain 0.85  bolt h 18
└── Q5_Overload       21 emitters, 15 textures  gain 0.75  bolt h 20

each model:
Model
└── Strike   Part 1x1x1, invisible, anchored, no collisions (PrimaryPart)
    ├── BeamBolt / Bolt / Restrike / BeamGhost / BoltGlow   Attachments along the bolt
    ├── Flash    Attachment y 2.5             -> Impact, Glow, RainbowFlare, LensFlare, Star, StarCross
    ├── Ground   Attachment y 0.12            -> Crater, CraterWide, ImpactRing, ShockRing
    ├── Burst    Attachment y 0.6             -> Glints, GlintsLate
    ├── Arcs     Attachment y 1.6, sideways   -> BezierArcs, GreyArcs
    └── Dust     Attachment y 1.3, sideways   -> Dust, DustKick
```

`gain` multiplies the Brightness of the flash layers, so the models with more stacked layers do not burn whiter than the lean ones. 79 emitters in total.

## Textures

Path root: `02 - VFX/VFX Textures/Texture Library/`. Library files are `<Category>/Plugin Textures/originals/<id>.png`.

| Asset id | Used by | Sheet | Category | Note |
| --- | --- | --- | --- | --- |
| `17005865240` | PlasmaBolt, PlasmaRestrike | 4x4, about 15 frames | not in the library | Lightning30: the main bolt |
| `79859337113979` | BeamBolt, BeamGhost | single | Beams | Beam115: bold bolt behind the plasma |
| `16892226410` | Impact | single | not in the library | Impact13 |
| `6673021984` | Glow | single | Particle Textures | Glow 2 |
| `109806158272032` | RainbowFlare | single | not in the library | rainbow flare (the library has a different one, `13417142950`) |
| `134484695262597` | LensFlare | single | not in the library | lens flare |
| `14367526987` | BezierArcs | 4x4 | Lightning and Electricity | Bezier Lightning |
| `89116956652289` | GreyArcs | 4x4, 13 frames | Lightning and Electricity | Light Grey Lightning; id read from a blurry card, confirmed by a capture |
| `78777197785281` | Crater, CraterWide | single | not in the library | Ground30 |
| `14590086212` | Glints, GlintsLate, Star, StarCross | single | from v5 | Star113 |
| `82589360934651` | ImpactRing | single | from v5 | |
| `18707464177` | ShockRing | 4x4 | from v5 | |
| `75621905123096` | BoltGlow | single | from v5 | |
| `13388193136` | Dust | single | Smoke and Clouds | |
| `13556798897` | DustKick | single | Smoke and Clouds | |

| | | |
| --- | --- | --- |
| ![[6673021984.png\|130]] | ![[14367526987.png\|130]] | ![[89116956652289.png\|130]] |

Five textures are used by id only and have no file in the library: `17005865240`, `16892226410`, `109806158272032`, `134484695262597`, `78777197785281`. All fifteen were checked loading in Studio.

**Not used, and why**

- `9178507829` (thin bolt), Sparks, Debris, thrown Arcs / BreakArcs / MicroArcs: removed on request.
- The v5 flash glow dot: replaced by Glow 2.
- `127173330487485` ("lens flare spec" in the tutorial note): a different texture from the card the owner sent.
- Ground23 `118883496017040` and sharp circle impact `71260831432005`: ids now known (unreadable in v5), not asked for in v6.

## Shared properties (every emitter)

| Property | Value |
| --- | --- |
| Enabled / Rate | `false` / `0` (BezierArcs and GreyArcs: a Rate for 0.55 s) |
| LightInfluence | 0 |
| LightEmission | 1, except PlasmaBolt 0.5, BeamBolt 0.6, and Crater / Dust layers 0 |
| Attributes | `EmitCount`, `EmitDelay`, `EmitDuration` (VFX Forge / EmitModule convention) |

Palette: WHITE, PALE (196, 224, 255), MAIN (50, 142, 255), DEEP (20, 72, 220), FLARE (90, 160, 255), DUST_A (232, 230, 226), DUST_B (196, 195, 193), GROUND_TINT (226, 230, 240).

## Emitters

`h` = bolt height, `s` = layer size, `g` = the model's gain. Sequences are `time:value`.

### Bolt

| Emitter | Texture | Count | Size | Transparency | Color | Lifetime | Brightness | Delay | Other |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PlasmaBolt | `17005865240` OneShot | 1 | 0:0.8 h, 0.15:h, 1:h; Squash 0.3 | 0:0, 0.55:0.08, 0.8:0.35, 1:1 | PALE, MAIN at 0.15, MAIN at 0.7, DEEP | 0.45 | 1.15 | 0 | LE 0.5, ZOffset 1.5, FacingCameraWorldUp, attachment at 0.56 h |
| PlasmaRestrike (Q3 h 12, Q5 h 13) | same | 1 | same | same | same | 0.36 | 1.1 | 0.2 | |
| BeamBolt | `79859337113979` | 1 | h / 1.85; Squash 0.65 | 0:0.45, 0.3:0.45, 0.42:0.8, 0.55:0.5, 0.8:0.74, 1:1 | PALE > MAIN > MAIN > DEEP | 0.26 | 1.2 | 0 | LE 0.6, ZOffset 0.6, attachment at 0.5 h |
| BeamGhost (Q5) | same | 1 | h 20 | 0:0.7, 0.5:0.82, 1:1 | same | 0.3 | 1.2 | 0.2 | Rotation 180 |
| BoltGlow (Q3 to Q5) | `75621905123096` | 1 | 0.8 h; Squash 0.8 | 0:0.45, 0.5:0.62, 1:1 | MAIN > DEEP | 0.34 | 0.9 g | 0 | ZOffset 0.3, attachment at 0.6 h |

### Flash

| Emitter | Texture | Count | Size | Transparency | Color | Lifetime | Brightness | Delay | Other |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Impact | `16892226410` | 1 | 0:0.5 s, 0.4:s, 1:1.1 s (s 14; 16 in Q4, Q5) | 0:0, 0.5:0.15, 1:1 | PALE > MAIN | 0.12 | 1.3 g | 0.03 | Rotation 0-360, ZOffset 4 |
| Glow | `6673021984` | 1 | s 30 (32 Q4, 34 Q5) | 0:1, 0.06:0.15, 0.5:0.45, 1:1 | MAIN > MAIN > DEEP | 0.9 | 2.4 g | 0.02 | ZOffset 3 |
| RainbowFlare | `109806158272032` | 1 | 0:0.7 s, 1:s (s 22; 24 Q5) | 0:1, 0.08:0.25, 0.5:0.5, 1:1 | FLARE > MAIN | 0.9 | 4.2 g | 0.04 | ZOffset 5 |
| LensFlare | `134484695262597` | 1 | 0:0.6 s, 0.15:s, 1:0.8 s (s 24; 26 Q5) | 0:1, 0.08:0.15, 0.5:0.45, 1:1 | FLARE > MAIN | 0.7 | 5 g | 0.04 | ZOffset 6 |
| Star (Q3 to Q5) | `14590086212` | 1 | 0:0.3 s, 0.15:s, 1:0.55 s (s 16) | 0:0.15, 0.35:0.35, 1:1 | WHITE > MAIN > MAIN | 0.28 | 1.6 g | 0.04 | ZOffset 4.2 |
| StarCross (Q5) | same | 1 | s 11 | same | same | 0.28 | 1.3 g | 0.08 | Rotation 45 |

### Ground

| Emitter | Texture | Count | Size | Transparency | Color | Lifetime | Brightness | Delay | Other |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Crater | `78777197785281` | 1 | 0:0.75 s, 0.06:s, 1:s (s 15; 16 Q4, Q5) | 0:1, 0.04:0.45, 0.6:0.57, 1:1 | GROUND_TINT | 1.5 | 1 | 0.06 | LE 0, flat, Rotation 0-360, ZOffset 0.1 |
| CraterWide (Q4, Q5) | same | 1 | s 25 | 0:1, 0.04:0.65, 0.6:0.77, 1:1 | same | 1.2 | 1 | 0.12 | ZOffset 0.05 |
| ImpactRing (Q2 to Q5) | `82589360934651` | 2 | 0:0.3 s, 0.35:0.85 s, 1:s (s 24; 26 Q4, Q5) | 0:0.15, 0.3:0.3, 0.7:0.65, 1:1 | PALE > MAIN > DEEP | 0.42 | 2.6 | 0.06 | flat, ZOffset 0.2 |
| ShockRing (Q4, Q5) | `18707464177` OneShot | 1 | 0:0.6 s, 0.4:s, 1:s (s 14) | 0:0.1, 0.3:0.3, 1:1 | PALE > MAIN | 0.8 | 1.1 | 0.08 | flat, ZOffset 0.25 |

"flat" = `Orientation VelocityPerpendicular` with Speed 0.01.

### Glints and lingering arcs

| Emitter | Texture | Count | Size | Transparency | Color | Lifetime | Brightness | Delay | Other |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Glints | `14590086212` | 22 (26 Q5) | 0:0, 0.2:1.5, 0.5:0.7, 0.75:1.3, 1:0 (envelope 0.3) | 0:0, 0.5:0.45, 0.75:0, 1:1 | WHITE > MAIN | 0.5-0.95 | 2 | 0.1 | Speed 14-40, Spread 80, Drag 3.5, Acceleration (0, -6, 0), ZOffset 0.8 |
| GlintsLate (Q4 10, Q5 12) | same | | same | same | same | same | 2 | 0.45 | |
| BezierArcs | `14367526987` OneShot | Rate 16 (22 Q5) for 0.55 s | 9 +/- 2 | 0:0, 0.8:0.15, 1:1 | PALE > MAIN | 0.35-0.55 | 1.6 | 0.15 | Speed 10-26, Spread (180, 40), Drag 6, Rotation 0-360, ZOffset 2 |
| GreyArcs | `89116956652289` OneShot | Rate 10 (14 Q5) for 0.55 s | 5.5 +/- 1.2 | 0:0.1, 0.8:0.25, 1:1 | PALE > MAIN | 0.35-0.55 | 1.4 | 0.15 | Speed 10-24, same spread and drag, ZOffset 1.8 |

The arcs start at 0.15 s, emit until 0.7 s and the last ones die at about 1.25 s.

### Dust

| Emitter | Texture | Count | Size | Transparency | Color | Lifetime | Brightness | Delay | Other |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dust | `13388193136` | 9 (10 Q4, Q5) | 0:5, 0.3:9, 1:13; Squash -0.3 | 0:1, 0.08:0.76, 0.5:0.86, 1:1 | DUST_A > DUST_B | 1.3-1.9 | 1.25 | 0.1 | LE 0, Speed 16-28, Spread (180, 6), Drag 2.6, no Acceleration, Rotation +-14, RotSpeed +-5, ZOffset -0.5 |
| DustKick (Q2 to Q5) | `13556798897` | 7 | 3 > 7; Squash -0.2 | 0:1, 0.1:0.7, 0.6:0.82, 1:1 | same | 0.6-1 | 1.25 | 0.08 | Speed 28-42, Drag 4, RotSpeed +-8, ZOffset -0.3 |

## Models

| Model | Layers |
| --- | --- |
| Q1_PlasmaStrike | BeamBolt, PlasmaBolt, Impact, Glow, RainbowFlare, LensFlare, Glints, BezierArcs, GreyArcs, Crater, Dust |
| Q2_RingImpact | Q1 + ImpactRing, DustKick |
| Q3_DoubleStrike | Q2 + PlasmaRestrike, BoltGlow, Star |
| Q4_GroundBreak | Q3 without the restrike, + ShockRing, CraterWide, GlintsLate |
| Q5_Overload | everything, + BeamGhost, PlasmaRestrike, StarCross, denser arcs |

## Why it reads the way it does

- **One bolt, two layers.** The plasma sheet plays once in front (ZOffset 1.5); the bold beam sits behind it at Transparency 0.45 and only thickens the silhouette.
- **Blue stays blue.** The bolt layers are only half additive (LE 0.5 to 0.6) and ramp PALE > MAIN > DEEP, so the stack does not burn to white.
- **Flares as tint, not as rainbow.** Tinted FLARE > MAIN and never more opaque than Transparency 0.15 to 0.25, they add a blue streak and halo without the colour fringes.
- **Something stays after the hit.** The two arc sheets are emitted sideways along the ground for 0.55 s, so the crater keeps crackling for about a second.
- **Dust moves outward, not up.** A sideways attachment with Spread (180, 6) and no upward acceleration keeps it a low ring.

## Measured (2026-11-11)

- Lightning30 tinted WHITE > MAIN at LE 0.7 / Brightness 1.5 reads pale grey-white. PALE > MAIN > MAIN > DEEP at LE 0.5 / Brightness 1.15 gives a saturated blue plasma.
- A flare or glow texture tinted MAIN loses most of its luminance: at Brightness 1.1 to 1.4 with Transparency 0.3 to 0.5 it was invisible. It needs Brightness 2.4 to 5 and a Transparency minimum of 0.15 to 0.25.
- Impact13 at Brightness 1.8, size 18 burns white and hides the bolt. Brightness 1.3, size 14 to 16, PALE > MAIN, Lifetime 0.12 keeps it a flash.
- The Ground30 crater alpha-blended at Transparency 0.3 is too dark; 0.45 > 0.57 (wide layer 0.65 > 0.77) reads as broken ground.
- Thin dust needs Transparency 0.76 > 0.86, otherwise it reads as a grey dome.
- Arcs and the shock ring tinted WHITE > MAIN at Brightness 1.3 to 2 read white; PALE > MAIN at 1.1 to 1.6 stays blue.
- Play capture: the `screen_capture` camera override is ignored in Play and `execute_luau` resets `CameraType`. Holding the camera with `BindToRenderStep` at `Camera.Value + 1` (Scriptable + CFrame every frame, then unbind) works.
- A second row's preview loop keeps firing in Play: the v5 dust showed up behind the v6 row. `PreviewLoop_v5_DeleteMe` was set to `Disabled = true` (both rows have since left the place).
- Play test: the loop fires all five models; the console shows only an asset-type error for `rbxassetid://203785492`, which is not from these models.

## Click to strike (2026-11-11)

Left click in Play: the strike appears where the mouse points, for every player.

```
ReplicatedStorage.lighting                                   RemoteEvent
ReplicatedStorage["Lighting VFX"].lighting                   the effect (owner's part)
ServerScriptService.LightningStrikeServer                    Script: checks the position, relays it
StarterPlayer.StarterPlayerScripts.LightningClickStrike      LocalScript: click, raycast, plays the effect
```

1. Client: `UserInputService:GetMouseLocation()` > `Camera:ViewportPointToRay` > `workspace:Raycast` (300 studs, excluding the character and the `Workspace.LightningStrikes` folder) > `FireServer(position)`.
2. Server: accepts only a `Vector3` within 450 studs of the player's HumanoidRootPart, at most one strike per player every 0.15 s, then `FireAllClients(position)`. It only relays a visual effect.
3. Every client: clones `lighting`, puts its centre half its height above the hit point, emits each emitter from `EmitCount` / `EmitDelay` / `EmitDuration`, and removes the clone 0.25 s after the last particle can fade (1.9 s with the current values).

Optional: a part named `lightingdebris` in `Lighting VFX` is thrown as 5 chunks. Without it, nothing is thrown.

Measured in Play (2026-11-11):

- A real left click at one screen point gave one strike exactly at the raycast point for that pixel; `gameProcessed` was false.
- The server dropped a string, a position 5000 studs away and a NaN position; 6 calls in one frame gave 1 strike.
- The strike folder was empty again 2.2 s after the last strike.
- The mouse tool's y is the viewport y without the 58 px top inset; `GetMouseLocation()` includes it, and `ViewportPointToRay` expects that value.
- The owner's own `StarterPlayerScripts.LightningTest` also listens to the same RemoteEvent. It stops at its line 6 (`lightingdebris` does not exist), so it only prints an error per strike. If it is fixed, each click plays two strikes: keep one of the two scripts.

![[capture_click_play.jpg]]

**Current state (later on 2026-11-11):** the owner removed `LightningClickStrike`, added the `lightingdebris` part (4x1x2) and asked for one short script. The place now runs `StarterPlayerScripts.LightningTest` (`click_strike/LightningTest.client.luau`, 42 lines): `Mouse.Button1Down` > `FireServer(mouse.Hit.Position)`, and on the reply it clones `lighting`, emits by attributes and throws 5 `lightingdebris` chunks. `LightningStrikeServer` is unchanged. Verified in Play: every click gave one strike and 5 chunks, no script errors. `LightningClickStrike.client.luau` stays here as the longer variant (camera raycast that ignores live strikes).

## Crater shows as a dark square (2026-11-11)

Seen by the owner in Play: the crater is a dark square sheet with straight edges instead of broken ground.

| Property of `Ground.Crater` | v6 value (captured, read as broken ground) | Value in the place now (owner's edit) |
|---|---|---|
| ZOffset | 0.1 | 10 |
| Size | 0.75 x 15 > 15 at 6% of life | 25 constant |
| Transparency | 0:1, 0.04:0.45, 0.6:0.57, 1:1 | 0.51 > 1, no fade-in |
| Lifetime | 1.5 | 1 |

- `ZOffset` is in studs toward the camera: 10 draws the flat sheet in front of characters and chunks and makes it look larger; it no longer sits on the floor.
- The texture is alpha-blended (LightEmission 0), so any part of its border that is not fully transparent shows as the edge of a square once the sheet is large, dark and not covered by dust.
- A constant size with no fade-in makes it pop in as a slab.
- Suggested order to fix: ZOffset back to 0.1 to 0.2 first, then transparency and size.
- **Not verified by capture:** `screen_capture` returned a black scene that session, and `CreateEditableImageAsync` cannot read the texture ("no permission to load asset"). Which of the three changes shows the square is not confirmed.
- The owner is retuning this emitter themselves; the place was left as it is.

## Known limits

- Mid-animation (frames 6 to 8) the plasma sheet looks like a tall flame spike more than a bolt.
- Where additive layers stack (hit point) the blue goes lighter, toward cyan.
- The flares are deliberately subtle.
- The dust clouds merge when all five models fire together; the preview loop fires them one at a time.
- `TryBeginRecording` returns nil in this session, so the build is not an undo step.
- The place has no `EmitModule`; the preview is a temporary loop script that reads the same attributes.

## Files in this folder

- `build_lightning_models_v6.luau` - rebuilds the row (same values as the live row)
- `comparison_v6.jpg` - reference on top, three frozen captures below
- `capture_v6_t013.jpg`, `capture_v6_t042.jpg`, `capture_v6_t085.jpg` - stage-and-freeze captures in Edit
- `capture_v6_play.jpg` - a frame from Play (a v5 strike is visible behind; its loop was still running)
- `click_strike/LightningClickStrike.client.luau`, `click_strike/LightningStrikeServer.server.luau` - the click-to-strike scripts, same code as in the place
- `click_strike/LightningTest.client.luau` - the short client script now in the place (click + listener + 5 chunks)
- `click_strike/capture_click_play.jpg` - a strike spawned by the scripts in Play

## Related

- [[Lightning Strike v5 - Textures and Properties]]
- [[Texture Library]]
- [[Texture-to-VFX Index]]
- [[VFX_Master_Project]]
- [[VFX Index]]
