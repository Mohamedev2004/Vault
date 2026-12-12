---
aliases: [Tornado burst, TornadoBurst, tornado recreation, mesh tornado]
tags: [roblox, roblox/vfx, vfx, mesh-vfx, particles, tornado, wind, measured]
type: effect-study
last_updated: 2026-11-13
status: complete
---
# Tornado burst recreation

Five one-shot tornado bursts (plus a sixth, a green merge of two of them) built in `UNSORTED_OS_RESOURCES.rbxl` from a reference video (a 1.6 s cyan wind burst, studied frame by frame), using the swirl meshes already in the place. No leaves (left out on request). Everything here is **Measured 2026-11-13** in Studio. The place was **not saved**; originals, Lighting and plugins were not touched.

> [!warning] State of the place (2026-11-13, later the same day)
> Studio was reopened **without saving**, so models 1–6, the first player module and the Replay script described below are **no longer in the file**. This note is the only record of them. What exists now is a rebuilt folder with one model, `Green swirl tornado` (section 7), a rebuilt player (MeshPart version) and a rebuilt Replay script. Still not saved.

> [!warning] State of the place (2026-11-13, evening) — replaces the callout above
> Studio is now on the auto-recovery file `UNSORTED_OS_RESOURCES_AutoRecovery_0.rbxl`. In it models 1–6, the first player module and `Replay` **are present**; `Green swirl tornado` and its rebuilt player are **not** (section 7 is their only record). Added here: `8 Mint whirlwind` (section 8), a MeshPart path in the first player, and `Replay` now waits 4 s. The recovery file is **not saved** under a name of its own.

For how the looping grey `Workspace.Tornado` is built (beams + discs, no meshes), see [[Tornado breakdown]]. This note is the opposite approach: **spinning meshes + bursts, driven by a tiny script**.

## Where it lives
| Object | What |
|---|---|
| `Workspace.TornadoBurst` (Folder) | 5 models built at x = -330, z = -90 / -45 / 0 / 45 / 90 (about 135 studs from the spawn). The user later moved model 1 to z = -99 and model 3 to z = -132.5. A sixth model, `6 Green union`, is at z = -180 (see below) |
| `Workspace.TornadoBurst.Replay` (Script, RunContext Client) | replays every model in the folder every 3 s in Play (4 s since section 8) |
| `ReplicatedStorage.TornadoBurst` (ModuleScript) | `play(model)`: reads the attributes and runs one burst |

The place has no `EmitModule`, so the module is a small stand-alone player that uses the same attribute names (`EmitDelay`, `EmitDuration`, `EmitCount`). `StreamingEnabled` is on: you must be near the models to see them.

## Reference timeline (seconds)
| Time | What happens |
|---|---|
| 0.00 | thin streak falls in |
| 0.03–0.07 | white core, tall spikes, spinning ground crescents, first orbs |
| 0.10–0.30 | squat cyan cone opens, white ring lines whip around it, floor ripples, smoke, crown on top |
| 0.30–0.70 | cone narrows and dims |
| 0.73–0.80 | second pulse: white star-burst with horizontal streaks, dark spike, body flares into a bowl |
| 0.83–0.90 | glowing ground ring, second orb burst |
| 0.90–1.20 | everything dissolves |
| 1.20–1.70 | orbs drift up and fade |

## Layers (variant 1; delays are multiplied by the variant's time scale `k`)
**Meshes** (Neon parts with a `SpecialMesh`; attributes `ScaleFrom`/`ScaleTo`, `Spin` deg/s, `MinTransparency`, `FadeOut`, optional `Base`, `Flipbook`):

| Part | Mesh | Texture | Delay / Duration | Spin | Job |
|---|---|---|---|---|---|
| SpikeMesh | `16006576221` | `16006587515` | 0.03 / 0.30 | 250 | tall start spikes |
| GroundCrescents | `16006576221` | `16006587515` | 0.03 / 0.42 | 520 | flat spinning crescents on the floor |
| BodyOuter | `15551223919` | flipbook | 0.05 / 0.85 | 760 | cone: starts wide and low, ends narrow and tall |
| BodyInner | `15551223919` | flipbook | 0.08 / 0.75 | 1150 | inner, faster cone |
| BodyPulse | `15551223919` | flipbook | 0.73 / 0.45 | 900 | second pulse: narrow → wide bowl |
| RingLine1..3 | `15551223919` | `118726955290846` | 0.15–0.25 / 0.75 | ±1400 | thin white lines, alternate directions |
| Crown | `136867373491158` | `119590273574302` | 0.10 / 0.55 | 620 | rim on top |
| GroundRingMesh | `16006576221` | `16006587515` | 0.83 / 0.40 | 420 | ground ring after the pulse |

The body flipbook is the 30-frame sequence `15551215361 … 15551204996` (the frames of the place's `WindReverse` effect), swapped on `SpecialMesh.TextureId` at 60 fps.

**Particles and beam** (attributes `EmitDelay` + `EmitCount` for bursts, `EmitDelay` + `EmitDuration` for timed emitters):

| Layer | Texture | Timing | Job |
|---|---|---|---|
| Streak (Beam) | – | 0 → 0.05 | opening streak |
| Core, Flare | `6679618752`, `10598374841` | 0.03 | white flash |
| Spikes, SpikesDark | `6679618752` | 0.03 / 0.04 | 14 bright + 5 dark stretched spikes |
| CrescentBurst | `133406139219651` | 0.05 | flying crescents |
| OrbsStart, OrbsPulse | `6679618752` | 0.05 / 0.80 | 10 + 22 glowing orbs |
| BodyHaze | `6679618752` | 0.08 → 0.80 | soft glow inside the cone |
| WindDiscsLow/High | `18584658493` | 0.10 → 0.90 | flat spinning discs (as in [[Tornado breakdown]]) |
| FloorRipples | `13417315284` | 0.12 → 0.47 | expanding floor rings |
| Smoke | `15123700665` | 0.13 | 3 puffs at the top |
| PulseFlare, PulseStreaks, PulseDarkSpike, PulseCore | `10598374841`, `6679618752` | 0.73–0.75 | the second-pulse star-burst |
| GroundRing | `13417315284` | 0.83 | ripple under the ground ring |

## The five variants
| # | Name | Height | Width | Time `k` | Spin | Spikes | Orbs | Pulse | Rings | Tint |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Reference match | 16 | 17 | 1 | 1 | 14 | 22 | 1 | 3 | cyan (105, 215, 255) |
| 2 | Tall twister | 30 | 15 | 1.375 | 1.6 | 10 | 26 | 0.8 | 6 | cyan (95, 205, 255) |
| 3 | Wide vortex | 10 | 30 | 1.15 | 0.8 | 4 | 18 | 1 | 2 | deep blue (60, 160, 255) |
| 4 | Storm burst | 18 | 18 | 0.75 | 1.4 | 34 | 30 | 1.5 | 3 | near white (185, 238, 255) |
| 5 | Soft drift | 17 | 19 | 1.625 | 0.55 | 6 | 40 | 0.5 | 3 | soft teal (120, 225, 245), 3× smoke |

## 6 Green union (Measured 2026-11-13)
Models 1 and 3 merged into one emerald tornado (the Tatsumaki look), built from clones; the two originals were left as they are.
- **Contents:** everything from model 1 (10 mesh parts, 17 emitters, 1 beam) plus only the 9 mesh parts of model 3, renamed `Wide…` (`WideBodyOuter`, `WideBodyInner`, `WideBodyPulse`, `WideRingLine1/2`, `WideCrown`, `WideSpikeMesh`, `WideGroundCrescents`, `WideGroundRingMesh`). Model 3's emitters and beam were removed.
- **Timing:** the Wide meshes' `EmitDelay` and `EmitDuration` are divided by 1.15 (model 3's `k`), so both mesh sets run on model 1's clock.
- **Result:** a narrow cone inside a wide bowl, white-mint core and orbs, green star-burst on the second pulse.

**Green recipe**

| Layer | Setting |
|---|---|
| Body, ring and crown meshes | `VertexColor = (0.3 + 0.3 × lo/hi, hi × 1.4, 0.45 + 0.3 × lo/hi)`, where `hi`/`lo` are the largest/smallest channel of the old colour. Result about (0.33, 5.6, 0.48) |
| Shock meshes (old `hi` > 10) | `VertexColor = (0.1, hi × 2, 0.28)` → (0.1, 40, 0.28) |
| Particles and beam | each Color keypoint with HSV saturation `s` and value `v`: `r = (0.2 + 0.5 × (1 - s)) / max(Brightness, 1)`, colour = `(r × v, v, min(1.5 × r, 1) × v)`. Near-white keypoints (`s` < 0.03) stay white. Examples: WindDiscs (25, 255, 38) at Brightness 4, Flare (45, 255, 68) at Brightness 3 |
| Crown parts | Material Plastic → Neon |
| Wide shock meshes | `MinTransparency` 0.5 |
| Smoke | (190, 255, 215) |

**Brightness knobs:** the mesh gain (the 1.4 in the body formula; raise for a hotter green, lower for a darker one) and each emitter's `Brightness` (re-apply the particle formula after changing it, or the colour goes pale).

**What I learned from it**
- **Colours clamp per channel.** `texture × VertexColor` on a mesh and `Color × Brightness` on a particle saturate each channel at 1. Any overbright colour whose R and B also reach 1 renders white or pale. For a saturated colour at high gain, keep the two off-channels below about 0.5 and push only the main channel.
- **A plain hue swap is not enough** for anything overbright: emitters at Brightness 3–4 came out as pale mint-grey rings. Divide the off-channels by the Brightness.
- **Plastic mesh parts are lit by the scene** and looked pale next to the Neon ones.
- **False-colour diagnosis:** to find which layer causes an artefact, freeze the effect and tint each mesh group a different flat colour (red, blue, yellow, magenta). Here it showed the pale rings were particles, not meshes.
- **Stacking two shock meshes doubles the dark floor disc**; `MinTransparency` 0.5 on the second set brings it back to faint.
- In Play, `execute_luau` resets a Scriptable camera back to Custom when the call ends; capture with `screen_capture`'s `camera_position` / `look_at_position` instead (this works in Play).

## 7 Green swirl tornado, from the Zeri stroke meshes (Measured 2026-11-13)
Same green tornado idea, rebuilt from the white line-art meshes in `Workspace["Zeri's FXs(VER 11)"].Regular` (MeshParts named `Shock`). Only clones are used. It lives in `Workspace.TornadoBurst["Green swirl tornado"]` at (-330, 0, 0), 26 studs tall, 20 MeshParts + 12 emitters + 1 beam, about 1.25 s long.

**The meshes** (all MeshParts, Neon, no texture, Y up, native size in studs):

| MeshId | Native size | Shape | Used as |
|---|---|---|---|
| `5862666989` | 9.6 × 7.4 × 10.2 | torn cage with holes and spikes | core burst at the start |
| `5862666538` | 5.2 × 3.3 × 5.0 | small holed shell | second-pulse shell |
| `5922911630` / `5922911391` | about 7 × 1 × 7 | thin flat rings | ground rings |
| `5922911496` | 12.6 × 1.4 × 13.5 | flat ring with a swoosh tail | main ground ring |
| `5922652409` | 12.5 × 10.5 × 12.3 | tall swirl with a long diagonal strand | lower funnel |
| `5922652307` | 11.7 × 7.7 × 12.7 | bowl of brush strokes | funnel |
| `5922652183` / `5922652091` | about 15 × 4.5 × 14 | wide shallow stroke bowls | upper funnel, crown, pulse |
| `5946437038` | 3.1 × 4.2 × 2.9 | small tall spiral | white spine in the middle |
| `5922911934`, `5922911838`, `5922911757` | about 3 wide, 0.7–1.6 tall | small swirl discs | thin counter-rotating lines |

Three more small discs exist (`5922911310`, `5922911173`, `5922911237`), not used.

**Layers** (bottom height → final size, delay, spin in deg/s):

| Layer | Mesh | Bottom y | Grows to | Delay / length | Spin | Colour |
|---|---|---|---|---|---|---|
| CoreCage | cage | 0 | 11 × 13 × 11 | 0.03 / 0.35 | 500 | mint (190,255,215) |
| GroundRing1–3 | tail ring, two thin rings | 0.1 | 34, 26, 30 wide | 0.03, 0.12, 0.83 | 600, -500, 420 | (0,230,100), (120,255,170) |
| Spine | spiral | 0 | 6 × 24 × 6 | 0.06 / 0.85 | 1300 | mint (renders white) |
| Funnel1, 1b | stroke bowl | 0, 3 | 12 × 9, 15 × 10 | 0.05, 0.07 / 0.9 | 900, 820 | (0,255,110), (0,200,90) |
| Funnel2, 2b | tall swirl | 1, 2 | 15 × 19, 18 × 22 | 0.08, 0.10 / 0.9 | 700, 620 | (60,255,140), (0,200,90) |
| Funnel3, 3b | wide bowl | 5, 8 | 19 × 7, 21 × 7 | 0.12, 0.14 / 0.88 | 800, 740 | (0,255,110), (60,255,140) |
| Funnel4, 5, 6 | wide bowl, stroke bowl, wide bowl | 10, 12, 17 | 22, 22, 29 wide | 0.16, 0.20, 0.24 | 650, 560, 480 | body greens, top one (0,200,90) |
| Crown | wide bowl | 21 | 34 × 7 × 32 | 0.28 / 0.8 | 400 | (0,200,90), MinTransparency 0.25 |
| RingLine1–3 | small swirl discs | 5, 11, 17 | 15, 22, 29 wide | 0.15, 0.20, 0.25 | -1400, -1200, -1000 | (70,255,150) |
| PulseShell, PulseBowl | shell, wide bowl | 4 | 26 × 17, 36 × 9 | 0.73 / 0.4 | 700, 900 | (120,255,170), (0,255,110) |

Particles kept from variant 1, all green with the Brightness rule from section 6: Streak beam, Core, Flare, Spikes, BodyHaze, FloorRipples, OrbsStart, OrbsPulse, PulseFlare, PulseStreaks, PulseCore. Dropped: wind discs, crescents, smoke, dark spikes (the stroke meshes do that job).

**Brightness knobs:** a Neon MeshPart has no `VertexColor`, so brightness is the `Color` itself plus `MinTransparency`. Paler colour = brighter and whiter (mint (190,255,215) already renders white with bloom); (0,255,110) is the vivid emerald; (0,200,90) with `MinTransparency` 0.15–0.25 is the darker outer layer. Mixing the three is what gives depth.

**What I learned from it**
- **Stroke meshes are thin**, so one layer looks empty. Two copies of the same mesh at different yaw, height and spin (Funnel1/1b, 2/2b, 3/3b) fill the funnel without looking like a solid cone.
- **MeshParts scale by `Size`**, in studs, so `ScaleFrom`/`ScaleTo` are real sizes. Growing in height moves the bottom, so the player re-seats each part on a `Floor` attribute every frame.
- **Neon mint reads as white.** Keep it for the core/spine only; lines that should look green need G = 255 with R and B at about 70 and 150 or lower.
- **Parallel `screen_capture` calls time out**: send one capture per message.
- A Play capture at a random moment often lands in the 1.75 s gap between replays. For a reliable Play shot, disable `Replay` on the client only, play once, disconnect at the wanted time and set `TimeScale = 0`.

## 8 Mint whirlwind, from a second reference video (Measured 2026-11-13)
`Workspace.TornadoBurst["8 Mint whirlwind"]` at (-330, 0, 135), W = 13, H = 10, about 3.3 s long. 23 mesh layers + 15 emitters, plus three clones of the looping `Workspace.Tornado` as the wind (see Layers), all clones of assets already in the place. Replica of a mint/white whirlwind ability seen in a 27 s screen recording (look only: no assets, names or characters from that game).

### Reference timeline (seconds from the start of the effect, read at 12 fps)
| Time | What happens |
|---|---|
| 0.00 | small green glow at the feet |
| 0.08–0.30 | pale mint ground flash, small thin grey-white spinning rings |
| 0.33–0.50 | big white-mint glow ball (10–12 studs), up-leaning streaks, first teal arcs |
| 0.50–2.10 | sustained whirlwind about 13 wide × 10 tall: bright white ground swirl, pale mint torn wind sheets, thin teal crescents (radius 5–9, about 0.4 s each), thin grey ground rings out to 14–16 studs, white sparkles |
| 2.10–2.30 | dip |
| 2.35–2.60 | final burst: wind sheets about 30 wide × 24 tall, huge teal arcs (radius about 15), big white ground spiral |
| 2.60–3.3 | tail: thin ground spiral lines, sparkles, grey-white dust |

Colours read from the frames: wisps pale mint ≈ (200–205, 245–255, 215–225), semi-transparent; arcs teal-mint ≈ (60–100, 255, 185–210), glowing; core white.

### Layers
| Reference element | Built from | Key settings |
|---|---|---|
| Wind sheets | wind mesh `15551223919` + 30-frame flipbook (`BodyA/B/C`, `FinalBody1…4`; 3 and 4 are clones of 1 and 2 at × 0.85 / × 1.2, added for density) | `VertexColor (3.6, 5.2, 4.6)` (was `(2.6, 4.4, 3.1)`); MinTransparency 0.03 / 0.08 / 0.15, final 0.02 (were 0.12 / 0.2 / 0.35, final 0); each tilted 4–8° with `Wobble` ±110–230; spin 760 / 1150 / -600; sustained scales wide and low: A (1.5 W, 0.5 H) → (1.3 W, 0.85 H), B (1.0, 0.5) → (0.9, 0.75), C (1.3, 0.6) → (1.6, 1.0); final 1 (1.4 W, 1.2 H) → (2.4 W, 2.4 H) in 0.6 s, FadeOut 0.4 |
| White ground swirl | shock mesh `16006576221` flat (`GroundSwirl`, `FinalSwirl`) + DISC `18584658493` flat particles (`GroundDiscs`, Brightness 4, rate 14) | swirl spin 620, MinTransparency 0.3 |
| Teal crescents | Zeri stroke MeshParts (ring A/B/tail, swirl) as `Arc1…8`, `BurstArc1/2`, `FinalArc1/2` | Neon, `Color (70, 255, 150)`, tilted 12–25° and spun 1000–1400 °/s about their own axis, 0.4 s each, one every 0.2 s, width 6–8 → 15–20; final 16–20 → 28–36 |
| Grey ground rings | RIPPLE `13417315284` flat (`GreyRings`, `FinalRipple`), ring A grey (`StartRing1`, `FinalGreyRing`) | transparency 0.7 → 1, LightEmission 0.6 |
| Glows | GLOW `6679618752` (`ChargeGlow`, `BurstBall`, `CoreGlow`, `FinalFlash`), FLARE `10598374841` | BurstBall 5 → 12 → 9, Brightness 4, ZOffset 0.6 W |
| Sparkles, glints | GLOW on a `Rod` part (`Sparkles` rate 30, `Glints` rate 8, `FinalSparkles` ×30) | size 0 → 0.35 → 0, Acceleration (0, 4, 0), Drag 2 |
| Dust | SMOKE `15123700665` flipbook (`Dust` ×10 at 2.5 s) | (225, 232, 228), transparency 1 → 0.82 → 1 |

| Wind cone + ground skirt (added later the same day, on request) | three scaled clones of `Workspace.Tornado` ([[Tornado breakdown]]: 48 scrolling ring beams + 23 live emitters each; the original is untouched): `Wind1`, `Wind2`, `WindFinal` | scale 0.45 / 0.33 / 0.95 of the source (Wind1 bbox 13.95 × 9.78 × 13.95), yaw 0 / 45 / 20°, windows 0.40 + 1.75 s / 0.50 + 1.60 s / 2.33 + 0.52 s; beams tinted `(205, 250, 222)` and faded by the player (`BaseT` = original 0.7 / 0.9 / 0.8); particle colours × (0.82, 1, 0.88); lifetimes × 0.5 and rates × 2 (`WindFinal` × 6, smoke × 1) so the wind fills and clears fast; emitter windows end 0.35 s before the beams |

Timing: charge 0.00, start rings 0.08, burst 0.30, sustained 0.38–2.15, final 2.33, tail spiral 2.55.

Used as a click-to-cast ability with an aura, in the place "VFX": [[Mint whirlwind cast]].

### Findings
- **Wind flipbook colour by `VertexColor`:** `(2.2, 4, 2.8)` reads mint-green, `(3.4, 5, 4)` reads grey-white, `(2.6, 4.4, 3.1)` is the pale mint in between; × 1.6 is nearly invisible.
- **`Transparency = 0` puts a SpecialMesh part in the opaque pass, where the texture's alpha is ignored:** the flipbook cone became a solid blown-out white block with dark-green holes. At any value above 0 (0.02 is enough) it is drawn with alpha, as thin translucent wisps, and is much fainter: one 31-stud final layer between 0.05 and 0.4 is almost invisible. Keep the layers at 0.02–0.15 and get density by **stacking** layers (different scale, opposite spin, small tilt), never by going to 0.
- **`VertexColor` in the transparent pass** (static tests at Transparency 0.02): `(3.0, 4.2, 3.5)` dull grey-green; `(7.5, 10.5, 8.75)` and `(5.5, 11, 7.5)` grey-white torn wisps; `(3.3, 6.2, 4.3)` pale mint; `(3.6, 5.2, 4.6)` pale mint-white (kept).
- **Irregular rotation without new parts:** a random start yaw per play, a noise factor on the spin speed and a slow precession of slightly tilted layers (see `SpinJitter` and `Wobble` in the player). With `SpinJitter` 0.8 and `Wobble` 190, `BodyA` (spin 760) measured 255–1146 °/s over one play and started at a different yaw each run.
- **Rejoining a model whose layers were dragged apart:** every layer sits on the model's axis, only the height differs. Heights above the origin: bodies 5; `GroundSwirl`, `FinalSwirl`, `StartRing1`, `FinalGreyRing` 0.3; `StartRing2` 2.5; `BurstArc1/2` 6 / 3.5; `Arc1…8` 3, 6.5, 4.5, 8, 2.5, 7, 5, 3.5; `FinalArc1/2` 6 / 3; `TailSpiral` 0.25; `Rod` 4; `Root` 0.15. Setting only `Position` keeps each layer's tilt and every other setting.
- **A squat whirlwind needs the cone scaled wide and low** (width 1.3–1.6 W at 0.5–1.0 H); at W × H it reads as a narrow tall funnel.
- **Zeri ring meshes read as single crescents** only when tilted and spinning fast; flat and slow they read as full rings.
- **Edit camera:** setting only `Camera.CFrame` is not enough (CameraType Fixed re-aims at the old `Focus`, the capture shows sky). Set `cam.Focus = CFrame.new(target)` too.
- **In Play,** `execute_luau` resets a Scriptable camera to Custom when it returns; for a frozen client capture pass `camera_position` / `look_at_position` to `screen_capture` instead.
- **`Model:ScaleTo(x)` is absolute against the model's canonical scale, not relative to its current size.** `Workspace.Tornado` has `GetScale() = 1.24`, so `clone:ScaleTo(0.45)` came out 0.36 × the visible size. Use `clone:ScaleTo(factor * source:GetScale())`.
- **`ScaleTo` also scales Beam `Width0/1` and `CurveSize0/1` and ParticleEmitter `Size`, `Speed` and `Acceleration`**, so a whole beam + particle effect resizes in one call and keeps its proportions (at 0.45: smoke speed 55 → 24.75, size 8.33 → 3.75, wind acceleration 550 → 247.5). `Drag` is not scaled (8 and 55 stay), and since travel ≈ speed / drag the skirt still shrinks with the model (7 → 3.1 studs).
- **A looping beam effect pops when it is just switched on and off.** Storing each beam's own transparency in a `BaseT` attribute and letting the player fade it (in over 15 % of the window, out over 30 %) makes it arrive and leave softly.
- **The scrolling ring beams read as torn wind wisps** much better than the smooth flipbook cone alone; the cone mesh gives the bright body, the beams give the pale streaks, the smoke skirt gives the ground wind.

## How the player works
Stateless: each frame it reads the attributes of every descendant that has `EmitDelay`.
- **ParticleEmitter:** `EmitDuration` > 0 → `Enabled` only inside the window; otherwise one `Emit(EmitCount)` at `EmitDelay`.
- **Beam:** `Enabled` only inside the window. If it has a `BaseT` attribute (added for the wind clones of section 8), its `Transparency` is also set every frame to `1 - (1 - BaseT) × vis`, with `vis` fading in over the first 15 % and out over the last 30 % of the window. Beams without `BaseT` behave as before.
- **Mesh part:** `SpecialMesh.Scale` lerps `ScaleFrom → ScaleTo` with quad-out easing; the part spins about Y; `Transparency = 1 - (1 - MinTransparency) × vis`, where `vis` fades in over the first 12 % and out over the last `FadeOut` fraction; `Base` keeps the mesh's bottom on the floor through `SpecialMesh.Offset` while it changes height.
- **MeshPart (rebuilt player, section 7):** `Size` lerps `ScaleFrom → ScaleTo` (studs) with the same easing; each frame `CFrame = rotation × spin + (x, Floor + Size.Y / 2, z)` keeps the bottom on `Floor`; same `Transparency` rule. The rebuilt player has only this mesh path (no SpecialMesh, `Base` or `Flipbook`), because models 1–6 are gone.
- **MeshPart (first player, added for section 8):** a mesh layer without a `SpecialMesh` gets `Size = ScaleFrom → ScaleTo` (studs), centre-fixed, with the same spin (about its own Y, so a tilted arc spins about its tilted axis) and `Transparency` rule. No `Floor` re-seat.
- **Optional `SpinJitter` (0–1) on a mesh layer:** at start the layer gets a random yaw; each frame its spin is multiplied by `1 + 2 × SpinJitter × math.noise(t × 2.5, i × 7.3)`, so every layer speeds up and slows down on its own curve.
- **Optional `Wobble` (deg/s) on a mesh layer:** the layer's rotation is also turned about the world's vertical, so a layer built with a small tilt sways around the axis instead of spinning flat. Layers without these two attributes (models 1–6) behave as before.
- It disconnects itself when every layer is finished.

To use one in a game: clone the model where you need it (client side), `require(ReplicatedStorage.TornadoBurst)(clone)`, destroy the clone after about 2 × `k` seconds.

## What I learned (Measured 2026-11-13)
- **Decals on a SpecialMesh part are lit by the scene**, not emissive. In a dark place they look dull. For a glowing translucent mesh: put the texture on `SpecialMesh.TextureId`, use an overbright `VertexColor`, and control visibility with the part's `Transparency`.
- **Uniform overbright VertexColor washes out to white/grey.** For saturated cyan use `Vector3(R^2.5, G^1.5, B) × 4` (with R, G, B in 0–1). The shock mesh needs × 20.
- **Mesh `16006576221` (ShockPART)** is a ring of thin crescents/spikes, native about 333 wide × 150 tall, used with negative scale. Its texture `16006587515` has opaque dark areas: at Transparency 0 it shows as a black column with white spikes, at 0.4 almost only faint spikes remain. 0.15–0.35 is the usable range.
- **Mesh `15551223919` (WindReverse)** is an inverted cone, native about 50³. **Mesh `136867373491158`** is the crown.
- **Texture `7474837624`** is a solid, off-centre disc, not a ring: it rendered as a stray white blob. Use the ripple ring `13417315284` instead.
- **Particles inside a mesh column are hidden** by it. Give them a `ZOffset` larger than the column radius (Core/Flare use 0.4 × width).
- **Off-screen emitters are not simulated in Edit**, and `screen_capture`'s camera parameters only move the camera for the shot. For a stage-and-freeze capture: set `workspace.CurrentCamera.CFrame` first, wait, play, set `TimeScale = 0`, then capture without camera parameters. `screen_capture` also works in Play.
- `loadstring` works inside `execute_luau`, so a long builder can live in a temporary ModuleScript's `Source` and be patched and re-run.
- Smoke with low `LightEmission` reads dark grey in this place's lighting; 0.8 fixes it.

## Verification and known gaps
- Variant 1 frozen and captured at 0.06, 0.25, 0.5, 0.8, 0.95 and 1.3 s against the reference frames; variants 2–5 captured once mid-burst; one Play test with all five streaming in and replaying, no errors from the two new scripts.
- `6 Green union`: frozen and captured at about 0.3, 0.5 and 0.82 s; one Play test (streamed in, replaying, no errors from the two scripts). Gap: a faint dark disc on the floor from the two shock meshes.
- `Green swirl tornado`: frozen and captured in Edit at about 0.1, 0.5 and 0.84 s; one Play test (streamed in; on the client `Funnel5` went 12 → 22 studs wide and down to 0.10 transparency in one cycle; one frozen client capture at 0.5 s; no errors from the two scripts). Gaps: the lower third is thinner than the top; the second pulse reads mostly as a bright centre, its shell and bowl are faint; not compared against a reference frame.
- `8 Mint whirlwind`: frozen and captured in Edit at 0.42, 1.2, 2.48, 2.55 and 2.9 s against the reference frames; one Play test (38 layers streamed in, one frozen client capture at 1.2 s, no errors from the two scripts). Not captured: 0.08–0.30 (start rings and ground flash) and the 2.1–2.3 dip. Gaps: the reference's wind is paler, denser and made of torn wisps, mine is a smoother translucent bowl; the reference's crescents are thinner single strokes; the grey outer ground ring is faint; the final burst's wind sheets are fainter than the reference's.
- `8 Mint whirlwind` with the wind clones: frozen and captured in Edit at 1.2, 2.55 and 3.1 s (at 3.1 s all 144 beams and 90 emitters are off, only the last ground crescents are still fading); one Play test (257 timed items on the client, 96 beams on at 1.2 s, one frozen client capture, no errors from the two scripts). Not captured: the wind's first 0.2 s and its fade-out around 2.0 s. Gaps: `WindFinal`'s ring beams are faint behind the bright final cone; the wind is still a regular cone of rings, not the reference's irregular torn wisps; rates up to × 6 on 69 live emitters have not been profiled on a low-end device.
- `8 Mint whirlwind` after the translucency and rotation fix: frozen and captured in Edit at 1.2 and 2.55 s (translucent pale-mint cone, no opaque block); one Play test (48 beams on and 9 mesh layers visible at 2.55 s, all four final bodies at 0.02, one frozen client capture, no errors from the two scripts). Gaps: the rotation change was measured as numbers and seen only in still frames, not judged in motion; in Play the final cone is fainter against the sky than in the Edit capture; `Wind2` / `WindFinal` beam `TextureSpeed` × 1.5 / × 1.8 was not captured separately.
- Later the same day the layers had been dragged 20–60 studs apart in Studio (and recoloured greener by hand); 22 parts were put back on the axis with `Position` only, colours and other settings left as found. One Edit freeze at 1.2 s and one Play freeze at 2.55 s (33 parts on the client, none more than 20 studs from the centre).
- Gaps against the first reference: the start spikes are thinner and fainter than the reference's tall cyan-white spikes; the ground crescent mesh leaves a faint dark disc on the floor; no leaves or debris (by request).

Notes used: [[Tornado breakdown]], [[reference vfx and settings]], [[RVS Effect index]].
