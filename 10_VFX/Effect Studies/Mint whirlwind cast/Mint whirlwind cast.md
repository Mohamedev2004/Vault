---
aliases: [Mint whirlwind cast, whirlwind click cast, tornado cast, wind aura]
tags: [roblox, roblox/vfx, vfx, mesh-vfx, particles, tornado, wind, aura, remotes, measured]
type: effect-study
last_updated: 2026-11-13
status: complete
---
# Mint whirlwind cast

Left click: an aura (sparkles, spinning ring meshes, a small wind cone) wraps the caster, and the mint whirlwind of [[Tornado burst recreation]] (section 8) spawns in front and travels forward. Visual only, no damage. Everything here is **Measured 2026-11-13** in the place "VFX" (placeId 128992748674573, `StreamingEnabled` on, Baseplate top at y = 0). The place was not saved or published by me.

> [!info] Read in two passes
> Studio closed during the first read; the place was reopened the same day and the rest was read then: every beam and emitter of the aura's `Wind2`, and every layer of the whirlwind as it is in this place. Still not read: the text of the string attributes written by the curve editors (`_vfxEditorGraphTransparency`, `SMOOTHSEQUENCE_Size`, and an `EmitCount` stored as text on two smoke emitters). Returning those strings through the Studio tool times the request out.

## Where it lives
| Object | What |
|---|---|
| `ReplicatedStorage.MintWhirlwind` (Folder) | everything the cast needs |
| `…MintWhirlwind.Cast` (RemoteEvent) | client → server "I clicked"; server → all clients "show this cast" |
| `…MintWhirlwind.Whirlwind` (Model, 331 descendants) | copy of the imported `Workspace["8 Mint whirlwind"]` in its rest state |
| `…MintWhirlwind.Aura` (Model, 99 descendants) | the aura template (see below) |
| `…MintWhirlwind.Play` (ModuleScript) | the layer player: reads the timing attributes and runs one play |
| `ServerScriptService.MintWhirlwindCast` (Script) | checks each cast |
| `StarterPlayer.StarterPlayerScripts.MintWhirlwindCast` (LocalScript) | the click and the visuals |
| `Workspace["8 Mint whirlwind"]` (Model) | the imported original, layers around (146.57, 1.37, -109.22); the scripts never touch it. As found on the second read it is no longer whole (see "What the user changed") |

The place has no `EmitModule`; `Play` is a small stand-alone player that uses the same attribute names (`EmitDelay`, `EmitDuration`, `EmitCount`). Templates sit in `ReplicatedStorage` because streaming is on.

**Rest state of a template:** every part with `EmitDelay` at Transparency 1, emitters disabled, beams with `BaseT` disabled, all parts Anchored with CanCollide / CanQuery / CanTouch off.

## How a cast runs
1. Client: `MouseButton1` (not consumed by the UI) → `Cast:FireServer()` with no arguments.
2. Server: caster alive, has a `HumanoidRootPart`, 2 s cooldown per player → `Cast:FireAllClients(character, root.CFrame)`. The client sends nothing it could fake.
3. Every client:
   - **Aura:** clones `Aura`, plays it, sets its pivot to the caster's root position every frame, removed after 2 s.
   - **Whirlwind:** clones `Whirlwind` 6 studs in front of where the caster stood (ray down 50 studs to find the ground, + 0.15), plays it, and moves it along the caster's flattened look direction: 25 studs in 2.2 s with ease-out `1 - (1 - a)^2`. Removed after 4.5 s. The final burst (2.33 s) goes off where it stops.

| Constant | Value | Where |
|---|---|---|
| `START` | 6 studs | LocalScript |
| `DISTANCE` | 25 studs | LocalScript |
| `TRAVEL` | 2.2 s | LocalScript |
| aura life / whirlwind life | 2 s / 4.5 s | LocalScript (`show(..., life, ...)`) |
| `COOLDOWN` | 2 s | Script |

## The aura (as found after the user's edits)
`Aura` model: pivot (0, 0, 0), PrimaryPart `Root`, scale 1. Positions below are relative to the caster's root.

| Part | What | Settings |
|---|---|---|
| `Root` | Part 1 × 1 × 1, invisible | pivot only |
| `Core` | Part 4 × 5.5 × 2.5, invisible | holds `Sparkles` |
| `RingLow` | MeshPart, mesh `5922911630`, Neon, no texture | y -2.2, yaw 38.8°, colour (127, 222, 125); `EmitDelay 0`, `EmitDuration 0.7`, `ScaleFrom (3, 0.445, 2.878)` → `ScaleTo (7, 1.038, 6.714)`, `Spin 900`, `SpinJitter 0.8`, `FadeOut 0.5`, `MinTransparency 0.05` |
| `RingMid` | MeshPart, mesh `5922911496`, Neon, no texture | y 0, orientation (3.6, 42.1, 11.4)°, colour (156, 222, 156); `EmitDelay 0.12`, `EmitDuration 0.7`, `(3, 0.336, 3.219)` → `(6.5, 0.728, 6.974)`, `Spin -1000`, `SpinJitter 0.8`, `FadeOut 0.5`, `MinTransparency 0.05` |
| `RingHigh` | MeshPart, mesh `5922911630`, Neon, no texture | y +1.8, orientation (-7.2, -36.5, -18.7)°, colour (156, 222, 156); `EmitDelay 0.24`, `EmitDuration 0.7`, `(3, 0.445, 2.878)` → `(6, 0.889, 5.755)`, `Spin 1100`, `SpinJitter 0.8`, `FadeOut 0.5`, `MinTransparency 0.05` |
| `Wind2` | Model, 92 descendants: a copy of the whirlwind's `Wind2` (itself a scaled clone of the looping grey tornado, see [[Tornado breakdown]]) | scale 0.238 (the whirlwind's `Wind2` is 0.409, so 58 % of it); bounding box 5.95 × 4.17 × 5.95; pivot (-0.04, -1.58, 0.12), box centre y +0.27; yaw 45° |

The rings are clones of the whirlwind's `StartRing1` (low), `Arc3` (mid) and `Arc1` (high), and keep those layers' colours. Their rest Transparency is 0.45 / 0.3 / 0.45; it has no effect on the look, because the player sets Transparency every frame.

### `Aura.Wind2` (the wind cone)
A copy of the whirlwind's `Wind2` scaled to 0.238. Compared with the template `Wind2` brought to the same scale, **the only differences are the timing attributes** (73 beams and emitters):

| Layers | Whirlwind `Wind2` | Aura `Wind2` |
|---|---|---|
| 48 beams (`Beam2`, `Beam3`, `Beam5` × 16) | `EmitDelay 0.5`, `EmitDuration 1.6` | `EmitDelay 0`, `EmitDuration 0.75` |
| 23 emitters (`Windsfr` × 10, `Main swirl body` × 3, `Main swirl effect` × 2, `smoke1…4` × 2) | `EmitDelay 0.5`, `EmitDuration 1.25` | `EmitDelay 0`, `EmitDuration 0.75` |
| 2 `Windparawindow` | `EmitDelay 0`, `EmitDuration 0` (with `EmitCount 0`: never emit) | `EmitDelay 0`, `EmitDuration 0.75` (now emit at rate 25) |

`_PartIcleNativeDurationGen` went up by 7 on each emitter (a counter the Part_Icles plugin raises on every edit).

**Structure** (sizes at scale 0.238):
- `Linglang`: Part 0.019 × 4.032 × 0.019, invisible, yaw 45°, centre 1.92 studs above the model pivot. Holds 16 emitters.
- `TornadoPart`: Part 5.952 × 0.476 × 5.952, invisible, yaw 45°, at the pivot. Holds 16 attachments `Floor1…Floor16` (height 0.34 to 2.95, radius 1.45 to 3.27), `Attachmentsmuke` at its centre (5 emitters) and 4 smoke emitters.
- Each `Floor` attachment carries three beams to the next one (for example `Floor1` at (-2.07, 1.79, -0.03) → `Floor2` at (0.17, 1.78, -2.26)): the beams form four quarter-turn rings, tilted about 30°.

**Beams** (all: Color (149, 218, 157), `TextureLength 1`, `TextureMode Stretch`, `LightEmission 0`, `LightInfluence 0`, `Brightness 1`, `Segments 100`, `FaceCamera` off, rest Transparency 1, disabled):

| Beam | Texture | `BaseT` | TextureSpeed | ZOffset |
|---|---|---|---|---|
| `Beam2` | `130414031179645` | 0.7 | 6 | 0.002 |
| `Beam3` | `92862385030924` | 0.9 | 7.5 | 0 |
| `Beam5` | `138319609723740` | 0.8 | 7.5 | 0.001 |

| Ring (4 attachments each) | Width | CurveSize0 / CurveSize1 |
|---|---|---|
| a | `Beam2` 5.568, `Beam3` 7.68, `Beam5` 4.8 | 1.446 / 1.084 |
| b | 2.112 | 1.446 / 1.084 |
| c | 0.768 | 0.768 / 0.576 |
| d | 2.112 | 2.88 / 0.384 |

`BaseT` is the most opaque the beam gets: the player fades it from 1 to `BaseT` over the first 15 % of its window and back over the last 30 %.

**Emitters in `Linglang`** (all: Color (119, 214, 109), `LockedToPart` on, disabled at rest). Sizes are at scale 0.238.

| Emitter | Texture | Settings |
|---|---|---|
| `Windsfr` × 7, shared | | Size 0 → 4.29 (0.18) → 5.68, Rate 8, SpreadAngle (15, 15), Rotation -360..360, RotSpeed -250, LightEmission 1, LightInfluence 0, VelocityPerpendicular, Disc / Volume / Outward, ShapePartial 0 |
| `Windsfr` 1 | `139882555533361` | `EmitCount 8`, Transparency 0.83 → 0.76 (0.16) → 1, Lifetime 0.15–0.8, Speed 0.019, Drag 0, Brightness 1 |
| `Windsfr` 2 | `15602640682` | `EmitCount 5`, otherwise as 1 |
| `Windsfr` 3 | `108126894652583` | `EmitCount 8`, otherwise as 1 |
| `Windsfr` 4 | `16877832428` | `EmitCount 5`, Transparency 0.83 → 0.76 → 1, Lifetime 0.25–0.8, Speed 0–1.92, Drag 7, Brightness 2, flipbook 4 × 4 OneShot |
| `Windsfr` 5, 6 | `17006200673` | `EmitCount 5`, Transparency 0.94 → 1, otherwise as 4 |
| `Windsfr` 7 | `124524993547748` | `EmitCount 5`, Transparency 0.89 → 1, otherwise as 4 |
| `Main swirl body` × 3 | `18584658493` (DISC) | Size 5.76, Transparency 1 → 0.66 (0.19) → 1 (0.67) → 1, Lifetime 0.15–0.9, Rate 4, Speed 0, SpreadAngle (10, 10), Rotation -360..360, RotSpeed -250, Brightness 5, LightEmission 1, ZOffset -0.01 / -0.1 / -0.02, VelocityPerpendicular, Box |
| `Main swirl effect` × 2 | `8746501634` | Size 0 → 6.72, same Transparency and Lifetime, Rate 4, Speed 0, SpreadAngle (15, 15), RotSpeed -250, Brightness 5, ZOffset -1, Box |
| `smoke1` | `98792625311685` | `EmitCount 20`, Size 0.64 → 1.6 (20 keypoints), Transparency 1 → 0.93 (0.5) → 1, Lifetime 0.15–0.9, Rate 25, Speed 10.56, SpreadAngle (300, 0), Drag 8, LightEmission 0.5, LightInfluence 1, FacingCamera, Disc, ShapePartial 5, flipbook Loop at 30 |
| `smoke2` | `13401485455` | Size 0.05 → 2.88, Transparency 1 → 0.98 → 1, LightEmission 1, otherwise as `smoke1`; `EmitCount` stored as text |
| `smoke3` | `93245648535243` | Size 0 → 0.91, Transparency 1 → 0.87 → 1, LightEmission 1, flipbook framerate 1, otherwise as `smoke1`; no `EmitCount` |
| `smoke4` | `11355872735` | Size 1.44, Transparency 1 → 0.59 (0.1) → 0.53 (0.5) → 0.52 (0.9) → 1, LightEmission 1, LightInfluence 0, Brightness 0.1, ZOffset 1.1, flipbook 8 × 8 Loop at 5–10; no `EmitCount` |

**Emitters in `TornadoPart.Attachmentsmuke`:**

| Emitter | Texture | Settings |
|---|---|---|
| `Windparawindow` × 2 | `133776739912245`, `71104856688611` | `EmitCount 0`, Size 1.536, Transparency 0.9 → 0.86 (0.17) → 1, Lifetime 0.1–1.8, Rate 25, Speed 0.19–68.2, SpreadAngle (0, 300), Acceleration (0, 105.6, 0), Drag 55, LightEmission 1, Brightness 0.5, FacingCamera, Box, `LockedToPart` off, flipbook 4 × 4 OneShot |
| `Windsfr` | `139882555533361` | `EmitCount 8`, Size 0 → 6.41 (0.2) → 10.35, Transparency 1 → 0.94 (0.1) → 1, Lifetime 0.15–0.8, Rate 50, Speed 0.019, SpreadAngle (16, 16), RotSpeed -350..350, Brightness 1, VelocityPerpendicular, Disc |
| `Windsfr` × 2 | `17006200673` | `EmitCount 5`, same Size, Transparency 0.94 → 1, Lifetime 0.25–0.8, Rate 30 and 50, Speed 0–1.92, SpreadAngle (9, 9), RotSpeed -60..60, Drag 7, Brightness 2, flipbook 4 × 4 |

**Emitters directly in `TornadoPart`:** `smoke1…4` as in `Linglang`, but Color (148, 181, 159), Rate 55, SpreadAngle (0, 300), ShapePartial 2 (`smoke1`'s `EmitCount` is stored as text here).

With `EmitDuration` above 0 the player switches `Enabled` for the window and never calls `Emit`, so the `EmitCount` values above are not used: each emitter runs at its `Rate` for 0.75 s.

### `Core.Sparkles` (ParticleEmitter)
| Property | Value |
|---|---|
| Texture | `rbxassetid://6679618752` (GLOW) |
| Color | (64, 255, 102) constant |
| Size | 0 → 0.211 (0.19) → 0.076 (0.40) → 0.193 (0.61) → 0.063 (0.80) → 0.206 (0.92) → 0: a twinkle |
| Transparency | 0 → 0.41 at 0.60 → 1, 20 keypoints from a bezier curve (below) |
| Lifetime | 0.2–0.5 |
| Rate | 90 |
| Speed | 6–10 |
| SpreadAngle | (120, 120) |
| Rotation / RotSpeed | 0 / 0 |
| Acceleration / Drag | (0, 4, 0) / 2 |
| LightEmission / LightInfluence / Brightness | 1 / 0 / 3 |
| ZOffset | 1 |
| Orientation | VelocityParallel |
| Shape | Box, Volume, Outward, ShapePartial 1, EmissionDirection Top |
| LockedToPart / VelocityInheritance / TimeScale | false / 0 / 1 |
| Flipbook | none |
| Attributes | `EmitDelay 0`, `EmitDuration 1`, `EmitCount 30` (unused while `EmitDuration` > 0), `_PartIcleNativeDurationGen 46`, `Transparency_BezierHandles` |

```
Transparency keypoints (time:value)
0:0 0.073:0.065 0.144:0.115 0.202:0.149 0.355:0.229 0.443:0.283 0.524:0.344 0.595:0.41 0.618:0.442 0.639:0.487
0.707:0.69 0.74:0.774 0.771:0.839 0.798:0.882 0.84:0.933 0.864:0.954 0.89:0.971 0.919:0.985 0.949:0.994 1:1

Transparency_BezierHandles
[{"hoy":0.2,"hox":0.2,"hiy":0,"e":0,"t":0,"hix":0,"v":0},
 {"hoy":0.09566666666666668,"hox":0.0957,"hiy":-0.23766666666666667,"e":0,"t":0.5954,"hix":-0.2377,"v":0.4101},
 {"hoy":0,"hox":0,"hiy":0,"e":0,"t":1,"hix":-0.287,"v":1}]
```
The two attributes come from the Part_Icles curve editor (`ReplicatedStorage.Part_Icles` is in the place).

### Aura timeline (seconds after the click)
| Time | Layer |
|---|---|
| 0.00–1.00 | `Sparkles` on |
| 0.00–0.70 | `RingLow` grows 3 → 7 studs wide |
| 0.12–0.82 | `RingMid` 3 → 6.5 |
| 0.24–0.94 | `RingHigh` 3 → 6 |
| 0.00–0.75 | `Wind2`: beams fade in by 0.11 s and start fading out at 0.53 s; emitters on for the whole window, their last particles gone by about 1.65 s (longest lifetime 0.9 s; `Windparawindow` up to 1.8 s, cut at 2 s) |
| 2.00 | aura removed |

## What the user changed (found 2026-11-13, against what I had built)
| Where | Before (my build) | After |
|---|---|---|
| `Aura.Funnel` (mini flipbook cone: clone of `BodyA`, scale 0.10 → 0.14 of the mesh, `MinTransparency 0.25`) | present | **removed** |
| `Aura.Wind2` | not there | **added**: copy of the whirlwind's `Wind2` at scale 0.238 (58 % of the original), centred on the caster, retimed to start at the click and last 0.75 s (original: starts at 0.5 s, beams 1.6 s, emitters 1.25 s). Nothing else in it was changed |
| `Aura.Core.Glints` (GLOW, rate 30, speed 2–5) | present | **removed** |
| `Sparkles.Lifetime` | 0.5–1 | 0.2–0.5 |
| `Sparkles.Speed` | 3–8 | 6–10 |
| `Sparkles.Size` | one bump, 0 → about 0.9 → 0 | twinkle, peaks about 0.2 (table above) |
| `Sparkles.Transparency` | as cloned | bezier curve from Part_Icles |
| Rings, rest Transparency | 1 | 0.45 / 0.3 / 0.45 |
| `Workspace["8 Mint whirlwind"]` | 331 descendants, all layers together | 238: **`Wind2` is gone** (93 instances; confirmed on the second read). **`Root` sits at (0.03, 0.16, -0.22)**, near the world origin, 146 studs from the rest of the model, and takes the model pivot with it (it is the PrimaryPart). **`Rod` sits at (120.57, 5.22, -109.24)**, 26 studs off in X. Every other layer is where it was, with the same values as the template; the only other differences are `_PartIcleNativeDurationGen` counters. The template in the folder is whole (`Wind1`, `Wind2`, `WindFinal`, `Root` and `Rod` in place), so the cast plays the full whirlwind |
| `Workspace.Aura` (the template had been dragged out of the folder) | in Workspace | gone; the edited aura is in the folder |
| `StarterPlayerScripts.LightningTest`, `…WaterCombo` | enabled (both also fired on left click) | **disabled** |
| The three `MintWhirlwind` scripts | | unchanged, character for character |

Settled on the second read: `Sparkles` Orientation (VelocityParallel) and ZOffset (1) are those of the whirlwind's `Rod.Sparkles`, so they came with the clone, and the ring colours are those of the layers they were cloned from. SpreadAngle (120, 120) is a value from my build script. The user's `Sparkles` Size curve is close to the whirlwind's own (peaks 0.19–0.22): the 2.5 × enlargement of my build was taken back, with shorter life and higher speed instead.

> [!info] `Root` and `Rod` put back (2026-11-13, on the user's request)
> In `Workspace["8 Mint whirlwind"]`, `Root` was moved back to (146.57, 1.37, -109.22) and `Rod` to (146.57, 5.22, -109.24) by copying the CFrame of the same parts in the template. Checked after the move: all 25 top-level parts sit at the template's positions and the model pivot is back on `Root`. No undo step was recorded for the move, and the place was not saved by me.
> The Workspace copy still has no `Wind2` (left as the user made it): copying it into the folder would give a whirlwind without its mid wind cone. `ReplicatedStorage.MintWhirlwind.Whirlwind` remains the whole one.

## The whirlwind
How it was designed and why: [[Tornado burst recreation]] section 8. In this place: 331 descendants (144 Beams, 89 ParticleEmitters, 17 Parts, 16 MeshParts, 9 SpecialMeshes, 53 Attachments, 3 wind sub-models), PrimaryPart `Root` with no rotation, pivot 0.15 above its ground. The tables below are the template `ReplicatedStorage.MintWhirlwind.Whirlwind` as read on 2026-11-13. Heights (y) are relative to `Root`; every layer is on the model's axis. Every mesh layer has `SpinJitter 0.8`.

### Wind sheets (the body)
Part 13 × 10 × 13, Neon, Color (149, 222, 148), invisible; SpecialMesh `15551223919` with texture swapped from the 30-frame flipbook, `VertexColor (3.6, 5.2, 4.6)`; `Base 25`, `Flipbook true`. All at y +4.85. `ScaleFrom` / `ScaleTo` are the mesh scale.

| Layer | Delay | Duration | FadeOut | MinTransparency | ScaleFrom → ScaleTo | Spin | Wobble |
|---|---|---|---|---|---|---|---|
| `BodyA` | 0.42 | 1.75 | 0.25 | 0.03 | (0.39, 0.1, 0.39) → (0.34, 0.17, 0.34) | 760 | -128.42 |
| `BodyB` | 0.48 | 1.65 | 0.25 | 0.08 | (0.26, 0.1, 0.26) → (0.23, 0.15, 0.23) | 1150 | 197.94 |
| `BodyC` | 0.9 | 1.25 | 0.3 | 0.15 | (0.34, 0.12, 0.34) → (0.42, 0.2, 0.42) | -600 | -143.48 |
| `FinalBody1` | 2.33 | 0.6 | 0.4 | 0.02 | (0.36, 0.24, 0.36) → (0.62, 0.48, 0.62) | 700 | 192.45 |
| `FinalBody2` | 2.36 | 0.55 | 0.4 | 0.02 | (0.26, 0.2, 0.26) → (0.44, 0.38, 0.44) | -900 | 163.37 |
| `FinalBody3` | 2.34 | 0.6 | 0.4 | 0.02 | (0.31, 0.2, 0.31) → (0.53, 0.41, 0.53) | -1000 | -190 |
| `FinalBody4` | 2.38 | 0.55 | 0.4 | 0.02 | (0.31, 0.24, 0.31) → (0.53, 0.46, 0.53) | 800 | 140 |

### Arcs and rings (MeshParts, Neon, no texture)
`ScaleFrom` / `ScaleTo` are the part Size in studs. `MinTransparency 0` unless noted.

| Layer | Mesh | Colour | y | Delay | Duration | FadeOut | ScaleFrom → ScaleTo | Spin | Wobble |
|---|---|---|---|---|---|---|---|---|---|
| `StartRing1` | `5922911630` | (127, 222, 125) | +0.15 | 0.08 | 0.32 | 0.5 | (4, 0.59, 3.84) → (11, 1.63, 10.55), MinT 0.5 | 900 | |
| `StartRing2` | `5922911391` | (127, 222, 125) | +2.35 | 0.1 | 0.32 | 0.5 | (4, 0.4, 4.29) → (10, 1, 10.72), MinT 0.55 | -700 | |
| `BurstArc1` | `5922911496` | (127, 222, 125) | +5.85 | 0.3 | 0.4 | 0.5 | (8, 0.9, 8.58) → (19, 2.13, 20.39) | 1100 | 202.95 |
| `BurstArc2` | `5922911630` | (127, 222, 125) | +3.35 | 0.32 | 0.4 | 0.5 | (6, 0.89, 5.76) → (16, 2.37, 15.35) | -1300 | -172.24 |
| `Arc1` | `5922911630` | (156, 222, 156) | +2.85 | 0.5 | 0.4 | 0.5 | (7, 1.04, 6.71) → (17.5, 2.59, 16.79) | 1050 | 156.88 |
| `Arc2` | `5922911934` | (156, 222, 156) | +6.35 | 0.7 | 0.4 | 0.5 | (8, 3.69, 8.18) → (20, 9.22, 20.45) | -1100 | -242.35 |
| `Arc3` | `5922911496` | (156, 222, 156) | +4.35 | 0.9 | 0.4 | 0.5 | (6, 0.67, 6.44) → (15, 1.68, 16.09) | 1150 | 200.66 |
| `Arc4` | `5922911391` | (156, 222, 156) | +7.85 | 1.1 | 0.4 | 0.5 | (7, 0.7, 7.5) → (17.5, 1.74, 18.75) | -1200 | 287.99 |
| `Arc5` | `5922911630` | (156, 222, 156) | +2.35 | 1.3 | 0.4 | 0.5 | (8, 1.19, 7.67) → (20, 2.96, 19.18) | 1250 | 287.02 |
| `Arc6` | `5922911934` | (156, 222, 156) | +6.85 | 1.5 | 0.4 | 0.5 | (6, 2.77, 6.13) → (15, 6.91, 15.34) | -1300 | -208.02 |
| `Arc7` | `5922911496` | (156, 222, 156) | +4.85 | 1.7 | 0.4 | 0.5 | (7, 0.78, 7.51) → (17.5, 1.96, 18.78) | 1350 | -184.78 |
| `Arc8` | `5922911391` | (156, 222, 156) | +3.35 | 1.9 | 0.4 | 0.5 | (8, 0.8, 8.57) → (20, 1.99, 21.43) | -1400 | -305.44 |
| `FinalArc1` | `5922911496` | (127, 222, 125) | +5.85 | 2.33 | 0.4 | 0.6 | (20, 2.24, 21.46) → (36, 4.03, 38.63) | 900 | 258.31 |
| `FinalArc2` | `5922911391` | (127, 222, 125) | +2.85 | 2.35 | 0.4 | 0.6 | (16, 1.59, 17.15) → (28, 2.79, 30.01) | -1100 | -305.34 |
| `FinalGreyRing` | `5922911630` | (127, 222, 125) | +0.15 | 2.33 | 0.5 | 0.6 | (12, 1.78, 11.51) → (32, 4.74, 30.69), MinT 0.55 | 500 | |
| `TailSpiral` | `5922911496` | (127, 222, 125) | +0.1 | 2.55 | 0.7 | 0.7 | (14, 1.57, 15.02) → (22, 2.46, 23.61), MinT 0.4 | 300 | |

Four ring meshes are used: `5922911630`, `5922911496`, `5922911391`, `5922911934`.

### Ground swirls
Part 2 × 0.4 × 2, Plastic, Color (127, 222, 125), invisible, y +0.15; SpecialMesh `Shock` `16006576221`, texture `16006587515`, `VertexColor (23.5, 30, 26.5)`. Negative scale mirrors the mesh.

| Layer | Delay | Duration | FadeOut | MinTransparency | Mesh scale at rest | Spin |
|---|---|---|---|---|---|---|
| `GroundSwirl` | 0.38 | 1.8 | 0.2 | 0.3 | (-0.043, -0.006, -0.043) | 620 |
| `FinalSwirl` | 2.33 | 0.55 | 0.6 | 0.3 | (-0.039, -0.005, -0.039), growing to about -0.08 wide | 520 |

### Particles on `Root` and `Rod`
`Root`: Part 1 × 0.3 × 1 at the ground, with attachments `Low` (y +1.2) and `Mid` (y +4). `Rod`: Part 6.5 × 6 × 6.5 at y +3.85. All LightEmission 1 unless noted; "burst n" means `EmitCount n` fired once at the delay.

| Emitter | In | Texture | Colour | Timing | Settings |
|---|---|---|---|---|---|
| `ChargeGlow` | `Mid` | GLOW `6679618752` | (119, 214, 109) | 0, burst 1 | Size 2 → 5, Transparency 0.2 → 1, Lifetime 0.18, Brightness 2, ZOffset 2, locked |
| `GroundFlash` | `Root` | GLOW | (119, 214, 109) | 0.08, burst 1 | Size 4 → 11, Transparency 0.25 → 1, Lifetime 0.25, Brightness 2, VelocityPerpendicular, locked |
| `BurstBall` | `Mid` | GLOW | (119, 214, 109) | 0.3, burst 2 | Size 5 → 12 (0.35) → 9, Transparency 0 → 0.35 (0.6) → 1, Lifetime 0.22–0.26, Brightness 4, ZOffset 7.8, locked |
| `BurstFlare` | `Mid` | FLARE `10598374841` | (119, 214, 109) | 0.3, burst 1 | Size 8 → 18 (0.4) → 6, Transparency 0.1 → 1, Lifetime 0.16, Rotation -30..30, Brightness 3, ZOffset 7.8, locked |
| `GroundDiscs` | `Root` | DISC `18584658493` | (119, 214, 109) | 0.38 + 1.72 | Size 5.85 → 11.05, Transparency 1 → 0.1 (0.25) → 1, Lifetime 0.25–0.4, Rate 14, Rotation 0..360, RotSpeed -560..-420, Brightness 4, VelocityPerpendicular, locked |
| `CoreGlow` | `Low` | GLOW | (119, 214, 109) | 0.4 + 1.7 | Size 5.85 → 7.8, Transparency 1 → 0.3 (0.3) → 1, Lifetime 0.3, Rate 12, Brightness 5, ZOffset -1, locked |
| `GreyRings` | `Root` | RIPPLE `13417315284` | (119, 214, 109) | 0.4 + 1.6 | Size 6.5 → 18.2, Transparency 0.7 → 1, Lifetime 0.5, Rate 3.5, Rotation 0..360, LightEmission 0.6, Brightness 1, VelocityPerpendicular, locked |
| `Sparkles` | `Rod` | GLOW | (64, 255, 102) | 0.42 + 2 | Size twinkle with peaks 0.19 / 0.19 / 0.22, Transparency 0 → 0.1 (0.8) → 1, Lifetime 0.5–1, Rate 30, Speed 10–15, SpreadAngle (80, 80), Acceleration (0, 4, 0), Drag 2, Brightness 3, ZOffset 1, VelocityParallel, not locked |
| `Glints` | `Rod` | GLOW | (64, 255, 102) | 0.5 + 1.8 | Size 0 → 0.7 (0.3) → 0, Transparency 0, Lifetime 0.4–0.7, Rate 8, Speed 4–10, SpreadAngle (70, 70), Rotation 0..360, RotSpeed -200..200, Acceleration (0, 5, 0), Drag 2, Brightness 3, not locked |
| `FinalFlash` | `Mid` | GLOW | (119, 214, 109) | 2.33, burst 2 | Size 8 → 16, Transparency 0.1 → 1, Lifetime 0.2, Brightness 4, ZOffset 7.8, locked |
| `FinalFlare` | `Mid` | FLARE | (119, 214, 109) | 2.33, burst 1 | Size 10 → 24 (0.4) → 8, Transparency 0.1 → 1, Lifetime 0.16, Rotation -30..30, Brightness 3, ZOffset 7.8, locked |
| `FinalRipple` | `Root` | RIPPLE | (119, 214, 109) | 2.35, burst 3 | Size 10.4 → 28.6, Transparency 0.3 → 1, Lifetime 0.45, Rotation 0..360, Brightness 2, VelocityPerpendicular, locked |
| `FinalSparkles` | `Rod` | GLOW | (64, 255, 102) | 2.4, burst 60 | Size twinkle with peaks 0.42 / 0.38 / 0.37, Transparency 0 → 0.1 (0.8) → 1, Lifetime 0.5–0.9, Speed 10–30, SpreadAngle (90, 90), Acceleration (0, 3, 0), Drag 2.5, Brightness 3, ZOffset 1, not locked |
| `Dust` | `Root` | SMOKE `15123700665` | (225, 232, 228) | 2.5, burst 10 | Size 6 → 13, Transparency 1 → 0.82 (0.2) → 1, Lifetime 0.7–1, Speed 8–16, SpreadAngle (85, 85), Rotation 0..360, Drag 3, LightEmission 0.6, Brightness 1, not locked |

### Wind sub-models
Three scaled copies of the same 92-instance wind cone (48 beams, 25 emitters; parts and values as in "`Aura.Wind2`" above, multiplied by the scale ratio).

| Model | Scale | Size factor vs the aura's `Wind2` | Pivot y | Yaw | Beams | Emitters (23 of 25) |
|---|---|---|---|---|---|---|
| `Wind1` | 0.558 | × 2.34 | +0.41 | 0° | 0.4 + 1.75 | 0.4 + 1.4 |
| `Wind2` | 0.409 | × 1.72 | +0.26 | 45° | 0.5 + 1.6 | 0.5 + 1.25 |
| `WindFinal` | 1.178 | × 4.95 | +1.03 | 20° | 2.33 + 0.52 | 2.33 + 0.25 |

In all three the two `Windparawindow` emitters have `EmitDelay 0`, `EmitDuration 0`, `EmitCount 0`: they never emit. `Wind2` bounding box: 10.23 × 7.17 × 10.23.

### Whirlwind timeline (seconds)
| Time | What |
|---|---|
| 0.00–0.40 | charge: `ChargeGlow`, `GroundFlash`, `StartRing1/2` |
| 0.30–0.72 | burst: `BurstBall`, `BurstFlare`, `BurstArc1/2` |
| 0.38–2.42 | body: wind sheets `BodyA/B/C`, `GroundSwirl`, ground particles, `Wind1`, `Wind2`, sparkles, and one arc every 0.2 s from 0.5 to 1.9 |
| 2.33–3.25 | final burst: `FinalBody1…4`, `FinalArc1/2`, `FinalGreyRing`, `FinalSwirl`, `WindFinal`, flashes, ripple, 60 sparkles, dust at 2.5, `TailSpiral` 2.55–3.25 |
| 4.50 | removed |

### Textures and meshes
| Asset | Id | Used by |
|---|---|---|
| GLOW | `6679618752` | aura `Sparkles`; whirlwind `Sparkles`, `Glints`, `FinalSparkles`, `ChargeGlow`, `BurstBall`, `CoreGlow`, `FinalFlash` |
| Ring mesh A | `5922911630` | aura `RingLow`, `RingHigh`; whirlwind arcs and rings |
| Ring mesh B | `5922911496` | aura `RingMid`; whirlwind arcs, `TailSpiral` |
| Ring mesh C | `5922911391` | whirlwind `StartRing2`, `Arc4`, `Arc8`, `FinalArc2` |
| Ring mesh D | `5922911934` | whirlwind `Arc2`, `Arc6` |
| Shock texture | `16006587515` | texture of the shock mesh |
| Wind cone mesh | `15551223919` | whirlwind `BodyA/B/C`, `FinalBody1…4` (Neon, `VertexColor` about (3.6, 5.2, 4.6)) |
| Wind flipbook, 30 frames | `15551215361` … `15551204996` (full list in `Play`, below) | texture of the wind cone, swapped 60 times a second |
| Shock mesh | `16006576221` | `GroundSwirl`, `FinalSwirl` |
| DISC | `18584658493` | `GroundDiscs`; main swirl body of the wind clones |
| RIPPLE | `13417315284` | `GreyRings`, `FinalRipple` |
| FLARE | `10598374841` | glows |
| SMOKE | `15123700665` | `Dust` |
| Wind clone ring beams | `130414031179645`, `92862385030924`, `138319609723740` | 48 beams in each of `Wind1`, `Wind2`, `WindFinal` (and the aura's `Wind2`) |
| Wind clone particles | `139882555533361`, `15602640682`, `108126894652583`, `16877832428`, `17006200673`, `124524993547748`, `8746501634`, `98792625311685`, `13401485455`, `93245648535243`, `11355872735`, `133776739912245`, `71104856688611` | 25 emitters in each wind clone; settings in "`Aura.Wind2`" above, origin in [[Tornado breakdown]] |

## Scripts
### `ServerScriptService.MintWhirlwindCast`
```lua
-- Checks a whirlwind cast (alive, off cooldown) and tells every client to show it from where the caster stands.
local Players = game:GetService("Players")
local remote = game:GetService("ReplicatedStorage").MintWhirlwind.Cast

local COOLDOWN = 2 -- seconds between casts

local last = {} -- player -> time of their last cast

remote.OnServerEvent:Connect(function(player) -- the client sends nothing: the server reads where the caster is
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (humanoid and root) or humanoid.Health <= 0 then return end
	local now = os.clock()
	if now - (last[player] or -COOLDOWN) < COOLDOWN then return end
	last[player] = now
	remote:FireAllClients(character, root.CFrame)
end)

Players.PlayerRemoving:Connect(function(player) last[player] = nil end)
```

### `StarterPlayerScripts.MintWhirlwindCast`
```lua
-- Click: an aura of sparkles and small tornado meshes wraps the caster, and the mint whirlwind spawns in front and travels forward.
local Debris = game:GetService("Debris")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local src = ReplicatedStorage:WaitForChild("MintWhirlwind")
local remote = src:WaitForChild("Cast")
local play = require(src:WaitForChild("Play"))

local START = 6 -- studs in front of the caster where the whirlwind appears
local DISTANCE = 25 -- studs it travels
local TRAVEL = 2.2 -- seconds it takes; the final burst goes off where it stops

-- Clones a template, plays it and keeps it at where(t) until it is removed after `life` seconds.
local function show(template, life, where)
	local model = template:Clone()
	model:PivotTo(CFrame.new(where(0)))
	model.Parent = workspace
	play(model)
	local t, conn = 0, nil
	conn = RunService.Heartbeat:Connect(function(dt)
		t += dt
		if model.Parent then model:PivotTo(CFrame.new(where(t))) else conn:Disconnect() end
	end)
	Debris:AddItem(model, life)
end

-- The server sends every accepted cast with the caster's character and where it stood.
remote.OnClientEvent:Connect(function(character, origin)
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if root then -- nil when that character is not loaded on this client
		show(src.Aura, 2, function() return root.Position end)
	end

	local look = (origin.LookVector * Vector3.new(1, 0, 1)).Unit
	local params = RaycastParams.new()
	params.FilterDescendantsInstances = { character }
	local ground = workspace:Raycast(origin.Position + look * START, Vector3.new(0, -50, 0), params)
	if not ground then return end
	local from = ground.Position + Vector3.new(0, 0.15, 0)
	show(src.Whirlwind, 4.5, function(t)
		local a = math.min(t / TRAVEL, 1)
		return from + look * DISTANCE * (1 - (1 - a) ^ 2) -- fast at first, slowing to a stop
	end)
end)

UserInputService.InputBegan:Connect(function(input, processed)
	if not processed and input.UserInputType == Enum.UserInputType.MouseButton1 then remote:FireServer() end
end)
```

### `ReplicatedStorage.MintWhirlwind.Play`
How each attribute is used: "How the player works" in [[Tornado burst recreation]].
```lua
-- Plays a model whose layers carry timing attributes (EmitDelay, EmitDuration, ScaleFrom, ScaleTo, Spin, ...).
local RunService = game:GetService("RunService")
local FRAMES = {15551215361,15551215068,15551214639,15551214253,15551214253,15551213424,15551213017,15551212557,15551212557,15551211832,15551211832,15551211832,15551211832,15551210573,15551210274,15551209853,15551209853,15551209171,15551208797,15551208419,15551208077,15551207750,15551207750,15551207083,15551206745,15551206379,15551206090,15551206090,15551205296,15551204996}

return function(model)
	local items, fired, t, conn = {}, {}, 0, nil
	for _, d in model:GetDescendants() do
		if d:GetAttribute("EmitDelay") then table.insert(items, d) end
		if d:GetAttribute("SpinJitter") then -- random start angle each play
			d.CFrame = CFrame.new(d.Position) * CFrame.Angles(0, math.random() * 2 * math.pi, 0) * d.CFrame.Rotation
		end
	end
	conn = RunService.Heartbeat:Connect(function(dt)
		t += dt
		local busy = false
		for i, d in items do
			local t0, dur = d:GetAttribute("EmitDelay"), d:GetAttribute("EmitDuration") or 0
			local a = dur > 0 and (t - t0) / dur or (t >= t0 and 1 or -1)
			local on = a >= 0 and a < 1
			busy = busy or a < 1
			if d:IsA("ParticleEmitter") then
				if dur > 0 then d.Enabled = on
				elseif a >= 0 and not fired[d] then fired[d] = true; d:Emit(d:GetAttribute("EmitCount")) end
			elseif d:IsA("Beam") then
				d.Enabled = on
				if d:GetAttribute("BaseT") then
					local vis = on and math.min(a / 0.15, (1 - a) / 0.3, 1) or 0
					d.Transparency = NumberSequence.new(1 - (1 - d:GetAttribute("BaseT")) * vis)
				end
			else
				local mesh = d:FindFirstChildOfClass("SpecialMesh")
				local s = d:GetAttribute("ScaleFrom"):Lerp(d:GetAttribute("ScaleTo"), on and 1 - (1 - a) ^ 2 or 0)
				if mesh then
					mesh.Scale = s
					if d:GetAttribute("Base") then mesh.Offset = Vector3.new(0, d:GetAttribute("Base") * math.abs(s.Y) - d.Size.Y / 2, 0) end
					if d:GetAttribute("Flipbook") then mesh.TextureId = "rbxassetid://" .. FRAMES[math.floor(t * 60) % #FRAMES + 1] end
				else
					d.Size = s
				end
				local j, w = d:GetAttribute("SpinJitter"), d:GetAttribute("Wobble")
				local speed = d:GetAttribute("Spin") * (j and 1 + 2 * j * math.noise(t * 2.5, i * 7.3) or 1)
				d.CFrame *= CFrame.Angles(0, math.rad(speed * dt), 0)
				if w then d.CFrame = CFrame.new(d.Position) * CFrame.Angles(0, math.rad(w * dt), 0) * d.CFrame.Rotation end
				local vis = on and math.min(a / 0.12, (1 - a) / d:GetAttribute("FadeOut"), 1) or 0
				d.Transparency = 1 - (1 - d:GetAttribute("MinTransparency")) * vis
			end
		end
		if not busy or not model.Parent then conn:Disconnect() end
	end)
	return conn
end
```

## Findings (Measured 2026-11-13)
- **Moving a playing model with `PivotTo` every frame works with the layer player**, because the player changes each layer's rotation, size and transparency but keeps its `Position`, and the mover only translates (the model's `Root` has no rotation).
- **Particles that are not `LockedToPart` trail behind the moving whirlwind**, which reads as wind left in its wake.
- **A template dragged out of the folder the script reads breaks the cast silently until the next click** (`src.Aura` is then missing). The template that plays is the one in `ReplicatedStorage.MintWhirlwind`; edit that one, or move the edited copy back.
- **Two scripts listening to the same mouse button all fire.** `LightningTest` and `WaterCombo` also reacted to left click until they were disabled.
- **A 1 s aura cannot be captured live through the Studio tools**: about 1.4 s pass between an input and the capture. Clone the template, play it, stop the player after about 0.5 s, set every emitter's `TimeScale` to 0, then capture.
- **A wind cone can be reused at another size and timing without touching its look**: the user's aura cone is the whirlwind's `Wind2` with `ScaleTo` 0.238 and two attribute values changed on every layer (`EmitDelay 0`, `EmitDuration 0.75`). Model scale carries beam widths, curve sizes, particle sizes and speeds with it.
- **Giving a duration to an emitter whose `EmitCount` is 0 turns it on.** `Windparawindow` never emits in the whirlwind (burst of 0); with `EmitDuration 0.75` the player enables it and it runs at its `Rate` of 25.
- **Reading string attributes through the Studio tool can time the request out and drop the link for 20–30 s.** Long editor strings (`_vfxEditorGraphTransparency`, 558 characters; `SMOOTHSEQUENCE_Size`; bezier handles) did it every time. Print numbers and booleans only, write `<string N>` for text, strip non-ASCII characters and cap the output near 12,000 characters.
- **Comparing two copies of a model by descendant order gives garbage** when children were re-ordered (the wind sub-models). Compare multisets of "path + class + values" signatures instead, and leave the top model's own name out of the path.
- **First aura was too faint** at the whirlwind's own sparkle values (rate 30, speed 10–15, size peak about 0.35): fast, tiny and sparse around a character. Rate 90 at speed 3–8 with 2.5 × the size read clearly; lowering the rings' `MinTransparency` to 0.05 made them visible against the sky.

## Verification and known gaps
- Travel, one Play test from the spawn facing -Z (pivot z): -12.1 at 0.3 s, -20.7 at 0.8 s, -28.4 at 1.5 s, -31.0 at 2.3 s and 3.2 s, removed by 5.2 s. One side capture with the whirlwind ahead of the player.
- Aura (my version, with the funnel): one frozen capture on the character at about 0.55 s; it follows the root and is gone by 2.3 s.
- After the aura template was put back in the folder: one more Play cast, aura on the player and whirlwind present, no errors from the three scripts. The console showed only two asset errors from other content: `14850580310` (small bubbles of `WaterCombo_Cyan`, "not approved for the requester") and `203785492` ("asset type does not match", source not found in any texture, mesh or sound property).
- Second read (place reopened): folder, both scripts, `Whirlwind` (331) and `Aura` (99) all present; the values in this note come from that read, in Edit mode, without changing anything.
- **Not captured or tested by me:** the aura as the user edited it (with `Wind2`, without the funnel and `Glints`). Its values are read, its look in Play is not checked.
- **Not read:** the text of string attributes (editor curve data, and the text `EmitCount` on `smoke2` in `Linglang` and `smoke1` in `TornadoPart`). The player ignores them while `EmitDuration` is above 0.
- Gaps: the whirlwind keeps the ground height of its start point (flat ground assumed); no damage or hit detection; another player's aura is shown only if their character is streamed in on this client (their whirlwind is shown either way); not profiled on a low-end device.

Notes used: [[Tornado burst recreation]], [[Tornado breakdown]].
