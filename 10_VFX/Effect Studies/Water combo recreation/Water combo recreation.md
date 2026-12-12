---
aliases: [WaterCombo_Cyan, cyan water combo]
tags: [roblox, vfx, particles, water, recolor, recreation, measured]
type: effect-study
last_updated: 2026-11-12
status: complete
---
# Water combo recreation

Thirteen water models built from existing effects of `UNSORTED_OS_RESOURCES.rbxl`, tuned toward a stylized water combo reference (video by @dabeedfx, 18.45 s, studied frame by frame). They live in `Workspace.WaterCombo_Cyan` of that place, in a row along X at Z=925, 40 studs apart. Nineteen were built over the first two passes in a single cyan hue; the current state is the third pass below (white → azure → royal blue, with white accents on `04`, `05`, `06`). Source effects and their original settings are in [[reference vfx and settings]] and [[RVS Effect index]]; emitter basics in [[ParticleEmitter Analysis]].

Every number here is **Measured 2026-11-12** in Studio (Edit captures with stage-and-freeze, then one Play test on the client).

![[water_combo_result_side_by_side.jpg]]

Files: `result/` holds the sheet above, the six Studio captures (`studio_01_02.jpg` … `studio_09_10.jpg`) and the Play capture `play_04_05.jpg`. `preview/v1` and `preview/v2` are the earlier candidate sheets.

## Colour rule (first two passes, replaced by the third pass)

One hue, 190°, on every emitter (rechecked after the second pass: all 200 emitters in the 18 models have only hue-190 keypoints).

| Role | Value |
|---|---|
| Main body | `Color3.fromRGB(0, 200, 240)` |
| Dark underlay | `Color3.fromHSV(190/360, 1, 0.22)` or `(190/360, 0.95, 0.32)` |
| Pale layers (foam, highlights) | `HSV(190, 0.45–0.7, 1)` with Brightness 1.5–2.5 at most |

No white and no orange layers: former whites became pale cyan, former darks became dark teal.

## The first ten models

Every emitter is `Enabled = false` and carries `EmitCount` and `EmitDelay` attributes; a model plays by calling `:Emit(EmitCount)` after `EmitDelay` on each emitter. The clones contain no scripts.

| Model | Built from | Emitters | Total EmitCount | Result | What still differs from the reference |
|---|---|---|---|---|---|
| `01_RingSlash` | Yamato Water Slice + WaterSlash `InitialSparks` + two flat crescent cards from Slash1 (×1.5, second rotated 180°, delay 0.06) | 16 | 136 | Bold cyan ring, dark inner disc, foam bits | Ring is glowier; no hooked dark tips |
| `02_SpiralRingSlash` | Yamato Water Slice + `Water_Dissolve_1` `Toon` ring + one flat crescent (×0.95), tilted -22° | 15 | 96 | Smaller tilted crescent ring with short spark streaks | Small bright vertical streak left at the centre |
| `03_CrescentSlash` | Slash1 vertical crescent + StarA1 layers + delayed ghost arc | 15 | 156 | Bold crescent with dark body | `SlashBG` texture `13805828128` reads navy, not pure teal; faint rings at the centre |
| `04_SlamBurst` | WaterSlam without crack and debris | 17 | 333 | Thin stream from above, spiky splash, toon foam, bubbles, ground ring | Closest of the set; ground ring brighter than the reference |
| `05_StreamPillar` | GeyserRedo + a stream column | 23 | 766 | Pillar with stream line, pale foam, puddle | Taller and denser than the reference stream |
| `06_SplashCrown` | spiky splash layers (`15431912045`, `15484052560`) + bubbles | 10 | 240 | Spiky crown with bubbles | No dome flash |
| `07_PuddleRipple` | floor water ripple disc layers | 10 | 49 | Dark-teal disc, cyan ripple rings, glassy centre | No texture for the reference's glassy puddle with holes |
| `08_ToonBlobSplat` | toon blob `15057892718` + recoloured `Toon`/`Realistic` | 7 | 32 | Cluster of toon blobs | Blobs are softer-edged than the hand-painted ones |
| `09_SmallBubbles` | `15056626828`, `8511527728`, `4x4WaterBubble` `14850580310` | 3 | 28 | About ten outlined bubbles plus dots | Good match |
| `10_LargeBubble` | glassy ball layers (`16430855742`, `WaterRippleMain`, `water wave`, `water ball`) ×1.95 | 7 | 22 | About 12-stud ball with swirl lines | Good match; swirl is busier |

Key per-layer changes:

- `01`/`02`: `SlashBG` set to dark teal, Brightness 1; `WaterSliceSub(1)` count 20 (01) and 12 with Speed 1–30, Brightness 3 (02). In 02 `Blue Sparks long up` and `WaterSliceMain(1)` were removed.
- `04`: `ShockwaveInnOut2` Br 2 LE 0.5, `ShockwaveInnOut1` Br 4, `SmokeSlashBarrage1` LE 0.5, `WaterBurstFaceCamera1` Br 3 LE 0.5, `BubbleCrash1` Br 2 LE 1, `ShardSplash1(1)` 2.5/0.6, `ShardSplash1(2)` 1.5/0.6, `ShockwaveWater1` 3/0.45, `WaterCracklesPillar1(1)` Br 1 LE 0.1, `WaterLineSlam1` 1.5/1, `CrashWindWater1` 1/0.5.
- `05`: small layers (size ≤ 0.5) to `HSV(190, 0.7, 1)`, Br ≤ 1.5, LE ≤ 0.4; large layers Br ≤ 2.5, LE ≤ 0.5; crackle `13795304468` to `HSV(190, 0.6, 1)` Br 1; `InOutShockwave` LE 1 Br 1.
- `05`: `WaterLineSlam1` LE 1 Br 1.5.
- `08`: blob `15057892718` count 6, Speed 5–16, Drag 3, LE 1 Br 0.4, size ×1.2, Lifetime 0.5–0.8; `Realistic` LE 0.4.
- `09`: `15056626828` LE 1 Br 2, size ×3, count 12; `8511527728` LE 1 Br 2, size ×1.4, count 12; bubble flipbook `14850580310` LE 0.3 Br 3, count 4; Speed 4–14, Acceleration (0, 4, 0).
- `10`: `14526168571` LE 1 Br 1.

## Second pass: models 11–19 and brighter slashes (Measured 2026-11-12)

`02_SpiralRingSlash` was no longer in the folder when this pass started (not removed by the assistant); slot X=400 is empty. The nine new models continue the row at X=760…1080, Z=760.

| Model | Cloned from | Emitters | Result |
|---|---|---|---|
| `11_TwinSlash` | `FullMoveAssets.Particles.Changli.M1.m2` (photo 0132) | 6 | Two crossed flat ring slashes |
| `12_TripleSlash` | `Changli.M1.m3` (0133) | 9 | Three ring slashes, beats at 0.1 / 0.2 / 0.35 s |
| `13_BigSlash` | `Changli.M1.m3big` (0134) | 6 | 23-stud ring slash, brightest of the set |
| `14_SlashFinisher` | `Changli.M1.m4` (0135) | 27 | Slashes, impact, 4-point stars, speed lines; spreads about 60 studs |
| `15_SpinSlash` | `Changli.M1.SlashParticle` (0136) | 4 | Single spinning ring slash |
| `16_WaterOrb` | `Workspace.Water Orb` | 18 | Small foamy orb, then an `Explosion` burst at +0.5 s |
| `17_SpiralSlashOrb` | `Workspace.nqtices os orb` | 12 | Orb wrapped in spiral slashes with a 4-point glare and dark core |
| `18_SketchRings` | five flipbooks of `Workspace.blackhole_texture` (strips X=-413 and X=-507) | 5 | Thin hand-drawn rings, Brightness 6 |
| `19_SketchSwirl` | five flipbooks of `blackhole_texture` (strips X=-475 and X=-445) | 5 | Hand-drawn vortex swirl, Brightness 3 |

![[studio_11_12.jpg]]
![[studio_13_14_15.jpg]]
![[studio_16_17.jpg]]
![[studio_18_19.jpg]]

In `studio_18_19.jpg` the swirl is on the left and the rings on the right; it was taken with the rings still at Brightness 3.

Recolour rule used for the clones: source black (V < 0.12) → dark teal with Brightness ≤ 1; source saturation < 0.5 → `HSV(190, 0.5, V)` with Brightness ≤ 2.5; everything else → `HSV(190, 1, V)` with the source Brightness kept (10–25 on the Changli slashes). LightEmission was left as in the source, including the negative values.

Looping source emitters (`Water Orb`, `nqtices os orb`: Enabled, Rate > 0) were turned into bursts with `EmitCount = clamp(round(Rate × Lifetime × 0.5), 1, 20)`. The two Trails in `16_WaterOrb` are recoloured and disabled; its Script was removed from the clone.

Brighter slashes:

| Model | Layer | Brightness | Colour |
|---|---|---|---|
| `01_RingSlash` | `SlashMain` ×2 | 8 → 14 | `HSV(190, 1, 1)` |
| `01_RingSlash` | `AlphaWaterSlice(1)` | 3 → 6 | `HSV(190, 1, 1)` |
| `01_RingSlash` | `WaterSliceTrailMain(1)` | 2 → 4 | `HSV(190, 1, 1)` |
| `03_CrescentSlash` | `SlashMain` (the Brightness-8 one) | 8 → 14 | `HSV(190, 1, 1)` |
| `03_CrescentSlash` | `Main` | 8 → 12 | `HSV(190, 1, 1)` |
| `03_CrescentSlash` | `BackGround` | 5 → 8 | `HSV(190, 1, 1)` |
| `13_BigSlash` | all six layers | ×1.5 (15 / 18 / 21) | unchanged |

![[studio_01_03_brighter.jpg]]
![[studio_13_brighter.jpg]]

Not matched: a screenshot of a strip of thin white and blue slashes over a lavender floor. Its source was not found in the place.

**Correction, Measured 2026-11-12.** The first pass had `15056626828`, `8511527728`, `15057892718`, `15024913515` and `14526168571` at LE 0.3–0.6. All five are black-background textures, so the bubbles showed black squares on any backdrop that was not pure black. They are back at LE 1 with lower Brightness.

## Third pass: blue ramp on every model, white on three (Measured 2026-11-12)

Starting state: the user had removed `02`, `11`, `15`, `17`, `18`, `19`, moved the row to Z=925 and recoloured almost everything to one flat blue, `HSV(203°, 0.64, 0.90)` ≈ (83, 174, 230). Remaining models: `01`, `03`–`10`, `12`, `13`, `14`, `16`. A copy of that state is in `ServerStorage.WaterCombo_Cyan_backup_before_blue`.

Reference palette (measured from the user's reference frame, a blue water burst with a white core):

| Role | RGB |
|---|---|
| White core and foam, about 30% of the lit pixels | (239, 252, 254) |
| Pale cyan | (164, 235, 253) |
| Azure body | (90, 201, 250) → (40, 178, 251) |
| Royal edges | (54, 89, 168), (31, 74, 186) |
| Navy shadows | (35, 47, 92), (19, 39, 117) |

Ramp per emitter, chosen by its Brightness (Brightness values themselves were left as the user set them):

| Tier | Applies to | Color keypoints (time: RGB) |
|---|---|---|
| low | Br ≤ 1.5 | 0: (150,228,255) · 0.3: (64,186,252) · 1: (36,104,225) |
| mid | 1.5 < Br ≤ 4, Trails; also the Br ≤ 1.5 layers of `08` and `16` | 0: (64,186,252) · 0.4: (40,140,245) · 1: (30,90,220) |
| hot | Br > 4, and every non-white layer of `06` | 0: (80,172,255) · 0.35: (44,136,250) · 1: (28,90,230) |
| deep | LightEmission < 0, and the background layers of `04`/`05`/`06` | 0: (64,186,252) · 1: (30,80,200) |
| white | the layers listed below | 0–0.6: (239,252,254) · 1: (164,235,253) |

White on the three target models:

| Model | White layers | New `WhiteCore` (texture `6288018083`, LE 1, Br 2, ZOffset 2, life 0.35–0.45, EmitCount 1) |
|---|---|---|
| `04_SlamBurst` | `ShardRiseFallWhite1`, `BubbleCrash1`, `StarFollow1`, `ShockwaveInnOut1` | Size 4 → 8 → 9.6 |
| `05_StreamPillar` | `ShardRiseFallWhite`, `WaterSplash`, `WaterStars`, `InOutShockwave` | Size 3.5 → 7 → 8.4 |
| `06_SplashCrown` | `WaterSplash`, `B`, `dots`, `qick shards` | Size 3.5 → 7 → 8.4 |

`WhiteCore` Transparency is 0.35 → 0.6 (at 0.4) → 1. White layers with LE < 0.5 and Br < 4 were raised to Br 4. Per-layer exceptions:

- `04` `WaterCracklesPillar1(1)` and `05` `WaterCracklesGravity`: foam ramp (215,246,255) → (164,235,253) → (64,186,252), Brightness 1.5 and 2.
- `05` `WaterRippleWhite`: (120,210,255) → (44,136,250), Brightness 2.
- `09` glow emitter (Br 3, LE 0.3): (36,80,100) → (14,40,92), the target colour divided by Brightness.
- `10` PointLight: (64,186,252).

![[blue_before_05.jpg]]
![[blue_after_05.jpg]]
![[blue_after_04.jpg]]
![[blue_after_06.jpg]]
![[blue_after_01_03.jpg]]
![[blue_after_12_13.jpg]]
![[blue_after_16.jpg]]
![[blue_play_04_05_06.jpg]]

First image is `05` before (flat blue), the rest are after; the last is the Play test on the client (`06` left, `05` centre, `04` right). More captures in `result/blue_after_*.jpg`.

Lessons from this pass:

- **Colour × Brightness clamps per channel.** When green and blue clamp and red does not, the highlight drifts to turquoise (hue ≈ 180). A pale tint (150,228,255) at Br 8 reads turquoise; a pure royal tint (30,96,255) at Br 8 reads flat electric blue; the middle ramp in the `hot` row gives an azure body with royal edges.
- **To keep a hue on a bright glow, divide the target colour by Brightness.** A light tint at Br 3 renders as a white ball.
- **White on a large toon texture is a flat blob.** Keep pure white for small shards, bubbles, stars and one small core; give large foam textures a pale ramp at Br 1.5–2. Near-white at Br 1 with LE 0 reads grey.
- **Capture from 40–47 studs.** Large flipbook layers did not render after `:Emit` with the camera 57–85 studs away.
- **Honour `EmitDelay` when capturing.** Emitting every layer of `16` at once shows only the explosion flash; with the 0.5 s delay respected the orb reads correctly at 0.75 s.

## Sword combo on the player (Measured 2026-11-12)

A three-hit click combo that plays the approved sword animation (`sword_combo_preview/v2_reference_recreation`) on the player's own character and fires the water models on its markers.

**Objects in `UNSORTED_OS_RESOURCES.rbxl`**

- `ReplicatedStorage.WaterSwordCombo`: `R6_WaterCombo` (approved clip, 152 keyframes, 60 fps, 2.533 s), `R15_WaterCombo` (the same clip retargeted), `FX` (copies of `01`, `03`, `04`, `06`, `07`, `08`, `09`, `13`).
- `ServerStorage.WaterSword`: the sword model with a Motor6D `Grip` in its `Handle`.
- `StarterPlayer.StarterCharacterScripts.GiveWaterSword` (Script): clones the sword and sets `Grip.Part0` to `RightHand`.
- `StarterPlayer.StarterCharacterScripts.WaterSwordCombo` (LocalScript): the click combo.
- `Workspace.WaterSwordCombo.SwordRig`: the R6 test rig, now idle. Side-by-side with the Blender preview: `sword_combo_preview/roblox_result_v1/side_by_side_preview_vs_roblox.jpg`.

**Markers and bursts** (offsets are from the character's feet, in root axes)

| Time (s) | Marker | Models |
|---|---|---|
| 0.233 | `Hit` = 1 | `03_CrescentSlash` (0, 4.5, 0) rolled -41°, `07_PuddleRipple` (0, 0.3, 0), `09_SmallBubbles` (0, 2, 0) |
| 0.983 | `Hit` = 2 | `01_RingSlash` (0.9, 3.4, 0) |
| 1.233 | `Spin` | `01_RingSlash` (0.9, 4.4, 0), `09_SmallBubbles` |
| 1.667 | `Hit` = 3 | `13_BigSlash` (1.7, 3.2, 0.5), `08_ToonBlobSplat` (2.9, 1.4, 0.2) |
| 1.767 | `Slam` | `04_SlamBurst` (2.9, 3.7, 0.2), `06_SplashCrown` (2.9, 0.45, 0.2), `07_PuddleRipple` (2.9, 0.3, 0.2) |

`TrailOn`/`TrailOff` markers (0.200/0.367, 0.883/1.450, 1.533/1.700) switch the sword's `SlashTrail`.

**Click flow.** One clip, paused between hits: the clip stops at 0.667 s (after hit 1) and 1.467 s (after hit 2) with `AdjustSpeed(0)` and waits up to 0.6 s for the next click; a click made earlier is queued and the clip runs through. No click in the window stops the track and resets the combo.

**R6 to R15 retarget.** The player's avatar is R15 with `HipHeight` 1.8 and no Motor6Ds: 15 `AnimationConstraint`s (Avatar Joint Upgrade) between rig attachments that all have identity rotation.

- Per R6 joint, the part's motion in its parent's axes is `D = C0 * Transform * C1:Inverse()`.
- Limbs and head: R15 pose CFrame = `D.Rotation` (Torso → LowerTorso, arms → upper arms, legs → upper legs). Lower limbs, hands, feet and UpperTorso get identity poses, so the limbs stay straight like R6.
- Root: `CFrame.new(0, 1, 0) * D * CFrame.new(0, -1, 0)` with `KeyframeSequence.AuthoredHipHeight = 2`.
- The `Handle` pose is copied unchanged under `RightHand`; grip `C0` = `RightGripAttachment.Position` with the R6 grip rotation.
- Result in Play at 0.358 s, R15 player against the R6 rig playing the source clip: 0° rotation difference on torso, head, hands, feet, handle and blade; handle and blade 0.37 studs apart (the R15 body is shorter).
- A Motor6D from `RightHand` to the sword is animated normally on an AnimationConstraint character.

**Play test.** Three clicks (0 s, 0.9 s, 1.9 s): every burst spawned at its marker time (clip time 0.233, 0.983, 1.233, 1.667, 1.779) and the clip paused at 0.679 and 1.471. Captures: `sword_combo_preview/player_r15_v1/`.

**Lessons**

- A Script and a Model with the same name inside the character break `script.Parent.Name` lookups: the giver script is `GiveWaterSword`, the model `WaterSword`.
- `VirtualInputManager:SendMouseButtonEvent` is blocked for scripts (lacking capability RobloxScript). Simulate clicks with the Studio MCP `user_mouse_input` tool.
- Freeze for a capture in Play: `track:AdjustSpeed(0)` and `TimeScale = 0` on the emitters, then capture in the same message. `Debris` still removes the burst after its 4 s, so a capture sent later shows no water.
- `AnimationClipProvider:RegisterAnimationClip` gives an id that works only in Studio. A published game needs the clip uploaded and its id in the script.
- Offsets measured from the feet need `-(humanoid.HipHeight + root.Size.Y / 2)`, not a fixed -3.

**Other players (Measured 2026-11-12).** `ReplicatedStorage.WaterSwordCombo.ComboEffect` (RemoteEvent) and `ServerScriptService.WaterSwordComboRelay` (Script).

- The clicking client shows each marker at once and sends only the marker name. The server accepts a string from the list `Hit1`, `Hit2`, `Hit3`, `Spin`, `Slam`, `TrailOn`, `TrailOff`, from a living character that holds `WaterSword`, at most 10 per second per player, then `FireClient`s every other player with the sender's own character and the name. The client never names a character or a position.
- Each receiving client runs the same `show(character, name)` as the sender: bursts at that character's feet, or the `SlashTrail` on its sword. A character that is not streamed in arrives as `nil` and is skipped.
- Solo Play test: the server received the 11 markers of one combo in order; junk (a number, a table, an unknown name, nothing, an Instance, 50 `Slam` in a row) raised no error; a server `FireClient` with the player's character showed `TrailOn`, the `Hit3` burst at the right offsets and `TrailOff`, and a `nil` character was skipped.
- Not tested: two real clients. Studio's solo Play has no second player, so who receives the relay and the rate limit were not observed.
- A Luau source that contains `]]` (for example `t[fx[1]]`) closes a `[[ ]]` string: write script sources with `[==[ ]==]`.

**Known gaps**

- The animation is not published, so on other clients the pose will not replicate until it is; the place was not saved by the assistant.
- The sword tip dips under the floor at the bottom of the spins and the stab.

## Click-only combo in the place "VFX" (Measured 2026-11-12)

The same three attacks with no animation and no sword, in the cloud place "VFX" (placeId 128992748674573). That place already holds the 13 models in `ReplicatedStorage.WaterCombo_Cyan`; the scripts clone from that folder and change nothing in it.

**Objects**

- `ReplicatedStorage.WaterComboAttack` (RemoteEvent).
- `ServerScriptService.WaterComboServer` (Script): the client sends nothing. Per player the server keeps the time and number of the last attack, refuses a click less than 0.35 s after it, starts again from attack 1 after attack 3 or after a pause longer than 1.2 s, and `FireAllClients(character, attack)`.
- `StarterPlayer.StarterPlayerScripts.WaterCombo` (LocalScript): a click or touch fires the remote; on the server's answer every client spawns the attack's models at that character's feet.

**Attacks** (offsets from the feet, forward is -Z). Current table, after the user's slash swap of 2026-11-12 (the first version is in the bullet "Slash swap" below).

| Click | Models (delay after the click) |
|---|---|
| 1 | `13_BigSlash` (0, 3.2, -1.7) turned `Angles(0, 90°, 0) * Angles(90°, 180°, 0)` (its two slashes angled and at 0.8 size, see "Angled slashes" below), `07_PuddleRipple` (0, 0.3, 0), `09_SmallBubbles` (0, 2, 0) |
| 2 | `01_RingSlash` flat on the ground at (0, 1.3, 0); at 0.25 s `01_RingSlash` (0, 1.5, 0) turned 180°. Nothing else. |
| 3 | `14_SlashFinisher` (0, 3, 6) not rotated, `08_ToonBlobSplat` (0, 1.4, -10.5); at 0.1 s `04_SlamBurst` (0, 3.7, -10.5), `06_SplashCrown` (0, 0.45, -10.5), `07_PuddleRipple` (0, 0.3, 0) under the player |

**Play test** (solo, R15, `HipHeight` 1.8). Three clicks 0.75 s apart gave attacks 1, 2, 3 with every model at its offset and delay. Twenty remote calls in a row with junk arguments gave one attack; the next three calls gave 2, 3, 1; a call after 1.6 s gave 1. No script errors. Captures: `sword_combo_preview/click_only_v1/`.

- Attack 2 correction (user, 2026-11-12): the ring slashes lie on the ground. The first version stood them upright (the sword combo's rotation, `Angles(90°, 0, 0)`), `click2_ring_slashes.jpg`; now the pivot keeps its own up axis, `click2_ring_slashes_on_ground.jpg`. In `01_RingSlash` the two `FlatCrescent` parts sit 1 stud under the pivot and the water slice 1.5 above it, so the pivot must be at least 1.1 above the floor or the crescents go under it.
- Attack 3 correction (user, 2026-11-12): the puddle is under the player, not where the slash lands. `07_PuddleRipple` moved from (0, 0.3, -2.9) to (0, 0.3, 0); blob splat, slam burst and splash crown stay in front. `click3_puddle_under_player.jpg`.
- Slash colour correction (user, 2026-11-12: "dark blue … more light blue but not too much"). The navy in `01_RingSlash` and `03_CrescentSlash` is in the textures, not in the Color ramp: `SlashBG` `13805828128` is pure navy (no red or green) and `SlashMain` `13805841956` has a black body with an azure edge. Lerping the ramps toward light blue only turned the Brightness-14 layers white. What worked, in both `WaterCombo_Cyan` copies: `SlashBG` Brightness at least 4, LightEmission 0.25, every Transparency keypoint at least 0.45; `SlashMain` LightEmission 0.5 (Brightness left alone: 14 and 9 look the same). The body goes from navy to a see-through medium blue with white-cyan edges. `13_BigSlash` already reads light azure and was not changed. `click1_diagonal_slash_light_blue.jpg`, `click2_ring_slashes_light_blue.jpg`.
- Capture method for these two corrections: the attack's templates cloned at the feet in the Client, emitted from their attributes, frozen with `TimeScale = 0` (0.14 s attack 1, 0.33 s attack 2), then captured. Captures taken after real clicks came back empty twice (4 s `Debris` and the click timing), so the click path was checked by the events (1, 2, 3) and the model positions instead: puddle at the feet, splash 2.9 studs in front (14.5 after the slash swap below).
- Slash swap (user, 2026-11-12: attack 1 takes "the 3rd slashes", attack 3 takes "the final slasher", attack 3 "more forward", attack 2 "everything on the ground not flying"). First version of the table: click 1 `03_CrescentSlash` (0, 4.5, 0) rolled -41° + puddle + bubbles; click 2 the two rings + `09_SmallBubbles` at 0.25 s; click 3 `13_BigSlash` (0, 3.2, -1.7) with splat, slam burst and crown at z -2.9. `03_CrescentSlash` is no longer used by the combo. Captures: `click1_big_slash.jpg`, `click2_all_on_ground.jpg`, `click3_finisher_forward.jpg`.
  - `01_RingSlash` floating ring: the parts `WaterSlash ( EMIT )` (`InitialSparks`, 35 particles, spread 360) and `Yamato Water Slice` (slice trails, suds, size up to 15.4) sat 1.5 studs above the pivot, so with the crescents on the floor they drew a second ring at head height. Both parts moved to 0.9 under the pivot in both `WaterCombo_Cyan` copies (the crescents are at 1.0 under it).
  - `09_SmallBubbles` cannot stay on the ground: spread 180, speed 4 to 14, acceleration +4 up, life 0.9 to 1.8. Removed from attack 2.
  - `14_SlashFinisher` layout: the `Slash` part is at the pivot and its quad is horizontal when the model is not rotated (arc bulges toward +X, runs from +Z to -Z, radius about 11.5, one slash, no delay). Its impact part is 20.5 studs along -Z from the pivot and sprays along ±X. So the pivot goes 6 studs behind the player, (0, 3, 6), and the hit lands 14.5 studs in front, where the splat, slam burst and crown were moved. To bring the whole attack nearer or farther, shift those four Z values together.
  - Rejected placements for the finisher: the big slash's rotation (model -Z becomes world down, the impact ends 20 studs underground); a 90° roll for an overhead arc (the impact sprays into the floor on one side and floats high on the other).
  - `13_BigSlash` layout: one part, two attachments tilted ∓10°, three layers each (`17325340717`, `17325373335`, `13805841956`), size about 23, delays 0.1 and 0.2; freeze at 0.3 s to capture it.
  - Checked in Play (solo, R15): the remote gave attacks 1, 2, 3 with every model at the offsets in the table; captures by the frozen harness (0.3 s, 0.36 s, 0.24 s).
- Angled slashes and closer finisher (user, 2026-11-12: attack 3 "a little bit far off", attack 1 "2 that are angles and a little bit smaller"). Captures: `click1_two_angled_slashes.jpg`, `click3_finisher_10_studs.jpg`.
  - Attack 3 from 14.5 to 10.5 studs: the finisher's impact `Part` moved 4 studs toward the slash inside the model (pivot-relative z -20.52 to -16.52, both copies), so the slash stays where it was; splat, slam burst and crown moved to z -10.5. Moving the pivot back instead would have put most of the arc behind the player.
  - Attack 1: in `13_BigSlash` the two attachments went from `Angles(0, 0, ∓10°)` to `Angles(0, 0, ∓30°) * Angles(±35°, 0, 0)` and every Size keypoint was multiplied by 0.8 (23 to about 18.5), both copies. With the attack's rotation, model Z is world up and model X is the forward axis, so the Z angle is a yaw and the X angle a roll.
  - Roll alone (±35° about the forward axis) is not enough: both planes still contain the forward axis, so a camera behind the player sees them edge-on as thin lines. The ±30° yaw opens them toward the camera.
  - The emitters are `VelocityPerpendicular`, so turning the attachment about its own emission axis (Y) changes nothing: a 180° flip gave the same picture. Where the crescent sits inside the quad is set by the emitter's `Rotation`, not by the attachment. The crescent of this slash sits over and behind the player; left as it was.
  - Emission from an Attachment goes along the attachment's +Y here (quad normal = attachment Y).
  - Checked in Play (solo, R15): events 1, 2, 3; finisher hit and splash group at z -10.5; harness captures at 0.3 s and 0.24 s.
- Feet height on R6 needs the leg length added: `HipHeight + root.Size.Y / 2 + 2` (R6 `HipHeight` is 0). The script has it; only R15 was tested.
- The place's own `StarterPlayerScripts.LightningTest` also listens to clicks. It is disabled in the place (found that way, not changed); if it is enabled again, every click fires both the lightning and the water.
- Texture `14850580310` (`09_SmallBubbles.4x4WaterBubble`, 4 particles) does not load in this place: "Asset is not approved for the requester". The other bubble layers render. `122971515214929` (`16_WaterOrb`, not used by the combo) fails the same way.
- Not tested: two real clients. The place was not saved or published by the assistant.

## Lessons (Measured 2026-11-12)

- **Camera distance throttles bursts.** `:Emit` called while the camera is about 180 studs or more away produces sparse or empty bursts. Put the camera near the model, wait about 0.8 s, then emit.
- **A floor at the same height hides ground cards.** Flat ripple and puddle cards vanish when a stage floor sits at their height. Keep the floor a little lower (y = -0.09 for cards at y = 0).
- **Black-background textures need LightEmission 1.** Lowering LE on them shows the square quad (`8214520142` in `InOutShockwave`, and the five textures in the correction above). Keep LE 1 and lower Brightness.
- **Never check additive layers on a black stage.** Black squares are invisible on black. Use a grey wall behind the effect; the default dark baseplate is already enough to show them.
- **Find black-background textures from the raw data.** In `effects.jsonl`, a texture that every source uses only at LE 1 is almost certainly drawn on black. Do not set a layer below the lowest LE any source uses for that texture.
- **A person moving the Studio camera overrides a scripted camera.** Hold the camera in a loop while emitting, then pass the camera position to the capture call.
- **Additive stacking turns cyan into white.** LE 1 with Brightness 8 on many overlapping particles blows out. Lower Brightness and LE per layer until the core stays cyan.
- **Tint cannot change a texture's own colour.** `13805828128` stays navy and `8133065785` keeps its own swirl colour. To lighten a navy layer use Brightness (4 gives royal blue, 6 electric blue), a little LightEmission (0.25) and more Transparency, not the Color ramp.
- **Negative LightEmission takes a tint cleanly.** The Changli slash layers at LE -5 and -10 recoloured to cyan render as cyan with dark edges on a grey wall: no red, no orange, no black squares.
- **A fully saturated tint stays cyan at any Brightness.** `HSV(190, 1, 1)` has no red channel, so Brightness 14–21 at LE 0 stays cyan with a pale core. At saturation 0.74 the same Brightness washes toward white. To brighten a slash, raise saturation to 1 first, then Brightness.
- **A flipbook strip changes shape over its life.** The `blackhole_texture` strips at X=-475 and X=-445 show a vortex swirl at 0.3 s of a 0.75 s life; the strip at X=-413 shows rings.
- **A Folder clone has no pivot of its own.** After wrapping a Folder's children in a Model, move it by the average emitter position, not by the first part.
- **Freeze times for captures:** 0.12 s for slashes and bursts (0.15 for the pillar), 0.25 toon blobs, 0.4 puddle, 0.5 large bubble, 0.6 small bubbles. Flat rings need a high camera (y ≈ 20).
- **Looking along +Z, +X is on the left of the capture.**
- Dead texture ids, do not use: `9295449811`, `16651298188`, `15657359362`, `16640652838`, `13980004222`.

## State of the place

- `ReplicatedStorage.EmitModule` does not exist in `UNSORTED_OS_RESOURCES.rbxl`. Add it with VFX Forge → Emit Module before driving these models through `shared.vfx`.
- The place has StreamingEnabled: move the models to `ReplicatedStorage` before using them as client templates.
- Third Play test (third pass): the client rendered `04`, `05`, `06` from their attributes with the new white layers (`result/blue_play_04_05_06.jpg`); the other ten models were checked in Edit captures only.
- Second Play test: the client saw all 18 models then in the place; `16` and `17` rendered from their attributes, including the delayed `Explosion` burst (`result/play_16_17.jpg`).
- First Play test: the client saw all 10 models and `04`/`05` rendered from their attributes. The console errors in that session came from scripts and assets already in the place, none from this folder.
- The source effects were not changed. The place was not saved by the assistant.
- These packs are other creators' work: check each pack's licence before shipping.
