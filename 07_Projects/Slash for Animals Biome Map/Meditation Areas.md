# Meditation Areas (2026-12-15, v5 auras = place version 22; Aura Proposal B = place version 31)

20 meditation shrines, one per zone (map order = upgrade tier). The player floats in a **stoic samurai seiza** (kneeling, back straight, fists on thighs) above the seat, gains XP every rep and levels up. The showcase shrine upgrades tier by tier with its own "ascension" animation and sounds. The HUD copies reference video 2 (a training-bench station from another game).

**Visibility rule (user, 2026-12-15): while meditating, the player's body must always be visible and clear.**
- Bug found on Deep Abyss: every shrine mesh had been facing backwards. The Roblox GLB importer turns each mesh 180° about Y in place.
  - The layout offsets were right, so the pieces sat in the right places, but each one faced the wrong way.
  - On Deep Abyss, the fish's solid back pressed into the player's face, with the mouth and teeth pointing away.
  - Fix: `ShrineBuilder` applies `MESH_FIX = CFrame.Angles(0, math.pi, 0)` after positioning every piece and the pad.
- Blender check now covers the body box and also a view corridor in front of it (x ±2.6, y 2.6..16, z 4.6..12.5). The export stops if any voxel is inside either.
- Client: an orbiter that crosses the line from the camera to the head, chest or hips fades to 0.88 `LocalTransparencyModifier`, then fades back in.

**v5 changes (auras, place version 22):**
- Each of the 20 shrines has its own aura around the meditating player, modelled on 5 TikTok aura clips. Full details are in the "Auras" section below.
- The server sets the character attribute `AuraTier` when meditation starts and clears it on stop.
  - Clearing also happens on upgrade from the seat, because that path goes through `stop()`.
- The old sparkle "calm aura" in MeditationClient is removed.
- After user feedback, Shadow Realm and Dragon Peaks no longer use a black "eclipse" disc, which looked like a black hole. They use glowing cores instead: a purple vortex and a fire sun.

**v4 changes (round 3):**
- No confetti anywhere (level up or upgrade).
- Meditation audio is only the calm ambient loop plus:
  - a soft tick on each "+X XP" (`17779566040`, pitch ±6 %);
  - a bubble pop with a sparkle under it on x2 (`132948338000932` + `9125635650`);
  - the level-up sound.
  - The temple bell at the start is gone.
- Upgrade sounds are the plots' (Press 0 s, Build 1.2 s, Land + LevelUp 2.55 s) with the eastern gong `1845250569` last, at 3.0 s. It is the long "boooum" from v2's finale and fades out on its own over 9.5 s. The user rejected the ringing hand bell `9125597663` and the small bell hit `9113416142`.
- x2 boost: double XP for 2 s only, no stacking (`C.BOOST = {duration = 2, max = 2}`). Before, a 10 s boost with bubbles every 5-9 s never ran out.
- The x2 tap copies the reference clip:
  - the disc vanishes at once and a thin white ring spreads (0.38 s);
  - the hand floats up;
  - the "x2" label grows, rocks -14 → 12 → -9 → 6 → -4 degrees, drifts and fades;
  - the "x2!" over the station is tilted -16 degrees and wobbles.
- The reference videos have no audio track, so the x2 sound is a best match, not the original.

**v3 changes (user feedback round 2):**
- Pose: kendo-style seiza (the user's photo): open hands resting on the thighs, elbows relaxed, knees a little apart, head level. Animation `72393368584000`.
- Upgrade button: a round floor pad beside the showcase shrine, at (R + 3.4, 0, +2.5). It has the native ProximityPrompt "E  Upgrade" over it, like the reference.
  - Each tier's pad is its own Blender mesh `T##_Pad`: that shrine's ground colours and speckle on the face, the darkest base tone at 55 % for the rim, and a raised white arrow.
  - The prompt reaches the seat, so you can upgrade while meditating. The server then stops meditation and stands you next to the pad, then runs the price check and the upgrade.
- Upgrade animation is now plot-style:
  - 0.0 s: the old shrine sinks with Back In, front first.
  - New pieces pop up from under the ground with Back Out: pad 0.75 s, base 0.9 s, deco 1.25 s, landmark 1.55 s, seat 2.15 s, glow, spin and orbiters 2.5 s.
  - Same five sounds. Mandala, motes and shockwaves stay. The descending pillar is gone.
- HUD:
  - The level badge is a rounded capsule Frame (UICorner 0.44, 72x82), not an egg image.
  - x2 bubble: pops up beside the character (screen position of the HRP ± 150-220 pt) and keeps pulsing (1 ↔ 1.13, 0.42 s).
  - x2 tap: purple Highlight, "x2!" and white sparkles only. No gold or yellow flash, no ring.
  - LEVEL UP!: 430x78 at y 138, with the subtitle 345x52 at +107. No yellow light column.
- Sound: the per-rep pop is removed. A calm ambient loop "Winds of Stillness" `115907387271753` (vol 0.45) fades in while meditating.
- Clearance: `meditation_shrines.py` checks that no voxel (Spin pieces over their whole sweep) is inside the seated body volume x ±2.6, y -2.6..2.6, z 4.6..11.2. Export stops if one is.
  - Fixed: T3 acacia moved back and up, T9 moss, T17 skull moved back 2 studs, T18 halo moved back 1 stud.
- Fixed bug: after an upgrade, the new shrine's Meditate prompt stayed disabled.
- Models: `100253266306005` (A) and `120457052696991` (B). Both include the pads.

v1 (rejected): every tier was the same dais/halo/lotus in a new colour, it reused the plot sink/rise animation and the plot sounds, the pose was a lotus, and the HUD was only close to the reference. v2 answers each point.

## Where
- Roblox place: **Meditation**, placeId 102518360495584 (universe 10787970985). It is cloud-saved. The Biome Map stays read-only.
- Local sources: `~/Documents/Meditation/` (v1 files are kept as `*_v1.py` / `*.bak`).
  - `blender/meditation_anim.py` builds the seiza loop (aim-target pose, breathing on Waist/Neck, root rise 0.1). Then `python3 json_to_anim.py MeditateLoop.json` writes `MeditateLoop.rbxmx`.
  - `blender/meditation_shrines.py` holds the 20 hand-made designs on a stud-based `V` painter over the vault `voxel_kit`. It writes `MeditationShrinesA.glb` (T1-10 + orbiters Orb/Bubble/Islet) and `MeditationShrinesB.glb` (T11-20). The packs are split because an Open Cloud upload is capped at 20 MB. It also writes `studio/ShrineLayout.luau` and `renders/shrine_T##.png`.
  - `ui/make_ui_images.py` makes the egg badge, stripes, studs and toast icons.
  - `studio/MeditationAura.luau` (v5) is a LocalScript in StarterPlayerScripts. It draws every tagged character's aura.
  - Studio: `MeditationConfig` and the generated `ShrineLayout` go in ReplicatedStorage. `ShrineBuilder` goes in ServerStorage, `MeditationServer` in ServerScriptService and `MeditationClient` in StarterPlayerScripts.
- Assets:
  - Animation `72393368584000` (seiza v3)
  - Models `100253266306005` (A) and `120457052696991` (B)
  - Images:
    - egg `71942458977047`
    - stripes `76554587359371`
    - studs `120547853692549`
    - check `87402929304836`
    - warn `85738963378716`

## Design
- **Shrines:** each tier has its own landmark and props, and grows from R 6.5 to R 14. Each is made of these pieces:
  - Base (collides)
  - Seat (bobs)
  - Back / Back2 (landmark)
  - Deco
  - Glow (neon, pulses)
  - Spin / Spin2 (turns on Y or Z)
  - Orbiters (they circle the seat)
- **Themes:**
  1. Meadow sunflower arch
  2. Dark Forest toadstool + twisted tree
  3. Savanna acacia + djembe
  4. Tundra ice spires + snowflake
  5. Reef clamshell + pearls + bubbles
  6. Volcano + lava moat
  7. Desert obelisks + sun disc
  8. Jungle temple gate with a stone face
  9. Swamp mangrove + lily pad
  10. Mountain cairn + prayer flags
  11. Crystal cluster
  12. Haunted mausoleum
  13. Ruins colonnade
  14. Abyss anglerfish
  15. Thunder tesla towers + storm cloud
  16. Shadow void portal
  17. Dragon skull + wings
  18. Celestial pearly gates + halos
  19. Sky castle + orbiting islets
  20. Mythic arch + rune rings
- **Anchors** are the same on every tier: Root, Seat at SEAT_Y 4.8, PromptAnchor, SignAnchor.
- **Layout:** 2 rows of 10, 44 studs apart (x from -198), at z -40 and z -110. The showcase is at (0, 0, 45).
- **Upgrade "ascension"** (server tweens, 4 s; nothing like the plot sink/rise):
  - 0.0 s: Gong. A mandala decal opens on the ground, and the old pieces lift and fade into spirit motes.
  - 0.35 s: Rise.
  - 0.9 s: A neon pillar descends.
  - 1.3 s: The new base rises through a ring ripple.
  - 1.55 s: Chimes. The landmark and deco float down with a sway.
  - 2.5 s: The seat drops with a spin.
  - 3.0 s: Bowl.
  - 3.1 s: Finale gong. Glow, spin and orbiters grow in; a double shockwave and bursts.
- **Sounds** (none shared with the plots):
  - Upgrade: Gong `1840209851`, Rise `9125807267`, Chimes `9119448154`, Bowl `100048167297200`, Finale `1845250569`.
  - UI:
    - Start: temple bell `9125597663`
    - Rep: bubble pop `9112872239`
    - Tap: chimes `9119447936`
    - Boost `9125635650`
    - BoostMax `9120120782`
    - Level `112485797063762`
  - The reference videos have no audio track, so these are meditation-themed picks.
- **HUD spec** (reference 2, 1x points of the 1408x881 capture; a UIScale fits it to the viewport):
  - Bottom group 578x211, with its bottom edge 46 from the screen bottom.
    - Name at (78, -3), 22 tall.
    - Bar at (68, 22), 505x50, navy #1D2B41 with outline #17273A. Fill gradient #90D9FF→#69B1FF with stripes.
    - Egg badge 74x84 at (0, 5): gold #E6B233/#DCA02F/#DB842B, ink #18263C.
    - STOP 205x77: #C52934→#831D2E, text #DBEDFF, stroke #1E253A.
  - JUMP TO STOP: 36 tall, centred at y 63.
  - x2 bubble 168: #9036FF→#5B20E0, "x2" stroke #2F2968.
  - Popups "+X XP": #FFCF37, BillboardGui 7.5x1.7 studs, a 0.12 s Back pop, rising for 0.75 s. When boosted: white, with extra popups over the shrine.
  - LEVEL UP!: gold gradient, stroke #1C1E24, tilt -2.5°. Subtitle cyan #6ED8FF with stroke #032339. Gold light column, confetti.
  - Toasts: green #94ED59→#5EC323 (outline #0F2903) and red #F3595A→#BC1F1F (outline #250605), studded, with an icon.
  - Boost FX: a purple Highlight on the shrine (gold at MAX), a white ring shockwave, "x2!" text #F3D3FF over the shrine, sparkles.
  - The shrine's own price sign is hidden locally while meditating on it.
- **Numbers** (MeditationConfig):
  - gain per rep = 5·2^(tier-1)
  - XP needed for a level = 30·1.12^(L-1)
  - upgrade price = 5000·2.5^(tier-1)
  - Each level gives Slash Power +5.
  - x2 → x4 → x8 MAX, for 10 s.
  - `FREE_SHOWCASE = true` while testing.
- **Not included yet:** DataStore persistence and the real Cash currency. Those belong in the main game.

## Auras (v5, place version 22)
A themed aura shows around the body while someone meditates. It was modelled on 5 TikTok references, which share the same parts: a turning ground sigil, rising light shafts, rings, one hero element behind or above the body, and floating specks.
- **Script:** `StarterPlayerScripts.MeditationAura` (LocalScript, `~/Documents/Meditation/studio/MeditationAura.luau`).
  - The server sets `AuraTier` on the character in `start()` and clears it in `stop()`.
  - Every client draws the aura for every character tagged that way, so other players see it too.
  - Parts are local only and sit under `workspace.CurrentCamera`, so they have no collision and no replication cost.
- **Layers in each aura:**
  - dark underlay;
  - accent glow;
  - sigil (spins 9°/s);
  - counter-turning ring;
  - rim light shafts;
  - sparkle shell;
  - themed hero plates and particles;
  - orbiters;
  - PointLight;
  - entry shockwave;
  - 0.8 s fade out.
- **Hero element per tier:**

  | Tier | Biome | Hero element |
  |---|---|---|
  | 1 | Meadow | Flower and butterflies |
  | 2 | Forest | Leaf wheel, falling leaves |
  | 3 | Savanna | Sun |
  | 4 | Tundra | Snowflake, snow |
  | 5 | Ocean | Whirlpool, bubbles |
  | 6 | Volcano | Fire ring, embers |
  | 7 | Desert | Double sun, sand |
  | 8 | Jungle | Vine wheel, orbiting leaves |
  | 9 | Swamp | Rune, wisps |
  | 10 | Mountain | Wind vortex |
  | 11 | Crystal | Crystal |
  | 12 | Haunted | Moon, ghosts |
  | 13 | Ruins | Rune circle, petals |
  | 14 | Abyss | Abyss vortex |
  | 15 | Thunder | Bolt ring, lightning |
  | 16 | Shadow | Glowing purple vortex core, dark smoke |
  | 17 | Dragon | Blazing fire sun, fire corona |
  | 18 | Celestial | Gold wings, halo, light pillar, feathers |
  | 19 | Sky Kingdom | Constellation wheel over a galaxy |
  | 20 | Mythic | Clock over a galaxy, gears, pillar |

- **Body stays clear:**
  - upright plates are placed behind the body, just inside the shrine clearance box (z ≈ −1.3);
  - particle emitters use a negative ZOffset;
  - any plate or orbiter that crosses the camera-to-torso line fades to 90 % transparent.
- **Facing:** HRP.LookVector is −Z. The aura frame uses `* CFrame.Angles(0, π, 0)` so that negative z means behind the body.

### Aura testing recipe
- Stop Play before patching.
- Patch the script Source in Edit with execute_luau: unique find/replace, then check the byte length against the disk file.
- In Play, define a server `_G.seatT(i)` through a Server execute_luau call. It pivots the character onto shrine i's seat, sets `AuraTier` and fires FX "Start".
- On the client, set a Scriptable camera at `(x, 11, z+17)` looking at `(x, 7.5, z)`. Set CameraType again on each call, because execute_luau resets it.
- Shrine roots:
  - T1-10: x = -198 … 198 in steps of 44, z = -40.
  - T11-20: the same x values, z = -110.
- Texture sources are the vault Texture Library catalogs (`10_VFX/VFX Textures/Texture Library`). Their alpha column says whether a texture can go on a plate.
- Status: checked on screen after the final fixes are T1-3, T6, T9, T12, T14-T20, the real Meditate prompt, and stop with fade-out.
  - Not yet re-captured after their colour fixes: T4, T5, T7, T8, T10, T11, T13.
  - Not yet checked: side and back views.

## Aura Proposal B (2026-12-17, place version 31)
A second upgradable showcase, **next to** the original one, to compare a new aura style. Nothing was deleted or changed in the v5 aura: the original showcase still uses it.
- **References:** two TikTok clips (vt.tiktok.com/ZSGuJQpSH, vt.tiktok.com/ZSGuJp9xc). Both are AETRON VFX ads that compare flat "toolbox" auras with dense flipbook auras: green and orange fire, a pastel spirit cloud with stars, a white DBZ wind aura, an ice-crystal aura, a dark purple smoke aura, a lime electric burst with ground rings, a cyan ghost blob, a crimson liquid and a cosmic purple goo. The clips have no audio that matters (music only).
- **Where:** `workspace.MeditationShowcaseV2` at (48, 0, 45). It has attributes `RootCF` and `AuraStyle = "V2"` and a floating "AURA PROPOSAL B" label at (-15, 1, 10) from its root. It has the same shrines, pad, prompts and upgrade animation and sounds, and it upgrades on its own.
- **Code:**
  - `ShrineBuilder`: `M.buildProposal()`. `M.upgrade` reads the area's `RootCF` and keeps a busy flag per area.
  - `MeditationServer`: handles a set of showcases, with one Audio part each. On a V2 showcase it sets `AuraTierV2` instead of `AuraTier`, and clears both on stop.
  - New LocalScript `StarterPlayerScripts.MeditationAuraV2` (`studio/MeditationAuraV2.luau`).
  - Backups of the v5 builder and server: `studio/*_v5.bak`.
- **Technique** (the same build as the vault's "SSJR aura"):
  - Every layer is a 2x2 or 4x4 OneShot flipbook with near-zero speed, `LockedToPart`, and the transparency curve 1 > .48 > 0 > .48 > 1.
  - Emitters sit on 7 body parts: Head, Upper and Lower Torso, both UpperArms and both LowerLegs. The rest are big shapes at the HumanoidRootPart, themed bits on a sphere shell, one PointLight and an entry burst.
  - **Every layer has a negative ZOffset**, so the aura always draws behind the body, from the front and from behind. This keeps the body-visibility rule.
- **6 archetypes:** flame, ssj (DBZ spiky), cloud, electric, goo, smoke, plus sand for Savanna.
- **Tier → look:**

  | Tier | Zone | Look |
  |---|---|---|
  | 1 | Meadow | Golden cloud |
  | 2 | Forest | Green fire |
  | 3 | Savanna | Sand |
  | 4 | Tundra | Frost cloud |
  | 5 | Ocean | Water goo |
  | 6 | Volcano | Fire |
  | 7 | Desert | Golden saiyan |
  | 8 | Jungle | Lime burst |
  | 9 | Swamp | Toxic smoke |
  | 10 | Mountain | White wind |
  | 11 | Crystal | Pastel cloud |
  | 12 | Haunted | Ghost goo |
  | 13 | Ruins | Crimson goo |
  | 14 | Abyss | Teal smoke |
  | 15 | Thunder | Yellow burst |
  | 16 | Shadow | Purple smoke |
  | 17 | Dragon | Crimson fire |
  | 18 | Celestial | Holy gold saiyan |
  | 19 | Sky | Blue burst |
  | 20 | Mythic | Cosmic goo plus spiky aura |

- **Textures** (vault Texture Library):
  - Flames: 13528074773, 13528075510, 13528076463, 14050565084
  - Aura shapes: 17612127081, 72491576114490, 81332883799807, 126174900723501, 88906848236437
  - Rings and bursts: 103322792859007, 16877832428, 81684806845935
  - Puff 13180760354, blob 13276308344, swirl 12800351571, cloud 103895216347171, sand 12386017408
  - The v5 single images are reused for the bits.
- **Checked on screen** (front camera, daylight): T2, T4, T6, T7, T10, T12, T15, T16, T20.
  - Also checked in Play: the real flow (meditate → upgrade from the seat → tier 2 → meditate gives `AuraTierV2 = 2`) and that the original showcase still gets `AuraTier`.
  - Not yet captured: T1, T3, T5, T8, T9, T11, T13, T14, T17, T18, T19, and the side and back views.
- **Cost:** about 25 to 35 emitters per meditating player, which is heavier than v5. Check it on phone before adopting it.

### Lessons (Proposal B)
- `ContentProvider:PreloadAsync` reports **Failure** for most vault plugin textures in this place, but they do load: `ImageLabel.IsLoaded` is true after a few seconds. Check textures with IsLoaded, not with Preload.
- The references are shot on a black background. In daylight, additive layers burn to white. Keep body layers much dimmer than the big shapes (brightness ×0.4, at most LightEmission 0.6 on the coloured layer, the hot core at half rate) because 7 emitters overlap.
- Soft, blurry dark layers (smoke flipbook 126533699507957, swirl 12800351571) read as a black hole behind the player. Dark rim layers must use a crisp texture (puff 13180760354) and a mid-dark tint, never near-black.
- The filled aura sheets (126174900723501, cloud 103895216347171) turn into white fill behind the body. Use spikes or flame sheets on the body instead.
- A white aura needs a grey-blue main colour plus a dark spiky copy behind it, or it reads as a flat white blob.
- Lua long strings drop a leading newline (`[=[` + newline). Patch generators must double it, or check the byte length and hash after every patch.

## Lessons learned
- **Localhost HTTP is blocked once a place is published** ("not in the Assistant HTTP allowlist"). Paste sources into execute_luau inside `[=====[ ... ]=====]` long strings instead.
- **Open Cloud asset upload works** through `open_cloud_invoke` POST `/assets/v1/assets` (Model for .glb, Animation for .rbxmx), once the user approves the source folder. Poll `/assets/v1/operations/{id}`.
- **R15 rest joints are world-aligned** (AnimationConstraint rig). Author poses as aim targets (bone → child joint position) solved into rotations. Euler-angle guesses gave splayed legs.
- **Bake animation keys densely with Linear easing.** Cubic easing between sparse baked keys stutters.
- **Edit mode does not play animations.** Neither `Animator:StepAnimations` nor writing `AnimationConstraint.Transform` poses a dummy. Check poses in a Play test.
- **BillboardGuis don't render inside a ScreenGui or a Folder in PlayerGui.** Parent client-only billboards to the character's HumanoidRootPart.
- **Studio `screen_capture` leaves out `AlwaysOnTop` BillboardGuis.** Use AlwaysOnTop = false when you need to verify them, and push them toward the camera so the head doesn't cover them.
- **Client idle motion (bob, orbit, pulse) that writes CFrame every frame overrides server tweens.** Mark the outgoing model (`Leaving` attribute) and skip it on the client.
- **`execute_luau` can occasionally run a command twice.** Guard one-shot test triggers (check the state first), and check results in a separate call.
- **`ProximityPrompt:InputHoldBegin()` does nothing beyond MaxActivationDistance.** Move the test character close first.
- **Voxel colours are 0-255 in the vault `voxel_kit`.** A `(1, 1, 1)` "white" is 1/255, almost black, and Roblox multiplies the mesh vertex colour into the part Color, so neon pieces rendered black. `meditation_shrines.py` scales 0-1 tuples to 255 in its painter.
- **Keep each GLB under 20 MB** (the Open Cloud upload cap). Split the packs and merge their MeshParts into one ServerStorage folder.
- **`_G` set in a LocalScript is not visible to `execute_luau`** (a separate script context). Test through remotes or the real prompts instead.
- **Install many scripts without pasting them:** pack them into one `.rbxmx` (Folder of ModuleScript/Script/LocalScript with CDATA sources). Upload it as a Model with contentType `model/x-rbxm`, `insert_asset` it, copy `.Source` across, then delete it. Animation `.rbxmx` uploads also need contentType `model/x-rbxm`.
- **`require` in execute_luau caches modules per instance.** After changing a ModuleScript's Source, replace the instance with a Clone (or require a clone) to see the new code.
- **Seated-player clearance:** a prop can sit outside the body and still look "fused" from the camera. Keep a generous box (±2.6 studs, up to about 2 studs above the head) clear, and check it automatically in Blender.
- **SurfaceGui images have no additive blending.** A black-background texture (alpha mode RGB or L in the texture catalog) shows as a dark square on a plate. Use only LA or RGBA textures on plates. Black-background textures belong in ParticleEmitters with LightEmission 1.
- **Aura colours must contrast with the shrine.** Yellow on a gold shrine and white on a white shrine wash out. Give each theme a deeper `color` override and a dark soft underlay under the sigil.
- **`_G` in game scripts is not visible to execute_luau** (it runs in a separate VM). Test through visuals and attributes instead.

- **No solid black shapes behind the body.** An opaque black disc (the old "eclipse") reads as a hole. Use a glowing core instead: a bright soft glow over a turning vortex or sun texture.
