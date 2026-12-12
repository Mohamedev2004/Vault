---
aliases: []
tags: [roblox, vfx, particles, beams, trails, textures, reference, reverse-engineering, packs, recipes, measured]
type: reference
last_updated: 2026-11-12
status: complete
---
# reference vfx and settings

Reverse-engineered reference of every VFX in the user's Studio place `UNSORTED_OS_RESOURCES.rbxl`, read on 2026-11-12: 7,389 ParticleEmitters, 1,819 Beams and 127 Trails grouped into 685 effects, with the texture id and the full settings of every layer, the 2,318 textures they use, and the rules for rebuilding each kind of effect. Use it to pick textures and starting numbers when asked for a new effect. The earlier study of the place "VFX trying" is in [[VFX Index]]; emitter, beam and trail basics are in [[ParticleEmitter Analysis]], [[Beam Analysis]] and [[Trail Analysis]].

Source labels: every number here is **Measured** (read from the instances on 2026-11-12). Each effect in the detail notes has a photo right under its heading (677 of 685, see **Photos** below). A photo is one frozen frame of a staged copy: it shows the look, not the motion or the timing, so still stage an effect and watch it before copying it into a game. Layer descriptions in the recipes come from the settings and layer names. These packs are other creators' work: study and adapt, check each pack's licence before shipping.

---

## What is in this reference

| File (folder `reference vfx and settings/`) | Content |
|---|---|
| this note | Method, statistics, techniques, typical settings per layer type, 13 dissected recipes, checklist |
| [[RVS Effect index]] | All 685 effects: which detail note holds each one, layer counts, layer roles, main colours |
| [[RVS Texture index]] | All 2,318 texture ids, most used first: flipbook grid, orientation, LightEmission, layer names, where to see it |
| [[RVS Workspace effects 1]], [[RVS Workspace effects 2]], [[RVS Workspace effects 3]] | Effects sitting loose in `Workspace` (blank name to `Model#2`, `Model#3` to `SSJR aura`, `Star` to `WindUltDash`) |
| [[RVS VFXAssets 1]], [[RVS VFXAssets 2]], [[RVS VFXAssets 3]] | `Workspace.VFXAssets` (`ATTHOLDER` to `Particles/FireBall`, `Particles/FirePillarByRealis` to `Particles/Pierce`, `Particles/purple-slash` to `Vasto ichigo`) |
| [[RVS FullMoveAssets 1]], [[RVS FullMoveAssets 2]] | `Workspace.FullMoveAssets`: complete moves (LightningBlast, Yinlin, Changli, Forwarddash, Szl/MythicSlash) |
| [[RVS ReplicatedStorage packs]] | `ReplicatedStorage`: `Effects`, `RANDOM AHH ASSETS`, `saythrt's Mega Pack`, `vfx archive` |
| [[RVS Texture showcase]] | `Workspace.Textures`: sample emitters that show one texture each |
| `effects.jsonl` | Raw data, one JSON record per instance (12,278 lines): every property exactly as read. Grep it by texture id or path |
| `photos/` | 677 photos `rvs_photo_NNNN.jpg` (NNNN = position of the effect in [[RVS Effect index]]), embedded under each effect heading in the detail notes |

### How to answer a request with it

1. Name the layers the effect needs (core flash, ring, smoke, sparks, cracks, slash card...). Take starting numbers from **Typical settings per layer type** below.
2. Pick textures: grep [[RVS Texture index]] for the role (`| slash |`, `| smoke |`, `| crack |`) or for a layer name (`Crescent`, `Shockwave`). The most used ones are listed per type below.
3. Find a full example: grep [[RVS Effect index]] for the theme (`slash`, `Explosion`, `Portal`, `aura`), open the detail note it points to and search the `### <effect path>` heading.
4. For an exact value not printed in the notes (full colour sequence, flipbook framerate, parent size), grep `effects.jsonl` for the instance path.
5. Build it with the user's flow (preview first, then Studio after approval; timing in `EmitCount` / `EmitDelay` / `EmitDuration`), look at it, tune.

---

## How it was studied (reusable method)

1. **Originals untouched.** The settings were read without creating or changing anything. The photos (later the same day) used temporary non-archivable clones that were destroyed afterwards; the place was not saved.
2. **Dump to disk instead of printing.** One `execute_luau` (Edit datamodel) walks `Workspace`, `ReplicatedStorage`, `ServerStorage`, `StarterPack` and friends, serialises every `ParticleEmitter`, `Beam`, `Trail`, light, `Highlight`, `Decal`, `MeshPart`, `SpecialMesh` and `Sound` with attributes, and posts JSON chunks with `HttpService:RequestAsync` to a receiver on `http://127.0.0.1:8765` (a 20-line Python `http.server`). 21,346 records came out in 43 chunks. Yield (`task.wait()`) between chunks.
3. **Make the JSON safe**: NaN and infinity become the strings `"nan"`, `"inf"`, `"-inf"`; same-named siblings get `Name#2`, `Name#3` so paths stay unique.
4. **Segment into effects offline**: an effect is the smallest folder or model that holds up to about 45 FX objects, or the part that holds the attachments. Identical effects are collapsed ("Same layers as ...").
5. **Classify layers by name** (`smoke`, `spark`, `slash`, `shockwave`, `wind`, `crack`...) and textures by the names of the layers that use them.
6. **Photos**: stage a clone, fire it, freeze it, grab the Studio window. The full method is in **Photos** below. If a capture shows no scene, say so and do not invent the look.

### Photos (Measured 2026-11-12)

Every effect was photographed in Studio (Edit mode) and the photo sits under its `### <effect path>` heading. 677 of 685 have one.

How each photo was taken:

- **Staged clone.** The effect is cloned (never the original), parented to a temporary folder far from the map in front of a dark backdrop, joints, constraints and scripts stripped, parts anchored. The clone is destroyed after the shot.
- **Fire, then freeze.** One-shot layers get `:Emit(EmitCount)`, looping layers run at their `Rate`; then `TimeScale = 0` freezes everything at about 40% of the longest burst lifetime (60% for looping effects). Low-rate looping layers (`Rate * TimeScale * time < 4`) get one extra `:Emit(1)` so they are not caught empty.
- **Clean render.** `DepthOfField` disabled and `Atmosphere.Density` 0 during the run (restored after), camera at about 30 degrees above, distance from the measured bounds, then up to two re-centre passes on the detected content; zoom out when content touches the frame edge, zoom in when the frame is empty.
- **Only the effect shows.** Default-grey unstyled parts (emitter hosts) and slabs 1,000 studs wide or more are hidden; styled meshes that are part of the effect stay.
- **Special cases.** Trail-only effects are photographed while the clone orbits (a trail draws only while it moves). Beams whose attachments live outside the effect get stand-in attachments at the same world positions. Emitters parented to a folder or script (they render nothing there) are hosted on an invisible part. `Terrain` is reduced to its children that carry effects.
- **Capture.** `screen_capture` is too slow for 685 shots: a local Python server grabs the Studio window with `PrintWindow` on a request from the runner (`HttpService` to `127.0.0.1`), crops the viewport and reports whether the frame is empty or cut.

- **Restore.** Read `CameraType`, `CFrame`, DoF and Atmosphere before the first capture and put them back at the end. The Edit camera was left `Scriptable` after the run even though the runner restores it (an earlier capture had already changed it before the value was saved): set it back inside `task.delay(1.5, ...)` and re-check in a fresh `execute_luau` call.

What a photo does **not** show: motion, `EmitDelay` beats (all layers fire together), beam collapse (`Duration` / `Width0` / `Width1`), script-driven movement, camera effects. Very large bursts fill or overflow the frame; very small or faint ones (single specs, thin rays) are hard to read at this size.

No photo (8 effects):

| Effect | Why |
|---|---|
| `Textures/Flipbooks/4x4BubblePop`, `4x4Shock`, `4x4Slash`, `Lines`, `Part#47` ([[RVS Texture showcase]]) | The texture no longer loads: `ContentProvider:PreloadAsync` returns `Failure` for `9295449811`, `16651298188`, `15657359362`, `16640652838`, `13980004222`. Do not use these ids |
| `VFXAssets/.../StarkWhirlwind/Model/e/beamshigh/(loose)` | Its three beams are disabled and have no attachments |
| `FullMoveAssets/Suiryu Bullet Move` | Its pieces sit about 1,900 studs apart: no single frame shows them |
| `Assets/Meshes/Effects` (ReplicatedStorage packs) | Meshes at transparency 0.9 spread over about 300 studs; the same pack is photographed under `Effects` |

### Shorthand used in the detail notes

`tex` = texture id (`rbxassetid://<id>`) · `(4x4 OneShot)` = flipbook layout and mode · `Facing` / `VelPerp` / `VelPar` / `FacingWorldUp` = `Orientation` (FacingCamera, VelocityPerpendicular, VelocityParallel, FacingCameraWorldUp) · `LE` = LightEmission, `Br` = Brightness, `LI` = LightInfluence · `a > b` = start > end · `t:v` lists = keypoints · `±e` = envelope · `EmitCount / delay / duration` = the `EmitCount` / `EmitDelay` / `EmitDuration` attributes · `Rate n (off)` = `Enabled` false · `Z` = ZOffset · `@Name` = the attachment or part holding the layer · `×N` = N identical layers. Defaults are left out (spread 0, drag 0, acceleration 0, rotation 0, Z 0, Br 1, LI 0, Box emitter, not locked, TimeScale 1).

---

## What the place contains (Measured 2026-11-12)

| Fact | Count |
|---|---|
| ParticleEmitter / Beam / Trail | 7,389 / 1,819 / 127 |
| Decal (texture libraries) / MeshPart / SpecialMesh / Sound | 7,850 / 2,139 / 699 / 873 |
| PointLight / SpotLight / Highlight | 72 / 5 / 11 |
| Distinct textures: emitters / beams / trails | 2,090 / 202 / 31 |
| Orientation: Facing / VelPerp / VelPar / FacingWorldUp | 3,247 / 2,243 / 1,780 / 119 |
| Flipbook: none / 4x4 / 8x8 / 2x2 | 4,092 / 2,755 / 381 / 161 |
| Flipbook mode: OneShot / Loop / PingPong / Random | 2,908 / 287 / 83 / 19 |
| Emitter parent: Attachment / Part / MeshPart | 5,328 / 1,879 / 173 |
| `LockedToPart` true | 3,459 |
| `LightInfluence` 0 | 6,654 |
| LightEmission: exactly 0 / exactly 1 / 0 to 0.5 / negative / above 1 | 2,886 / 2,873 / 644 / 716 / 84 |
| Brightness: up to 1 / 2 to 5 / 5 to 10 / 10 to 25 / 25 to 100 / above 100 | 2,214 / 1,721 / 1,561 / 1,142 / 445 / 35 |
| ZOffset: 0 / 0 to 1 / negative | 2,911 / 2,105 / 1,021 |
| Drag: 0 / 2 to 5 / 5 to 10 | 3,569 / 1,368 / 1,061 |
| Lifetime max: up to 0.5 s / 0.5 to 1 s / 1 to 2 s | 2,658 / 2,770 / 1,546 |
| Flat cards (VelPerp with speed 0.1 or less) | 1,758 |
| Negative speed | 243 |
| `TimeScale` below 1 | 453 |
| Emitters with `EmitCount` / `EmitDelay` above 0 / `EmitDuration` | 5,631 / 1,185 / 1,206 |
| `EmitCount` value: 1 / 3 to 5 / 6 to 10 / 11 to 20 / 21 to 50 | 1,087 / 1,074 / 761 / 790 / 598 |
| Beams: Stretch / Static / Wrap texture mode | 1,544 / 249 / 26 |
| Beams: FaceCamera / curved / with `Duration`+`Width0`+`Width1` attributes | 600 / 992 / 488 |
| Beam TextureSpeed: 0 to 1 / 1 to 3 / 3 to 10 / negative | 622 / 508 / 449 / 95 |
| Trails with lifetime 0.5 s or less | 95 of 127 |

Texture reuse is high: the 50 most used textures cover 1,436 emitters, the top 200 cover 3,157. Only 679 of the used textures are also in the place's decal libraries (`ReplicatedStorage/saythrt's Mega Pack/Textures` 6,710 decals, `Workspace/Textures/Misc` 313, `Workspace/Textures/Textures i recommend!` 61).

---

## Techniques these effects are built from

1. **Flat ground cards.** `Orientation = VelocityPerpendicular`, `Speed = 0.001` (not 0: the card needs a velocity to orient), attachment pointing up. This is how every ground ring, shockwave, crack, ground shade and slash card is made (1,758 emitters). Size grows from 0 to its peak; lifetime 0.2 to 0.75 s for rings, 0.5 to 3 s for cracks.
2. **Streaks.** `Orientation = VelocityParallel` plus `Squash` 1 to 3 stretches a spark, debris chip or speed line along its travel. High speed (40 to 200), drag 3 to 10 so it brakes, size shrinking to 0.
3. **Flipbook OneShot for anything that evolves.** Smoke, fire, slashes, cracks, lightning: 4x4 (sometimes 8x8) sheets in `OneShot` mode play once across the particle lifetime, so lifetime sets the playback speed. `Loop` with `FlipbookStartRandom` is used only for looping auras and fire.
4. **Brightness instead of LightEmission.** Half the layers keep `LightEmission 0` and push `Brightness` to 5, 10, 15, even 100 with `LightInfluence 0`. The colour stays saturated and readable on bright backgrounds; additive `LE 1` is kept for flashes, glows and rings.
5. **Dark copy under bright copy.** The same layer is duplicated: one black or very dark (`LE 0`, lower Z, sometimes transparency 0.9), one coloured and bright on top (higher Z, small Z step like 1 and 1.01). It gives outlines and contrast (`SlashBG` + `SlashMain`, grey + red specs, dark + bright sparks).
6. **ZOffset layering.** Smoke behind (`Z -1` to `-5`), body at 0 to 1, flashes and glows in front (`Z 2` to `15`). Two cards on the same plane get 0.01 to 0.1 of difference to avoid flicker.
7. **Charge-in.** Either negative `Speed` (243 emitters, for example `-131..-150` with VelPar) or a `Sphere` / `Disc` shape with `ShapeInOut = Inward`, often with `TimeScale 0.3` to 0.7, or size curves that shrink to 0. Particles are born on a shell and fly to the centre.
8. **Locked for anything attached.** `LockedToPart = true` on 3,459 emitters: impacts, slashes, auras and orbs all move with their part.
9. **Beat structure with `EmitDelay`.** Layers are grouped on a few delays (0, 0.03, 0.2, 0.3, 1.7...): anticipation, hit, aftermath. `EmitDuration` (for example 0.3) keeps a layer emitting for that long instead of one burst.
10. **Collapsing beams.** A beam is authored at its visible width and carries the attributes `Duration`, `Width0`, `Width1` (the END widths, usually 0) and `EmitDelay`: the runtime tweens the width from the property to the attribute. Without the runtime the beam sits frozen at full size.
11. **Scrolling curved beams** build funnels and limb auras: several beams in a ring, `CurveSize0/1` non zero, `TextureMode = Stretch`, `TextureSpeed` 1 to 5, two or three textures at different speeds and transparencies.
12. **Static shaped beams** build claws and blades: `TextureSpeed 0`, `FaceCamera`, width tapering, transparency fading at both ends, 4 or 5 beams stacked per claw (black outline, colour, light core).
13. **Spin.** Rings, wind and crescents get `RotSpeed` (180 to 400 for discs, 800 to 2,000 for crescents) and a random start `Rotation`.
14. **LightEmission outside 0 to 1.** 716 emitters use a negative value (`-0.3`, `-1`, `-5`, `-10`) and 84 a value above 1 (2 to 5). The docs describe the property between 0 and 1; the engine accepts these values and the packs rely on them for dark or over-bright layers. Not confirmed by eye here: test the look before copying.

---

## Typical settings per layer type

Medians over all emitters of that type (in brackets the middle half of the values). `n` = EmitCount.

| Layer | Orientation | Texture form | Lifetime | Peak size | Speed | Other | Light | n |
|---|---|---|---|---|---|---|---|---|
| **Spark** (775) | Facing, or VelPar + squash | single image | 1 (0.6 to 1.5) | 1 (0.5 to 3.8), shrinks | 45 (5 to 100) | drag 5, opaque | LE 0 or 1, Br 5 to 15 | 10 |
| **Smoke** (639) | Facing, random rotation | 4x4 or 8x8 OneShot | 1.2 (0.8 to 1.8) | 6.7 (3 to 14), grows | 30 | drag 4, fade in and out | LE 0, Br 1 | 12 |
| **Shockwave** (603) | VelPerp flat card | single or 4x4 | 0.65 (0.35 to 1.2) | 15 (6 to 30), grows from 0 | 0.001 | fade in and out | LE 1 (or 0) | 3 |
| **Wind ring** (555) | VelPerp | single or 4x4 | 0.75 | 18 (10 to 30), grows | about 0 | rotSpeed not 0, fade in and out | LE 1 | 3 |
| **Slash** (483) | VelPerp (VelPar for thrusts) | 4x4 OneShot or single | 0.4 (0.3 to 0.55) | 15 (8 to 24) | 0.001 to 0.1 | rotSpeed, Z 0.4 to 1 | LE 0 + Br 15, or negative LE | 3 |
| **Fire** (471) | Facing or VelPar | 4x4 OneShot | 0.8 | 4 (2 to 10), grows | 25 (6 to 87) | drag 4, locked, squash | LE 0, Br 5 to 10 | 10 |
| **Flash** (385) | Facing or VelPerp | single | 0.35 (0.2 to 0.75) | 15 (6 to 34) | about 0 | Z 2 and more | LE 1 | 3 |
| **Glow** (359) | Facing | single or 4x4 | 1 | 5 (1.6 to 17) | about 0 | locked, fade in and out | LE 1 | 1 |
| **Debris** (349) | VelPar + squash | single | 0.7 | 2.9 | 96 (35 to 213) | drag 5, gravity on a third | LE 0 | 15 |
| **Star / glint** (326) | Facing | single | 1 | 1.25 | about 0 | locked | Br 10 | 1 |
| **Lightning** (250) | Facing or VelPar | 4x4 OneShot | 0.4 (0.25 to 0.65) | 4.8 | 0.1 | spread 360,360, squash | Br 15 to 100 | 3 |
| **Speed lines** (230) | VelPar + squash | single | 0.5 | 6.4 | 50 (up to 180) | drag 3 | LE 0 or 1 | 5 |
| **Crack** (169) | VelPerp flat card | 4x4 OneShot or single | 1 (0.4 to 1.5) | 15 (7.5 to 29) | 0.001 | random rotation | LE 0 (dark) | 1 |
| **Water** (128) | Facing | 4x4 OneShot | 0.9 | 2.1 | varies | | LE 0 or 1 | varies |

### Most used textures per layer type

All ids are used as `rbxassetid://<id>`. `4x4` / `8x8` = flipbook grid; no mark = single image. The number in brackets is how many emitters use it. Full list: [[RVS Texture index]].

| Layer | Textures |
|---|---|
| Spark | 16878181512 (59), 867619398 (37), 8084996370 (33), 8030760338 (30), 9997556038 (28), 13997926164 4x4 (22), 18227138407 4x4 (22) |
| Smoke | 15123700665 4x4 (21), 13712007292 4x4 (18), 11828552375 8x8 (17), 10180479311 (17), 11871320339 4x4, 14390491754 4x4, 12441202218 8x8 |
| Shockwave | 7474837624 (21), 14762708319 4x4 (20), 10529371971 (16), 10316078099 (15), 13992197350 4x4, 13992190852 4x4, 13992057187 8x8 |
| Wind ring | 15021706755 (31), 15008670938 (22), 18584658493 (17), 8746501634 (15), 1084996536 (14), 17006200673 4x4 (14), 16877883455 4x4 |
| Slash | 13805841956 4x4 (59), 17085222506 4x4 (24), 17325340717 4x4 (17), 12817881196 4x4 (15), 105736806428900 4x4, 13780268621 4x4, 81652418195608 |
| Fire | 17889753348 4x4 (30), 15413764911 4x4 (29), 11846119288 4x4 (26), 12942158384 (22), 16845227778 4x4, 16860424478 4x4, 16877839414 4x4 |
| Flash | 10598374841 (29), 8048608283 (14), 16431771159 4x4 (12), 14006783533, 9710916533 |
| Glow | 15983860523 4x4 (20), 12160798454 (18), 13712004045 (15), 6679618752 (15), 12683695494 8x8 (14), 14842257638 4x4 (13), 12159555294 (11) |
| Debris | 15431912045 (61), 8030734851 (38), 13802469635 (23), 10439119562 (15), 13711999895, 16171607099 |
| Star / glint | 12090248314 (71), 12131250818 (21), 17062452122 (17), 14590086212 (15), 15294279094 (12), 7216854591, 10556525755 |
| Lightning | 15134927040 4x4 (19), 243098098 (18), 13780092154 4x4 (16), 13771592635 4x4 (13), 15057992719 4x4 (13), 11861733639 4x4 (12), 13390196434 4x4 (12) |
| Speed lines | 8708881616 (16), 18116056206 (12), 14945509165 4x4 (11), 14851056482, 8599882518, 11226108137, 13701677824 |
| Crack | 14550142746 4x4 (17), 13781849388 4x4 (12), 15333819074 4x4 (11), 13782885260 4x4, 17061494025 4x4, 91734814797493, 13795304468 4x4 |
| Water | 14431663347 4x4 (12), 11794599322 4x4, 14261754295 8x8, 11362424823 4x4, 15814918201 4x4, 13973332586 4x4, 13069381792 |
| Distortion | 5234388158 (15), 136409048959000 2x2 (10), 16900439171 4x4, 16537172445 4x4 |
| Beam (most used) | 13622546112 (105 beams), 16010823598 (82), 112808149793034 (75), 12171850345 (68) |
| Unnamed layers | 11133563100 (66), 12907658987 (40), 243660364 4x4 (34), 13374973219 4x4 (30), 12893271073 4x4 (24), 11517935503 4x4 (20) |

---

## Recipes (13 effects dissected layer by layer)

Each one is in a detail note with every value. Here: the structure to reproduce.

### 1. Ground explosion: `Workspace/explosion` ([[RVS Workspace effects 1]])
23 emitters, all one-shot at delay 0, all locked, red on grey.
- **Smoke**: 3 flipbooks `115498973868996`, `89287393208800`, `111074155179460` (4x4, Facing), n 10, speed 40 to 60, spread 0,360 (a flat ring outward), drag 10, size 0 > 3, grey `#d6d6d6`, Br 0.5.
- **Ground cards** (VelPerp, speed 0.001): groundslash `72840733104917` 8x8 Br 30 life 0.1 to 0.3 n 10 size 0 > 5 Z 0.2; shade `1075864321` size 4 > 15; sphere `14480839965` 4x4; cracks `13782458713` 4x4 (Z 0.8), `14163275307` (size 15, life 1.5, `#5e5e5e`), `11705672210`; ground smoke `16172858603` 4x4; ground flash `12363771712` LE 1 Br 50 life 0.4 n 2 size 10 Z 2.
- **Sparks** `18777652007` 8x8, VelPar, n 20 to 30, speed 20 to 100, spread 30,360, drag 5, size 5 > 1, squash 3. Three copies: LE 0.3 Br 30, LE 1 Br 5, and a dark one at transparency 0.9.
- **Core**: sphere `15314450862` 8x8; flash `15314495414` life 0.1 n 1 Br 50 plus a Br 1 copy; fire `15314376121` 4x4 n 10 speed 20 Br 20; wind `15314650876` 4x4 and specs `15011464541` 8x8 as VelPerp cards size 0 > 10.
- **Specs** `10747986900`, Facing, n 20, speed 40 to 80, drag 10, rotSpeed ±360, grey copy plus red Br 30 copy.

### 2. Sword slash: `VFXAssets/Particles/SwordSlashCombo/Slash1` ([[RVS VFXAssets 3]])
14 emitters, blue, all locked, all LE 0.
- **Slash card**: `SlashBG` `13805828128` 4x4 (dark `#1037a5`, Br 3, Z 1) under `SlashMain` `13805841956` 4x4 (`#435cff`, Br 10, Z 1.01). VelPerp, life 0.2, n 1, size 8, rotation 280, rotSpeed -100.
- **Crescents** `16822259518` n 15, life 0.15 to 0.3, size 0 > 9, rotation 0 to 400, rotSpeed 800, spread 20,20; second set `10176632695`; wave `1057939773`.
- **Background** `12403112662`, `8133065785` (transparency 1 > 0.7 > 1), `14550142746` 4x4 VelPar squash 2 Z 2.
- **Smoke** `12441202218` 8x8 Facing n 25 speed 0 to 100 drag 14, Box / InAndOut; plus `13973332586` 4x4 and `16822377172` 4x4.
- **Streaks** `16924383752` VelPar n 20 to 25 speed 0 to 80 drag about 20 size 0 > 1.7 to 2.7 > 0; specs `16857590333` n 15 speed 0 to 50 drag 5 rotSpeed ±300 Z -1.

### 3. Ground crack impact: `VFXAssets/groundcrack` ([[RVS VFXAssets 1]])
15 emitters, orange.
- **Cracks**: 4 flipbooks `13781849388`, `13782885260`, `15107926359`, `13452217224` (all 4x4), VelPerp, size 25, life 0.5 to 3, n 1 to 3, black and `#ffd8c5`.
- **Shockwaves** VelPerp size 0 > 30 to 44, life 0.25 to 0.75: `13712007548` (n 5), `9464170229`, `16074687112`.
- **Specs** `15887200134` 2x2, Facing, n 5 to 25, speed 50 to 150, spread 90,90, drag 8, size 2 > 0, life 1 to 2.5, rotSpeed ±300, Z 2, orange copy plus black copy.
- **Smoke** `13712007292` 4x4 n 15 size 0 > 23, Disc, Z 3. **Flare** `13909361910` and **glow** `13712004045`, LE 1, size 44 to 48, life 0.1 to 0.3, Z 8 and 15.

### 4. Dash burst: `Workspace/Dash/Effects` ([[RVS Workspace effects 1]])
23 emitters, green, every layer at delay 0.3, some with `EmitDuration 0.3`.
- **Sticks** `10439119562` VelPar n 80 to 100 speed up to 570 drag 8 with squash.
- **Rings** `16477162837` 4x4 VelPerp Br 50 n 2 duration 0.3, Disc; second one size 6 > 54; wind `75465085136894`; gust `16026345008`, `14006234837` 4x4; air `17533636711`.
- **Spots** `8511527728` n 75. **Debris** `5688488020`, `243664729` VelPar n 30, acceleration 0,-18,0.
- **Fwoosh** `17166199796`, `91401201051010`, `15719007646`, `11862186106`, `88093431422427`: VelPar, **speed -131 to -150** (pulled backward), life 0.3 to 0.55, n 7, Br 25, Disc.

### 5. Lightning charge: `FullMoveAssets/LightningBlast/IntCharge` ([[RVS FullMoveAssets 1]])
14 emitters on a 12 stud part, pale blue `#b5d5ff` / yellow `#fff3b7` / orange `#ffa245`.
- **Implosion**: `8030734851` and `13390196434`, VelPar, n 99, speed 100, life 0.05 to 0.1, Sphere / Surface / **Inward**, TimeScale 0.3.
- **Bolts**: `11861733639` 4x4 Facing n 7 life 0.15 to 0.25 spread 360 rotation ±360 Z 1.7 squash 1 to 2 (one copy LE 5 Br 500, the others LE 0.3 Br 7); moving `13390196434` 4x4; `13771592635` 4x4 VelPar; sparks `13997926164` 4x4.

### 6. Looping fire orb: `VFXAssets/Particles/FireBall` ([[RVS VFXAssets 1]])
26 emitters, all enabled, locked, Facing, speed about 0.003.
- **Stacked cores** at size 8 to 13.6, life 0.5 to 1, rates 2 to 20, transparency 1 > 0 > 1, Z 1 to 4: `15930472432` 4x4, `15930386147`, `16083872452` 4x4 (LE 1 Br 100), `15930409331` 8x8, `16083817816` 8x8, `16083855593` 4x4, `15930481564` 8x8, `15930534868` 8x8, `14039691837` 4x4.
- **Fire** `11627083142` 8x8 rate 50 speed 11.7; ring `15930825801` 4x4; light `8985593494`.
- **Specs** `10953167939` rate 300 Z -5 Disc rotSpeed ±600; embers `15841621175` 8x8 speed 30 to 45 acceleration 0,-7.5,0; smoke `12441202218` 8x8 Sphere / InAndOut Z -2 and `10439914655`.
- **Air rings** VelPerp size 8 > 15.5: `8618373035`, `10859315454` (LE 4.01, negative speed), `10893072914`, `11037291253`.

### 7. Beam claws: `Workspace/Beam Claw` ([[RVS Workspace effects 1]])
20 beams = 4 claws of 5 layers. FaceCamera, Stretch, TextureSpeed 0, Br 10, length 6.3 to 7.5, transparency fading at both ends. The claws differ only by `CurveSize1` (0, -4, -6, -8).
- Layers per claw: black `118613370531472` width 1.5 > 0.3; blue `83108983635987` 1 > 1.5; light blue `89185242534188` LE 1 1 > 0.8; blue `135790432285434` texture length 0.25 LE 1 1 > 0.6; black `125449362531870` texture length 1.125 1 > 0.5.

### 8. Limb aura: `Workspace/1:WORKSHOP/curse energy/R6/Left Arm` ([[RVS Workspace effects 1]])
23 beams and 9 emitters, pink `#f164c0`.
- **Beams** along the limb: length 4, Stretch with texture length 0.75 to 2, TextureSpeed 1.2 to 1.5, width about 1 to 1.6 > 1.6 to 4.8; textures `10472974536`, `11911000027`, `10652181274`, `14919848175`, `13105633098`, `13712010449`.
- **Emitters** (enabled): `16263103935` and `14842257638` 4x4 (VelPar rate 2 to 10, Facing rate 6); `13686383219` 4x4 FacingWorldUp LE -0.5 acceleration 0,10,0; `13455668887` 4x4; smoke `11799607237` 8x8; specs `14795103410` 4x4 rate 100 Disc.

### 9. Wind barrage with trails: `Workspace/WindBarrage` ([[RVS Workspace effects 3]])
8 emitters, 16 beams, 8 trails.
- **Beams** length 1.6: `80760357671862` (width 0.5 > 0) and `138597835705107` (TextureSpeed 10, Br 15, width 0.3 > 0), 8 of each.
- **Emitters**: crescent `101944037578157` and outline `84653086896932` VelPerp rotSpeed 1,400 to 2,000; slash `135795976174545` 4x4; wind `17006200673` 4x4 rotSpeed 1,000; ring `114656597667803`; shockwave `14674845469`; stars `120017021171270` and dots `115383622210422`, Cylinder / InAndOut, rate 100.
- **Trails**: lifetime 0.3, width about 0.19, WidthScale 0.325 > 0.

### 10. Meteor impact: `VFXAssets/Particles/Meteor` ([[RVS VFXAssets 2]])
15 emitters and 15 beams, purple, delays 0.03 / 0.2 / 1.7 / 10.
- **Impact rings** VelPerp speed 34 to 50 size 0 > 19 to 61: `10269309720`, `12216496300`, `13875556025`, `10269759573`. Crescent `10558425570` n 13 delay 0.03 rotSpeed -400 to -150. Shards `7545397747` VelPar speed 80 acceleration 0,150,0 (they fly up).
- **Wind beams** `13105589524`, `12171850345`, `13105633098`: width 4 > 25, length 52 to 55, curve 23.8 / -3.9, FaceCamera, TextureSpeed 1 to 2, with the collapse attributes.

### 11. Portal: `Workspace/Portal` ([[RVS Workspace effects 2]])
18 emitters, blue, looping, locked.
- **Spinning discs** VelPerp, rotSpeed 180 to 360, life 1.001, rate 2 to 10, size 7 to 18: `124649184587590` (Br 100, TimeScale 0.7), `137616452433379`, `139907108933554`, `134871315187295`, `70835829488056`, `91740965518228`.
- **Sparks** `15887200134` 2x2 with **LE -10**, `16020762555` with **LE -5**; stars `18920754055` life 3.5; specs `84026052578030` rate 25 to 100 acceleration 0,55,0.
- **Upright flipbooks** (FacingWorldUp, Disc / Inward) `111088800612397`, `127087582325428`, `114161130081399` 4x4; electric `130194649909711` 4x4; smoke `133229746174698` 8x8 Z -3 TimeScale 0.55.

### 12. Charge-up: `VFXAssets/Particles/charging` ([[RVS VFXAssets 1]])
16 emitters, purple, LE 2 to 3 on most layers, size curves that shrink to 0.
- ring `18123363238`, spikes `18142640160`, shards `18142677144` n 30 size 7.5 > 0, inward `13621316962` LE -0.3, swirl `13612525166` 4x4 rotSpeed 720, swirl `15311971152` rotSpeed 400, aberration `18142820698`, specs `18140700861` speed 22 to 45 drag 6.5, glows `18123356919` life 0.1, glow ring `18142960195`, wisps `18143001801` 4x4 VelPar speed 37 to 55 drag 8.7.

### 13. Tornado: `Workspace/Tornado#2/TornadoPart` ([[RVS Workspace effects 3]])
48 beams and 9 emitters.
- Three scrolling textures: `130414031179645` (TextureSpeed 4, transparency 0.7), `92862385030924` (speed 5, 0.9), `138319609723740` (speed 5, 0.8). Stretch with texture length 1, LE 0, curved beams (7.5 / 5.6 and 4 / 3) placed in a ring. Tiers of width 29 / 40 / 25, then 11, then 4 make the funnel.
- Full breakdown (4 beam rings, all 25 emitters of the model, how the spin works, rebuild steps): [[Tornado breakdown]].

---

## Where to look for a given request

| Request | Good starting effects (search the name in [[RVS Effect index]]) |
|---|---|
| Sword slash, combo | `VFXAssets/Particles/SwordSlashCombo/*`, `SlashParticles` (121 emitters), `bigslash/*`, `FullMoveAssets/Szl/MythicSlash/*`, `VFXAssets/Vasto ichigo/*`, `VFXAssets/sword/*`, `SlashesExplosion`, `Clash` |
| Hit, parry, impact | `SwordHit`, `PARRY`, `ImpactFlash`, `VFXAssets/Particles/Dissect`, `VFXAssets/Particles/Pierce` |
| Explosion | `explosion`, `Explosion Practice`, `VFXAssets/Particles/Kaboom`, `Atomic Bomb`, `starsplosion`, `FullMoveAssets/Particles/Changli/explosion`, `Yinlin/explosion`, `IAMATOMIC` (20 emitters + 49 beams) |
| Ground slam, cracks | `VFXAssets/groundcrack`, `VFXAssets/AxeSlam/*`, `FullMoveAssets/Particles/Yinlin/Slam`, `FullMoveAssets/Szl/MythicSlash/GroundEffect` |
| Fire | `VFXAssets/Particles/FireBall`, `FirePillarByRealis` (27 emitters + 95 beams), `fireee`, `FullMoveAssets/Skill FireBall/*`, `Model#11/flamewave` |
| Lightning | `FullMoveAssets/LightningBlast/*` (IntCharge, Projectile, SideBeams, newfloor), `Lightning Thing` |
| Aura, charge | `1:WORKSHOP/curse energy`, `SSJR aura or something`, `AriseBlue`, `ArisePurple`, `Nebula`, `Sukuna`, `VFXAssets/Particles/charging` |
| Portal, zone | `Portal`, `Model#6/PortalFx` (three colour variants), `VFXAssets/FX/FxStorage/Frozen Zone`, `blackhole_texture` |
| Dash, wind | `Dash`, `WindBarrage`, `WindUltDash`, `FullMoveAssets/Forwarddash/*`, `Tornado*`, `Air Vent` |
| Beam work | `Beam Claw`, `Beam Claws`, `BEAM03`, `RhoAias` (32 beams), `VFXAssets/FX/FxStorage/Beam`, `Abyssal Red/Explosion` (48 beams), `StarkkVFX/StarkWhirlwind` |
| Weapons with idle FX | `VFXAssets/DarkGreatSword`, `VFXAssets/KorbloxScythe1`, `VFXAssets/Particles/GenshinSwords`, `AnimationTrident`, `Depth Trident` |
| Water | `VFXAssets/Particles/WaterVFXPack` |
| Biggest composite moves | `Os5` (267 emitters), `FullMoveAssets/Szl/MythicSlash/Ball` (179), `VFXAssets/Particles/HexCreationVFX/MainBox` (125) |

---

## Attributes and runtimes found in the place

- **Emitters**: `EmitCount` (burst size), `EmitDelay` (seconds before the burst), `EmitDuration` (above 0: keep emitting that long). Same convention as the user's VFX Forge flow, see [[Animation and Timing]]. An enabled emitter with a `Rate` is a looping layer.
- **Beams**: `Duration`, `Width0`, `Width1` (end widths), `EmitDelay`. On most beams the end widths are 0: the beam collapses over `Duration`.
- **MeshParts**: `EmitDelay`, `Duration`, `Transparency`, `Size`, `CFrame`, `Roation` (spelt like that), `TimeBeforeReset`. Also seen: `BaseEmitCount`, `BaseRate`, `SMOOTHSEQUENCE_Size`, `_vfxEditorGraph*` (editor data). No script in the place reads `TimeBeforeReset` or `BaseEmitCount`.
- **Emit runtimes in the place**: `ReplicatedStorage.Part_Icles` (large framework, has its own LICENSE), `saythrt's Mega Pack ... EmitScript.EmitVFXv2`, and per-move modules in `FullMoveAssets` (`Modules.Utility.ParticleEmitter`). In the user's own games the runtime stays `ReplicatedStorage.EmitModule` -> `shared.vfx`.
- **Helper scripts worth reading when the request needs them**: `Workspace.CraterEffects`, `DebrisModule`, `RockModule`, `GroundRocks` (ground debris), `TrailLibrary`, `InGameCameraEffects.CameraEffectsModule` (shake and camera FX).

---

## Common mistakes

- **Speed 0 on a VelocityPerpendicular card.** The card has no velocity to orient against. Use 0.001.
- **Copying a texture as a single image when the source uses it as a flipbook** (or the reverse). Check the `flipbook` column in [[RVS Texture index]] and set `FlipbookLayout` to match.
- **Raising LightEmission to make a layer brighter.** It washes the colour out on bright maps. Raise `Brightness` with `LightInfluence 0`, keep LE 1 for flashes and glows.
- **One bright layer with no dark layer under it.** The effect loses its shape against a light background. Add the dark copy at a lower ZOffset.
- **Showing a pack beam without its runtime.** It stays frozen at full width, because the collapse is in the attributes.
- **Trusting a negative or above-1 LightEmission blindly.** Outside the documented range: look at the result first.
- **Looking at ground cards from ground level.** Flat cards are invisible edge-on: view from about 30 degrees above.
- **Shipping pack content without checking the licence.** These are other creators' packs.
- **Leaving enabled looping emitters in a one-shot effect.** In the user's flow set `Enabled = false` and put the timing in `EmitCount` / `EmitDelay` / `EmitDuration`.

## Checklist

- [ ] Layers listed (flash, ring, smoke, sparks, cracks, slash card, beams) before choosing textures
- [ ] Texture ids taken from [[RVS Texture index]] with the right flipbook grid
- [ ] Ground rings, cracks and slashes are VelPerp with speed 0.001
- [ ] Sparks, debris and lines are VelPar with squash, drag 3 to 10, size shrinking to 0
- [ ] Brightness and LightInfluence 0 used for colour, LE 1 only for flashes and glows
- [ ] Dark copy under the bright copy, ZOffset ordered back to front
- [ ] Beats set with `EmitDelay`; one-shot layers disabled with `EmitCount`
- [ ] Beams carry `Duration` / `Width0` / `Width1` when they must collapse
- [ ] Effect looked at in Studio from above before it is called done
- [ ] Pack licence checked before shipping

Connected notes: [[VFX Index]], [[VFX Knowledge Index]], [[ParticleEmitter Analysis]], [[Beam Analysis]], [[Trail Analysis]], [[Animation and Timing]], [[Color Palettes]], [[Texture-to-VFX Index]], [[Texture to VFX Reference Map]], [[VFX Complete Knowledge and Workflow Guide]].
