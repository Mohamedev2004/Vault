---
aliases: [Movement dust and vault, landing dust, slide dust, vault VFX, parkour movement VFX]
tags: [roblox, roblox/vfx, vfx, particles, dust, smoke, parkour, vfx-forge, emitmodule, measured]
type: effect-study
last_updated: 2026-11-15
status: complete
---
# Movement dust and vault

Small cartoon dust for a parkour game: landing, slide, and the four beats of a vault (take-off, hand on the edge, flight, touch-down). Off-white soft puffs, no glow, at most about 20 live particles per player. Everything here is **Measured 2026-11-15** in the place "Chase Tag" (placeId 79090550093523, `StreamingEnabled` on, R6 characters, floor top at y = 0.646), played through VFX Forge 1.4.5's `ReplicatedStorage.EmitModule` (`shared.vfx.emit`).

> [!warning] Not tested
> Other players' effects. Each client fires them from the animation tracks it sees on the other characters; solo Play cannot show that. It needs a 2-player test (Studio "Test → Clients and Servers").

## Where it lives
| Object | What |
|---|---|
| `ReplicatedStorage.MovementVFX` (Folder) | the six templates (in `ReplicatedStorage` because streaming is on) |
| `StarterPlayer.StarterPlayerScripts.MovementVFX` (LocalScript, 202 lines) | watches animations, fires the effects |
| `workspace.MovementVFX` (Folder) | made by the script at runtime, on the client only; holds the live bursts |

Nothing runs on the server and no remote is used. The movement script (`StarterCharacterScripts.Movement`) was not edited.

## What fires when
| Moment | Template | Trigger |
|---|---|---|
| Landing from a jump or fall | `Land`: 8 puffs in a flat ring + 1 ground ring | `Jump` / `Fall` track stops with the floor within 4 studs under the root, not moving up, no vault playing, **and the drop is 5 studs or more** (`LAND_MIN_DROP = 5`, see below). Only the first of the two tracks to stop counts |
| Slide | `Slide`: continuous trail at the feet | `SlideStart` / `SlideLoop` track plays; stops when neither is still live (played and not yet `Stopped`) |
| Vault take-off | `VaultTakeoff`: 4 small puffs pushed backwards | `Vault` track starts |
| Vault flight | `VaultLines`: speed lines behind the torso, 0.3 s | `Vault` track starts |
| Hand on the edge | `VaultHand`: small ring + 5 specs | `Vault` track reaches frame 8.5 of 30 fps (the peak); placed at the lowest hand tip |
| Vault touch-down | `VaultLand`: 5 puffs, no ring | `Unvault` track reaches 0.1 s (frame 15; the track starts at 12) |

## The pattern: effects from replicated animations
- `Animator.AnimationPlayed` fires on every client for every character, because tracks played by a client on its own character replicate. So one LocalScript can watch all players and no remote is needed.
- On the local character the `Animation` object keeps its name (`Vault`, `SlideLoop`, …). On other characters the track's `Animation` is a bare object: only `AnimationId` identifies it. The script builds an id → name table from the `Animation` children of the movement script and matches on that.
- A beat inside a track (hand plant, touch-down) is caught by polling `track.TimePosition` on `Heartbeat` until it passes the frame time; no animation markers are needed, so the animations do not have to be re-uploaded.
- Floor position comes from a downward raycast that excludes the character, with `RespectCanCollide = true` (skips triggers and the obstacle a vault has made non-collidable). Effects sit 0.1 above the hit so the ground ring does not z-fight the floor.
- A landing check waits one frame after the `Jump`/`Fall` track stops: a vault that cuts the jump short starts its own track in that frame, and the landing is then skipped.
- `SlideStart` hands over to `SlideLoop` on the same frame, so the "stop the trail" check also waits one frame.

### "Is this track still playing?" — do not ask `GetPlayingAnimationTracks` (Measured 2026-11-15)
- `AnimationTrack.Stopped` fires as soon as `Stop(fade)` is called, but the track **stays in `Animator:GetPlayingAnimationTracks()`** (with falling weight) until the fade ends. The movement script stops the slide with `Stop(0.15)`.
- Bug this caused: the first slide's trail never cleared (the "is a slide track still playing?" check found the fading track), so every later slide thought it already had a trail. Result: slide dust only on the first slide.
- Fix: keep a table `live[track] = kind`, set in `AnimationPlayed`, cleared in `track.Stopped:Once`. "Playing" means "in `live`". Checked: 3 slides in a row, each started and removed its own trail.

### Landing only from 5 studs or more (Measured 2026-11-15)
- A flight starts on the `Jump` track (always from the ground: resets) or on the `Fall` track (only if no flight is running; a fall right after a jump is the same flight). Its highest root Y (`airTop`) is tracked on `Heartbeat`.
- A walk off an edge is seen late (the `Fall` track starts after some falling), so the start height adds `vy² / (2g)` with `vy` the current downward speed. The movement script uses the same correction for its own land animation (`LAND_MIN_DROP = 10` there).
- On landing: `drop = airTop - (floor.Y + 3)` (R6 root stands 3 above the floor). Dust if `drop >= 5`. `airTop` is cleared on landing and when a `Vault`, `Unvault` or slide track starts (those start on the ground).
- Checked in Play: flat jump (jump height 3) no dust; drop of 4 no dust; drop of 7 dust; jump off a 5.6-high wall top to the floor dust.

## VFX Forge runtime, as read from the EmitModule (1.4.5)
- `require(EmitModule).init()` on a client sets `shared.vfx`; a second call returns at once (`api.setup`). On the server `init` returns without setting it.
- `shared.vfx.emit(object, ...)` emits the object and recurses into its children, so one call on a holder Part or Attachment fires every emitter in it. It returns `{ Finished = Promise }`.
- A ParticleEmitter that is under `workspace` is emitted in place. One that is not gets its ancestry cloned into `workspace.Terrain`. So: clone the template, parent it under `workspace` at the right CFrame, then `emit` it, and remove it yourself (`Debris`).
- Per emitter it reads `EmitDelay` (default 0), `EmitCount` (default 1), `EmitDuration` (default 0): wait the delay, `Enabled = true` if the duration is above 0, `:Emit(count)`, then after the duration `Enabled = false`. A continuous emitter is therefore `EmitCount = 0`, `EmitDuration > 0`, with its own `Rate`.
- Forge keeps two objects in `workspace.Terrain` in Edit: `DO_NOT_REMOVE_ForgeSharedPartCache` and `DO_NOT_REMOVE_ForgeTextureCache`. They are the plugin's; leave them.
- In Play, Studio's command context (and the MCP `execute_luau`) has its own `shared` table: `shared.vfx` reads `nil` there even while game scripts use it. Not a fault.

## Templates
All emitters: `Enabled = false`, `LightEmission = 0`, `LightInfluence = 0`, attributes `EmitCount`, `EmitDelay = 0`, `EmitDuration`. Holder Parts: 0.2 studs, Transparency 1, Anchored, no collision / query / touch, no shadow.

**Shared puff:** texture `11866744589` (4x4 flipbook, OneShot), colour `#F2F2F2`, Brightness 1.4, lifetime ±15%, size `0: from → 0.4: to → 1: to`, transparency `0: 0.05 → 0.7: 0.1 → 1: 1`, rotation ±180, RotSpeed ±40, acceleration (0, 2, 0), ZOffset 0.5.

**Shared ring:** texture `16477162837` (4x4 flipbook, OneShot), 1 particle, speed 0.01, direction Top, size `0: from → 0.45: to → 1: to`, transparency `0: 0.1 → 0.45: 0.3 → 1: 1`, colour `#E5E5E5`.

| Template | Holder | Settings |
|---|---|---|
| `Land` | Part | Puffs: 8, life 0.5, size 0.8 → 2.6, speed 14–18, drag 9, spread (0, 180), direction Front. Ring: life 0.55, size 1.2 → 5.5, `VelocityPerpendicular` |
| `VaultLand` | Part | Puffs: 5, life 0.45, size 0.6 → 2, speed 11–14, drag 9, spread (0, 180), direction Front |
| `VaultTakeoff` | Part | Puffs: 4, life 0.4, size 0.5 → 1.6, speed 6–9, drag 6, spread (25, 25), direction Back |
| `VaultHand` | Part | Ring: life 0.45, size 0.4 → 1.6, `FacingCamera`. Specs: texture `8084996370`, white, 5, life 0.25–0.4, speed 6–10, spread (70, 70), direction Top, acceleration (0, -20, 0), size `0: 0 → 0.2: 0.5 → 1: 0`, ZOffset 1 |
| `Slide` | Attachment (parented to the root, 2.7 below its centre) | Puffs: `EmitCount 0`, `EmitDuration 0.8`, Rate 25, life 0.45, size 0.5 → 1.8, speed 2–4, drag 3, spread (180, 180) |
| `VaultLines` | bare emitter (cloned into the Torso) | texture `10439119562`, white, `EmitCount 0`, `EmitDuration 0.3`, Rate 24, life 0.25, speed 4–8, direction Back, spread (8, 8), `VelocityParallel`, Rotation 90, size 1.6 → 1, Squash 1.2, transparency `0: 0.2 → 0.6: 0.4 → 1: 1` |

## Findings on emitters and textures
- **Flat ring of puffs on the floor:** Part parent, `EmissionDirection = Front`, `SpreadAngle = (0, 180)` gives a horizontal fan all around. `(180, 0)` fans vertically instead.
- **Ground ring decal:** Part parent, direction Top, speed 0.01, `Orientation = VelocityPerpendicular` lays the texture flat on the floor.
- **`VelocityParallel`:** the texture's horizontal axis follows the velocity. A texture drawn as a vertical stick needs `Rotation = 90`; positive `Squash` makes it thinner and longer.
- **Ring flipbook `16477162837`:** only 7 of its 16 frames hold an image, so with OneShot it is visible for about 44% of the lifetime. Set the lifetime about twice the time you want to see it.
- **Puff flipbook `11866744589`** reads as a defined cartoon puff. `4463193157` reads as faint mist; too weak for small bursts.
- On a dark floor the off-white puffs look slightly grey and translucent. Raise Brightness or lower the starting transparency if they must pop more.

## How it was captured
- **In Edit**, particles only simulate while their emitter is on screen: set `workspace.CurrentCamera.CFrame` to the capture view and wait about 0.3 s before emitting. Freeze with `TimeScale = 0`: bursts 0.12–0.15 s after `:Emit`, continuous emitters 0.25–0.3 s after enabling.
- **In Play**, a session-only hook on the client (`ChildAdded` on the live-effects folder → `task.delay(0.13)` → `TimeScale = 0` on its emitters) holds each burst until `Debris` removes it (2 s), so a `screen_capture` taken right after the key press catches it. It disappears when Play stops.
- A fixed camera in Play: setting `CameraType = Scriptable` from `execute_luau` is reset by the tool. Bind a render step after the camera (`Enum.RenderPriority.Last.Value + 1`) that writes `CurrentCamera.CFrame` every frame instead. Movement keys stay camera-relative, so with a side view use `A` / `D`, or place the character within vault reach and press only the vault key.
- A Luau long string `[==[` already drops the newline right after the opening bracket: do not strip the first character again.

## Result of the Play test
- A session played by the user: Land 10, VaultTakeoff 17, VaultLines 17, VaultHand 17, VaultLand 15 (two vaults without a touch-down burst; cause not found, not reproduced in 15 later vaults).
- Bursts on the floor appear at y = 0.75; the hand ring at y ≈ 2.9 / 3.9 / 4.9, matching the obstacle tops.
- One frame with a fixed side camera shows all four vault beats; a second shows the slide trail; a third the landing ring.
- After the slide / landing fix (2026-11-15): slides 3 out of 3 with their own trail; landings as listed above.
- Console: nothing from this script. The only message was `ContentId: rbxassetid://203785492 failed due to: Asset type does not match requested type`, three times per session, from something else in the place (not looked into).
