---
aliases: []
tags: [roblox, vfx, particles, beams, reference, reverse-engineering, measured]
type: reference
last_updated: 2026-11-12
status: complete
---
# RVS Workspace effects 1

Layer-by-layer settings read from `UNSORTED_OS_RESOURCES.rbxl` (Measured 2026-11-12). Part of [[reference vfx and settings]]: read that note first for the method and the shorthand.

Shorthand: `tex` = texture id (`rbxassetid://<id>`); `(4x4 OneShot)` = flipbook; Facing / VelPerp / VelPar = Orientation; LE = LightEmission, Br = Brightness, LI = LightInfluence; `a > b` = start > end, `t:v` lists = keypoints, `±e` = envelope; `EmitCount / delay / duration` = the EmitCount / EmitDelay / EmitDuration attributes; `Rate n (off)` = Enabled false; `Z` = ZOffset; `@Name` = the attachment or part that holds the layer; `×N` = N identical layers. Defaults are left out (spread 0, drag 0, acc 0, rotation 0, Z 0, Br 1, LI 0, Box emitter, not locked, TimeScale 1).


##  

###  /auraPart
![[rvs_photo_0035.jpg|360]]
3 emitters · 0/3 one-shot (EmitCount) · ends about 1s

- **Spec43** @auraPart(Part 4.4,4.97,2.1) — tex `16879847192` · VelPar · LE 0 Br 5 · life 0.3..0.6 · Rate 60 · speed 2..6 · size 0.5±0.5 > 0 · transp 0:1, 0.178:0, 1:0 · color #4750ff > #6b3eff · rot 90 · Z 2 · squash -1
- **Spec43** @auraPart(Part 4.4,4.97,2.1) — tex `16879847192` · VelPar · LE 0 Br 5 · life 0.3..0.6 · Rate 60 · speed 2..6 · size 0.5±0.5 > 0 · transp 0:1, 0.178:0, 1:0 · color #4750ff > #6b3eff · rot 90 · Z 2.1 · squash 0.075 > 0.5±0.263
- **Smoke32** @auraPart(Part 4.4,4.97,2.1) — tex `16867490141` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.5..1 · Rate 60 · speed 0 · size 4 · transp 0:1, 0.197:0.799, 1:1 · color #4750ff > #6b3eff · rot 0..360 · Z -2

###  /Left Arm
![[rvs_photo_0036.jpg|360]]
3 emitters, 15 beams · 0/3 one-shot (EmitCount) · ends about 1s

- **Fire1** @Left Arm(Part 1,2,1) — tex `16841991986` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 4 · life 0.6..1 · Rate 100 · speed 0..3 · drag 2 · size 0.75±0.438 > 0 · transp 0:1, 0.199:0, 1:0 · color #4750ff > #6b3eff · rot 0..360 · Z -1
- **Smoke45** @Left Arm(Part 1,2,1) — tex `16867563190` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 10 · life 0.6..1 · Rate 100 · speed 0..1 · drag 2 · size 0.8 · transp 0:1, 0.5:0.9, 1:1 · color #4750ff > #6b3eff · rot 0..360 · Z 2
- **Fire1** @Left Arm(Part 1,2,1) — tex `16841991986` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 0 · life 0.6..1 · Rate 100 · speed 0..3 · drag 2 · size 1±0.438 > 0 · transp 0:1, 0.199:0, 1:0 · color #4750ff > #6b3eff · rot 0..360 · Z -1.1
- Beam **Beam11 (4)** ×4 — tex `16892453445` · Static len 3 speed 1.5 · width 1.3 > 1.65 · length 2 · seg 10 · LE 0 Br 5 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff
- Beam **Beam11 (4)** ×4 — tex `16892453445` · Static len 4 speed 1 · width 1.3 > 1.65 · length 2 · seg 10 · LE 0 Br 0 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff · Z -0.02
- Beam **Beam127 (4)** ×4 — tex `135482100082072` · Static len 4 speed 0.6 · width 1.3 > 1.65 · length 2 · seg 10 · LE 0 Br 0.1 · transp 0:1, 0.11:0, 0.596:0, 0.831:1, 1:1 · color #4750ff > #6b3eff · Z -0.05
- Beam **Beam11** — tex `16892453445` · Static len 3 speed 1.5 · width 1.3 > 1.65 · length 1.1 · seg 10 · LE 0 Br 5 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff
- Beam **Beam11** — tex `16892453445` · Static len 4 speed 1 · width 1.3 > 1.65 · length 1.1 · seg 10 · LE 0 Br 0 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff · Z -0.02
- Beam **Beam127** — tex `135482100082072` · Static len 4 speed 0.6 · width 1.3 > 1.65 · length 1.1 · seg 10 · LE 0 Br 0.1 · transp 0:1, 0.11:0, 0.596:0, 0.831:1, 1:1 · color #4750ff > #6b3eff · Z -0.05

###  /Left Leg
![[rvs_photo_0037.jpg|360]]
3 emitters, 15 beams · 0/3 one-shot (EmitCount) · ends about 1s

- **Fire1** @Left Leg(Part 1,2,1) — tex `16841991986` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 4 · life 0.6..1 · Rate 100 · speed 0..3 · drag 2 · size 0.75±0.438 > 0 · transp 0:1, 0.199:0, 1:0 · color #4750ff > #6b3eff · rot 0..360 · Z -1
- **Smoke45** @Left Leg(Part 1,2,1) — tex `16867563190` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 10 · life 0.6..1 · Rate 100 · speed 0..1 · drag 2 · size 0.8 · transp 0:1, 0.5:0.9, 1:1 · color #4750ff > #6b3eff · rot 0..360 · Z 2
- **Fire1** @Left Leg(Part 1,2,1) — tex `16841991986` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 0 · life 0.6..1 · Rate 100 · speed 0..3 · drag 2 · size 1±0.438 > 0 · transp 0:1, 0.199:0, 1:0 · color #4750ff > #6b3eff · rot 0..360 · Z -1.1
- Beam **Beam11 (4)** ×4 — tex `16892453445` · Static len 3 speed 1.5 · width 1.3 > 1.65 · length 2 · seg 10 · LE 0 Br 5 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff
- Beam **Beam11 (4)** ×4 — tex `16892453445` · Static len 4 speed 1 · width 1.3 > 1.65 · length 2 · seg 10 · LE 0 Br 0 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff · Z -0.02
- Beam **Beam127 (4)** ×4 — tex `135482100082072` · Static len 4 speed 0.6 · width 1.3 > 1.65 · length 2 · seg 10 · LE 0 Br 0.1 · transp 0:1, 0.11:0, 0.596:0, 0.831:1, 1:1 · color #4750ff > #6b3eff · Z -0.05
- Beam **Beam11** — tex `16892453445` · Static len 3 speed 1.5 · width 1.3 > 1.65 · length 1.1 · seg 10 · LE 0 Br 5 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff
- Beam **Beam11** — tex `16892453445` · Static len 4 speed 1 · width 1.3 > 1.65 · length 1.1 · seg 10 · LE 0 Br 0 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff · Z -0.02
- Beam **Beam127** — tex `135482100082072` · Static len 4 speed 0.6 · width 1.3 > 1.65 · length 1.1 · seg 10 · LE 0 Br 0.1 · transp 0:1, 0.11:0, 0.596:0, 0.831:1, 1:1 · color #4750ff > #6b3eff · Z -0.05

###  /Right Arm
![[rvs_photo_0038.jpg|360]]
3 emitters, 15 beams · 0/3 one-shot (EmitCount) · ends about 1s

- **Fire1** @Right Arm(Part 1,2,1) — tex `16841991986` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 4 · life 0.6..1 · Rate 100 · speed 0..3 · drag 2 · size 0.75±0.438 > 0 · transp 0:1, 0.199:0, 1:0 · color #4750ff > #6b3eff · rot 0..360 · Z -1
- **Fire1** @Right Arm(Part 1,2,1) — tex `16841991986` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 0 · life 0.6..1 · Rate 100 · speed 0..3 · drag 2 · size 1±0.438 > 0 · transp 0:1, 0.199:0, 1:0 · color #4750ff > #6b3eff · rot 0..360 · Z -1.1
- **Smoke45** @Right Arm(Part 1,2,1) — tex `16867563190` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 10 · life 0.6..1 · Rate 100 · speed 0..1 · drag 2 · size 0.8 · transp 0:1, 0.5:0.9, 1:1 · color #4750ff > #6b3eff · rot 0..360 · Z 2
- Beam **Beam11 (4)** ×4 — tex `16892453445` · Static len 3 speed 1.5 · width 1.3 > 1.65 · length 2 · seg 10 · LE 0 Br 5 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff
- Beam **Beam11 (4)** ×4 — tex `16892453445` · Static len 4 speed 1 · width 1.3 > 1.65 · length 2 · seg 10 · LE 0 Br 0 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff · Z -0.02
- Beam **Beam127 (4)** ×4 — tex `135482100082072` · Static len 4 speed 0.6 · width 1.3 > 1.65 · length 2 · seg 10 · LE 0 Br 0.1 · transp 0:1, 0.11:0, 0.596:0, 0.831:1, 1:1 · color #4750ff > #6b3eff · Z -0.05
- Beam **Beam11** — tex `16892453445` · Static len 3 speed 1.5 · width 1.3 > 1.65 · length 1.1 · seg 10 · LE 0 Br 5 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff
- Beam **Beam11** — tex `16892453445` · Static len 4 speed 1 · width 1.3 > 1.65 · length 1.1 · seg 10 · LE 0 Br 0 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff · Z -0.02
- Beam **Beam127** — tex `135482100082072` · Static len 4 speed 0.6 · width 1.3 > 1.65 · length 1.1 · seg 10 · LE 0 Br 0.1 · transp 0:1, 0.11:0, 0.596:0, 0.831:1, 1:1 · color #4750ff > #6b3eff · Z -0.05

###  /Right Leg
![[rvs_photo_0039.jpg|360]]
3 emitters, 15 beams · 0/3 one-shot (EmitCount) · ends about 1s

- **Fire1** @Right Leg(Part 1,2,1) — tex `16841991986` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 4 · life 0.6..1 · Rate 100 · speed 0..3 · drag 2 · size 0.75±0.438 > 0 · transp 0:1, 0.199:0, 1:0 · color #4750ff > #6b3eff · rot 0..360 · Z -1
- **Smoke45** @Right Leg(Part 1,2,1) — tex `16867563190` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 10 · life 0.6..1 · Rate 100 · speed 0..1 · drag 2 · size 0.8 · transp 0:1, 0.5:0.9, 1:1 · color #4750ff > #6b3eff · rot 0..360 · Z 2
- **Fire1** @Right Leg(Part 1,2,1) — tex `16841991986` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 0 · life 0.6..1 · Rate 100 · speed 0..3 · drag 2 · size 1±0.438 > 0 · transp 0:1, 0.199:0, 1:0 · color #4750ff > #6b3eff · rot 0..360 · Z -1.1
- Beam **Beam11 (4)** ×4 — tex `16892453445` · Static len 3 speed 1.5 · width 1.3 > 1.65 · length 2 · seg 10 · LE 0 Br 5 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff
- Beam **Beam11 (4)** ×4 — tex `16892453445` · Static len 4 speed 1 · width 1.3 > 1.65 · length 2 · seg 10 · LE 0 Br 0 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff · Z -0.02
- Beam **Beam127 (4)** ×4 — tex `135482100082072` · Static len 4 speed 0.6 · width 1.3 > 1.65 · length 2 · seg 10 · LE 0 Br 0.1 · transp 0:1, 0.11:0, 0.596:0, 0.831:1, 1:1 · color #4750ff > #6b3eff · Z -0.05
- Beam **Beam11** — tex `16892453445` · Static len 3 speed 1.5 · width 1.3 > 1.65 · length 1.1 · seg 10 · LE 0 Br 5 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff
- Beam **Beam11** — tex `16892453445` · Static len 4 speed 1 · width 1.3 > 1.65 · length 1.1 · seg 10 · LE 0 Br 0 · transp 0:1, 0.11:0, 0.596:0, 1:1 · color #4750ff > #6b3eff · Z -0.02
- Beam **Beam127** — tex `135482100082072` · Static len 4 speed 0.6 · width 1.3 > 1.65 · length 1.1 · seg 10 · LE 0 Br 0.1 · transp 0:1, 0.11:0, 0.596:0, 0.831:1, 1:1 · color #4750ff > #6b3eff · Z -0.05

###  /Torso
![[rvs_photo_0040.jpg|360]]
9 emitters, 3 beams, 1 lights · 0/9 one-shot (EmitCount) · ends about 1.5s

- **Fire1** @Torso(Part 2,2,1) — tex `16841991986` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 4 · life 0.6..1 · Rate 100 · speed 0..3 · drag 2 · size 0.75±0.438 > 0 · transp 0:1, 0.199:0, 1:0 · color #4750ff > #6b3eff · rot 0..360 · Z -1
- **Smoke45** @Torso(Part 2,2,1) — tex `16867563190` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 10 · life 0.6..1 · Rate 100 · speed 0..1 · drag 2 · size 0.8 · transp 0:1, 0.5:0.9, 1:1 · color #4750ff > #6b3eff · rot 0..360 · Z 2
- **Fire1** @Torso(Part 2,2,1) — tex `16841991986` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 0 · life 0.6..1 · Rate 100 · speed 0..3 · drag 2 · size 1±0.438 > 0 · transp 0:1, 0.199:0, 1:0 · color #4750ff > #6b3eff · rot 0..360 · Z -1.1
- **Flare28** @Middle — tex `122881636456623` · VelPar · LE 0 Br 6 · life 1 · Rate 2 · speed 0.001 · size 5 · transp 0:1, 0.5:0, 1:1 · color #4750ff > #6b3eff · rot 90 · squash -1
- **Rainbow3** @Middle — tex `85664013418740` · Facing · LE 1 Br 15 · life 1 · Rate 2 · speed 0.001 · size 4 > 4±0.625 · transp 0:1, 0.5:0, 1:1 · color #4750ff > #6b3eff · rot 90 · Z 1
- **Flares12** @Middle — tex `86170160520422` · Facing · LE 0 Br 5 · life 0.8..1.3 · Rate 3 · speed 0.001 · size 4 > 4±0.625 · transp 0:1, 0.5:0.839, 1:1 · color #4750ff > #6b3eff · rot 0..360 · rotSpeed -50..50 · Z -1
- **Circle29** @Floor — tex `16878102398` · VelPerp · LE 0 Br 5 · life 1.01 · Rate 2 · speed 0.001 · size 5 · transp 0 · color #4750ff > #6b3eff · rotSpeed -180
- **Circle29** @Floor — tex `16878102398` · VelPerp · LE 0 Br 6 · life 1.01 · Rate 20 · speed 0.001 · size 5 > 0 · transp 0:1, 0.169:0.582, 1:1 · color #4750ff > #6b3eff · rotSpeed -180 · Z -0.01
- **Circle16** @Floor — tex `16878073342` · VelPerp · LE 0 Br 2 · life 1..1.5 · Rate 35 · speed 0.001 · acc 0,2,0 · size 0 > 10 · transp 0:1, 0.151:0.888, 1:1 · color #4750ff > #6b3eff · rot 0..360 · rotSpeed -50..50 · Z 0.01
- Beam **Beam127** — tex `135482100082072` · Static len 20 speed 0.5 · width 8 > 10 · length 6.94 · seg 10 · LE 0 Br 3 · transp 0:1, 0.085:0.293, 1:1 · color #4750ff > #6b3eff · FaceCamera
- Beam **Beam127** — tex `135482100082072` · Static len 15 speed 0.4 · width 8 > 10 · length 6.94 · seg 10 · LE 0 Br 0 · transp 0:1, 0.085:0.293, 1:1 · color #4750ff > #6b3eff · FaceCamera · Z -0.02
- Beam **Beam101** — tex `125449362531870` · Static len 10 speed 2.5 · width 8 > 8 · length 6.94 · seg 10 · LE 0 Br 3 · transp 0:1, 0.085:0.293, 1:1 · color #4750ff > #6b3eff · FaceCamera · Z -0.02
- PointLight **PointLight** — #211d90 brightness 4 range 11


## 1:WORKSHOP

### 1:WORKSHOP/[IN PROGRESS]
![[rvs_photo_0041.jpg|360]]
7 emitters, 24 meshes, 2 lights · 5/7 one-shot (EmitCount) · ends about 0.77s

- **ParticleEmitter** @Attachment — tex `8030760338` · VelPar · LE 1 Br 10 · life 0.2..0.4 · EmitCount 25 · speed 5..15 · spread -360,360 · drag 9 · acc 0,90,0 · size 0:0, 0.301:0.747±0.402, 1:0 · transp 0 · color #ff3108 · rot 90 · Z 1 · squash 2 · Disc/Volume/Outward partial 0 · Locked
- **ParticleEmitter** @Attachment — tex `13008173055` · Facing · LE 1 Br 9 · life 0.3..0.6 · EmitCount 0, Rate 250 (off) · speed 0..15 · spread -360,360 · drag 8 · acc 0,45,0 · size 0:0, 0.699:0.2±0.1, 1:0 · transp 0 · color #ff3c0b · rot -360..360 · rotSpeed -60..60
- **Flames** @Attachment — tex `13032290778` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.4..0.7 · Rate 150 (off) · speed 1..15 · spread 360,360 · drag 8 · acc 0,45,0 · size 0.4±0.1 > 0.4±0.1 · transp 0 · color #ff330a · rot -360..360 · rotSpeed -50..50 · Box/Volume/InAndOut · Locked
- **ParticleEmitter** @Attachment — tex `11764000644` (2x2 Random 1fps startRandom) · Facing · LE 1 · life 0.35..0.5 · EmitCount 0, Rate 250 (off) · speed 5..7.5 · spread -360,360 · drag 12 · acc 0,75,0 · size 0:0.575, 0.497:1.207±0.333, 1:0 · transp 0:1, 0.18:0, 0.526:0.206, 1:1 · color #ff2c02 · rot -360..360 · rotSpeed -100..100 · Z 1 · TimeScale 0.65
- **ParticleEmitter** @RightHand(MeshPart 0.85,0.285,0.92) — tex `11764000644` (2x2 Random 1fps startRandom) · Facing · LE 1 · life 0.35..0.5 · EmitCount 0, Rate 250 · speed 5..7.5 · spread -360,360 · drag 12 · acc 0,75,0 · size 0:0.575, 0.497:1.207±0.333, 1:0 · transp 0:1, 0.18:0, 0.526:0.206, 1:1 · color #377dff · rot -360..360 · rotSpeed -100..100 · Z 1 · Sphere/Volume/Outward · TimeScale 0.65
- **ParticleEmitter** @Attachment — tex `8030760338` · VelPar · LE 1 Br 10 · life 0.2..0.4 · EmitCount 25, Rate 111 · speed 5..15 · spread -360,360 · drag 9 · acc 0,90,0 · size 0:0, 0.301:0.747±0.402, 1:0 · transp 0 · color #377dff · rot 90 · Z 1 · squash 2 · Disc/Volume/Outward partial 0 · Locked
- **Fragments** @Attachment — tex `13008210057` (2x2 OneShot startRandom) · Facing · LE 1 Br 3 · life 0.3..0.6 · Rate 250 · speed 1..15 · spread 360,360 · drag 8 · acc 0,45,0 · size 0:0, 0.699:0.2±0.1, 1:0 · transp 0 · color #377dff · rot -360..360 · rotSpeed -50..50 · Box/Volume/InAndOut · Locked
- Mesh **Head** — mesh `7430070993` tex `none` size 1.138,1.142,1.138 Plastic #f5cd30 transp 0
- Mesh **LeftHand** — mesh `7430070991` tex `none` size 0.85,0.285,0.92 Plastic #f5cd30 transp 0
- Mesh **RightHand** — mesh `7430070997` tex `none` size 0.85,0.285,0.92 Plastic #f5cd30 transp 0
- Mesh **LeftLowerArm** — mesh `7430071005` tex `none` size 0.85,0.999,0.92 Plastic #f5cd30 transp 0
- Mesh **RightLowerArm** — mesh `7430071013` tex `none` size 0.85,0.999,0.92 Plastic #f5cd30 transp 0
- Mesh **LeftUpperArm** — mesh `7430071044` tex `none` size 0.85,1.11,0.92 Plastic #f5cd30 transp 0
- Mesh **RightUpperArm** — mesh `7430071041` tex `none` size 0.85,1.11,0.92 Plastic #f5cd30 transp 0
- Mesh **LeftFoot** — mesh `7430071039` tex `none` size 0.85,0.285,0.92 Plastic #f5cd30 transp 0
- Mesh **LeftLowerLeg** — mesh `7430071049` tex `none` size 0.85,1.133,0.92 Plastic #f5cd30 transp 0
- Mesh **LeftUpperLeg** — mesh `7430071065` tex `none` size 0.85,1.156,0.92 Plastic #f5cd30 transp 0
- Mesh **RightFoot** — mesh `7430071082` tex `none` size 0.85,0.285,0.92 Plastic #f5cd30 transp 0
- Mesh **RightLowerLeg** — mesh `7430071105` tex `none` size 0.85,1.133,0.92 Plastic #f5cd30 transp 0
- Mesh **RightUpperLeg** — mesh `7430071119` tex `none` size 0.85,1.156,0.92 Plastic #f5cd30 transp 0
- Mesh **UpperTorso** — mesh `542765884` tex `none` size 1.736,1.706,0.929 Plastic #f5cd30 transp 0
- Mesh **LowerTorso** — mesh `542765930` tex `none` size 1.638,0.516,0.929 Plastic #f5cd30 transp 0
- Mesh **Handle** — mesh `7106227467` tex `7106255195` size 1.17,1.173,1.17 Plastic #a3a2a5 transp 0
- Mesh **Handle** — mesh `7029909238` tex `7029909252` size 2.229,1.235,1.337 Plastic #a3a2a5 transp 0
- Mesh **Handle** — mesh `7483962717` tex `7484019998` size 1.72,2.301,1.645 Plastic #a3a2a5 transp 0
- Mesh **Handle** — mesh `7484039167` tex `7484275312` size 2.139,2.119,1.802 Plastic #a3a2a5 transp 0
- Mesh **Handle** — mesh `7484553745` tex `7484557197` size 1.735,1.633,1.623 Plastic #a3a2a5 transp 0
- Mesh **Handle** — mesh `13758600589` tex `13758278617` size 1.83,1.451,0.332 Plastic #a3a2a5 transp 0
- Mesh **Handle** — mesh `12254868682` tex `12254524871` size 1.589,0.543,1.063 Plastic #a3a2a5 transp 0
- Mesh **Handle** — mesh `12064719279` tex `12064636171` size 0.102,0.672,0.855 Plastic #a3a2a5 transp 0
- Mesh **Handle** — mesh `5726105367` tex `11681670595` size 1.164,0.345,1.197 Plastic #a3a2a5 transp 0
- PointLight **PointLight** — #ffa60b brightness 1 range 4
- PointLight **PointLight** — #2fbdff brightness 1 range 4

### 1:WORKSHOP/Beam Slash
![[rvs_photo_0042.jpg|360]]
8 beams

- Beam **Beam** — tex `12991508490` · Stretch len 1 speed 0 · width 7.1 > 7.1 · length 27 · curve -16.2,16.2 · seg 200 · LE 0 Br 10 · transp 0.1 · color #0037ff · FaceCamera · Z -0.05
- Beam **Beam2** — tex `13291002805` · Stretch len 1 speed 0 · width 6.45 > 6.45 · length 27 · curve -16.2,16.2 · seg 200 · LE 1 Br 5 · transp 0 · color #263cff · FaceCamera · Z -0.01
- Beam **Beam3** — tex `13291866458` · Stretch len 1 speed 0 · width 6.45 > 6.45 · length 27 · curve -16.2,16.2 · seg 200 · LE 0 Br 5 · transp 0 · color #000000 · FaceCamera
- Beam **Beam** — tex `12991508490` · Stretch len 1 speed 0 · width 6.75 > 0 · length 30.213 · curve -20.25,13.6 · seg 200 · LE 0.5 Br 10 · transp 0.1 · color #263cff > #000000 · FaceCamera · Z -0.1
- Beam **Beam2** — tex `13291002805` · Stretch len 1 speed 0 · width 6.75 > 0 · length 30.213 · curve -20.35,13.5 · seg 200 · LE 0.5 Br 5 · transp 0 · color 0:#55ffff, 0.47:#2020ff, 0.758:#0000ff, 1:#00007f · FaceCamera · Z 0.1
- Beam **Beam** — tex `12991508490` · Stretch len 1 speed 0 · width 6.45 > 6.45 · length 28.886 · curve -16.2,18.9 · seg 200 · LE 0 Br 0 · transp 0.1 · color #ffffff · FaceCamera · Z 1
- Beam **Beam2** — tex `13292295432` · Stretch len 1 speed 0 · width 5.4 > 5.4 · length 28.886 · curve -16.2,18.9 · seg 200 · LE 1 Br 25 · transp 0.2 · color #1c1cff · FaceCamera · Z 1.1
- Beam **Beam** — tex `13292221548` · Stretch len 1 speed 0 · width 2.4 > 2.4 · length 28.886 · curve -16.2,18.9 · seg 200 · LE 0.5 Br 10 · transp 0 · color 0:#1145ff, 0.25:#55aaff, 0.622:#1145ff, 1:#00007f · FaceCamera · Z 1.5

### 1:WORKSHOP/Beam Slash#2
![[rvs_photo_0043.jpg|360]]
Same layers as **1:WORKSHOP/Beam Slash**.

### 1:WORKSHOP/black flash
![[rvs_photo_0044.jpg|360]]
18 emitters, 8 meshes · 18/18 one-shot (EmitCount) · ends about 1.1s

- **wow3 (2)** ×2 @LeftGripAttachment,  @RightGripAttachment — tex `11846119288` (4x4 OneShot startRandom) · Facing · LE 0 Br 10 · life 0.2..0.7 · EmitCount 7, Rate 75 · speed 2.5..5 · spread 360,-360 · drag 8 · acc 0,12.5,0 · size 0:0.025±0.04, 0.173:0.195±0.38, 0.413:0.288±0.536, 1:0.298±0.587 · transp 0 · color #ff2020 · rot -360..360 · Z 1.225 · Locked · TimeScale 0.86
- **wow2 (2)** ×2 @LeftGripAttachment,  @RightGripAttachment — tex `11846119288` (4x4 OneShot) · Facing · LE 0 Br 10 · life 0.2..0.7 · EmitCount 7, Rate 100 · speed 2.5..8 · spread 360,-360 · drag 8 · acc 0,15,0 · size 0:0.225±0.24, 0.147:0.438±0.393, 0.406:0.552±0.536, 1:0.571±0.722 · transp 0 · color #090000 > #120000 · rot -360..360 · Z 1.2 · Locked · TimeScale 0.86
- **wow1 (2)** ×2 @LeftGripAttachment,  @RightGripAttachment — tex `11846119288` (4x4 OneShot) · VelPar · LE 0 Br 10 · life 0.2..0.7 · EmitCount 7, Rate 45 · speed 4..18 · spread 360,-360 · drag 8 · acc 0,20,0 · size 0:0, 0.181:0.099±0.187, 0.397:0.135±0.261, 1:0.142±0.274 · transp 0 · color #060e1b > #03080f · rot 90 · Z 1.2 · squash 0.5 · Locked · TimeScale 0.86
- **wow4 (2)** ×2 @LeftGripAttachment,  @RightGripAttachment — tex `17265921755` (4x4 OneShot) · Facing · LE 0 Br 10 · life 0.2..0.6 · EmitCount 7, Rate 100 · speed 3.5..10.5 · spread 360,-360 · drag 8 · acc 0,15,0 · size 0:0.038±0.067, 0.145:0.262±0.393, 0.411:0.435±0.536, 1:0.515±0.722 · transp 0:0, 0.56:0, 0.873:0.102, 0.967:0.398, 1:1 · color #090000 > #120000 · rot -360..360 · Z 1.2 · Locked · TimeScale 0.86
- **wow5 (2)** ×2 @LeftGripAttachment,  @RightGripAttachment — tex `17265921755` (4x4 Random 1fps startRandom) · Facing · LE 0 Br 10 · life 0.15..0.3 · EmitCount 7, Rate 100 · speed 2.5..8 · spread 360,-360 · drag 8 · acc 0,35,0 · size 0:0, 0.145:0.142±0.273, 0.401:0.228±0.447, 1:0.348±0.687 · transp 0:0, 0.621:0, 0.887:0.078, 0.967:0.455, 1:1 · color #ff5a5a · rot -360..360 · Z 1.3 · Locked · TimeScale 0.86
- **glints (2)** ×2 @LeftGripAttachment,  @RightGripAttachment — tex `8030734851` · VelPar · LE 0 Br 10 · life 0.1..0.5 · EmitCount 6, Rate 100 · speed 5..10.5 · spread 360,-360 · drag 5 · acc 0,25,0 · size 0:1.993±0.5, 0.025:0.893±0.25, 0.095:0.251±0.125, 1:0 · transp 0 · color #ff2020 · rot 90 · Z 1.15 · Locked · TimeScale 0.86
- **ParticleEmitter (2)** ×2 @LeftGripAttachment,  @RightGripAttachment — tex `16092142723` (4x4 OneShot) · VelPar · LE 0 Br 0 · life 0.3..0.6 · EmitCount 2, duration 0.5 · speed 4..12 · spread 90,-90 · drag 8 · acc 0,5,0 · size 0:0, 0.269:0.776±0.072, 1:1.07 · transp 0 · color #000000 · rot -360..360 · rotSpeed -45..45 · Z 2.654 · Locked
- **ParticleEmitter (2)** ×2 @LeftGripAttachment,  @RightGripAttachment — tex `16092142723` (4x4 OneShot) · VelPar · LE 0 Br 12 · life 0.3..0.6 · EmitCount 2, duration 0.5 · speed 4..12 · spread 90,-90 · drag 8 · acc 0,2.5,0 · size 0:0, 0.269:0.722±0.072, 1:0.999 · transp 0 · color #ff1919 · rot -360..360 · rotSpeed -45..45 · Z 2.654 · Locked
- **Shard.1 (2)** ×2 @LeftGripAttachment,  @RightGripAttachment — tex `15274046273` · Facing · LE 0 Br 10 · life 0.05..0.95 · EmitCount 75, Rate 100 · speed 6..14 · spread 360,-360 · drag 5 · acc 0,10,0 · size 0:0, 0.25:0.035±0.061, 1:0 · transp 0 · color #ff1919 · rot 360..720 · rotSpeed 200..400 · Z 0.455 · Locked
- Mesh **Head** — SpecialMesh FileMesh mesh `14719266373` tex `14719014469` scale 1,1,1 part #ffffcc Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `14745713013` tex `14745713267` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `14650084614` tex `14860450253` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `14543861216` tex `14543860319` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `14557406511` tex `14557406275` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `14892120866` tex `12575371214` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `13388950350` tex `13388950262` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `15302846308` tex `15302846325` scale 1,1,1 part #a3a2a5 Plastic transp 0

### 1:WORKSHOP/blue beams/test/Head
![[rvs_photo_0045.jpg|360]]
2 emitters, 1 meshes, 1 lights · 2/2 one-shot (EmitCount) · ends about 1s

- **Flare3 (2)** ×2 @start2 (2) — tex `10598374841` · Facing · LE 1 Br 1.5 · life 0.3..1 · EmitCount 20, Rate 10 · speed 0.003 · spread 180,180 · drag 20 · size 0:0, 0.202:1.046±0.209, 0.414:0, 0.497:2.252±0.359, 0.617:0, 0.834:0.902±0.193, 1:0 · transp 0 · color #3482ff · Z 1 · squash -0.25±0.25 > -0.25±0.25 · Locked
- Mesh **Head** — SpecialMesh Head mesh `-` tex `none` scale 1.25,1.25,1.25 part #a3a2a5 Plastic transp 0
- PointLight **PointLight** — #2f71ff brightness 1 range 5

### 1:WORKSHOP/blue beams/test/HumanoidRootPart
![[rvs_photo_0046.jpg|360]]
2 emitters, 3 beams · 2/2 one-shot (EmitCount) · beats 0s×1, 0.08s×1 · ends about 3.5s

- **Embers3** @HumanoidRootPart(Part 2,2,1) — tex `14229909590` (2x2 OneShot) · Facing · LE 1 Br 10 · life 0.2..0.5 · EmitCount 10, duration 3, Rate 500 · speed 20..25 · spread -360,360 · drag 20 · acc 0,20,0 · size 0:0, 0.195:0.375±0.062, 1:0 · transp 0 · color #274fff · rot -360..360 · rotSpeed -125..125 · Z -1.5 · Locked
- **Dots2** @HumanoidRootPart(Part 2,2,1) — tex `9781687320` · Facing · LE 1 Br 20 · life 0.2..1 · EmitCount 40, delay 0.08, Rate 100 · speed 20..25 · spread 360,-360 · drag 20 · size 0:0, 0.099:0.25±0.25, 0.201:0, 0.298:0.25±0.25, 0.414:0, 0.511:0.25±0.25, 0.617:0, 0.712:0.25±0.25, 0.842:0, 0.918:0.25±0.25, 1:0 · transp 0 · color #234bff · Z -2 · Locked
- Beam **Wind** — tex `12823611043` · Stretch len 0.25 speed 0.5 · width 5 > 10 · length 8.732 · seg 20 · LE 1 Br 0.1 · transp 0:1, 0.533:0, 0.654:0.136, 0.704:0.332, 0.76:0.641, 0.881:0.924, 1:1 · color #59a1ff · FaceCamera · Z -2 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Wind1** — tex `13105589524` · Stretch len 0.4 speed 0.5 · width 5 > 10 · length 8.732 · seg 20 · LE 1 Br 0.1 · transp 0:1, 0.533:0, 0.654:0.136, 0.704:0.332, 0.76:0.641, 0.881:0.924, 1:1 · color #59a1ff · FaceCamera · Z -2 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Wind2** — tex `12191903502` · Stretch len 0.4 speed 0.5 · width 5 > 10 · length 8.732 · seg 20 · LE 1 Br 0.1 · transp 0:1, 0.533:0, 0.654:0.136, 0.704:0.332, 0.76:0.641, 0.881:0.924, 1:1 · color #59a1ff · FaceCamera · Z -2 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### 1:WORKSHOP/blue beams/test/Left Arm
![[rvs_photo_0047.jpg|360]]
8 emitters, 20 beams, 1 lights · 6/8 one-shot (EmitCount) · beats 0s×7, 0.05s×1 · ends about 4.2s

- **ParticleEmitter** @Left Arm(Part 1,2,1) — tex `11891936366` · Facing · LE 1 Br 0.4 · life 0.3..0.8 · EmitCount 0, Rate 50 · speed 3 · drag 5 · size 0.5 · transp 0:0, 0.69:0, 1:1 · color #2788ff · rot -360..360 · Z 1 · squash 0.15 · Disc/Volume/Outward · Locked
- **S2** @Left Arm(Part 1,2,1) — tex `13455668887` (4x4 OneShot) · Facing · LE 1 · life 1 · EmitCount 5, Rate 5 · speed 0.001 · spread 180,180 · drag 5 · acc 0,5,0 · size 0:0, 0.1:0.3, 0.2:0.501, 0.3:0.647, 0.4:0.757, 0.5:0.841, 0.6:0.903, 0.7:0.948, 0.8:0.978, 0.9:0.995, 1:1 · transp 0:0, 0.397:0, 1:1 · color #2962ff · rot -180..180 · Z -1 · Locked
- **Smoke2** @Left Arm(Part 1,2,1) — tex `14770932744` (2x2 OneShot startRandom) · Facing · LE 1 Br 0.1 · life 0.8..1.2 · EmitCount 10, duration 3, Rate 10 · speed 0.005 · drag 3 · acc 0,-0.938,0 · size 0.938±0.294 > 1.71±0.165 · transp 0:1, 0.501:0.85±0.05, 1:1 · color #2054ff · rot -180..180 · rotSpeed -30..30 · Z 1 · Locked
- **Specs (2)** ×2 @Left Arm(Part 1,2,1) (2) — tex `14795103410` (4x4 OneShot) · Facing · LE 1 · life 0.3..0.8 · EmitCount 0, Rate 100 · speed 3 · drag 5 · size 0:0, 0.1:0.442, 0.2:0.583, 0.3:0.674, 0.4:0.738, 0.5:0.786, 0.6:0.821, 0.7:0.846, 0.8:0.862, 0.9:0.872, 1:0.875, 1:0.875 · transp 0 > 1 · color #2788ff · rot -360..360 · Z 1 · Disc/Volume/Outward · Locked
- **Exploding** @Left Arm(Part 1,2,1) — tex `13374130611` · VelPar · LE 1 Br 10 · life 0.5 · EmitCount 10, delay 0.05, Rate 100 · speed 0..5 · drag 1 · size 0:0, 0.301:0.2, 1:0 · transp 0 > 0.419 · color #ffffff · rot 90 · Z 1 · squash 5 · Locked
- **ParticleEmitter** @Left Arm(Part 1,2,1) — tex `13686383219` (4x4 OneShot) · FacingWorldUp · LE 1 Br 20 · life 0.9 · Rate 20 · speed 0.001 · spread 0,360 · drag 10 · acc 0,20,0 · size 0:0, 0.1:0.225, 0.2:0.376, 0.3:0.485, 0.4:0.568, 0.5:0.63, 0.6:0.677, 0.7:0.711, 0.8:0.734, 0.9:0.746, 1:0.75, 1:0.75 · transp 0:1, 0.161:0, 1:1 · color #001aff · Z -1 · squash 0:0, 0.1:0.228, 0.2:0.446, 0.3:0.653, 0.4:0.847, 0.5:1.025, 0.6:1.183, 0.7:1.318, 0.8:1.421, 0.9:1.484, 1:1.5, 1:1.5 · Locked
- **Particles** @Left Arm(Part 0.1,2,0.1) — tex `10205180639` · Facing · LE 1 Br 5 · life 1..3 · Rate 300 · speed 1.5 · spread 360,360 · drag 3 · acc 0,1.5,0 · size 0:0, 0.322:0.1±0.05, 1:0 · transp 0.25 · color #ffffff · rot -360..360 · rotSpeed -360..360 · Z 0.5 · Locked
- Beam **Beam01 (4)** ×4 — tex `10472974536` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0 Br 10 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #2950ff · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `11911000027` · Stretch len 0.75 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 8 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #2950ff · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 6 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #2950ff · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `14919848175` · Stretch len 1 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 1 Br 20 · transp 0:1, 0.132:0, 0.42:0.75, 0.627:0.925, 1:1 · color #2950ff · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `13105633098` · Stretch len 2 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 8 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #8243ff · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- PointLight **PointLight** — #2f71ff brightness 1 range 3

### 1:WORKSHOP/blue beams/test/Left Leg
![[rvs_photo_0048.jpg|360]]
8 emitters, 20 beams, 1 lights · 6/8 one-shot (EmitCount) · beats 0s×7, 0.05s×1 · ends about 4.2s

- **Exploding** @Left Leg(Part 1,2,1) — tex `13374130611` · VelPar · LE 1 Br 10 · life 0.5 · EmitCount 10, delay 0.05, Rate 100 · speed 0..5 · drag 1 · size 0:0, 0.301:0.2, 1:0 · transp 0 > 0.419 · color #ffffff · rot 90 · Z 1 · squash 5 · Locked
- **ParticleEmitter** @Left Leg(Part 1,2,1) — tex `11891936366` · Facing · LE 1 Br 0.4 · life 0.3..0.8 · EmitCount 0, Rate 50 · speed 3 · drag 5 · size 0.5 · transp 0:0, 0.69:0, 1:1 · color #2788ff · rot -360..360 · Z 1 · squash 0.15 · Disc/Volume/Outward · Locked
- **ParticleEmitter** @Left Leg(Part 1,2,1) — tex `13686383219` (4x4 OneShot) · FacingWorldUp · LE 1 Br 20 · life 0.9 · Rate 20 · speed 0.001 · spread 0,360 · drag 20 · acc 0,40,0 · size 0:0, 0.1:0.225, 0.2:0.376, 0.3:0.485, 0.4:0.568, 0.5:0.63, 0.6:0.677, 0.7:0.711, 0.8:0.734, 0.9:0.746, 1:0.75, 1:0.75 · transp 0:1, 0.161:0, 1:1 · color #001aff · Z -1 · squash 0:0, 0.1:0.228, 0.2:0.446, 0.3:0.653, 0.4:0.847, 0.5:1.025, 0.6:1.183, 0.7:1.318, 0.8:1.421, 0.9:1.484, 1:1.5, 1:1.5 · Locked
- **Particles** @Left Leg(Part 1,2,1) — tex `10205180639` · Facing · LE 1 Br 5 · life 1..3 · Rate 300 · speed 0.75 · spread 360,360 · drag 3 · acc 0,1.5,0 · size 0:0, 0.322:0.1±0.05, 1:0 · transp 0.25 · color #ffffff · rot -360..360 · rotSpeed -360..360 · Z 0.5 · Locked
- **S2** @Left Leg(Part 1,2,1) — tex `13455668887` (4x4 OneShot) · Facing · LE 1 · life 1 · EmitCount 5, Rate 5 · speed 0.001 · spread 180,180 · drag 5 · acc 0,5,0 · size 0:0, 0.1:0.3, 0.2:0.501, 0.3:0.647, 0.4:0.757, 0.5:0.841, 0.6:0.903, 0.7:0.948, 0.8:0.978, 0.9:0.995, 1:1 · transp 0:0, 0.397:0, 1:1 · color #2962ff · rot -180..180 · Z -1 · Locked
- **Smoke2** @Left Leg(Part 1,2,1) — tex `14770932744` (2x2 OneShot startRandom) · Facing · LE 1 Br 0.1 · life 0.8..1.2 · EmitCount 10, duration 3, Rate 10 · speed 0.005 · drag 3 · acc 0,-0.938,0 · size 0.938±0.294 > 1.71±0.165 · transp 0:1, 0.501:0.85±0.05, 1:1 · color #2054ff · rot -180..180 · rotSpeed -30..30 · Z 1 · Locked
- **Specs (2)** ×2 @Left Leg(Part 1,2,1) (2) — tex `14795103410` (4x4 OneShot) · Facing · LE 1 · life 0.3..0.8 · EmitCount 0, Rate 100 · speed 3 · drag 5 · size 0:0, 0.1:0.442, 0.2:0.583, 0.3:0.674, 0.4:0.738, 0.5:0.786, 0.6:0.821, 0.7:0.846, 0.8:0.862, 0.9:0.872, 1:0.875, 1:0.875 · transp 0 > 1 · color #2788ff · rot -360..360 · Z 1 · Disc/Volume/Outward · Locked
- Beam **Beam01 (4)** ×4 — tex `10472974536` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0 Br 10 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #2950ff · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `11911000027` · Stretch len 0.75 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 8 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #2950ff · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 6 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #2950ff · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `14919848175` · Stretch len 1 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 1 Br 20 · transp 0:1, 0.132:0, 0.42:0.75, 0.627:0.925, 1:1 · color #2950ff · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `13105633098` · Stretch len 2 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 8 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #8243ff · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- PointLight **PointLight** — #2f71ff brightness 1 range 3

### 1:WORKSHOP/blue beams/test/Right Arm
![[rvs_photo_0049.jpg|360]]
8 emitters, 20 beams, 1 lights · 6/8 one-shot (EmitCount) · beats 0s×7, 0.05s×1 · ends about 4.2s

- **Exploding** @Right Arm(Part 1,2,1) — tex `13374130611` · VelPar · LE 1 Br 10 · life 0.5 · EmitCount 10, delay 0.05, Rate 100 · speed 0..5 · drag 1 · size 0:0, 0.301:0.2, 1:0 · transp 0 > 0.419 · color #ffffff · rot 90 · Z 1 · squash 5 · Locked
- **ParticleEmitter** @Right Arm(Part 1,2,1) — tex `11891936366` · Facing · LE 1 Br 0.4 · life 0.3..0.8 · EmitCount 0, Rate 50 · speed 3 · drag 5 · size 0.5 · transp 0:0, 0.69:0, 1:1 · color #2788ff · rot -360..360 · Z 1 · squash 0.15 · Disc/Volume/Outward · Locked
- **ParticleEmitter** @Right Arm(Part 1,2,1) — tex `13686383219` (4x4 OneShot) · FacingWorldUp · LE 1 Br 20 · life 0.9 · Rate 20 · speed 0.001 · spread 0,360 · drag 20 · acc 0,40,0 · size 0:0, 0.1:0.225, 0.2:0.376, 0.3:0.485, 0.4:0.568, 0.5:0.63, 0.6:0.677, 0.7:0.711, 0.8:0.734, 0.9:0.746, 1:0.75, 1:0.75 · transp 0:1, 0.161:0, 1:1 · color #001aff · Z -1 · squash 0:0, 0.1:0.228, 0.2:0.446, 0.3:0.653, 0.4:0.847, 0.5:1.025, 0.6:1.183, 0.7:1.318, 0.8:1.421, 0.9:1.484, 1:1.5, 1:1.5 · Locked
- **Specs (2)** ×2 @Right Arm(Part 1,2,1) (2) — tex `14795103410` (4x4 OneShot) · Facing · LE 1 · life 0.3..0.8 · EmitCount 0, Rate 100 · speed 3 · drag 5 · size 0:0, 0.1:0.442, 0.2:0.583, 0.3:0.674, 0.4:0.738, 0.5:0.786, 0.6:0.821, 0.7:0.846, 0.8:0.862, 0.9:0.872, 1:0.875, 1:0.875 · transp 0 > 1 · color #2788ff · rot -360..360 · Z 1 · Disc/Volume/Outward · Locked
- **S2** @Right Arm(Part 1,2,1) — tex `13455668887` (4x4 OneShot) · Facing · LE 1 · life 1 · EmitCount 5, Rate 5 · speed 0.001 · spread 180,180 · drag 5 · acc 0,5,0 · size 0:0, 0.1:0.3, 0.2:0.501, 0.3:0.647, 0.4:0.757, 0.5:0.841, 0.6:0.903, 0.7:0.948, 0.8:0.978, 0.9:0.995, 1:1 · transp 0:0, 0.397:0, 1:1 · color #2962ff · rot -180..180 · Z -1 · Locked
- **Smoke2** @Right Arm(Part 1,2,1) — tex `14770932744` (2x2 OneShot startRandom) · Facing · LE 1 Br 0.1 · life 0.8..1.2 · EmitCount 10, duration 3, Rate 10 · speed 0.005 · drag 3 · acc 0,-0.938,0 · size 0.938±0.294 > 1.71±0.165 · transp 0:1, 0.501:0.85±0.05, 1:1 · color #2054ff · rot -180..180 · rotSpeed -30..30 · Z 1 · Locked
- **Particles** @Arm(Part 0.1,2,0.1) — tex `10205180639` · Facing · LE 1 Br 5 · life 1..3 · Rate 300 · speed 1.5 · spread 360,360 · drag 3 · acc 0,1.5,0 · size 0:0, 0.322:0.1±0.05, 1:0 · transp 0.25 · color #ffffff · rot -360..360 · rotSpeed -360..360 · Z 0.5 · Locked
- Beam **Beam01 (4)** ×4 — tex `10472974536` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0 Br 10 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #2950ff · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `11911000027` · Stretch len 0.75 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 8 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #2950ff · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 6 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #2950ff · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `14919848175` · Stretch len 1 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 1 Br 20 · transp 0:1, 0.132:0, 0.42:0.75, 0.627:0.925, 1:1 · color #2950ff · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `13105633098` · Stretch len 2 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 8 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #8243ff · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- PointLight **PointLight** — #2f71ff brightness 1 range 3

### 1:WORKSHOP/blue beams/test/Right Leg
![[rvs_photo_0050.jpg|360]]
8 emitters, 20 beams, 1 lights · 6/8 one-shot (EmitCount) · beats 0s×7, 0.05s×1 · ends about 4.2s

- **Exploding** @Right Leg(Part 1,2,1) — tex `13374130611` · VelPar · LE 1 Br 10 · life 0.5 · EmitCount 10, delay 0.05, Rate 100 · speed 0..5 · drag 1 · size 0:0, 0.301:0.2, 1:0 · transp 0 > 0.419 · color #ffffff · rot 90 · Z 1 · squash 5 · Locked
- **ParticleEmitter** @Right Leg(Part 1,2,1) — tex `13686383219` (4x4 OneShot) · FacingWorldUp · LE 1 Br 20 · life 0.9 · Rate 20 · speed 0.001 · spread 0,360 · drag 20 · acc 0,40,0 · size 0:0, 0.1:0.225, 0.2:0.376, 0.3:0.485, 0.4:0.568, 0.5:0.63, 0.6:0.677, 0.7:0.711, 0.8:0.734, 0.9:0.746, 1:0.75, 1:0.75 · transp 0:1, 0.161:0, 1:1 · color #001aff · Z -1 · squash 0:0, 0.1:0.228, 0.2:0.446, 0.3:0.653, 0.4:0.847, 0.5:1.025, 0.6:1.183, 0.7:1.318, 0.8:1.421, 0.9:1.484, 1:1.5, 1:1.5 · Locked
- **ParticleEmitter** @Right Leg(Part 1,2,1) — tex `11891936366` · Facing · LE 1 Br 0.4 · life 0.3..0.8 · EmitCount 0, Rate 50 · speed 3 · drag 5 · size 0.5 · transp 0:0, 0.69:0, 1:1 · color #2788ff · rot -360..360 · Z 1 · squash 0.15 · Disc/Volume/Outward · Locked
- **S2** @Right Leg(Part 1,2,1) — tex `13455668887` (4x4 OneShot) · Facing · LE 1 · life 1 · EmitCount 5, Rate 5 · speed 0.001 · spread 180,180 · drag 5 · acc 0,5,0 · size 0:0, 0.1:0.3, 0.2:0.501, 0.3:0.647, 0.4:0.757, 0.5:0.841, 0.6:0.903, 0.7:0.948, 0.8:0.978, 0.9:0.995, 1:1 · transp 0:0, 0.397:0, 1:1 · color #2962ff · rot -180..180 · Z -1 · Locked
- **Smoke2** @Right Leg(Part 1,2,1) — tex `14770932744` (2x2 OneShot startRandom) · Facing · LE 1 Br 0.1 · life 0.8..1.2 · EmitCount 10, duration 3, Rate 10 · speed 0.005 · drag 3 · acc 0,-0.938,0 · size 0.938±0.294 > 1.71±0.165 · transp 0:1, 0.501:0.85±0.05, 1:1 · color #2054ff · rot -180..180 · rotSpeed -30..30 · Z 1 · Locked
- **Specs (2)** ×2 @Right Leg(Part 1,2,1) (2) — tex `14795103410` (4x4 OneShot) · Facing · LE 1 · life 0.3..0.8 · EmitCount 0, Rate 100 · speed 3 · drag 5 · size 0:0, 0.1:0.442, 0.2:0.583, 0.3:0.674, 0.4:0.738, 0.5:0.786, 0.6:0.821, 0.7:0.846, 0.8:0.862, 0.9:0.872, 1:0.875, 1:0.875 · transp 0 > 1 · color #2788ff · rot -360..360 · Z 1 · Disc/Volume/Outward · Locked
- **Particles** @Right Leg(Part 1,2,1) — tex `10205180639` · Facing · LE 1 Br 5 · life 1..3 · Rate 300 · speed 0.75 · spread 360,360 · drag 3 · acc 0,1.5,0 · size 0:0, 0.322:0.1±0.05, 1:0 · transp 0.25 · color #ffffff · rot -360..360 · rotSpeed -360..360 · Z 0.5 · Locked
- Beam **Beam01 (4)** ×4 — tex `10472974536` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0 Br 10 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #2950ff · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `11911000027` · Stretch len 0.75 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 8 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #2950ff · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 6 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #2950ff · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `14919848175` · Stretch len 1 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 1 Br 20 · transp 0:1, 0.132:0, 0.42:0.75, 0.627:0.925, 1:1 · color #2950ff · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `13105633098` · Stretch len 2 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 8 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #8243ff · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- PointLight **PointLight** — #2f71ff brightness 1 range 3

### 1:WORKSHOP/breathing
![[rvs_photo_0051.jpg|360]]
14 emitters, 16 beams, 2 meshes, 2 lights · 2/14 one-shot (EmitCount) · beats 0s×12, 0.08s×2 · ends about 1.4s

- **Smoke** @Start — tex `14201241100` (8x8 OneShot startRandom) · Facing · LE 1 Br 5 · life 0.8..1.2 · Rate 30 · speed 40.5..54 · spread 6,6 · drag 5 · size 0:1.139, 0.1:1.942, 0.2:2.47, 0.3:2.81, 0.4:3.034, 0.5:3.184, 0.6:3.284, 0.7:3.35, 0.8:3.39, 0.9:3.411, 1:3.417 · transp 0:1, 0.405:0.087, 1:1 · color #ff9d2e · rot -360..360 · Z 1 · Locked
- **spikes** @Start — tex `8599882518` · VelPar · LE 1 Br 10 · life 0.5..1 · Rate 30 · speed 56.25..140.625 · spread 15,15 · drag 10 · size 0:0, 0.169:0.32±0.32, 1:0 · transp 0 · color #ff3908 · rot 90 · Z 2
- **dots** @Start — tex `8511527728` · VelPar · LE 1 Br 10 · life 0.7..1.4 · Rate 10 · speed 42.188..105.469 · spread 15,15 · drag 10 · size 0:0, 0.179:0.559±0.559, 1:0 · transp 0 · color #ff3908 · rot -180..180 · rotSpeed -500..500 · Z 2
- **Smoke** @Start — tex `14162711722` (2x2 OneShot startRandom) · Facing · LE 0 · life 0.8..1.2 · Rate 100 · speed 17.55..22.95 · spread 6,6 · drag 1 · size 0:0, 0.1:0.324, 0.2:0.63, 0.3:0.916, 0.4:1.18, 0.5:1.418, 0.6:1.626, 0.7:1.798, 0.8:1.928, 0.9:2.005, 1:2.025, 1:2.025 · transp 0:1, 0.396:0.875, 1:1 · color #ff9326 · rot -360..360 · Z 1 · Locked
- **Smoke** @Start — tex `14201241100` (8x8 OneShot startRandom) · Facing · LE 0 Br 5 · life 0.8..1.2 · Rate 30 · speed 81..108 · spread 6,6 · drag 10 · size 0:1.424, 0.1:2.428, 0.2:3.088, 0.3:3.513, 0.4:3.793, 0.5:3.98, 0.6:4.105, 0.7:4.187, 0.8:4.237, 0.9:4.264, 1:4.271 · transp 0:1, 0.405:0.087, 1:1 · color #b56100 · rot -360..360 · Z 1 · Locked
- **Smoke** @Start — tex `14201241100` (8x8 OneShot startRandom) · Facing · LE 1 · life 0.8..1.2 · Rate 30 · speed 0..81 · spread 6,6 · drag 7 · size 0:1.709, 0.1:2.913, 0.2:3.705, 0.3:4.216, 0.4:4.551, 0.5:4.776, 0.6:4.926, 0.7:5.025, 0.8:5.085, 0.9:5.116, 1:5.126 · transp 0:1, 0.405:0.087, 1:1 · color #ff9020 · rot -360..360 · Z -1 · Locked
- **Dots2** @Start — tex `9781687320` · Facing · LE 1 Br 20 · life 0.3..1 · EmitCount 40, delay 0.08, Rate 20 · speed 0..22.5 · spread 10,10 · drag 1 · size 0:0, 0.099:0.335±0.335, 0.201:0, 0.298:0.484±0.484, 0.414:0, 0.511:0.856±0.335, 0.617:0, 0.712:0.707±0.447, 0.844:0, 0.918:0.261±0.261, 1:0 · transp 0 · color #ff7e15 · Z 0.35 · Locked
- **Smoke** @Start — tex `14201241100` (8x8 OneShot startRandom) · Facing · LE 1 Br 5 · life 0.8..1.2 · Rate 30 · speed 40.5..54 · spread 6,6 · drag 5 · size 0:1.139, 0.1:1.942, 0.2:2.47, 0.3:2.81, 0.4:3.034, 0.5:3.184, 0.6:3.284, 0.7:3.35, 0.8:3.39, 0.9:3.411, 1:3.417 · transp 0:1, 0.405:0.087, 1:1 · color #457dff · rot -360..360 · Z 1 · Locked
- **spikes** @Start — tex `8599882518` · VelPar · LE 1 Br 10 · life 0.5..1 · Rate 30 · speed 56.25..140.625 · spread 15,15 · drag 10 · size 0:0, 0.169:0.32±0.32, 1:0 · transp 0 · color #457dff · rot 90 · Z 2
- **dots** @Start — tex `8511527728` · VelPar · LE 1 Br 10 · life 0.7..1.4 · Rate 10 · speed 42.188..105.469 · spread 15,15 · drag 10 · size 0:0, 0.179:0.559±0.559, 1:0 · transp 0 · color #457dff · rot -180..180 · rotSpeed -500..500 · Z 2
- **Smoke** @Start — tex `14162711722` (2x2 OneShot startRandom) · Facing · LE 0 · life 0.8..1.2 · Rate 100 · speed 17.55..22.95 · spread 6,6 · drag 1 · size 0:0, 0.1:0.324, 0.2:0.63, 0.3:0.916, 0.4:1.18, 0.5:1.418, 0.6:1.626, 0.7:1.798, 0.8:1.928, 0.9:2.005, 1:2.025, 1:2.025 · transp 0:1, 0.396:0.875, 1:1 · color #457dff · rot -360..360 · Z 1 · Locked
- **Smoke** @Start — tex `14201241100` (8x8 OneShot startRandom) · Facing · LE 0 Br 5 · life 0.8..1.2 · Rate 30 · speed 81..108 · spread 6,6 · drag 10 · size 0:1.424, 0.1:2.428, 0.2:3.088, 0.3:3.513, 0.4:3.793, 0.5:3.98, 0.6:4.105, 0.7:4.187, 0.8:4.237, 0.9:4.264, 1:4.271 · transp 0:1, 0.405:0.087, 1:1 · color #457dff · rot -360..360 · Z 1 · Locked
- **Smoke** @Start — tex `14201241100` (8x8 OneShot startRandom) · Facing · LE 1 · life 0.8..1.2 · Rate 30 · speed 0..81 · spread 6,6 · drag 7 · size 0:1.709, 0.1:2.913, 0.2:3.705, 0.3:4.216, 0.4:4.551, 0.5:4.776, 0.6:4.926, 0.7:5.025, 0.8:5.085, 0.9:5.116, 1:5.126 · transp 0:1, 0.405:0.087, 1:1 · color #457dff · rot -360..360 · Z -1 · Locked
- **Dots2** @Start — tex `9781687320` · Facing · LE 1 Br 20 · life 0.3..1 · EmitCount 40, delay 0.08, Rate 20 · speed 0..22.5 · spread 10,10 · drag 1 · size 0:0, 0.099:0.335±0.335, 0.201:0, 0.298:0.484±0.484, 0.414:0, 0.511:0.856±0.335, 0.617:0, 0.712:0.707±0.447, 0.844:0, 0.918:0.261±0.261, 1:0 · transp 0 · color #457dff · Z 0.35 · Locked
- Beam **Beam** — tex `15824238175` · Stretch len 3 speed 3 · width 0 > 2.812 · length 18.301 · seg 20 · LE 1 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #ff7a22 > #ff1515 · FaceCamera · Z 0.1
- Beam **Beam** — tex `15824184093` · Stretch len 3 speed 3 · width 0 > 4.219 · length 18.301 · seg 20 · LE 1 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #ff7a22 > #ff1515 · FaceCamera · Z -0.1
- Beam **Beam (2)** ×2 — tex `15824087323` · Stretch len 3 speed 2.5 · width 0 > 2.812 · length 18.301 · seg 20 · LE 1 Br 2 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #ff7a22 > #ff1515 · FaceCamera
- Beam **Beam** — tex `13703813488` · Stretch len 3 speed 1.5 · width 0 > 3.516 · length 18.301 · seg 20 · LE 1 Br 2 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #ff0000 · FaceCamera · Z -0.2
- Beam **Beam** — tex `13712010201` · Stretch len 3 speed 3 · width 0 > 3.516 · length 18.301 · seg 20 · LE 0 Br 2 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #ff9046 · FaceCamera · Z -0.2
- Beam **Beam (2)** ×2 — tex `13712010201` · Stretch len 3 speed 3 · width 0 > 3.516 · length 18.301 · seg 20 · LE 0 Br 2 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #000000 · FaceCamera · Z -0.2
- Beam **Beam** — tex `6091474388` · Stretch len 3 speed 5 · width 0 > 6.075 · length 18.301 · seg 20 · LE 1 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #ff7a22 > #ff1515 · FaceCamera · Z -0.1
- Beam **Beam** — tex `15824238175` · Stretch len 3 speed 3 · width 0 > 2.812 · length 18.301 · seg 20 · LE 1 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #2243ff · FaceCamera · Z 0.1
- Beam **Beam** — tex `15824184093` · Stretch len 3 speed 3 · width 0 > 4.219 · length 18.301 · seg 20 · LE 1 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #2197ff · FaceCamera · Z -0.1
- Beam **Beam** — tex `15824087323` · Stretch len 3 speed 2.5 · width 0 > 2.812 · length 18.301 · seg 20 · LE 1 Br 2 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #6996ff · FaceCamera
- Beam **Beam** — tex `15824087323` · Stretch len 3 speed 2.5 · width 0 > 2.812 · length 18.301 · seg 20 · LE 1 Br 2 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #2a7fff · FaceCamera
- Beam **Beam** — tex `13703813488` · Stretch len 3 speed 1.5 · width 0 > 3.516 · length 18.301 · seg 20 · LE 1 Br 2 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #0004ff · FaceCamera · Z -0.2
- Beam **Beam** — tex `13712010201` · Stretch len 3 speed 3 · width 0 > 3.516 · length 18.301 · seg 20 · LE 0 Br 2 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #457dff · FaceCamera · Z -0.2
- Beam **Beam** — tex `6091474388` · Stretch len 3 speed 5 · width 0 > 6.075 · length 18.301 · seg 20 · LE 1 · transp 0:0, 0.1:0.009, 0.2:0.042, 0.3:0.114, 0.4:0.257, 0.5:0.508, 0.6:0.753, 0.7:0.889, 0.8:0.959, 0.9:0.991, 1:1 · color #273dff · FaceCamera · Z -0.1
- Mesh **Head (2)** ×2 — SpecialMesh Head mesh `-` tex `none` scale 1.25,1.25,1.25 part #a3a2a5 Plastic transp 0
- SpotLight **SpotLight** — #ff6923 brightness 3 range 24
- SpotLight **SpotLight** — #315eff brightness 3 range 24

### 1:WORKSHOP/curse energy/R6#2/Left Arm
![[rvs_photo_0052.jpg|360]]
9 emitters, 23 beams · 2/9 one-shot (EmitCount) · ends about 2s

- **CursedEnergy1** @Attachment — tex `16263103935` (4x4 OneShot) · VelPar · LE 0 Br 4 · life 1..2 · Rate 2 · speed 0.01 · drag 4 · size 0:0.6±0.2, 0.1:0.665±0.2, 0.2:0.702±0.2, 0.3:0.728±0.2, 0.4:0.747±0.2, 0.5:0.761±0.2, 0.6:0.772±0.2, 0.7:0.781±0.2, 0.8:0.788±0.2, 0.9:0.794±0.2, 1:0.8±0.2 · transp 0:1, 0.086:0.469, 0.2:0.144, 0.297:0.069, 0.4:0.071, 0.5:0.122, 0.6:0.199, 0.7:0.312, 0.8:0.482, 0.9:0.727, 1:1 · color #32aef1 · rot -50..180 · Z 1 · Locked
- **CursedEnergy1** @Attachment — tex `14842257638` (4x4 OneShot) · VelPar · LE 0 Br 4 · life 1..2 · Rate 2 · speed 0.01 · drag 4 · size 0:0.6±0.2, 0.1:0.665±0.2, 0.2:0.702±0.2, 0.3:0.728±0.2, 0.4:0.747±0.2, 0.5:0.761±0.2, 0.6:0.772±0.2, 0.7:0.781±0.2, 0.8:0.788±0.2, 0.9:0.794±0.2, 1:0.8±0.2 · transp 0:1, 0.086:0.469, 0.2:0.144, 0.297:0.069, 0.4:0.071, 0.5:0.122, 0.6:0.199, 0.7:0.312, 0.8:0.482, 0.9:0.727, 1:1 · color #32aef1 · rot -50..180 · Locked
- **CursedEnergy2** @Attachment — tex `14842257638` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 6 · speed 0 · spread -1000,1000 · drag 1 · size 1 · transp 0 > 1 · color #32aef1 · rot -1000..1000 · Z 1.4
- **CursedEnergy3** @Left Arm(Part 1,2,1) — tex `16263103935` (4x4 OneShot) · VelPar · LE 0 Br 8 · life 0.4..1 · Rate 10 · speed 2 · drag 4 · size 0:0.4±0.1, 0.1:0.419±0.1, 0.2:0.436±0.1, 0.3:0.452±0.1, 0.4:0.469±0.1, 0.5:0.486±0.1, 0.6:0.505±0.1, 0.7:0.525±0.1, 0.8:0.547±0.1, 0.9:0.571±0.1, 1:0.6±0.1, 1:0.6±0.1 · transp 0:1, 0.086:0.469, 0.2:0.144, 0.297:0.069, 0.4:0.071, 0.5:0.122, 0.6:0.199, 0.7:0.312, 0.8:0.482, 0.9:0.727, 1:1 · color #32aef1 · rot -180..180 · Z 1.7 · Locked
- **CursedEnergy2** @Left Arm(Part 1,2,1) — tex `14842257638` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 6 · speed 0 · spread -1000,1000 · drag 1 · size 1 · transp 0 > 1 · color #32aef1 · rot -1000..1000 · Z 1
- **ParticleEmitter** @Left Arm(Part 1,2,1) — tex `13686383219` (4x4 OneShot) · FacingWorldUp · LE -0.5 Br 0 · life 0.9 · Rate 20 · speed 0.001 · spread 0,360 · drag 10 · acc 0,10,0 · size 0:0, 0.1:0.225, 0.2:0.376, 0.3:0.485, 0.4:0.568, 0.5:0.63, 0.6:0.677, 0.7:0.711, 0.8:0.734, 0.9:0.746, 1:0.75, 1:0.75 · transp 0:1, 0.161:0, 1:1 · color #32aef1 · Z -1 · squash 0:1±0.1, 0.1:1.009±0.1, 0.2:1.018±0.1, 0.3:1.026±0.1, 0.4:1.034±0.1, 0.5:1.043±0.1, 0.6:1.052±0.1, 0.7:1.062±0.1, 0.8:1.073±0.1, 0.9:1.086±0.1, 1:1.1±0.1, 1:1.1±0.1 · Locked
- **S2** @Left Arm(Part 1,2,1) — tex `13455668887` (4x4 OneShot) · Facing · LE 0.5 · life 1 · EmitCount 5, Rate 20 · speed 0.001 · spread 180,180 · drag 5 · acc 0,5,0 · size 0:0, 0.1:0.3, 0.2:0.501, 0.3:0.647, 0.4:0.757, 0.5:0.841, 0.6:0.903, 0.7:0.948, 0.8:0.978, 0.9:0.995, 1:1 · transp 0:0, 0.397:0, 1:1 · color #32aef1 · rot -180..180 · Z -1 · Locked
- **Smoke** @Left Arm(Part 1,2,1) — tex `11799607237` (8x8 OneShot startRandom) · Facing · LE 1 · life 0.8..1.2 · Rate 10 · speed 0.006 · spread 180,180 · drag 5 · size 0:1.688±0.562, 0.1:2.079±0.562, 0.2:2.357±0.562, 0.3:2.534±0.562, 0.4:2.645±0.562, 0.5:2.715±0.562, 0.6:2.759±0.562, 0.7:2.786±0.562, 0.8:2.802±0.562, 0.9:2.81±0.562, 1:2.812±0.562 · transp 0:1, 0.455:0, 1:1 · color #32aef1 · rot -360..360 · Z -0.4
- **Specs** @Left Arm(Part 1,2,1) — tex `14795103410` (4x4 OneShot) · Facing · LE 0.8 · life 0.3..0.8 · EmitCount 0, Rate 100 · speed 3 · drag 5 · size 0:0, 0.1:0.442, 0.2:0.583, 0.3:0.674, 0.4:0.738, 0.5:0.786, 0.6:0.821, 0.7:0.846, 0.8:0.862, 0.9:0.872, 1:0.875, 1:0.875 · transp 0 > 1 · color #32aef1 · rot -360..360 · Z 1 · Disc/Volume/Outward · Locked
- Beam **Beam01 (4)** ×4 — tex `10472974536` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0 Br 5 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #32aef1 · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (3)** ×3 — tex `11911000027` · Stretch len 0.75 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #32aef1 · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #32aef1 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `14919848175` · Stretch len 1 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 1 Br 5 · transp 0:1, 0.132:0, 0.42:0.75, 0.627:0.925, 1:1 · color #32aef1 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `13105633098` · Stretch len 2 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #32aef1 · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (2)** ×2 — tex `13712010449` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0.35 Br 0 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #32aef1 · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `11911000027` · Stretch len 0.75 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0.35 Br 4 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #32aef1 · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 5 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #32aef1 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `13712010449` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0 Br 0 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #32aef1 · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 2.014 > 3.222 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #32aef1 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 3 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #32aef1 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### 1:WORKSHOP/curse energy/R6#2/Right Arm
![[rvs_photo_0053.jpg|360]]
9 emitters, 23 beams · 2/9 one-shot (EmitCount) · ends about 2s

- **CursedEnergy1** @Attachment — tex `16263103935` (4x4 OneShot) · VelPar · LE 0 Br 4 · life 1..2 · Rate 2 · speed 0.01 · drag 4 · size 0:0.6±0.2, 0.1:0.665±0.2, 0.2:0.702±0.2, 0.3:0.728±0.2, 0.4:0.747±0.2, 0.5:0.761±0.2, 0.6:0.772±0.2, 0.7:0.781±0.2, 0.8:0.788±0.2, 0.9:0.794±0.2, 1:0.8±0.2 · transp 0:1, 0.086:0.469, 0.2:0.144, 0.297:0.069, 0.4:0.071, 0.5:0.122, 0.6:0.199, 0.7:0.312, 0.8:0.482, 0.9:0.727, 1:1 · color #32aef1 · rot -50..180 · Z 1 · Locked
- **CursedEnergy1** @Attachment — tex `14842257638` (4x4 OneShot) · VelPar · LE 0 Br 4 · life 1..2 · Rate 2 · speed 0.01 · drag 4 · size 0:0.6±0.2, 0.1:0.665±0.2, 0.2:0.702±0.2, 0.3:0.728±0.2, 0.4:0.747±0.2, 0.5:0.761±0.2, 0.6:0.772±0.2, 0.7:0.781±0.2, 0.8:0.788±0.2, 0.9:0.794±0.2, 1:0.8±0.2 · transp 0:1, 0.086:0.469, 0.2:0.144, 0.297:0.069, 0.4:0.071, 0.5:0.122, 0.6:0.199, 0.7:0.312, 0.8:0.482, 0.9:0.727, 1:1 · color #32aef1 · rot -50..180 · Locked
- **CursedEnergy2** @Attachment — tex `14842257638` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 6 · speed 0 · spread -1000,1000 · drag 1 · size 1 · transp 0 > 1 · color #32aef1 · rot -1000..1000 · Z 1.4
- **CursedEnergy2** @Right Arm(Part 1,2,1) — tex `14842257638` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 6 · speed 0 · spread -1000,1000 · drag 1 · size 1 · transp 0 > 1 · color #32aef1 · rot -1000..1000 · Z 1
- **ParticleEmitter** @Right Arm(Part 1,2,1) — tex `13686383219` (4x4 OneShot) · FacingWorldUp · LE -0.5 Br 0 · life 0.9 · Rate 20 · speed 0.001 · spread 0,360 · drag 10 · acc 0,10,0 · size 0:0, 0.1:0.225, 0.2:0.376, 0.3:0.485, 0.4:0.568, 0.5:0.63, 0.6:0.677, 0.7:0.711, 0.8:0.734, 0.9:0.746, 1:0.75, 1:0.75 · transp 0:1, 0.161:0, 1:1 · color #32aef1 · Z -1 · squash 0:1±0.1, 0.1:1.009±0.1, 0.2:1.018±0.1, 0.3:1.026±0.1, 0.4:1.034±0.1, 0.5:1.043±0.1, 0.6:1.052±0.1, 0.7:1.062±0.1, 0.8:1.073±0.1, 0.9:1.086±0.1, 1:1.1±0.1, 1:1.1±0.1 · Locked
- **S2** @Right Arm(Part 1,2,1) — tex `13455668887` (4x4 OneShot) · Facing · LE 0.5 · life 1 · EmitCount 5, Rate 20 · speed 0.001 · spread 180,180 · drag 5 · acc 0,5,0 · size 0:0, 0.1:0.3, 0.2:0.501, 0.3:0.647, 0.4:0.757, 0.5:0.841, 0.6:0.903, 0.7:0.948, 0.8:0.978, 0.9:0.995, 1:1 · transp 0:0, 0.397:0, 1:1 · color #32aef1 · rot -180..180 · Z -1 · Locked
- **Specs** @Right Arm(Part 1,2,1) — tex `14795103410` (4x4 OneShot) · Facing · LE 0.8 · life 0.3..0.8 · EmitCount 0, Rate 100 · speed 3 · drag 5 · size 0:0, 0.1:0.442, 0.2:0.583, 0.3:0.674, 0.4:0.738, 0.5:0.786, 0.6:0.821, 0.7:0.846, 0.8:0.862, 0.9:0.872, 1:0.875, 1:0.875 · transp 0 > 1 · color #32aef1 · rot -360..360 · Z 1 · Disc/Volume/Outward · Locked
- **Smoke** @Right Arm(Part 1,2,1) — tex `11799607237` (8x8 OneShot startRandom) · Facing · LE 1 · life 0.8..1.2 · Rate 10 · speed 0.006 · spread 180,180 · drag 5 · size 0:1.688±0.562, 0.1:2.079±0.562, 0.2:2.357±0.562, 0.3:2.534±0.562, 0.4:2.645±0.562, 0.5:2.715±0.562, 0.6:2.759±0.562, 0.7:2.786±0.562, 0.8:2.802±0.562, 0.9:2.81±0.562, 1:2.812±0.562 · transp 0:1, 0.455:0, 1:1 · color #32aef1 · rot -360..360 · Z -0.4
- **CursedEnergy3** @Right Arm(Part 1,2,1) — tex `16263103935` (4x4 OneShot) · VelPar · LE 0 Br 8 · life 0.4..1 · Rate 10 · speed 2 · drag 4 · size 0:0.4±0.1, 0.1:0.419±0.1, 0.2:0.436±0.1, 0.3:0.452±0.1, 0.4:0.469±0.1, 0.5:0.486±0.1, 0.6:0.505±0.1, 0.7:0.525±0.1, 0.8:0.547±0.1, 0.9:0.571±0.1, 1:0.6±0.1, 1:0.6±0.1 · transp 0:1, 0.086:0.469, 0.2:0.144, 0.297:0.069, 0.4:0.071, 0.5:0.122, 0.6:0.199, 0.7:0.312, 0.8:0.482, 0.9:0.727, 1:1 · color #32aef1 · rot -180..180 · Z 1.7 · Locked
- Beam **Beam01 (4)** ×4 — tex `10472974536` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0 Br 5 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #32aef1 · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (3)** ×3 — tex `11911000027` · Stretch len 0.75 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #32aef1 · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 3 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #32aef1 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `14919848175` · Stretch len 1 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 1 Br 5 · transp 0:1, 0.132:0, 0.42:0.75, 0.627:0.925, 1:1 · color #32aef1 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `13105633098` · Stretch len 2 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #32aef1 · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 2.014 > 3.222 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #32aef1 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (2)** ×2 — tex `13712010449` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0.35 Br 0 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #32aef1 · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #32aef1 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `11911000027` · Stretch len 0.75 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0.35 Br 4 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #32aef1 · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 5 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #32aef1 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `13712010449` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0 Br 0 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #32aef1 · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### 1:WORKSHOP/curse energy/R6/Left Arm
![[rvs_photo_0054.jpg|360]]
9 emitters, 23 beams · 2/9 one-shot (EmitCount) · ends about 2s

- **CursedEnergy1** @Attachment — tex `16263103935` (4x4 OneShot) · VelPar · LE 0 Br 4 · life 1..2 · Rate 2 · speed 0.01 · drag 4 · size 0:0.6±0.2, 0.1:0.665±0.2, 0.2:0.702±0.2, 0.3:0.728±0.2, 0.4:0.747±0.2, 0.5:0.761±0.2, 0.6:0.772±0.2, 0.7:0.781±0.2, 0.8:0.788±0.2, 0.9:0.794±0.2, 1:0.8±0.2 · transp 0:1, 0.086:0.469, 0.2:0.144, 0.297:0.069, 0.4:0.071, 0.5:0.122, 0.6:0.199, 0.7:0.312, 0.8:0.482, 0.9:0.727, 1:1 · color #f164c0 · rot -50..180 · Z 1 · Locked
- **CursedEnergy1** @Attachment — tex `14842257638` (4x4 OneShot) · VelPar · LE 0 Br 4 · life 1..2 · Rate 2 · speed 0.01 · drag 4 · size 0:0.6±0.2, 0.1:0.665±0.2, 0.2:0.702±0.2, 0.3:0.728±0.2, 0.4:0.747±0.2, 0.5:0.761±0.2, 0.6:0.772±0.2, 0.7:0.781±0.2, 0.8:0.788±0.2, 0.9:0.794±0.2, 1:0.8±0.2 · transp 0:1, 0.086:0.469, 0.2:0.144, 0.297:0.069, 0.4:0.071, 0.5:0.122, 0.6:0.199, 0.7:0.312, 0.8:0.482, 0.9:0.727, 1:1 · color #f164c0 · rot -50..180 · Locked
- **CursedEnergy2** @Attachment — tex `14842257638` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 6 · speed 0 · spread -1000,1000 · drag 1 · size 1 · transp 0 > 1 · color #f164c0 · rot -1000..1000 · Z 1.4
- **CursedEnergy3** @Left Arm(Part 1,2,1) — tex `16263103935` (4x4 OneShot) · VelPar · LE 0 Br 8 · life 0.4..1 · Rate 10 · speed 2 · drag 4 · size 0:0.4±0.1, 0.1:0.419±0.1, 0.2:0.436±0.1, 0.3:0.452±0.1, 0.4:0.469±0.1, 0.5:0.486±0.1, 0.6:0.505±0.1, 0.7:0.525±0.1, 0.8:0.547±0.1, 0.9:0.571±0.1, 1:0.6±0.1, 1:0.6±0.1 · transp 0:1, 0.086:0.469, 0.2:0.144, 0.297:0.069, 0.4:0.071, 0.5:0.122, 0.6:0.199, 0.7:0.312, 0.8:0.482, 0.9:0.727, 1:1 · color #f164c0 · rot -180..180 · Z 1.7 · Locked
- **CursedEnergy2** @Left Arm(Part 1,2,1) — tex `14842257638` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 6 · speed 0 · spread -1000,1000 · drag 1 · size 1 · transp 0 > 1 · color #f164c0 · rot -1000..1000 · Z 1
- **ParticleEmitter** @Left Arm(Part 1,2,1) — tex `13686383219` (4x4 OneShot) · FacingWorldUp · LE -0.5 Br 0 · life 0.9 · Rate 20 · speed 0.001 · spread 0,360 · drag 10 · acc 0,10,0 · size 0:0, 0.1:0.225, 0.2:0.376, 0.3:0.485, 0.4:0.568, 0.5:0.63, 0.6:0.677, 0.7:0.711, 0.8:0.734, 0.9:0.746, 1:0.75, 1:0.75 · transp 0:1, 0.161:0, 1:1 · color #f164c0 · Z -1 · squash 0:1±0.1, 0.1:1.009±0.1, 0.2:1.018±0.1, 0.3:1.026±0.1, 0.4:1.034±0.1, 0.5:1.043±0.1, 0.6:1.052±0.1, 0.7:1.062±0.1, 0.8:1.073±0.1, 0.9:1.086±0.1, 1:1.1±0.1, 1:1.1±0.1 · Locked
- **S2** @Left Arm(Part 1,2,1) — tex `13455668887` (4x4 OneShot) · Facing · LE 0.5 · life 1 · EmitCount 5, Rate 20 · speed 0.001 · spread 180,180 · drag 5 · acc 0,5,0 · size 0:0, 0.1:0.3, 0.2:0.501, 0.3:0.647, 0.4:0.757, 0.5:0.841, 0.6:0.903, 0.7:0.948, 0.8:0.978, 0.9:0.995, 1:1 · transp 0:0, 0.397:0, 1:1 · color #f164c0 · rot -180..180 · Z -1 · Locked
- **Smoke** @Left Arm(Part 1,2,1) — tex `11799607237` (8x8 OneShot startRandom) · Facing · LE 1 · life 0.8..1.2 · Rate 10 · speed 0.006 · spread 180,180 · drag 5 · size 0:1.688±0.562, 0.1:2.079±0.562, 0.2:2.357±0.562, 0.3:2.534±0.562, 0.4:2.645±0.562, 0.5:2.715±0.562, 0.6:2.759±0.562, 0.7:2.786±0.562, 0.8:2.802±0.562, 0.9:2.81±0.562, 1:2.812±0.562 · transp 0:1, 0.455:0, 1:1 · color #f164c0 · rot -360..360 · Z -0.4
- **Specs** @Left Arm(Part 1,2,1) — tex `14795103410` (4x4 OneShot) · Facing · LE 0.8 · life 0.3..0.8 · EmitCount 0, Rate 100 · speed 3 · drag 5 · size 0:0, 0.1:0.442, 0.2:0.583, 0.3:0.674, 0.4:0.738, 0.5:0.786, 0.6:0.821, 0.7:0.846, 0.8:0.862, 0.9:0.872, 1:0.875, 1:0.875 · transp 0 > 1 · color #f164c0 · rot -360..360 · Z 1 · Disc/Volume/Outward · Locked
- Beam **Beam01 (4)** ×4 — tex `10472974536` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0 Br 5 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #f164c0 · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (3)** ×3 — tex `11911000027` · Stretch len 0.75 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #f164c0 · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #f164c0 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `14919848175` · Stretch len 1 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 1 Br 5 · transp 0:1, 0.132:0, 0.42:0.75, 0.627:0.925, 1:1 · color #f164c0 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `13105633098` · Stretch len 2 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #f164c0 · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (2)** ×2 — tex `13712010449` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0.35 Br 0 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #f164c0 · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `11911000027` · Stretch len 0.75 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0.35 Br 4 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #f164c0 · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 5 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #f164c0 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `13712010449` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0 Br 0 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #f164c0 · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 2.014 > 3.222 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #f164c0 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 3 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #f164c0 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### 1:WORKSHOP/curse energy/R6/Right Arm
![[rvs_photo_0055.jpg|360]]
9 emitters, 23 beams · 2/9 one-shot (EmitCount) · ends about 2s

- **CursedEnergy1** @Attachment — tex `16263103935` (4x4 OneShot) · VelPar · LE 0 Br 4 · life 1..2 · Rate 2 · speed 0.01 · drag 4 · size 0:0.6±0.2, 0.1:0.665±0.2, 0.2:0.702±0.2, 0.3:0.728±0.2, 0.4:0.747±0.2, 0.5:0.761±0.2, 0.6:0.772±0.2, 0.7:0.781±0.2, 0.8:0.788±0.2, 0.9:0.794±0.2, 1:0.8±0.2 · transp 0:1, 0.086:0.469, 0.2:0.144, 0.297:0.069, 0.4:0.071, 0.5:0.122, 0.6:0.199, 0.7:0.312, 0.8:0.482, 0.9:0.727, 1:1 · color #f164c0 · rot -50..180 · Z 1 · Locked
- **CursedEnergy1** @Attachment — tex `14842257638` (4x4 OneShot) · VelPar · LE 0 Br 4 · life 1..2 · Rate 2 · speed 0.01 · drag 4 · size 0:0.6±0.2, 0.1:0.665±0.2, 0.2:0.702±0.2, 0.3:0.728±0.2, 0.4:0.747±0.2, 0.5:0.761±0.2, 0.6:0.772±0.2, 0.7:0.781±0.2, 0.8:0.788±0.2, 0.9:0.794±0.2, 1:0.8±0.2 · transp 0:1, 0.086:0.469, 0.2:0.144, 0.297:0.069, 0.4:0.071, 0.5:0.122, 0.6:0.199, 0.7:0.312, 0.8:0.482, 0.9:0.727, 1:1 · color #f164c0 · rot -50..180 · Locked
- **CursedEnergy2** @Attachment — tex `14842257638` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 6 · speed 0 · spread -1000,1000 · drag 1 · size 1 · transp 0 > 1 · color #f164c0 · rot -1000..1000 · Z 1.4
- **CursedEnergy2** @Right Arm(Part 1,2,1) — tex `14842257638` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 6 · speed 0 · spread -1000,1000 · drag 1 · size 1 · transp 0 > 1 · color #f164c0 · rot -1000..1000 · Z 1
- **ParticleEmitter** @Right Arm(Part 1,2,1) — tex `13686383219` (4x4 OneShot) · FacingWorldUp · LE -0.5 Br 0 · life 0.9 · Rate 20 · speed 0.001 · spread 0,360 · drag 10 · acc 0,10,0 · size 0:0, 0.1:0.225, 0.2:0.376, 0.3:0.485, 0.4:0.568, 0.5:0.63, 0.6:0.677, 0.7:0.711, 0.8:0.734, 0.9:0.746, 1:0.75, 1:0.75 · transp 0:1, 0.161:0, 1:1 · color #f164c0 · Z -1 · squash 0:1±0.1, 0.1:1.009±0.1, 0.2:1.018±0.1, 0.3:1.026±0.1, 0.4:1.034±0.1, 0.5:1.043±0.1, 0.6:1.052±0.1, 0.7:1.062±0.1, 0.8:1.073±0.1, 0.9:1.086±0.1, 1:1.1±0.1, 1:1.1±0.1 · Locked
- **S2** @Right Arm(Part 1,2,1) — tex `13455668887` (4x4 OneShot) · Facing · LE 0.5 · life 1 · EmitCount 5, Rate 20 · speed 0.001 · spread 180,180 · drag 5 · acc 0,5,0 · size 0:0, 0.1:0.3, 0.2:0.501, 0.3:0.647, 0.4:0.757, 0.5:0.841, 0.6:0.903, 0.7:0.948, 0.8:0.978, 0.9:0.995, 1:1 · transp 0:0, 0.397:0, 1:1 · color #f164c0 · rot -180..180 · Z -1 · Locked
- **Specs** @Right Arm(Part 1,2,1) — tex `14795103410` (4x4 OneShot) · Facing · LE 0.8 · life 0.3..0.8 · EmitCount 0, Rate 100 · speed 3 · drag 5 · size 0:0, 0.1:0.442, 0.2:0.583, 0.3:0.674, 0.4:0.738, 0.5:0.786, 0.6:0.821, 0.7:0.846, 0.8:0.862, 0.9:0.872, 1:0.875, 1:0.875 · transp 0 > 1 · color #f164c0 · rot -360..360 · Z 1 · Disc/Volume/Outward · Locked
- **Smoke** @Right Arm(Part 1,2,1) — tex `11799607237` (8x8 OneShot startRandom) · Facing · LE 1 · life 0.8..1.2 · Rate 10 · speed 0.006 · spread 180,180 · drag 5 · size 0:1.688±0.562, 0.1:2.079±0.562, 0.2:2.357±0.562, 0.3:2.534±0.562, 0.4:2.645±0.562, 0.5:2.715±0.562, 0.6:2.759±0.562, 0.7:2.786±0.562, 0.8:2.802±0.562, 0.9:2.81±0.562, 1:2.812±0.562 · transp 0:1, 0.455:0, 1:1 · color #f164c0 · rot -360..360 · Z -0.4
- **CursedEnergy3** @Right Arm(Part 1,2,1) — tex `16263103935` (4x4 OneShot) · VelPar · LE 0 Br 8 · life 0.4..1 · Rate 10 · speed 2 · drag 4 · size 0:0.4±0.1, 0.1:0.419±0.1, 0.2:0.436±0.1, 0.3:0.452±0.1, 0.4:0.469±0.1, 0.5:0.486±0.1, 0.6:0.505±0.1, 0.7:0.525±0.1, 0.8:0.547±0.1, 0.9:0.571±0.1, 1:0.6±0.1, 1:0.6±0.1 · transp 0:1, 0.086:0.469, 0.2:0.144, 0.297:0.069, 0.4:0.071, 0.5:0.122, 0.6:0.199, 0.7:0.312, 0.8:0.482, 0.9:0.727, 1:1 · color #f164c0 · rot -180..180 · Z 1.7 · Locked
- Beam **Beam01 (4)** ×4 — tex `10472974536` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0 Br 5 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #f164c0 · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (3)** ×3 — tex `11911000027` · Stretch len 0.75 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #f164c0 · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 3 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #f164c0 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `14919848175` · Stretch len 1 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 1 Br 5 · transp 0:1, 0.132:0, 0.42:0.75, 0.627:0.925, 1:1 · color #f164c0 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (4)** ×4 — tex `13105633098` · Stretch len 2 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #f164c0 · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 2.014 > 3.222 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #f164c0 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01 (2)** ×2 — tex `13712010449` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0.35 Br 0 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #f164c0 · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 4 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #f164c0 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `11911000027` · Stretch len 0.75 speed 1.5 · width 1.208 > 1.611 · length 4 · seg 8 · LE 0.35 Br 4 · transp 0:1, 0.126:0.842, 0.492:0.95, 1:1 · color #f164c0 · Z 0.1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `10652181274` · Stretch len 0.75 speed 1.5 · width 1.007 > 1.611 · length 4 · seg 8 · LE 0 Br 5 · transp 0:1, 0.184:0, 0.42:0.75, 0.627:0.925, 1:1 · color #f164c0 · Z 0.05 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Beam01** — tex `13712010449` · Stretch len 0.75 speed 1.2 · width 1.611 > 4.833 · length 4 · seg 8 · LE 0 Br 0 · transp 0:1, 0.048:0, 0.202:0, 0.234:0.331, 0.289:0.594, 0.37:0.844, 0.469:0.95, 0.632:1, 0.741:1, 0.881:1, 1:1 · color #f164c0 · Z 0.15 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### 1:WORKSHOP/FlameSword
![[rvs_photo_0056.jpg|360]]
4 emitters, 3 trails, 1 meshes · 4/4 one-shot (EmitCount) · ends about 5s

- **BloodDrip** @VFX(Part 0.5,0.3,3) — tex `16866150548` (8x8 OneShot) · VelPar · LE 0 Br 3 LI 0.5 · life 5 · EmitCount 0, Rate 10 · speed 0.001 · drag 25 · acc 0,-0.3,0 · size 0:0, 0.1:0.323, 0.2:0.627, 0.3:0.912, 0.4:1.174, 0.5:1.409, 0.6:1.615, 0.7:1.783, 0.8:1.909, 0.9:1.982, 1:2, 1:2 · transp 0 · color #550000 · squash -1 · Box/Surface/Outward · emitFace Bottom
- **BloodSplash1** @VFX(Part 0.5,0.3,3) — tex `16865899680` (4x4 OneShot) · VelPerp · LE -1 Br 5 LI 0.5 · life 1..3 · EmitCount 0, Rate 25 · speed 0.001 · spread -1000,1000 · size 0:0, 0.1:0.032, 0.2:0.063, 0.3:0.091, 0.4:0.117, 0.5:0.141, 0.6:0.161, 0.7:0.178, 0.8:0.191, 0.9:0.198, 1:0.2, 1:0.2 · transp 0 · color #550000 · rot -1000..1000 · Locked
- **BloodSplash2** @VFX(Part 0.5,0.3,3) — tex `16865902191` (4x4 OneShot) · VelPerp · LE -1 Br 5 LI 0.5 · life 1..3 · EmitCount 0, Rate 25 · speed 0.001 · spread -1000,1000 · size 0:0, 0.1:0.161, 0.2:0.314, 0.3:0.456, 0.4:0.587, 0.5:0.705, 0.6:0.807, 0.7:0.892, 0.8:0.954, 0.9:0.991, 1:1 · transp 0 · color #550000 · rot -1000..1000 · Locked
- **Smoke1** @VFX(Part 0.5,0.3,3) — tex `16867365247` (8x8 OneShot) · Facing · LE -1 Br 5 LI 0.5 · life 1 · EmitCount 0, Rate 1509 · speed 0.001 · spread -1000,1000 · size 0.3 · transp 1 > 0.9 · color #550000 · rot -1000..1000 · Z 1 · Locked
- Trail **Trail (3)** ×3 — tex `16892545697` · Stretch len 1 · life 0.5 · width 0.5 · widthScale 1 > 0 · minLen 0 · LE 0 Br 5 · transp 0 · color #550000 · FaceCamera
- Mesh **Handle** — SpecialMesh FileMesh mesh `rbxasset://fonts/sword.mesh` tex `rbxasset://textures/SwordTexture.png` scale 1,1,1 part #635f62 Plastic transp 0

### 1:WORKSHOP/FlameSword#2
![[rvs_photo_0057.jpg|360]]
5 emitters, 1 trails, 1 meshes, 1 lights · 5/5 one-shot (EmitCount) · ends about 1.75s

- **Spec1** @VFX(Part 0.5,0.3,3) — tex `8238126392` · Facing · LE 0 Br 3 · life 0.568..1.136 · EmitCount 15, Rate 45 · speed 0.5..1 · spread 1000,-1000 · drag 1 · size 0:0.372±0.311, 0.083:0.267±0.286, 0.131:0.395±0.273, 0.356:0.209±0.212, 0.414:0.442±0.194, 0.622:0.198±0.132, 0.676:0.477±0.113, 0.718:0.232±0.208, 0.77:0.174±0.081, 0.822:0.349±0.064, 0.845:0.148±0.167, 0.869:0.204±0.124, 0.894:0.093±0.227, 0.924:0.209±0.142, 0.942:0.093±0.098, 0.954:0.186±0.205, 0.965:0.065±0.258, 0.978:0.139±0.158, 0.995:0.084±0.007, 1:0 · transp 0:1, 0.099:0, 1:0 · color #ff6f55 · rot -360..360 · rotSpeed -30..30 · Z 1 · Box/Volume/Outward partial 0 · Locked
- **art** @VFX(Part 0.5,0.3,3) — tex `18369727963` (4x4 OneShot startRandom) · Facing · LE 0 Br 12 LI 0.05 · life 0.65..0.85 · EmitCount 4, Rate 150 · speed 0.001 · spread 1000,-1000 · drag 2 · size 0:0, 0.1:0.081, 0.2:0.157, 0.3:0.228, 0.4:0.293, 0.5:0.352, 0.6:0.404, 0.7:0.446, 0.8:0.477, 0.9:0.495, 1:0.5, 1:0.5 · transp 0.2±0.15 > 1 · color #f75737 · rot -1000..1000 · Z 0.3 · Locked
- **contrast** @VFX(Part 0.5,0.3,3) — tex `13013256540` (4x4 OneShot) · Facing · LE 0 Br 2 · life 0.75..1.75 · EmitCount 25, Rate 15 · speed 0.001 · spread 1000,-1000 · drag 3 · acc 0,5,0 · size 0:0, 0.1:0.161, 0.2:0.314, 0.3:0.456, 0.4:0.587, 0.5:0.705, 0.6:0.807, 0.7:0.892, 0.8:0.954, 0.9:0.991, 1:1 · transp 0:0.5±0.1, 0.78:0.506±0.06, 1:0.969±0.031 · color #000000 · rot -1000..1000 · rotSpeed -30..30 · Z 0.1
- **gaga** @VFX(Part 0.5,0.3,3) — tex `18369800560` (4x4 OneShot startRandom) · VelPar · LE 0 Br 15 LI 0.05 · life 0.65..0.85 · EmitCount 4, Rate 65 · speed 0.001 · spread 1000,-1000 · drag 3 · size 0:0, 0.1:0.161, 0.2:0.314, 0.3:0.456, 0.4:0.587, 0.5:0.705, 0.6:0.807, 0.7:0.892, 0.8:0.954, 0.9:0.991, 1:1 · transp 0 · color #f75737 · rot -1000..1000 · Z 0.3 · Locked
- **pinksmoke** @VFX(Part 0.5,0.3,3) — tex `13013256540` (4x4 OneShot) · Facing · LE 0 Br 7 LI 0.05 · life 1 · EmitCount 4, Rate 15 · speed 0.001 · spread -20,20 · drag 2 · acc 0,5,0 · size 0:0, 0.1:0.161, 0.2:0.314, 0.3:0.456, 0.4:0.587, 0.5:0.705, 0.6:0.807, 0.7:0.892, 0.8:0.954, 0.9:0.991, 1:1 · transp 0:0.069±0.037, 0.773:0.113±0.044, 1:1 · color 0:#f78b59, 0.128:#f78554, 0.238:#f7552d, 1:#f7552d · rot -360..360 · rotSpeed -70..70 · Z 0.4
- Trail **Trail** — tex `16892386886` · Stretch len 1 · life 0.15 · width 3.067 · widthScale 1 > 0 · minLen 0.1 · LE 0 Br 7 · transp 0 > 1 · color 0:#f78b59, 0.128:#f78554, 0.238:#f7552d, 1:#f7552d
- Mesh **Handle** — SpecialMesh FileMesh mesh `rbxasset://fonts/sword.mesh` tex `rbxasset://textures/SwordTexture.png` scale 1,1,1 part #635f62 Plastic transp 0
- PointLight **PointLight** — #ff953e brightness 5 range 8

### 1:WORKSHOP/Slash test
![[rvs_photo_0058.jpg|360]]
7 beams

- Beam **Left** — tex `12991508490` · Stretch len 1 speed 0 · width 10 > 10 · length 21 · curve 15,-15 · seg 500 · LE 1 Br 3 · transp 0 · color #2b1717 · FaceCamera · Z -2
- Beam **Right** — tex `12991508490` · Stretch len 1 speed 0 · width 10 > 10 · length 21 · curve 15,-15 · seg 500 · LE 1 Br 3 · transp 0 · color #2b1414 · FaceCamera · Z -2
- Beam **Main** — tex `12991508490` · Stretch len 1 speed 0 · width 10 > 10 · length 21 · curve 16,-16 · seg 500 · LE 0 · transp 0 · color #000000 · FaceCamera · Z -0.1
- Beam **Bright** — tex `8292854478` · Stretch len 1 speed 0 · width 10 > 10 · length 21 · curve 15,-15 · seg 500 · LE 1 Br 3 · transp 0:1, 0.098:0, 0.897:0, 1:1 · color #ffa1a1 · FaceCamera · Z 2
- Beam **MainNotFacing** — tex `12991508490` · Stretch len 1 speed 0 · width 10 > 10 · length 21 · curve 14,-14 · seg 500 · LE 0 Br 0 · transp 0 · color #000000
- Beam **MainNotFacingF** — tex `12991508490` · Stretch len 1 speed 0 · width 10 > 10 · length 21 · curve 16,-16 · seg 500 · LE 0 Br 0 · transp 0 · color #000000
- Beam **MainBehind** — tex `12991508490` · Stretch len 1 speed 0 · width 4 > 4 · length 21 · curve 14,-14 · seg 500 · LE 0 Br 10 · transp 0 · color #ff3939 · FaceCamera · Z 0.1


## 3d cube particle

### 3d cube particle
![[rvs_photo_0059.jpg|360]]
6 emitters · 6/6 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter (6)** ×6 @Attachment(ori 0,90,0) (6) — tex `75656009003043` (4x4 OneShot) · VelPerp · LE 0 Br 10 · life 1 · EmitCount 1, Rate 2 · speed 1 · size 0 > 1 · transp 0 > 1 · color #ff0000


## Air Vent

### Air Vent
![[rvs_photo_0060.jpg|360]]
1 emitters · 1/1 one-shot (EmitCount) · ends about 1s

- **Air Flow** @Air Vent(Part 0.001,7.79,8) — tex `17005865240` (4x4 Loop 6.4fps) · VelPar · LE 0 Br 100 · life 1 · EmitCount 35, Rate 1000 · speed 20 · size 2.625±0.2 > 0.2±0.2 · transp 0.996 · color #ffffff · rot 270 · Z 1 · squash 4 · Box/Surface/Outward · emitFace Right


## AnimationTrident

### AnimationTrident
![[rvs_photo_0061.jpg|360]]
11 emitters, 7 meshes · 10/11 one-shot (EmitCount) · ends about 3s

- **Wind** @Attachment — tex `15154476954` · VelPerp · LE 0 Br 3 · life 0.2..0.6 · EmitCount 6 · speed 5 · spread 15,15 · drag 11 · size 0:0±1, 0.1:1.832±1, 0.2:2.839±1, 0.3:3.571±1, 0.4:4.149±1, 0.5:4.621±1, 0.6:5.015±1, 0.7:5.345±1, 0.8:5.619±1, 0.9:5.84±1, 1:6±1 · transp 0:1, 0.118:0, 0.173:0.412, 0.279:0.744, 0.4:0.912, 0.607:0.981, 1:1 · color #ffffff · rot -360..360 · rotSpeed 300..600 · Disc/Volume/Outward partial 0
- **Wind2** @Attachment — tex `15021706755` · VelPerp · LE 0 Br 2 · life 0.1..0.3 · EmitCount 3 · speed -25..25 · spread 7,7 · drag 11 · size 0:0, 0.1:3.053, 0.2:4.732, 0.3:5.952, 0.4:6.915, 0.5:7.702, 0.6:8.358, 0.7:8.908, 0.8:9.364, 0.9:9.733, 1:10 · transp 0:0, 0.279:0.744, 0.4:0.912, 0.607:0.981, 1:1 · color #ffffff · rot -360..360 · rotSpeed 300..600 · Disc/Volume/Outward partial 0
- **extra** @Attachment(ori 0,-0,0) — tex `16638875175` (4x4 OneShot) · VelPerp · LE 0 Br 10 · life 0.2 · EmitCount 2 · speed 0.003 · spread 5,5 · size 0:0±1, 0.1:3.358±1, 0.2:5.205±1, 0.3:6.548±1, 0.4:7.606±1, 0.5:8.472±1, 0.6:9.194±1, 0.7:9.799±1, 0.8:10.301±1, 0.9:10.706±1, 1:11±1 · transp 0 · color #ffffff · rot -360..360 · Z 0.416 · Disc/Volume/Outward partial 35
- **Wind** @Attachment(ori 0,-0,0) — tex `15056130357` · VelPerp · LE 1 Br 0.5 · life 0.3..0.7 · EmitCount 3 · speed 0.001 · spread 30,30 · size 0:0±1, 0.1:3.358±1, 0.2:5.205±1, 0.3:6.548±1, 0.4:7.606±1, 0.5:8.472±1, 0.6:9.194±1, 0.7:9.799±1, 0.8:10.301±1, 0.9:10.706±1, 1:11±1 · transp 0:0, 0.148:0.531, 0.345:0.844, 0.65:0.956, 1:1 · color #ffffff · rot -360..360 · squash 0.3 · Disc/Volume/Outward partial 0
- **Shard** @Attachment(ori 0,-0,0) — tex `15602866664` · VelPar · LE 0 Br 0 · life 0.1 · EmitCount 3 · speed 46.234 · size 0:0, 0.049:6.75, 0.087:3.938, 1:0 · transp 0 · color #ffffff · rot 180 · Z 0.583 · squash 0:1, 0.527:-1.837, 1:-3 · Disc/Volume/Outward partial 35
- **Left** @Attachment(ori 0,-0,0) — tex `15038820436` · VelPar · LE 0.2 Br 0.3 · life 0.1..0.3 · EmitCount 3 · speed 55 · spread 15,15 · drag 8 · size 0:0±1, 0.1:1.527±1, 0.2:2.366±1, 0.3:2.976±1, 0.4:3.457±1, 0.5:3.851±1, 0.6:4.179±1, 0.7:4.454±1, 0.8:4.682±1, 0.9:4.866±1, 1:5±1 · transp 0:1, 0.07:0.762, 0.151:0.919, 1:1 · color #ffffff · rot 90 · squash 1 · Disc/Volume/Outward partial 25
- **ShockwaveWind** @Attachment(ori 0,-0,0) — tex `15619789118` (4x4 OneShot) · VelPerp · LE 0.1 Br 0.5 · life 0.5..2 · Rate 75 (off) · speed 1..8 · spread 3,3 · size 0:0, 0.1:2.768, 0.2:3.842, 0.3:4.294, 0.4:4.548, 0.5:4.71, 0.6:4.818, 0.7:4.893, 0.8:4.944, 0.9:4.978, 1:5 · transp 0:1, 0.082:0.919, 1:1 · color #ffffff · rot -360..360 · Disc/Volume/Outward partial 0
- **Upper** @Attachment(ori 0,-0,0) — tex `15347950050` (4x4 OneShot) · VelPar · LE 1 Br 25 · life 0.2 · EmitCount 3 · speed 55 · drag 40 · size 0:0, 0.1:2.768, 0.2:3.842, 0.3:4.294, 0.4:4.548, 0.5:4.71, 0.6:4.818, 0.7:4.893, 0.8:4.944, 0.9:4.978, 1:5 · transp 0:0, 0.466:0.838, 0.639:0.963, 1:1 · color #ffffff · Z 1.687 · squash 0.675 > -3 · Disc/Volume/Outward partial 0
- **Wind44** @Attachment(ori 0,-0,0) — tex `15602640682` · VelPerp · LE 0.2 Br 0.5 · life 0.548..3 · EmitCount 3 · speed 1 · spread 25,25 · drag 2 · size 0:0±1, 0.1:4.429±1, 0.2:6.148±1, 0.3:6.87±1, 0.4:7.277±1, 0.5:7.536±1, 0.6:7.709±1, 0.7:7.828±1, 0.8:7.91±1, 0.9:7.965±1, 1:8±1 · transp 0:1, 0.118:0, 0.173:0.412, 0.279:0.744, 0.4:0.912, 0.607:0.981, 1:1 · color #ffffff · rot -360..360 · rotSpeed 3..25 · Disc/Volume/Outward partial 0
- **Left16512** @Attachment(ori 0,-0,0) — tex `14945509165` (4x4 OneShot startRandom) · Facing · LE 0 Br 0.4 · life 0.4..2 · EmitCount 3 · speed 7.68..76.8 · spread 25,25 · drag 7.68 · size 0:0±1, 0.1:2.768±1, 0.2:3.842±1, 0.3:4.294±1, 0.4:4.548±1, 0.5:4.71±1, 0.6:4.818±1, 0.7:4.893±1, 0.8:4.944±1, 0.9:4.978±1, 1:5±1 · transp 0:1, 0.12:0.681, 1:1 · color #ffffff · rot -360..360 · Z 1
- **Left54** @Attachment(ori 0,-0,0) — tex `15619582736` (2x2 PingPong 0fps startRandom) · Facing · LE 0.2 Br 0.4 · life 0.4..2 · EmitCount 3 · speed 8..80 · spread 25,25 · drag 8 · size 0:0±1, 0.1:2.768±1, 0.2:3.842±1, 0.3:4.294±1, 0.4:4.548±1, 0.5:4.71±1, 0.6:4.818±1, 0.7:4.893±1, 0.8:4.944±1, 0.9:4.978±1, 1:5±1 · transp 0:1, 0.12:0.681, 1:1 · color #ffffff · rot -360..360 · Z -0.2
- Mesh **Head** — SpecialMesh Head mesh `-` tex `none` scale 1.25,1.25,1.25 part #af9483 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `16717499857` tex `17359966894` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `17661869551` tex `18280826645` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Head** — SpecialMesh Head mesh `-` tex `none` scale 1.25,1.25,1.25 part #a3a2a5 Plastic transp 0
- Mesh **Start** — SpecialMesh FileMesh mesh `16006576221` tex `16006587515` scale -0.071,-0.044,-0.071 part #f8f8f8 Plastic transp 0.05
- Mesh **Start2** — mesh `7430299023` tex `none` size 22.22,5.007,22.22 Neon #a2a2a2 transp 0.95 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **End** — SpecialMesh FileMesh mesh `16400939596` tex `none` scale 1.691,1.269,1.691 part #a3a2a5 Neon transp 1


## AriseBlue

### AriseBlue
![[rvs_photo_0062.jpg|360]]
23 emitters · 23/23 one-shot (EmitCount) · ends about 2s

- **Sparks3** @AriseBlue(Part 5,2,5) — tex `8114157061` · VelPar · LE 1 Br 5 · life 0.6..1.2 · EmitCount 25, Rate 35 · speed 25..60 · spread 35,35 · drag 7 · acc 0,50,0 · size 0:0, 0.133:0.5±0.5, 1:0 · transp 0 · color #2365ff · rot 90 · Z 2 · Box/Volume/Outward partial 0.7 · Locked
- **Sparks3** @AriseBlue(Part 5,2,5) — tex `16878191468` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.6..1.2 · EmitCount 25, Rate 35 · speed 25..60 · spread 35,35 · drag 7 · acc 0,50,0 · size 0:0, 0.133:0.5±0.5, 1:0 · transp 0 · color #2365ff · rot -360..360 · Z 2 · Box/Volume/Outward partial 0.7 · Locked
- **Fire2** @AriseBlue(Part 5,2,5) — tex `16846880120` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 10..45 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @AriseBlue(Part 5,2,5) — tex `16843373901` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 10..45 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire3** @AriseBlue(Part 5,2,5) — tex `16848303531` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 10..45 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire4** @AriseBlue(Part 5,2,5) — tex `16860424478` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 10..45 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @AriseBlue(Part 5,2,5) — tex `16843373901` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 20..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire2** @AriseBlue(Part 5,2,5) — tex `16846880120` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 20..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire3** @AriseBlue(Part 5,2,5) — tex `16848303531` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 20..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire4** @AriseBlue(Part 5,2,5) — tex `16860424478` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 20..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire2** @Part(Part 3,1,3) — tex `16846880120` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 10..35 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #335fff · rot 90 · Z 1.25 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire3** @Part(Part 3,1,3) — tex `16848303531` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 10..35 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #335fff · rot 90 · Z 1.25 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire4** @Part(Part 3,1,3) — tex `16860424478` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 10..35 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #335fff · rot 90 · Z 1.25 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @Part(Part 3,1,3) — tex `16843373901` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 10..35 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #335fff · rot 90 · Z 1.25 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @Part(Part 3,1,3) — tex `16843373901` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 5..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #335fff · rot 90 · Z 1.25 · squash 0.5 · Sphere/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire2** @Part(Part 3,1,3) — tex `16846880120` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 5..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #335fff · rot 90 · Z 1.25 · squash 0.5 · Sphere/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire3** @Part(Part 3,1,3) — tex `16848303531` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 5..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #335fff · rot 90 · Z 1.25 · squash 0.5 · Sphere/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire4** @Part(Part 3,1,3) — tex `16860424478` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 5..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #335fff · rot 90 · Z 1.25 · squash 0.5 · Sphere/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire1** @Attachment — tex `16877839414` (4x4 OneShot) · VelPerp · LE 0.8 Br 5 · life 0.7..1.4 · EmitCount 25, Rate 5 · speed 5..15 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.092:3.552±1.093, 0.155:4.481±1.159, 0.23:5.137±1.241, 0.3:5.301±1.312, 1:6.776±1.858 · transp 0 · color #2f71ff · rot -360..360 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @Attachment — tex `16877855636` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 0.7..1.4 · EmitCount 25, Rate 5 · speed 5..15 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.092:3.552±1.093, 0.155:4.481±1.159, 0.23:5.137±1.241, 0.3:5.301±1.312, 1:6.776±1.858 · transp 0 · color #000000 · rot -360..360 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @Attachment — tex `16877839414` (4x4 OneShot) · VelPerp · LE 0.8 Br 5 · life 0.7..1.4 · EmitCount 25, Rate 5 · speed 0.1 · spread 5,5 · drag 4 · size 0:0, 0.032:4.121±1.093, 0.077:6.056±1.159, 0.213:8.187±1.241, 0.392:9.727±1.312, 1:10.914±1.858 · transp 0 · color #2f71ff · rot -360..360 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @Attachment — tex `16877855636` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 0.7..1.4 · EmitCount 25, Rate 5 · speed 0.1 · spread 5,5 · drag 4 · size 0:0, 0.032:4.121±1.093, 0.077:6.056±1.159, 0.213:8.187±1.241, 0.392:9.727±1.312, 1:10.914±1.858 · transp 0 · color #000000 · rot -360..360 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @Attachment — tex `116732552719369` (4x4 OneShot) · Facing · LE 1 Br 5 · life 2 · EmitCount 25, Rate 0.5 · speed 0 · spread 15,15 · drag 4 · size 5 · transp 0:1, 0.23:0.838, 0.295:0, 0.494:0, 1:1 · color #335fff · Z 2 · Box/Volume/Outward partial 0.7 · Locked


## ArisePurple

### ArisePurple
![[rvs_photo_0063.jpg|360]]
23 emitters · 23/23 one-shot (EmitCount) · ends about 2s

- **Sparks3** @ArisePurple(Part 5,2,5) — tex `8114157061` · VelPar · LE 1 Br 5 · life 0.6..1.2 · EmitCount 25, Rate 35 · speed 25..60 · spread 35,35 · drag 7 · acc 0,50,0 · size 0:0, 0.133:0.5±0.5, 1:0 · transp 0 · color #8c66ff > #5500ff · rot 90 · Z 2 · Box/Volume/Outward partial 0.7 · Locked
- **Sparks3** @ArisePurple(Part 5,2,5) — tex `16878191468` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.6..1.2 · EmitCount 25, Rate 35 · speed 25..60 · spread 35,35 · drag 7 · acc 0,50,0 · size 0:0, 0.133:0.5±0.5, 1:0 · transp 0 · color #8c66ff > #5500ff · rot -360..360 · Z 2 · Box/Volume/Outward partial 0.7 · Locked
- **Fire2** @ArisePurple(Part 5,2,5) — tex `16846880120` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 10..45 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @ArisePurple(Part 5,2,5) — tex `16843373901` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 10..45 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire3** @ArisePurple(Part 5,2,5) — tex `16848303531` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 10..45 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire4** @ArisePurple(Part 5,2,5) — tex `16860424478` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 10..45 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @ArisePurple(Part 5,2,5) — tex `16843373901` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 20..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire2** @ArisePurple(Part 5,2,5) — tex `16846880120` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 20..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire3** @ArisePurple(Part 5,2,5) — tex `16848303531` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 20..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire4** @ArisePurple(Part 5,2,5) — tex `16860424478` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 65 · speed 20..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #000000 · rot 90 · Z 1 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire2** @Part(Part 3,1,3) — tex `16846880120` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 10..35 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #7d41ff · rot 90 · Z 1.25 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire3** @Part(Part 3,1,3) — tex `16848303531` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 10..35 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #7d41ff · rot 90 · Z 1.25 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire4** @Part(Part 3,1,3) — tex `16860424478` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 10..35 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #7d41ff · rot 90 · Z 1.25 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @Part(Part 3,1,3) — tex `16843373901` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 10..35 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #7d41ff · rot 90 · Z 1.25 · squash 0.5 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @Part(Part 3,1,3) — tex `16843373901` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 5..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #7d41ff · rot 90 · Z 1.25 · squash 0.5 · Sphere/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire2** @Part(Part 3,1,3) — tex `16846880120` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 5..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #7d41ff · rot 90 · Z 1.25 · squash 0.5 · Sphere/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire3** @Part(Part 3,1,3) — tex `16848303531` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 5..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #7d41ff · rot 90 · Z 1.25 · squash 0.5 · Sphere/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire4** @Part(Part 3,1,3) — tex `16860424478` (4x4 OneShot) · VelPar · LE 0.8 Br 5 · life 0.4..0.6 · EmitCount 25, Rate 25 · speed 5..25 · spread 25,180 · drag 5 · acc 0,10,0 · size 0:0, 0.139:1.202±1.202, 1:1.913±1.913 · transp 0 · color #7d41ff · rot 90 · Z 1.25 · squash 0.5 · Sphere/Volume/Outward partial 0.7 · Locked · emitFace Front
- **Fire1** @Attachment — tex `16877839414` (4x4 OneShot) · VelPerp · LE 0.8 Br 5 · life 0.7..1.4 · EmitCount 25, Rate 5 · speed 5..15 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.092:3.552±1.093, 0.155:4.481±1.159, 0.23:5.137±1.241, 0.3:5.301±1.312, 1:6.776±1.858 · transp 0 · color #7d41ff · rot -360..360 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @Attachment — tex `16877855636` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 0.7..1.4 · EmitCount 25, Rate 5 · speed 5..15 · spread 15,15 · drag 4 · acc 0,25,0 · size 0:0, 0.092:3.552±1.093, 0.155:4.481±1.159, 0.23:5.137±1.241, 0.3:5.301±1.312, 1:6.776±1.858 · transp 0 · color #000000 · rot -360..360 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @Attachment — tex `16877839414` (4x4 OneShot) · VelPerp · LE 0.8 Br 5 · life 0.7..1.4 · EmitCount 25, Rate 5 · speed 0.1 · spread 5,5 · drag 4 · size 0:0, 0.032:4.121±1.093, 0.077:6.056±1.159, 0.213:8.187±1.241, 0.392:9.727±1.312, 1:10.914±1.858 · transp 0 · color #7d41ff · rot -360..360 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @Attachment — tex `16877855636` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 0.7..1.4 · EmitCount 25, Rate 5 · speed 0.1 · spread 5,5 · drag 4 · size 0:0, 0.032:4.121±1.093, 0.077:6.056±1.159, 0.213:8.187±1.241, 0.392:9.727±1.312, 1:10.914±1.858 · transp 0 · color #000000 · rot -360..360 · Box/Volume/Outward partial 0.7 · Locked
- **Fire1** @Attachment — tex `116732552719369` (4x4 OneShot) · Facing · LE 1 Br 5 · life 2 · EmitCount 25, Rate 0.5 · speed 0 · spread 15,15 · drag 4 · size 5 · transp 0:1, 0.23:0.838, 0.295:0, 0.494:0, 1:1 · color #974cff · Z 2 · Box/Volume/Outward partial 0.7 · Locked


## Assets

### Assets/Meshes/Effects
_No photo: the meshes are 90% transparent and spread over ~300 studs; the same pack is photographed under ReplicatedStorage `Effects` (see [[reference vfx and settings]], Photos)._
31 emitters, 7 meshes · 31/31 one-shot (EmitCount) · ends about 1.25s

- **Rays2** @Hit1(Part 1.6,1.4,16) — tex `8708881616` · VelPar · LE 0.2 Br 4 · life 0.15..0.25 · EmitCount 25 · speed 24 · spread 5,5 · drag 1 · size 0:4±1, 0.1:4.526±1, 0.2:5.072±1, 0.3:5.619±1, 0.4:6.149±1, 0.5:6.645±1, 0.6:7.088±1, 0.7:7.462±1, 0.8:7.75±1, 0.9:7.935±1, 1:8±1 · transp 0:1, 0.2:0.256, 0.402:0, 0.658:0.067, 1:1 · color #fc6e08 > #fb0007 · rot -90 · Z 1 · squash 0:-2.101, 0.352:-0.492, 1:3
- **Rocks** @Hit1(Part 1.6,1.4,16) — tex `8402270315` · Facing · LE 0 · life 0.75..1 · EmitCount 18 · speed 64.108..96.162 · spread 65,65 · drag 3 · acc 0,-101.287,0 · size 0.812±0.401 > 0 · transp 0:1, 0.202:0.237, 0.399:0, 0.787:0.131, 1:1 · color #ffffff > #000000 · rot -360..360 · rotSpeed 50..120 · Z 2.003
- **Main Fire** @Hit1(Part 1.6,1.4,16) — tex `9448614737` · Facing · LE 0.5 Br 10 · life 0.15..0.3 · EmitCount 12 · speed 25 · spread 15,15 · drag 5 · size 4.169±1.257 > 10 · transp 0:1, 0.203:0.25, 0.4:0, 0.599:0, 0.803:0.269, 1:1 · color #ff480b > #ff140c · rot -360..360 · rotSpeed 5..10 · Z 2 · Locked
- **Explosion Smoke** @Hit1(Part 1.6,1.4,16) — tex `8731728937` (4x4 OneShot startRandom) · Facing · LE 0 · life 0.7..1 · EmitCount 80 · speed 5..35 · spread 12,12 · drag 4 · size 0:0.703±0.703, 0.1:3.411±0.703, 0.2:4.161±0.703, 0.3:4.595±0.703, 0.4:4.869±0.703, 0.5:5.046±0.703, 0.6:5.157±0.703, 0.7:5.222±0.703, 0.8:5.255±0.703, 0.9:5.268±0.703, 1:5.269±0.703 · transp 0:0.972, 0.092:0.584, 0.238:0, 0.553:0, 1:1 · color #353535 · rot -360..360 · rotSpeed -50..50 · Z 1 · Box/Volume/InAndOut · emitFace Right
- **Embed** @mid — tex `8030760338` · VelPar · LE 0.4 Br 2 · life 0.5..1 · EmitCount 25 · speed 30..75 · spread 65,65 · drag 4 · size 0:0.912, 0.355:2.834±1.378, 1:0 · transp 0 · color #000000 · rot 90 · Z 1.361
- **Line** @mid — tex `9685043954` · VelPar · LE 0.45 Br 10 · life 0.2..0.7 · EmitCount 10 · speed 13.489..67.444 · spread -90,-90 · size 0:1.699±0.415, 0.2:3.938±1.462, 0.746:0.909±0.246, 1:0 · transp 0:0, 0.398:0, 0.602:0, 0.797:0.269, 1:1 · color 0:#ff4f14, 0.459:#43030a, 1:#000000 · rot -90 · Z 1.349 · squash 1.275 > 1.538±0.173
- **Fire Burst** @mid — tex `9165496243` (4x4 OneShot startRandom) · Facing · LE 0 Br 10 LI 0.1 · life 0.4..0.55 · EmitCount 50 · speed 33.722..67.444 · spread 0,360 · drag 3 · size 0:1.042, 0.177:2.927±1.042, 0.386:4.53±1.042, 0.58:5.889±1.042, 0.787:7.353±1.634, 1:8.642±1.777 · transp 0:1, 0.091:0.228, 0.167:0.063, 0.319:0, 0.498:0, 0.776:0, 0.868:0.749, 1:1 · color 0:#550000, 0.389:#c60508, 1:#000000 · rot -360..360 · rotSpeed -80..120 · Z 1
- **Rays2** @mid — tex `8708881616` · VelPar · LE 0.2 Br 4 · life 0.2..0.3 · EmitCount 12 · speed 50 · spread 0,180 · drag 1 · size 0:5.625±0.225, 0.1:6.312±0.225, 0.2:6.998±0.225, 0.3:7.653±0.225, 0.4:8.256±0.225, 0.5:8.792±0.225, 0.6:9.25±0.225, 0.7:9.621±0.225, 0.8:9.896±0.225, 0.9:10.066±0.225, 1:10.125±0.225 · transp 0:1, 0.2:0.256, 0.402:0, 0.658:0.067, 1:1 · color #fc6e08 > #fb0007 · rot -90 · squash 0:-2.101, 0.359:-0.861, 1:0.054
- **Ground Shards** @mid — tex `9685043954` · VelPar · LE 0 · life 0.2..0.35 · EmitCount 35 · speed 45..80 · spread 0,180 · drag 3 · acc 0,15,0 · size 0:1, 0.1:1.391, 0.2:1.581, 0.3:1.673, 0.4:1.721, 0.5:1.752, 0.6:1.782, 0.7:1.818, 0.8:1.865, 0.9:1.925, 1:2 · transp 0:0, 0.476:0.099, 0.836:0.267, 1:1 · color #000000 · rot -90 · Z 0.305 · squash 0:1, 0.1:2.174, 0.2:2.744, 0.3:3.02, 0.4:3.163, 0.5:3.257, 0.6:3.346, 0.7:3.455, 0.8:3.596, 0.9:3.776, 1:4 · Box/Surface/Inward
- **Embed** @Hit2(Part 23.69,0.4,2.8) — tex `8030760338` · VelPar · LE 0.25 Br 3 · life 0.2..1 · EmitCount 25 · speed 10..50 · spread 45,0 · drag 1 · acc 0,-5,0 · size 0:0, 0.117:9.188±0.812, 1:0 · transp 0:0, 0.699:0, 1:1 · color #fc4d33 · rot 90 · Z 5 · squash 0:0, 0.527:3, 0.77:3, 1:-0.075
- **Ground Shards** @Hit2(Part 23.69,0.4,2.8) — tex `8030760338` · VelPar · LE 0 Br 3 · life 0.25..0.4 · EmitCount 5 · speed 40..70 · spread 45,0 · acc 0,-200,0 · size 0:0, 0.058:0.358, 0.42:0.945, 0.786:0.326, 1:0 · transp 0:0, 0.476:0.099, 0.763:0.287, 0.878:0.694, 1:1 · color #000000 · rot -90 · Z 2 · squash 3 · Box/Surface/Outward · velInherit -0.25
- **Fire Burst** @Hit2(Part 23.69,0.4,2.8) — tex `9165496243` (4x4 OneShot startRandom) · Facing · LE 0 Br 0 · life 0.4..0.7 · EmitCount 50 · speed 20..30 · spread 0,45 · drag 3 · acc 0,5,0 · size 0:1.042, 0.177:2.927±1.042, 0.352:5.309±1.042, 0.514:5.994±1.042, 0.727:6.938±0.657, 1:7.296±0.348 · transp 0:1, 0.131:0, 1:1 · color #000000 · rot -360..360 · rotSpeed -80..120 · Z 2.612 · Box/Volume/InAndOut · emitFace Front
- **Line** @Hit2(Part 23.69,0.4,2.8) — tex `9685043954` · VelPar · LE 0.45 Br 10 · life 0.3..0.6 · EmitCount 10 · speed 30..60 · spread 360,360 · drag 2 · acc 0,100,0 · size 0:0.456±0.415, 0.168:2.812±1.53, 1:0 · transp 0:0, 0.398:0, 0.602:0, 0.797:0.269, 1:1 · color 0:#ff4f14, 0.11:#fc5b08, 0.3:#43030a, 0.478:#240205, 1:#000000 · rot -90 · Z 1.349 · squash 1.275 > 2.062 · emitFace Left
- **Main Fire** @Hit2(Part 23.69,0.4,2.8) — tex `9448614737` · Facing · LE 0.5 Br 10 · life 0.25..0.5 · EmitCount 1 · speed 20..40 · spread 15,15 · drag 0.25 · acc 0,75,0 · size 0:1±1, 0.1:1.272±1.272, 0.2:1.707±1.707, 0.3:2.222±2, 0.4:2.768±2, 0.5:3.311±2, 0.6:3.824±2, 0.7:4.279±2, 0.8:4.65±2, 0.9:4.904±2, 1:5±2 · transp 0:1, 0.11:0.163, 0.4:0, 0.599:0, 0.695:0.444, 0.847:0.844, 1:1 · color #ff480b > #ff140c · rot -360..360 · rotSpeed 5..10 · Z 3 · velInherit 0.6 · emitFace Left
- **Rocks** @Hit2(Part 23.69,0.4,2.8) — tex `8402270315` · Facing · LE 0 · life 0.75..1 · EmitCount 10 · speed 100..150 · spread 65,65 · drag 5 · acc 0,-200,0 · size 0.875±0.562 > 0 · transp 0:1, 0.202:0.237, 0.399:0, 0.787:0.131, 1:1 · color #ffffff > #000000 · rot -360..360 · Z -2 · squash 0:0, 0.499:0.15±0.6, 1:0.075
- **BlackRay** @Hit2(Part 23.69,0.4,2.8) — tex `8708881616` · VelPar · LE 0 · life 0.2 · EmitCount 12 · speed -15..15 · spread 10,10 · drag 1 · size 0:6, 0.1:8.276, 0.2:9.339, 0.3:9.918, 0.4:10.259, 0.5:10.5, 0.6:10.741, 0.7:11.082, 0.8:11.661, 0.9:12.724, 1:15 · transp 0:0.338, 0.115:0, 0.402:0, 0.658:0.067, 0.902:0.356, 1:1 · color #1a000e · rot -90 · squash 0:-2.721, 0.263:-1.62, 0.584:-0.69, 1:-0.023 · Locked
- **Rays2** @Hit2(Part 23.69,0.4,2.8) — tex `8708881616` · VelPar · LE 0.3 Br 2 · life 0.1 · EmitCount 4 · speed 0.81 · size 0:3.24, 0.1:4.307, 0.2:4.851, 0.3:5.222, 0.4:5.546, 0.5:5.89, 0.6:6.306, 0.7:6.84, 0.8:7.541, 0.9:8.472, 1:9.72 · transp 0:1, 0.2:0.256, 0.402:0, 0.658:0.067, 1:1 · color #fb6032 · rot 90 · Z 4 · squash 0:-1.27, 0.587:-0.238, 1:0.713 · Box/Volume/Inward · Locked · emitFace Bottom
- **Rays2** @Hit2(Part 23.69,0.4,2.8) — tex `8708881616` · VelPerp · LE 1 Br 2 · life 0.1 · EmitCount 4 · speed 0.81 · size 0:3.24, 0.1:4.307, 0.2:4.851, 0.3:5.222, 0.4:5.546, 0.5:5.89, 0.6:6.306, 0.7:6.84, 0.8:7.541, 0.9:8.472, 1:9.72 · transp 0:1, 0.2:0.256, 0.402:0, 0.658:0.067, 1:1 · color #fb6032 · rot 90 · Z 5 · squash 0:-1.27, 0.587:-0.238, 1:0.338 · Box/Volume/Inward · Locked · emitFace Bottom
- **Rays2** @Hit2(Part 23.69,0.4,2.8) — tex `8708881616` · VelPar · LE 0 · life 0.15 · EmitCount 4 · speed 0.81 · drag 3 · size 0:6.48, 0.1:6.53, 0.2:6.649, 0.3:6.823, 0.4:7.047, 0.5:7.323, 0.6:7.654, 0.7:8.047, 0.8:8.511, 0.9:9.062, 1:9.72 · transp 0:1, 0.227:0.606, 0.402:0, 0.658:0.067, 1:1 · color #a3000f · rot 90 · Z 1 · squash 0:-1.419, 0.526:-0.783, 0.768:0.163, 1:0.45 · Box/Volume/Inward · Locked · emitFace Bottom
- **Rays2** @Hit3(Part 1,1,1) — tex `8708881616` · VelPar · LE 0.15 Br 4 · life 0.15..0.25 · EmitCount 15 · speed 10 · drag 1 · size 0:3±1, 0.1:5.505±1, 0.2:7.008±1, 0.3:8.173±1, 0.4:9.133±1, 0.5:9.94±1, 0.6:10.617±1, 0.7:11.172±1, 0.8:11.601±1, 0.9:11.889±1, 1:12±1 · transp 0:0.456, 0.402:0, 0.658:0.067, 0.866:0.375, 1:1 · color #fc6e08 > #fb0007 · rot -90 · squash 0:-0.825, 0.275:0.222, 1:1.063 · Disc/Surface/Outward partial 25
- **Shockwave** @Hit3(Part 1,1,1) — tex `9281308716` · VelPar · LE 0 Br 4 · life 0.2..0.35 · EmitCount 4 · speed 0.414 · spread 180,180 · drag 3 · size 0:8±1, 0.1:8.537±1, 0.2:9.939±1, 0.3:11.93±1, 0.4:14.277±1, 0.5:16.774±1, 0.6:19.231±1, 0.7:21.464±1, 0.8:23.295±1, 0.9:24.539±1, 1:25±1 · transp 0:1, 0.122:0, 0.401:0, 0.603:0, 0.798:0.24, 1:1 · color 0:#fb4908, 0.375:#270b01, 1:#000000 · rot -360..360 · Z 2 · Locked
- **Shockwave** @Hit3(Part 1,1,1) — tex `9802270863` · VelPar · LE 0.45 Br 2 · life 0.15 · EmitCount 4 · speed 0.45 · spread 180,180 · size 0:4±1, 0.1:8.72±1, 0.2:12.391±1, 0.3:15.72±1, 0.4:18.78±1, 0.5:21.583±1, 0.6:24.112±1, 0.7:26.327±1, 0.8:28.154±1, 0.9:29.463±1, 1:30±1 · transp 0:0, 0.143:0, 0.47:0.069, 0.671:0.281, 0.812:0.731, 0.915:0.972, 1:1 · color #000000 · rot -180..180 · Z 2
- **Shockwave360** @Hit3(Part 1,1,1) — tex `9802269879` · VelPerp · LE 0 Br 5 · life 0.15..0.25 · EmitCount 5 · speed 0.001 · spread 25,25 · size 0:8±1, 0.1:9.562±1, 0.2:11.132±1, 0.3:12.675±1, 0.4:14.15±1, 0.5:15.509±1, 0.6:16.703±1, 0.7:17.682±1, 0.8:18.408±1, 0.9:18.851±1, 1:19±1 · transp 0:0, 0.143:0, 0.329:0.061, 0.481:0.45, 0.73:0.812, 0.894:0.915, 1:1 · color #000000 · rot -180..180 · rotSpeed -20 · Z 0.315
- **Fire Burst** @Hit3(Part 1,1,1) — tex `9688790351` · Facing · LE 0.25 Br 10 LI 0.1 · life 0.4..0.55 · EmitCount 0, Rate 200 (off) · speed 50..90 · spread 0,360 · drag 3 · size 0:8±1, 0.1:9.995±1, 0.2:11.278±1, 0.3:12.239±1, 0.4:12.998±1, 0.5:13.607±1, 0.6:14.096±1, 0.7:14.477±1, 0.8:14.758±1, 0.9:14.936±1, 1:15±1 · transp 0:1, 0.091:0.228, 0.167:0.063, 0.319:0, 0.425:0.333, 0.53:0.414, 0.72:0.549, 0.868:0.749, 1:1 · color 0:#550000, 0.389:#c60508, 1:#000000 · rot -360..360 · rotSpeed -80..120 · Z 2 · emitFace Left
- **Line** @Hit3(Part 1,1,1) — tex `9685043954` · VelPar · LE 0.45 Br 10 · life 0.5..0.7 · EmitCount 25 · speed 30..60 · spread 360,360 · size 0:2.038±0.498, 0.203:4.804±1.754, 0.727:3.225±0.296, 1:0 · transp 0:0, 0.398:0, 0.602:0, 0.797:0.269, 1:1 · color 0:#ff4f14, 0.459:#43030a, 1:#000000 · rot -90 · Z 1.619 · squash 1.275 > 1.538±0.173
- **Main Fire** @Hit3(Part 1,1,1) — tex `9448614737` · Facing · LE 0.5 Br 10 · life 0.25..0.35 · EmitCount 15 · speed 30..70 · spread 360,360 · drag 5 · size 4.503±1.357 > 10.8 · transp 0:1, 0.085:0, 0.291:0.412, 0.521:0.419, 0.814:0.562, 1:1 · color #ff480b > #ff140c · rot -360..360 · rotSpeed 5..10 · Z 2.16 · Locked
- **Ring** @Hit3(Part 1,1,1) — tex `9448614737` · Facing · LE 0 Br 0.75 · life 0.4..0.6 · EmitCount 12 · speed 50..70 · spread 0,180 · drag 5 · size 0:4±1, 0.1:6.28±1, 0.2:7.746±1, 0.3:8.845±1, 0.4:9.712±1, 0.5:10.409±1, 0.6:10.966±1, 0.7:11.402±1, 0.8:11.723±1, 0.9:11.927±1, 1:12±1 · transp 0:0.525, 0.103:0.331, 0.277:0, 0.559:0, 0.76:0.15, 0.847:0.7, 1:1 · color 0:#610033, 0.68:#850042, 1:#b90004 · rot -360..360 · rotSpeed 15..50 · Z 1 · Locked · emitFace Right
- **Smoke** @Hit3(Part 1,1,1) — tex `9688769295` · Facing · LE 0.1 Br 5 LI 0.5 · life 0.8..1.25 · EmitCount 15 · speed 23.162..81.068 · spread 0,360 · drag 5 · size 2.779±2.779 > 9.554 · transp 0:1, 0.124:0.519, 0.54:0.613, 0.878:0.969, 1:1 · color 0:#848484, 0.373:#0b0b0b, 1:#000000 · rot -360..360 · rotSpeed 5..10 · Locked · emitFace Front
- **Ground Shards** @Hit3(Part 1,1,1) — tex `9685043954` · VelPar · LE 0 · life 0.2..0.35 · EmitCount 5 · speed 54..96 · spread 0,180 · drag 3 · size 0:1.2, 0.1:1.669, 0.2:1.898, 0.3:2.008, 0.4:2.065, 0.5:2.103, 0.6:2.138, 0.7:2.182, 0.8:2.238, 0.9:2.311, 1:2.4 · transp 0:0, 0.476:0.099, 0.836:0.267, 1:1 · color #000000 · rot -90 · Z 0.366 · squash 0:1, 0.1:2.174, 0.2:2.744, 0.3:3.02, 0.4:3.163, 0.5:3.257, 0.6:3.346, 0.7:3.455, 0.8:3.596, 0.9:3.776, 1:4 · Box/Surface/Inward · emitFace Right
- **Rays2** @Hit3(Part 1,1,1) — tex `8708881616` · VelPar · LE 0.2 Br 4 · life 0.2..0.3 · EmitCount 36 · speed 80 · spread 0,180 · drag 1 · size 0:6.75±0.27, 0.1:7.574±0.27, 0.2:8.398±0.27, 0.3:9.184±0.27, 0.4:9.907±0.27, 0.5:10.55±0.27, 0.6:11.1±0.27, 0.7:11.545±0.27, 0.8:11.875±0.27, 0.9:12.08±0.27, 1:12.15±0.27 · transp 0:1, 0.2:0.256, 0.402:0, 0.658:0.067, 1:1 · color #fc6e08 > #fb0007 · rot -90 · squash 0:-2.101, 0.359:-0.861, 1:0.054 · emitFace Left
- **Rocks** @Hit3(Part 1,1,1) — tex `8402270315` · Facing · LE 0 · life 0.75..1 · EmitCount 25 · speed 76.93..115.394 · spread 65,65 · drag 3 · acc 0,-121.544,0 · size 1.062±0.668 > 0 · transp 0:1, 0.202:0.237, 0.399:0, 0.787:0.131, 1:1 · color #ffffff > #000000 · rot -360..360 · rotSpeed 90..160 · Z 2.404
- Mesh **Slash1** — SpecialMesh FileMesh mesh `11176699764` tex `none` scale 2.5,1,2.5 part #a3a2a5 Neon transp 0.9
- Mesh **Slash3** — SpecialMesh FileMesh mesh `11251510879` tex `none` scale 3.5,2,3.5 part #a3a2a5 Neon transp 0.9
- Mesh **Slash2** — SpecialMesh FileMesh mesh `11223218282` tex `none` scale 2.5,1.5,2.5 part #a3a2a5 Neon transp 0.9
- Mesh **Slash33** — SpecialMesh FileMesh mesh `6581340889` tex `none` scale 15,114.568,15 part #a3a2a5 Plastic transp 0.9
- Mesh **Slash22** — SpecialMesh FileMesh mesh `11326621393` tex `none` scale -2,1.25,-2 part #a3a2a5 Limestone transp 0.9
- Mesh **Slash11** — SpecialMesh FileMesh mesh `6581340889` tex `none` scale 12,18.689,12 part #a3a2a5 Plastic transp 0.9
- Mesh **Slash3** — SpecialMesh FileMesh mesh `11251510879` tex `none` scale 3.5,2,3.5 part #a3a2a5 Neon transp 1

### Assets/Meshes/Model
![[rvs_photo_0065.jpg|360]]
37 emitters, 6 beams, 1 meshes · 37/37 one-shot (EmitCount) · ends about 1.98s

- **6** @Ground(ori 0,0,0) — tex `15612970009` · VelPerp · LE 0.1 Br 0.9 LI 0.35 · life 0.44..1.43 · EmitCount 9 · speed 30.541..36.094 · spread 0,180 · drag 6.86 · size 0:0.191±0.1, 0.224:1.354±0.4, 0.569:2.394±0.6, 1:3.242±0.8 · transp 0:1, 0.098:0, 0.2:0.5, 0.486:0.8, 1:1 · color #cccccc · rot -360..360 · rotSpeed -10..10 · Z 0.1 · TimeScale 0.85
- **12** @Ground(ori 0,0,0) — tex `15612970009` · Facing · LE 0.1 Br 0.9 LI 0.35 · life 0.44..1.43 · EmitCount 12 · speed 36.094..41.647 · spread 0,180 · drag 6.86 · size 0:0.224±0.1, 0.224:1.593±0.4, 0.569:2.816±0.6, 1:3.814±0.8 · transp 0:1, 0.125:0, 0.234:0.312, 0.56:0.819, 1:1 · color #cccccc · rot -360..360 · rotSpeed -10..10 · Z 0.1 · TimeScale 0.85
- **10** @Ground(ori 0,0,0) — tex `15740276373` (2x2 Random 0fps startRandom) · Facing · LE -1 Br 0.9 LI 0.35 · life 0.44..1.43 · EmitCount 10 · speed 36.094..41.647 · spread 0,180 · drag 6.86 · acc 0,5,0 · size 0:0, 0.1:0.128±0.075, 1:0 · transp 0 · color #e1e1e1 > #989898 · rot -360..360 · rotSpeed -10..10 · Z 0.1 · TimeScale 0.85
- **5** @Ground(ori 0,0,0) — tex `15755638596` · Facing · LE 0.1 Br 0.9 LI 0.35 · life 0.44..1.43 · EmitCount 5 · speed 36.094..41.647 · spread 0,180 · drag 6.86 · size 0:0.224±0.1, 0.224:1.593±0.4, 0.569:2.816±0.6, 1:3.814±0.8 · transp 0:1, 0.098:0, 0.141:0.519, 0.219:0.781, 0.341:0.869, 1:1 · color #868686 · rot -360..360 · rotSpeed -10..10 · Z 0.1 · TimeScale 0.85
- **4** @Ground(ori 0,0,0) — tex `15755836987` · VelPerp · LE 1 Br 0.9 LI 0.45 · life 0.5..0.8 · EmitCount 4 · speed 0.427..1.388 · spread -12.5,12.5 · drag 0.49 · size 0 > 6.93±3 · transp 0:1, 0.125:0, 1:1 · color #f2f2f2 > #000000 · rot -360..360 · rotSpeed 120..360 · Z 0.1
- **__3** @Ground(ori 0,0,0) — tex `15620313312` · VelPerp · LE 1 Br 15 LI 0.45 · life 0.4..1.001 · EmitCount 3 · speed 0.427..1.388 · spread -16,16 · drag 0.49 · size 0:0±3, 0.1:2.349±3, 0.2:4.465±3, 0.3:6.421±3, 0.4:8.244±3, 0.5:9.945±3, 0.6:11.535±3, 0.7:13.018±3, 0.8:14.398±3, 0.9:15.677±3, 1:16.859±3 · transp 0:1, 0.046:0, 0.128:0.275, 0.275:0.606, 0.49:0.794, 0.712:0.919, 1:1 · color #bababa > #252525 · rot -360..360 · rotSpeed 92.16..204.8 · Z 0.1
- **_3** @Ground(ori 0,0,0) — tex `15486083983` · VelPerp · LE 1 LI 0.45 · life 0.1..0.3 · EmitCount 3 · speed 0.427..1.388 · spread -16,16 · drag 0.49 · size 0:0±3, 0.1:2.088±3, 0.2:3.969±3, 0.3:5.708±3, 0.4:7.328±3, 0.5:8.841±3, 0.6:10.253±3, 0.7:11.571±3, 0.8:12.798±3, 0.9:13.935±3, 1:14.986±3 · transp 0:0, 0.093:0.225, 0.598:0.806, 1:1 · color #bababa > #252525 · rot -360..360 · rotSpeed 92.16..204.8 · Z 0.1
- **15** @Ground(ori 0,0,0) — tex `15612970009` · VelPerp · LE 0.1 Br 0.9 LI 0.35 · life 0.44..1.43 · EmitCount 15 · speed 25.425 · spread 0,180 · drag 6.86 · size 0:0, 0.234:1.266±0.413, 0.611:1.947±0.477, 1:2.568±0.5 · transp 0:1, 0.077:0, 0.117:0.237, 0.206:0.6, 0.347:0.787, 0.51:0.887, 1:1 · color #cccccc · rot 90 · Z 0.1 · squash 0.5 > 0.25 · TimeScale 0.85
- **Crescents** @Ground(ori 0,0,0) — tex `15426684133` · VelPerp · LE 1 Br 5 LI 0.45 · life 0.374..0.936 · EmitCount 3 · speed 0.427..1.388 · spread -16,16 · drag 0.49 · size 0:0±3, 0.1:2.088±3, 0.2:3.969±3, 0.3:5.708±3, 0.4:7.328±3, 0.5:8.841±3, 0.6:10.253±3, 0.7:11.571±3, 0.8:12.798±3, 0.9:13.935±3, 1:14.986±3 · transp 0:1, 0.046:0, 0.128:0.275, 0.598:0.806, 1:1 · color #bababa > #000000 · rot -360..360 · rotSpeed 184.32..409.6 · Z 0.1
- **Thick** @Ground(ori 0,0,0) — tex `15950732546` · VelPerp · LE 0.1 Br 0.9 LI 0.45 · life 0.189..0.425 · EmitCount 4 · speed 0.427..1.388 · spread -12.5,12.5 · drag 0.49 · size 0 > 9.366±3 · transp 0:0, 0.152:0.481, 0.45:0.787, 1:1 · color #f2f2f2 · rot -360..360 · rotSpeed 153.6..358.4 · Z 1.1
- **Impact** @Ground(ori 0,0,0) — tex `13366469414` · VelPerp · LE 1 Br 5 LI 0.45 · life 0.2 · EmitCount 1 · speed 0.427..1.388 · drag 0.49 · size 0 > 14.859±3 · transp 0:0, 0.093:0.225, 0.598:0.806, 1:1 · color #bababa > #252525 · rot -360..360 · Z 0.1
- **6** @Floor(Part 5,0.001,5) — tex `15932920704` · VelPar · LE 0 Br 0 · life 0.125..0.475 · EmitCount 6 · speed 6.799..28.331 · drag 4 · size 0:0, 0.1:0.745±0.868, 0.2:1.115±1, 0.3:1.345±1, 0.4:1.507±1, 0.5:1.63±1, 0.6:1.728±1, 0.7:1.807±1, 0.8:1.875±1, 0.9:1.933±1, 1:1.983±1 · transp 0:0, 0.107:0.287, 0.354:0.606, 0.693:0.838, 1:1 · color #ffffff · rot 90 · Z 2.11 · squash 1 > 2 · TimeScale 0.85
- **3** @Floor(Part 5,0.001,5) — tex `15933275229` · VelPar · LE 0 Br 7000 · life 0.125..0.325 · EmitCount 3 · speed 3.432..55.77 · drag 6 · size 0:4.268±1, 0.043:1.91±0.821, 0.113:1.012±0.7, 1:0 · transp 0 · color #ffffff · rot 90 · Z 2.11 · squash 1.7±0.3 > 2.7±0.3 · TimeScale 0.985
- **_10** @Dash(ori 6.25,0,0.001) — tex `15612970009` · Facing · LE 0.1 Br 0.9 LI 0.35 · life 0.44..1.43 · EmitCount 9 · speed 31.185..106.029 · spread 5,20 · drag 9.261 · size 0:0.991±0.25, 0.227:2.035±0.3, 0.443:2.552±0.4, 1:3.3±0.5 · transp 0:0, 0.094:0.206, 0.307:0.531, 0.602:0.775, 1:1 · color #cccccc · rot -360..360 · rotSpeed -10..10 · Z -0.792
- **_6** @Dash(ori 6.25,0,0.001) — tex `15612970009` · VelPar · LE 0.1 Br 0.9 LI 0.35 · life 0.44..1.43 · EmitCount 6 · speed 31.185..106.029 · spread 5,20 · drag 9.261 · size 0:0.758, 0.2:2.202, 0.3:2.694, 0.4:3.038, 0.5:3.288, 0.6:3.476, 0.7:3.616, 0.8:3.721, 0.9:3.797, 1:3.85 · transp 0:0, 0.094:0.206, 0.307:0.531, 0.602:0.775, 1:1 · color #cccccc · Z -0.792 · squash -0.5 > -1
- **__10** @Dash(ori 6.25,0,0.001) — tex `15740276373` (2x2 Random 0fps startRandom) · Facing · LE -1 Br 0.9 LI 0.35 · life 0.7..1.8 · EmitCount 10 · speed 13.2..92.4 · spread 15,20 · drag 4.8 · acc 0,-7,0 · size 0:0, 0.1:0.141±0.075, 1:0 · transp 0 · color #e1e1e1 > #989898 · rot -360..360 · rotSpeed -10..10 · Z -0.784
- **1** @Pierce(ori -6.25,0,0) — tex `16007998944` · VelPar · LE 1 Br 5 · life 0.3 · EmitCount 1 · speed 5 · size 0:0, 0.143:2.25, 0.647:4.562, 1:5 · transp 0:0, 0.325:0, 0.386:0.812, 1:1 · color #ffffff > #000000 · rot 90 · squash 0:0.5, 0.276:0.642, 0.438:1.639, 0.801:1.95, 1:2
- **__1** @Slash(ori -0,0,18) — tex `16009151649` (4x4 OneShot) · VelPerp · LE 1 Br 35 · life 0.35 · EmitCount 1 · speed 1 · size 0:2.91, 0.172:5.509, 0.422:7.638, 0.711:9.04, 1:9.632 · transp 0 · color #ffffff > #000000 · rot 120 · rotSpeed 500 · Z 0.01 · TimeScale 0.86
- **___1** @Slash(ori -0,0,18) — tex `16009151649` (4x4 OneShot) · VelPerp · LE 0 Br 0 · life 0.35 · EmitCount 1 · speed 1 · size 0:2.619, 0.172:4.958, 0.422:6.874, 0.711:8.136, 1:8.669 · transp 0 · color #ffffff > #000000 · rot 120 · rotSpeed 500 · TimeScale 0.86
- **After** @Slash(ori -0,0,18) — tex `13548576250` · VelPerp · LE 0 Br 0 · life 0.287 · EmitCount 1 · speed 1 · size 0:2.328, 0.172:4.407, 0.422:6.11, 0.711:7.232, 1:7.705 · transp 0 > 1 · color #ffffff > #000000 · rot -45 · rotSpeed 500 · Z 0.01 · TimeScale 0.86
- **SlashWind** @Slash(ori -0,0,18) — tex `16009567511` · VelPerp · LE 1 Br 15 · life 0.45..1.2 · EmitCount 4 · speed 1 · spread 10,10 · size 0:0±6, 0.1:3.434±6, 0.2:5.709±6, 0.3:7.465±6, 0.4:8.899±6, 0.5:10.104±6, 0.6:11.133±6, 0.7:12.023±6, 0.8:12.797±6, 0.9:13.473±6, 1:14.062±6 · transp 0:0, 0.058:0.325, 0.216:0.7, 0.398:0.875, 0.643:0.944, 1:1 · color #ffffff > #000000 · rot -360..360 · rotSpeed 90..270 · Z 0.01 · TimeScale 0.86
- **SlashWindHard** @Slash(ori -0,0,18) — tex `16009643467` · VelPerp · LE 1 Br 15 · life 0.3..0.6 · EmitCount 4 · speed 1 · spread 10,10 · size 0 > 10.5±3 · transp 0 > 1 · color #ffffff > #000000 · rot -360..360 · rotSpeed 600..1500 · Z 0.01 · TimeScale 0.86
- **SlashImpact** @Slash(ori -0,0,18) — tex `13350500478` (8x8 OneShot) · VelPerp · LE 1 Br 35 · life 0.1 · EmitCount 1 · speed 1 · size 6 > 9 · transp 0 · color #ffffff > #000000 · rot 180 · rotSpeed 500 · Z 0.01 · TimeScale 0.86
- **_7** @Skortch(ori -0,0,0.001) — tex `15612970009` · Facing · LE 0.1 Br 0.9 LI 0.35 · life 0.7..1.7 · EmitCount 7 · speed 5..25 · spread 25,25 · drag 8 · acc 0,-5,0 · size 0:0.634±0.5, 0.227:1.306±0.6, 0.443:1.632±0.8, 1:2.112±1 · transp 0:0, 0.094:0.206, 0.307:0.531, 0.602:0.775, 1:1 · color #cccccc · rot -360..360 · rotSpeed -25..25 · Z -0.792 · TimeScale 0.86
- **_5** @Skortch(ori -0,0,0.001) — tex `15612970009` · VelPar · LE 0.1 Br 0.9 LI 0.35 · life 0.7..1.7 · EmitCount 5 · speed 7.5..20 · spread 25,25 · drag 8 · size 0:0.634±0.5, 0.1:1.31±0.6, 0.443:1.632±0.8, 1:2.112±1 · transp 0:0, 0.094:0.206, 0.307:0.531, 0.602:0.775, 1:1 · color #cccccc · Z -0.792 · squash -0.5 > -1 · TimeScale 0.86
- **Sparks** @Skortch(ori -0,0,0.001) — tex `16009266206` · VelPar · LE 1 Br 10 · life 0.6..1 · EmitCount 6 · speed 5..20 · spread 25,25 · drag 2 · acc -5,-10,0 · size 0:3±0.5, 0.028:1.497±0.25, 0.082:0.671±0.125, 1:0 · transp 0 · color #ff5e00 · rot 90 · Locked · TimeScale 0.86
- **ImpactOut** @Hit(ori -0,0,0) — tex `16010349788` · VelPar · LE 1 · life 0.125 · EmitCount 1 · speed 0.007 · size 7.5 > 0 · transp 0:0, 0.685:0.006, 0.954:0.319, 1:1 · color #ffffff · rot 90 · Z 1 · squash 1.5 · TimeScale 0.86
- **Wisp** @Hit(ori -0,0,0) — tex `16010223310` · VelPar · LE 1 Br 15 · life 0.281..0.984 · EmitCount 7 · speed 5.273..58.008 · drag 4.5 · size 0:3.75±1, 0.1:1.25±0.5, 1:0 · transp 0 · color #ffffff · rot -360..360 · Z 1 · squash 0.5 > 1.5 · Box/Volume/InAndOut · TimeScale 0.86
- **Shards** @Hit(ori -0,0,0) — tex `16010204912` · VelPar · LE 1 Br 15 · life 0.703 · EmitCount 7 · speed 5.273..58.008 · drag 4.5 · size 0:3.75±1, 0.05:1.25±0.5, 1:0 · transp 0 · color #ffffff · rot -90 · Z 1 · squash 1 · Box/Volume/InAndOut · TimeScale 0.86
- **Flipbook** @Hit(ori -0,0,0) — tex `16010378085` (4x4 OneShot) · VelPar · LE 0 Br 3 · life 0.25 · EmitCount 1 · speed 0.007 · size 3.75 > 6.25 · transp 0:0, 0.685:0.006, 0.954:0.319, 1:1 · color #ffffff · rot 90 · Z 1 · squash 1.5 · TimeScale 0.86
- **Contrast** @Hit(ori -0,0,0) — tex `16010390262` · VelPar · LE -10 Br 0 LI -1 · life 0.2 · EmitCount 1 · speed 0.007 · size 0:10, 0.042:7.137, 0.155:5.727, 1:0 · transp 0:0, 0.685:0.006, 0.954:0.319, 1:1 · color #ffffff · rot 90 · Z 5 · squash 1.5 > 0.75 · TimeScale 0.86
- **DarkShards** @Hit(ori -0,0,0) — tex `16010204912` · VelPar · LE -1 Br 0 · life 0.281 · EmitCount 6 · speed 43.75..68.75 · drag 4.5 · size 0:8.871±1, 0.054:3.78±0.887, 0.2:1.25±0.5, 1:0 · transp 0 · color #ffffff · rot -90 · Z 1 · squash 2 · Box/Volume/InAndOut · TimeScale 0.86
- **Linger** @Hit(ori -0,0,0) — tex `16010661934` · VelPerp · LE 1 Br 5 · life 0.8 · EmitCount 1 · speed 0.013 · size 0:0, 0.096:3.064, 0.229:5.696, 0.67:7.661, 1:8.619 · transp 0:0, 0.085:0.287, 0.296:0.619, 0.57:0.831, 1:1 · color #ffffff > #000000 · rotSpeed -22.5
- **HitSmoke** @Hit(ori -0,0,0) — tex `16010690731` · Facing · LE 0.1 Br 0.9 LI 0.35 · life 0.3..0.7 · EmitCount 4 · speed 3.75..25 · spread 35,35 · drag 4.5 · size 0:0.759, 0.389:1.843±0.4, 0.756:2.46±0.56, 1:2.531±0.75 · transp 0:0, 0.086:0.275, 0.221:0.537, 0.413:0.738, 1:1 · color #ffffff · rot -360..360 · rotSpeed -10..10 · Z -0.792 · Locked
- **FlipbookContrast** @Hit(ori -0,0,0) — tex `16010698693` (4x4 OneShot) · VelPar · LE 0 Br 0 · life 0.25 · EmitCount 1 · speed 0.007 · size 1.25 > 6.25 · transp 0:0, 0.685:0.006, 0.954:0.319, 1:1 · color #ffffff · rot 180 · Z -1 · squash -2 · TimeScale 0.86
- **ImpactShards** @Hit(ori -0,0,0) — tex `16010204912` · VelPar · LE -5 Br 0 · life 0.125..0.375 · EmitCount 7 · speed 6.25..68.75 · drag 5 · size 0:7.5±1, 0.039:3.796±0.798, 0.138:1.518±0.5, 1:0 · transp 0 · color #ffffff · rot -90 · Z 1 · squash 1 · Box/Volume/InAndOut · TimeScale 0.86
- **__7** @Rocks(ori 31.197,-11.347,-3.177) — tex `15740276373` (2x2 Random 0fps startRandom) · Facing · LE -1 Br 0.9 LI 0.35 · life 0.7..1.8 · EmitCount 7 · speed 10..30 · spread 20,25 · drag 2 · acc 0,-7,0 · size 0:0, 0.1:0.1±0.05, 1:0 · transp 0 · color #e1e1e1 > #989898 · rot -360..360 · rotSpeed -10..10 · Z -0.784
- Beam **LeftBeam2, RightBeam2** ×2 — tex `16001866725` · Static len 50 speed 1 · width 10 > 3 · length 12.902 · seg 10 · LE 1 LI 0.01 · transp 0:1, 0.25:0.55, 1:1 · color #ffffff
- Beam **LeftBeam1, RightBeam1** ×2 — tex `16001877312` · Static len 25 speed 1 · width 5 > 1.5 · length 12.902 · seg 10 · LE 1 LI 0.01 · transp 0:1, 0.25:0.55, 1:1 · color #ffffff
- Beam **ImpactBeamL, ImpactBeamR** ×2 — tex `16010823598` · Wrap len 20 speed 4 · width 2 > 6 · length 8.796 · seg 10 · LE 1 Br 3 · transp 0:0, 0.102:0.275, 0.328:0.631, 0.59:0.856, 1:1 · color #ffffff
- Mesh **ShockPART** — SpecialMesh FileMesh mesh `16006576221` tex `16006587515` scale -0.033,-0.067,-0.033 part #a3a2a5 Plastic transp 0.03

### Assets/Spears
![[rvs_photo_0066.jpg|360]]
27 emitters, 1 beams, 9 meshes, 1 highlights · 0/27 one-shot (EmitCount) · ends about 0.5s

- **ParticleEmitter (9)** ×9 @7 parents — tex `17005851315` (4x4 OneShot) · Facing · LE 0 Br 15 · life 0.5 · Rate 45 · speed 0 · size 0 > 0.65±0.433 · transp 0 · color #ff557f · rot -360..360 · Z 2
- **ParticleEmitter (9)** ×9 @7 parents — tex `16878181512` · Facing · LE 0 Br 15 · life 0.5 · Rate 25 · speed 0 · size 0:0, 0.133:0.253±0.253, 1:0 · transp 0 · color #ff557f · rot -360..360 · Z 1
- **ParticleEmitter (9)** ×9 @7 parents — tex `16879808635` · Facing · LE 0 Br 5 · life 0.5 · Rate 25 · speed 0 · size 0:0, 0.133:0.253±0.253, 1:0 · transp 0 · color #ff557f · rot -360..360 · Z 1
- Beam **Beam** — tex `12781785184` · Stretch len 1.5 speed 1 · width 5 > 5 · length 13 · seg 10 · LE 0 · transp 0:1, 0.505:0.256, 1:1 · color #d249ff · FaceCamera
- Mesh **2** — mesh `8592133314` tex `none` size 2.049,0.448,16.527 Neon #ff557f transp 0
- Mesh **3** — mesh `8599506720` tex `none` size 1.638,0.697,17.15 Neon #ff557f transp 0
- Mesh **4** — mesh `8599572475` tex `none` size 2.656,0.505,17.256 Neon #ff557f transp 0
- Mesh **5** — mesh `8599591674` tex `none` size 2.084,0.486,16.703 Neon #ff557f transp 0
- Mesh **6** — mesh `8592105090` tex `none` size 0.945,0.506,16.029 Neon #ff557f transp 0
- Mesh **1** — mesh `8592160858` tex `none` size 2.211,0.561,16.849 Neon #ff557f transp 0
- Mesh **7** — mesh `8599805892` tex `none` size 0.999,0.438,10.982 Neon #ff557f transp 0
- Mesh **5** — mesh `8599591674` tex `none` size 2.084,0.486,16.703 Glass #000000 transp 0
- Mesh **5** — mesh `8599591674` tex `none` size 2.084,0.486,16.703 ForceField #db57ff transp 0.65
- Highlight — fill #ff0000 1, outline #9c62ff 0.8, AlwaysOnTop


## bc flat speedlines

### bc flat speedlines
![[rvs_photo_0067.jpg|360]]
3 beams

- Beam **top layer** — tex `69542617` · Stretch len 0.1 speed 0.1 · width 30 > 30 · length 35.389 · seg 10 · LE 1 LI 1 · transp 0 · color #ffffff · Z 0.1
- Beam **beam bg** — tex `225666521` · Stretch len 0.1 speed 0.3 · width 30 > 30 · length 35.389 · seg 10 · LE 0 Br 1.11 · transp 0 · color #a6ebff
- Beam **CLOUDS!!** — tex `105729076564505` · Stretch len 0.1 speed 0.1 · width 30 > 30 · length 35.389 · seg 10 · LE 1 LI 1 · transp 0 · color #ffffff · Z 0.1


## Be Ef Ex!!!

### Be Ef Ex!!!
![[rvs_photo_0068.jpg|360]]
9 emitters, 2 trails, 1 meshes · 7/9 one-shot (EmitCount) · ends about 0.5s

- **Flames** @Body(Part 2,2,3.4) — tex `74935460211256` (4x4 OneShot) · Facing · LE 1 · life 0.05..0.5 · EmitCount 150 · speed 0..100 · spread 5,-5 · drag 5 · size 0:0, 0.225:4.113, 1:5 · transp 0 · color #3150ff · rot -500..500 · emitFace Front
- **Flames** @Body(Part 2,2,3.4) — tex `126705326382272` (4x4 OneShot) · Facing · LE 1 · life 0.05..0.5 · EmitCount 150 · speed 0..100 · spread 5,-5 · drag 5 · size 0:0, 0.225:4.113, 1:5 · transp 0 · color #3150ff · rot -500..500 · emitFace Front
- **Flames** @Body(Part 2,2,3.4) — tex `124838352965960` (4x4 OneShot) · Facing · LE 1 Br 15 · life 0.05..0.5 · EmitCount 150 · speed 50..60 · spread 500,-500 · drag 5 · acc 0,0,-150 · size 0:0, 0.445:0.793±0.207, 1:0 · transp 0 · color #3150ff · rot -500..500 · Locked · emitFace Front
- **Specs** @Body(Part 2,2,3.4) — tex `107771150205809` · VelPar · LE 1 Br 15 · life 0.05..0.5 · EmitCount 150 · speed 50..60 · spread 500,-500 · drag 5 · acc 0,0,-150 · size 0:0, 0.445:0.793±0.207, 1:0 · transp 0 · color #3150ff · rot 90 · Locked · emitFace Front
- **Specs** @Body(Part 2,2,3.4) — tex `107771150205809` · VelPar · LE 1 Br 15 · life 0.05..0.5 · EmitCount 150 · speed 15..50 · spread 15,-15 · drag 5 · acc 0,0,-399.003 · size 0:0, 0.445:2.108±0.55, 1:0 · transp 0 · color #3150ff · rot 90 · Locked · emitFace Front
- **Specs** @Body(Part 2,2,3.4) — tex `138354783922318` · VelPar · LE 1 Br 15 · life 0.05..0.5 · EmitCount 150 · speed 15..50 · spread 150,-150 · drag 5 · acc 0,0,-399.003 · size 0:0, 0.445:2.108±0.55, 1:0 · transp 0 · color #3150ff · rot 90 · Locked · emitFace Front
- **Specs** @Body(Part 2,2,3.4) — tex `138354783922318` · VelPar · LE 1 Br 15 · life 0.05..0.5 · EmitCount 150 · speed 50..60 · spread 150,-150 · drag 5 · acc 0,0,-150 · size 0:0, 0.445:0.793±0.207, 1:0 · transp 0 · color #3150ff · rot 90 · Locked · emitFace Front
- **Waves** @Fx — tex `116986259932060` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.1..0.5 · Rate 150 (off) · speed 2.011..70.397 · spread 15,-15 · size 0:0, 0.157:6.242, 1:10.057 · transp 0:1, 0.28:1, 0.737:0, 1:1 · color #2c5aff · rot -500..500 · rotSpeed -1500..1500 · Z -0.01
- **Waves** @Fx — tex `98031615749036` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.1..0.5 · Rate 150 (off) · speed 2.011..70.397 · spread 15,-15 · size 0:0, 0.157:6.242, 1:10.057 · transp 0:1, 0.28:1, 0.737:0, 1:1 · color #2c5aff · rot -500..500 · rotSpeed -1500..1500 · Z -0.01
- Trail **Trail** — tex `99421661918040` · Stretch len 1 · life 0.2 · width 2 · widthScale 0:0, 0.187:0.163, 1:0 · minLen 0.1 maxLen 150 · LE 1 Br 5 · transp 0 · color #4c7cff · FaceCamera
- Trail **Trail** — tex `105715929641619` · Stretch len 1 · life 0.2 · width 2 · widthScale 0:0, 0.187:0.163, 1:0 · minLen 0.1 maxLen 150 · LE 1 Br 5 · transp 0 · color #4c7cff · FaceCamera
- Mesh **Trail Fx** — mesh `2978733208` tex `none` size 0.1,0.1,0.1 Plastic #a3a2a5 transp 1


## Beam Claw

### Beam Claw
![[rvs_photo_0069.jpg|360]]
20 beams

- Beam **black** — tex `118613370531472` · Stretch len 1 speed 0 · width 1.5 > 0.3 · length 7.455 · seg 100 · LE 0 Br 10 · transp 0:1, 0.11:0, 0.505:0, 0.976:0, 1:1 · color #000000 · FaceCamera
- Beam **blue** — tex `83108983635987` · Stretch len 1 speed 0 · width 1 > 1.5 · length 7.455 · seg 100 · LE 0 Br 10 · transp 0:1, 0.089:1, 0.505:0, 0.993:0, 1:1 · color #3542ff · FaceCamera · Z 0.001
- Beam **light blue** — tex `89185242534188` · Stretch len 1 speed 0 · width 1 > 0.8 · length 7.455 · seg 100 · LE 1 Br 10 · transp 0:1, 0.014:1, 0.505:0, 0.993:0, 1:1 · color #3542ff · FaceCamera · Z 0.002
- Beam **blue** — tex `135790432285434` · Stretch len 0.25 speed 0 · width 1 > 0.6 · length 7.455 · seg 100 · LE 1 Br 10 · transp 0:1, 0.505:0, 0.86:1, 1:1 · color #5487ff · FaceCamera · Z 0.003
- Beam **black** — tex `125449362531870` · Stretch len 1.125 speed 0 · width 1 > 0.5 · length 7.455 · seg 100 · LE 0 Br 10 · transp 0:1, 0.084:0, 0.505:0, 0.973:1, 1:1 · color #000000 · FaceCamera
- Beam **black** — tex `118613370531472` · Stretch len 1 speed 0 · width 1.5 > 0.3 · length 6.439 · curve 0,-4 · seg 100 · LE 0 Br 10 · transp 0:1, 0.11:0, 0.505:0, 0.976:0, 1:1 · color #000000 · FaceCamera
- Beam **blue** — tex `83108983635987` · Stretch len 1 speed 0 · width 1 > 1.5 · length 6.439 · curve 0,-4 · seg 100 · LE 0 Br 10 · transp 0:1, 0.089:1, 0.505:0, 0.993:0, 1:1 · color #3542ff · FaceCamera · Z 0.001
- Beam **light blue** — tex `89185242534188` · Stretch len 1 speed 0 · width 1 > 0.8 · length 6.439 · curve 0,-4 · seg 100 · LE 1 Br 10 · transp 0:1, 0.014:1, 0.505:0, 0.993:0, 1:1 · color #3542ff · FaceCamera · Z 0.002
- Beam **blue** — tex `135790432285434` · Stretch len 0.25 speed 0 · width 1 > 0.6 · length 6.439 · curve 0,-4 · seg 100 · LE 1 Br 10 · transp 0:1, 0.505:0, 0.86:1, 1:1 · color #5487ff · FaceCamera · Z 0.003
- Beam **black** — tex `125449362531870` · Stretch len 1.125 speed 0 · width 1 > 0.5 · length 6.439 · curve 0,-4 · seg 100 · LE 0 Br 10 · transp 0:1, 0.084:0, 0.505:0, 0.973:1, 1:1 · color #000000 · FaceCamera
- Beam **black** — tex `118613370531472` · Stretch len 1 speed 0 · width 1.5 > 0.3 · length 6.348 · curve 0,-8 · seg 100 · LE 0 Br 10 · transp 0:1, 0.11:0, 0.505:0, 0.976:0, 1:1 · color #000000 · FaceCamera
- Beam **blue** — tex `83108983635987` · Stretch len 1 speed 0 · width 1 > 1.5 · length 6.348 · curve 0,-8 · seg 100 · LE 0 Br 10 · transp 0:1, 0.089:1, 0.505:0, 0.993:0, 1:1 · color #3542ff · FaceCamera · Z 0.001
- Beam **light blue** — tex `89185242534188` · Stretch len 1 speed 0 · width 1 > 0.8 · length 6.348 · curve 0,-8 · seg 100 · LE 1 Br 10 · transp 0:1, 0.014:1, 0.505:0, 0.993:0, 1:1 · color #3542ff · FaceCamera · Z 0.002
- Beam **blue** — tex `135790432285434` · Stretch len 0.25 speed 0 · width 1 > 0.6 · length 6.348 · curve 0,-8 · seg 100 · LE 1 Br 10 · transp 0:1, 0.505:0, 0.86:1, 1:1 · color #5487ff · FaceCamera · Z 0.003
- Beam **black** — tex `125449362531870` · Stretch len 1.125 speed 0 · width 1 > 0.5 · length 6.348 · curve 0,-8 · seg 100 · LE 0 Br 10 · transp 0:1, 0.084:0, 0.505:0, 0.973:1, 1:1 · color #000000 · FaceCamera
- Beam **black** — tex `118613370531472` · Stretch len 1 speed 0 · width 1.5 > 0.3 · length 6.348 · curve 0,-6 · seg 100 · LE 0 Br 10 · transp 0:1, 0.11:0, 0.505:0, 0.976:0, 1:1 · color #000000 · FaceCamera
- Beam **blue** — tex `83108983635987` · Stretch len 1 speed 0 · width 1 > 1.5 · length 6.348 · curve 0,-6 · seg 100 · LE 0 Br 10 · transp 0:1, 0.089:1, 0.505:0, 0.993:0, 1:1 · color #3542ff · FaceCamera · Z 0.001
- Beam **light blue** — tex `89185242534188` · Stretch len 1 speed 0 · width 1 > 0.8 · length 6.348 · curve 0,-6 · seg 100 · LE 1 Br 10 · transp 0:1, 0.014:1, 0.505:0, 0.993:0, 1:1 · color #3542ff · FaceCamera · Z 0.002
- Beam **blue** — tex `135790432285434` · Stretch len 0.25 speed 0 · width 1 > 0.6 · length 6.348 · curve 0,-6 · seg 100 · LE 1 Br 10 · transp 0:1, 0.505:0, 0.86:1, 1:1 · color #5487ff · FaceCamera · Z 0.003
- Beam **black** — tex `125449362531870` · Stretch len 1.125 speed 0 · width 1 > 0.5 · length 6.348 · curve 0,-6 · seg 100 · LE 0 Br 10 · transp 0:1, 0.084:0, 0.505:0, 0.973:1, 1:1 · color #000000 · FaceCamera


## Beam Claw#2

### Beam Claw#2
![[rvs_photo_0070.jpg|360]]
Same layers as **Beam Claw**.


## Beam Claws

### Beam Claws
![[rvs_photo_0071.jpg|360]]
18 beams

- Beam **Beam100 (3)** ×3 — tex `9988507605` · Stretch len 1.625 speed 0 · width 5 > 5 · length 51.24 · seg 100 · LE 1 Br 10 · transp 0:1, 0.032:1, 0.499:0, 0.901:1, 1:1 · color #2d1eff · Z 0.002
- Beam **Beam100 (3)** ×3 — tex `18470709110` · Stretch len 1.625 speed 0 · width 5 > 5 · length 51.24 · seg 100 · LE 1 Br 10 · transp 0:1, 0.123:0, 0.499:0, 0.85:0, 1:1 · color #8859ff · Z 0.002
- Beam **Beam100 (3)** ×3 — tex `15939596990` · Stretch len 0.1 speed 0 · width 6 > 6 · length 51.24 · seg 100 · LE 0 Br 0 · transp 0:1, 0.123:0, 0.499:0, 0.85:0, 1:1 · color #000000
- Beam **Beam100 (2)** ×2 — tex `9988507605` · Stretch len 1.625 speed 0 · width 5 > 5 · length 50.905 · seg 100 · LE 1 Br 10 · transp 0:1, 0.032:1, 0.499:0, 0.901:1, 1:1 · color #2d1eff · Z 0.002
- Beam **Beam100 (2)** ×2 — tex `18470709110` · Stretch len 1.625 speed 0 · width 5 > 5 · length 50.905 · seg 100 · LE 1 Br 10 · transp 0:1, 0.123:0, 0.499:0, 0.85:0, 1:1 · color #8859ff · Z 0.002
- Beam **Beam100 (2)** ×2 — tex `15939596990` · Stretch len 0.1 speed 0 · width 6 > 6 · length 50.905 · seg 100 · LE 0 Br 0 · transp 0:1, 0.123:0, 0.499:0, 0.85:0, 1:1 · color #000000
- Beam **Beam100** — tex `9988507605` · Stretch len 1.625 speed 0 · width 5 > 5 · length 51.696 · seg 100 · LE 1 Br 10 · transp 0:1, 0.032:1, 0.499:0, 0.901:1, 1:1 · color #2d1eff · Z 0.002
- Beam **Beam100** — tex `18470709110` · Stretch len 1.625 speed 0 · width 5 > 5 · length 51.696 · seg 100 · LE 1 Br 10 · transp 0:1, 0.123:0, 0.499:0, 0.85:0, 1:1 · color #8859ff · Z 0.002
- Beam **Beam100** — tex `15939596990` · Stretch len 0.1 speed 0 · width 6 > 6 · length 51.696 · seg 100 · LE 0 Br 0 · transp 0:1, 0.123:0, 0.499:0, 0.85:0, 1:1 · color #000000


## BEAM03

### BEAM03
![[rvs_photo_0072.jpg|360]]
18 beams

- Beam **Beam (3)** ×3 — tex `96967786104441` · Stretch len 1 speed 0 · width 0 > 4 · length 14.328 · curve 10,-6.5 · seg 50 · LE 1 Br 1.5 · transp 0 · color #ff3810 · Z 0.1
- Beam **BeamUnder1 (3)** ×3 — tex `96967786104441` · Stretch len 1 speed 0 · width 0 > 7 · length 14.328 · curve 10,-6.5 · seg 50 · LE 0 Br 10 · transp 0 · color #ff3810 · FaceCamera · Z -0.1
- Beam **BeamFaceCam (3)** ×3 — tex `96967786104441` · Stretch len 1 speed 0 · width 0 > 4 · length 14.328 · curve 10,-6.5 · seg 50 · LE 1 Br 1.5 · transp 0 · color #ff3810 · FaceCamera · Z 0.1
- Beam **BeamUnderFaceCam1 (3)** ×3 — tex `96967786104441` · Stretch len 1 speed 0 · width 0 > 7 · length 14.328 · curve 10,-6.5 · seg 50 · LE 0 Br 10 · transp 0 · color #ff3810 · Z -0.1
- Beam **BeamUnderBlackFaceCam1 (3)** ×3 — tex `96967786104441` · Stretch len 1 speed 0 · width 0 > 5.5 · length 14.328 · curve 10,-6.5 · seg 50 · LE 0 Br 0 · transp 0 · color #ff3810
- Beam **BeamUnderBlack1 (3)** ×3 — tex `96967786104441` · Stretch len 1 speed 0 · width 0 > 5.5 · length 14.328 · curve 10,-6.5 · seg 50 · LE 0 Br 0 · transp 0 · color #ff3810 · FaceCamera


## bigslash

### bigslash/Move 3
![[rvs_photo_0073.jpg|360]]
66 emitters · 65/66 one-shot (EmitCount) · ends about 2s

- **15** @Shockwave2 — tex `9281305957` · VelPerp · LE 1 Br 20 · life 0.25..0.6 · EmitCount 6 · speed 0.003 · spread 10,10 · size 0:0±4.043, 0.1:11.838±4.043, 0.2:15.696±4.043, 0.3:18.221±4.043, 0.4:20.047±4.043, 0.5:21.415±4.043, 0.6:22.449±4.043, 0.7:23.219±4.043, 0.8:23.768±4.043, 0.9:24.118±4.043, 1:24.258±4.043 · transp 0:1, 0.251:0.9, 1:1 · color #ffffff · Z 4.549 · Locked
- **SlashE1** @Shockwave2 — tex `13805841956` (4x4 OneShot) · VelPerp · LE -1 Br 10 · life 0.1 · EmitCount 2 · speed 0.056 · size 0:20±12, 0.1:19.92±12, 0.2:19.84±12, 0.3:19.76±12, 0.4:19.68±12, 0.5:19.6±12, 0.6:19.52±12, 0.7:19.44±12, 0.8:19.36±12, 0.9:19.28±12, 1:19.2±12, 1:19.2±12 · transp 0:0, 0.753:0, 1:1 · color #ff3725 · rot 180 · rotSpeed -30 · Z 1 · Locked
- **Circ5** @Punch — tex `15825835111` · VelPerp · LE 1 · life 0.5 · EmitCount 1 · speed 0.001 · size 0:11.75, 0.1:9.02, 0.2:6.8, 0.3:4.992, 0.4:3.528, 0.5:2.36, 0.6:1.453, 0.7:0.78, 0.8:0.322, 0.9:0.068, 1:0 · transp 0:0.8, 0.1:0.873, 0.2:0.912, 0.3:0.939, 0.4:0.958, 0.5:0.973, 0.6:0.984, 0.7:0.991, 0.8:0.996, 0.9:0.999, 1:1 · color #ff631a · rot -360..360 · Locked
- **Circ2** @Punch — tex `15825614984` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.5 · EmitCount 1 · speed 0.001 · size 0:11.75, 0.1:9.02, 0.2:6.8, 0.3:4.992, 0.4:3.528, 0.5:2.36, 0.6:1.453, 0.7:0.78, 0.8:0.322, 0.9:0.068, 1:0 · transp 0 · color #ff631a · rot -360..360 · Locked
- **Circ3** @Punch — tex `15825676974` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.5 · EmitCount 2 · speed 0.001 · size 0:11.75, 0.1:9.02, 0.2:6.8, 0.3:4.992, 0.4:3.528, 0.5:2.36, 0.6:1.453, 0.7:0.78, 0.8:0.322, 0.9:0.068, 1:0 · transp 0 · color #ff631a · rot -360..360 · Locked
- **Circ4** @Punch — tex `15825792654` · VelPerp · LE 1 · life 0.5 · EmitCount 2 · speed 0.001 · size 0:11.75, 0.1:9.02, 0.2:6.8, 0.3:4.992, 0.4:3.528, 0.5:2.36, 0.6:1.453, 0.7:0.78, 0.8:0.322, 0.9:0.068, 1:0 · transp 0:0.5, 0.1:0.682, 0.2:0.779, 0.3:0.847, 0.4:0.896, 0.5:0.932, 0.6:0.959, 0.7:0.978, 0.8:0.991, 0.9:0.998, 1:1 · color #ff631a · rot -360..360 · Locked
- **Circ1** @Punch — tex `15825519468` · VelPerp · LE 0.5 · life 0.5 · EmitCount 1 · speed 0.001 · size 0:11.75, 0.1:9.02, 0.2:6.8, 0.3:4.992, 0.4:3.528, 0.5:2.36, 0.6:1.453, 0.7:0.78, 0.8:0.322, 0.9:0.068, 1:0 · transp 0:0, 0.1:0.005, 0.2:0.021, 0.3:0.051, 0.4:0.099, 0.5:0.173, 0.6:0.285, 0.7:0.457, 0.8:0.715, 0.9:0.941, 1:1 · color #ff631a · rot -360..360 · Locked
- **Impact** @Punch — tex `15851072150` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.222..0.244 · EmitCount 1 · speed 0.002 · size 0:9.593, 0.1:9.979, 0.2:10.343, 0.3:10.683, 0.4:10.996, 0.5:11.277, 0.6:11.523, 0.7:11.726, 0.8:11.878, 0.9:11.968, 1:11.991 · transp 0:1, 0.087:0.944, 0.182:0.85, 0.3:0.644, 0.412:0.212, 0.5:0.119, 0.592:0.188, 0.696:0.606, 0.82:0.844, 0.922:0.969, 1:1 · color #ffffff · rot -360..360 · Z 0.2 · Locked
- **Impact2** @Punch — tex `15851072150` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.222..0.244 · EmitCount 1 · speed 0.003 · size 0:14.389, 0.1:14.968, 0.2:15.514, 0.3:16.025, 0.4:16.494, 0.5:16.916, 0.6:17.284, 0.7:17.589, 0.8:17.817, 0.9:17.952, 1:17.986 · transp 0:1, 0.087:0.944, 0.182:0.85, 0.3:0.644, 0.412:0.212, 0.5:0.119, 0.592:0.188, 0.696:0.606, 0.82:0.844, 0.922:0.969, 1:1 · color #ffffff · rot -360..360 · Z 0.2 · Locked
- **Impact3** @Punch — tex `15851093567` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.222..0.244 · EmitCount 1 · speed 0.003 · size 0:14.389, 0.1:14.968, 0.2:15.514, 0.3:16.025, 0.4:16.494, 0.5:16.916, 0.6:17.284, 0.7:17.589, 0.8:17.817, 0.9:17.952, 1:17.986 · transp 0:1, 0.087:0.944, 0.182:0.85, 0.3:0.644, 0.412:0.212, 0.5:0.119, 0.592:0.188, 0.696:0.606, 0.82:0.844, 0.922:0.969, 1:1 · color #ffffff · rot -360..360 · Z 0.2 · Locked
- **Shockwave1** @Punch — tex `15851093567` (4x4 OneShot) · VelPerp · LE 1 · life 0.65 · EmitCount 3 · speed 0.001 · size 0:2.051, 0.1:12.206, 0.2:16.439, 0.3:19.215, 0.4:21.211, 0.5:22.695, 0.6:23.802, 0.7:24.612, 0.8:25.174, 0.9:25.514, 1:25.635 · transp 0:1, 0.233:0.606, 0.481:0.569, 0.639:0.806, 0.745:0.887, 0.84:0.925, 0.913:0.95, 1:1 · color #ff631a · rot 37..999 · Z -1 · Locked · velInherit 1
- **Shockwave2** @Punch — tex `10529371971` · VelPerp · LE 1 Br 0.005 · life 0.65 · EmitCount 1 · speed 0.001 · size 0:1.641, 0.1:9.765, 0.2:13.151, 0.3:15.372, 0.4:16.969, 0.5:18.156, 0.6:19.041, 0.7:19.689, 0.8:20.139, 0.9:20.411, 1:20.508 · transp 0:1, 0.233:0.606, 0.481:0.569, 0.639:0.806, 0.745:0.887, 0.84:0.925, 0.913:0.95, 1:1 · color #ff631a · rot 37..999 · Z -1 · Locked · velInherit 1
- **Smoke1** @Punch — tex `13410359900` (8x8 OneShot) · Facing · LE 0 Br 0.1 · life 1..2 · EmitCount 100 · speed 0.938..168.75 · spread 15,360 · drag 10 · acc 0,-12.5,31.25 · size 0:0, 0.07:5.801, 0.135:8.027, 0.347:8.789, 1:9.375 · transp 0:1, 0.178:0.944, 1:1 · color #ffffff · rot -360..360 · Z 1 · Locked
- **Smoke2** @Punch — tex `10357918337` · VelPerp · LE 0 Br 0.1 · life 0.4..0.6 · EmitCount 5 · speed 0.002 · spread -360,360 · drag 4 · size 0:0, 0.286:15.268, 0.42:19.408, 0.529:22.433, 0.694:24.857, 1:25.965 · transp 0:1, 0.27:0.881±0.019, 1:1 · color #ffffff · rot -360..360 · rotSpeed -35..35 · Z 0.7 · Locked
- **Fire** @Punch — tex `12693242441` (4x4 OneShot) · VelPar · LE 2 Br 2 · life 0.2..0.5 · EmitCount 15 · speed 187.5 · spread 65,65 · drag 20 · size 0:0, 0.102:7.675±1.7, 1:0 · transp 0.9 · color #ff5500 · rot 90 · squash 0:0, 0.22:0.412, 0.584:0.787, 1:3 · Locked
- **Fire2** @Punch — tex `12693242441` (4x4 OneShot) · VelPar · LE 2 Br 2 · life 0.2..0.5 · EmitCount 15 · speed 187.5..281.25 · spread 30,30 · drag 20 · size 0:0, 0.125:15.134±13.414, 1:0 · transp 0.9 · color #ff5500 · rot 80..100 · squash 0:0, 0.22:0.412, 0.595:0.825, 1:2.025 · Locked
- **Shockwave1** @Punch — tex `10529371971` · VelPerp · LE 1 Br 0.3 · life 0.65 · EmitCount 1 · speed 0.067 · size 0:0, 0.333:24.921, 0.667:34.666, 1:37.5 · transp 0:1, 0.233:0.606, 0.481:0.569, 0.639:0.806, 0.745:0.887, 0.84:0.925, 0.913:0.95, 1:1 · color #ffffff · rot 37..999 · Locked · velInherit 1
- **Circle1** @Punch — tex `13712004355` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.1 · EmitCount 2 · speed 0.025 · spread 360,-360 · size 12.5 · transp 0:1, 0.5:0, 1:1 · color #ff631a · Z 1 · Locked
- **Flare1** @Punch — tex `10598374841` · Facing · LE 1 Br 5 · life 0.1 · EmitCount 2 · speed 0.025 · spread 360,-360 · size 0:25, 0.7:25, 1:0 · transp 0:1, 0.5:0, 1:1 · color #ffffff · Z 1 · Locked
- **Particles** @Punch2 — tex `10205180639` · Facing · LE -100 Br 5 · life 0.3..0.5 · Rate 100 (off) · speed 0..126.562 · spread 180,0 · drag 5 · size 0:0, 0.319:4.746±2.272, 1:0 · transp 0.25 · color #ffffff · rot -360..360 · rotSpeed -360..360 · Locked
- **Ring** @Punch2 — tex `13841187088` (4x4 OneShot) · VelPerp · LE 0 Br 3 · life 0.25 · EmitCount 1 · speed 0.042 · drag 5 · size 12.129 > 21.094 · transp 0:1, 0.208:0.894, 0.497:0.869, 1:1 · color #ffffff · rot -180..180 · rotSpeed -10..10
- **center ring (1)** @Punch2 — tex `7083340510` · VelPerp · LE 1 Br 5.625 · life 0.4 · EmitCount 1 · speed 0.042 · size 0:0, 0.159:7.808, 0.484:9.067, 1:11.082 · transp 0:0, 0.611:0.275, 0.817:0.961, 1:1 · color #ffffff · rot -180..180 · rotSpeed -400..400 · Z 1 · Locked
- **Circ1** @Punch2 — tex `15825519468` · VelPerp · LE 0.5 · life 0.25 · EmitCount 1 · speed 0.001 · size 0:0, 0.1:6.958, 0.2:11.774, 0.3:15.254, 0.4:17.796, 0.5:19.635, 0.6:20.924, 0.7:21.772, 0.8:22.266, 0.9:22.483, 1:22.523 · transp 0:0, 0.1:0.005, 0.2:0.021, 0.3:0.051, 0.4:0.099, 0.5:0.173, 0.6:0.285, 0.7:0.457, 0.8:0.715, 0.9:0.941, 1:1 · color #ffffff · rot -360..360 · Locked
- **Circ2** @Punch2 — tex `15825614984` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.25 · EmitCount 1 · speed 0.001 · size 0:0, 0.1:6.888, 0.2:11.657, 0.3:15.101, 0.4:17.618, 0.5:19.439, 0.6:20.715, 0.7:21.555, 0.8:22.043, 0.9:22.259, 1:22.297 · transp 0 · color #ffffff · rot -360..360 · Locked
- **Circ3** @Punch2 — tex `15825676974` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.25 · EmitCount 2 · speed 0.001 · size 0:0, 0.1:7.654, 0.2:12.952, 0.3:16.779, 0.4:19.576, 0.5:21.599, 0.6:23.017, 0.7:23.95, 0.8:24.492, 0.9:24.732, 1:24.775 · transp 0 · color #ffffff · rot -360..360 · Locked
- **Circ4** @Punch2 — tex `15825792654` · VelPerp · LE 1 · life 0.25 · EmitCount 2 · speed 0.001 · size 0:0, 0.1:9.184, 0.2:15.542, 0.3:20.135, 0.4:23.491, 0.5:25.918, 0.6:27.62, 0.7:28.74, 0.8:29.391, 0.9:29.678, 1:29.73 · transp 0:0.5, 0.1:0.682, 0.2:0.779, 0.3:0.847, 0.4:0.896, 0.5:0.932, 0.6:0.959, 0.7:0.978, 0.8:0.991, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · Locked
- **Circ5** @Punch2 — tex `15825835111` · VelPerp · LE 1 · life 0.25 · EmitCount 1 · speed 0.001 · size 0:0, 0.1:5.445, 0.2:9.215, 0.3:11.938, 0.4:13.928, 0.5:15.367, 0.6:16.376, 0.7:17.04, 0.8:17.426, 0.9:17.596, 1:17.627 · transp 0:0.8, 0.1:0.873, 0.2:0.912, 0.3:0.939, 0.4:0.958, 0.5:0.973, 0.6:0.984, 0.7:0.991, 0.8:0.996, 0.9:0.999, 1:1 · color #ffffff · rot -360..360 · Locked
- **Smoke** @Punch2 — tex `13810617229` (2x2 OneShot) · VelPerp · LE 0 Br 3 · life 0.35 · EmitCount 3 · speed 0.042 · drag 5 · size 0:4.746, 0.126:9.229, 0.308:14.502, 0.585:18.721, 1:21.094 · transp 0:1, 0.208:0.894, 0.497:0.869, 1:1 · color #ffffff · rot -180..180 · rotSpeed -10..10
- **Flare1** @Punch2 — tex `10598374841` · Facing · LE 0 Br 5 · life 0.3 · EmitCount 2 · speed 0.01 · spread 360,-360 · size 0:10, 0.7:10, 1:0 · transp 0:1, 0.5:0, 1:1 · color #ffffff · Z 1 · Locked
- **Flare1** @Punch2 — tex `7216849325` · Facing · LE 1 Br 5 · life 0.07 · EmitCount 5 · speed 0.095 · spread 360,-360 · size 0:70.061, 0.701:71.417, 1:0 · transp 0:1, 0.5:0, 1:1 · color #ffffff · rot 30 · Z 2 · Locked
- **ParticleEmitter** @Punch3(Part 4,4,4) — tex `15540697602` (4x4 OneShot) · VelPar · LE 1 Br 2 · life 1..2 · EmitCount 60 · speed 75..750 · drag 20 · size 0:0, 0.258:6.328±1.115, 1:5.625±1.875 · transp 0.656 > 1 · color #ff631a · squash -10 · emitFace Right
- **whirl** @Punch3(Part 4,4,4) — tex `13084191700` (4x4 OneShot) · VelPerp · LE -5 Br 8 · life 0.5..1 · EmitCount 10 · speed 0..600 · drag 10 · size 0:9.492±3.797, 0.1:9.492±3.797, 0.2:9.492±3.797, 0.3:9.492±3.797, 0.4:9.492±3.797, 0.5:9.492±3.797, 0.6:9.492±3.797, 0.7:9.492±3.797, 0.8:9.492±3.797, 0.9:9.492±3.797, 1:9.492±3.797 · transp 0:1, 0.237:0, 0.696:0, 1:1 · color #ff6010 · rot 0..360 · rotSpeed 500 · Z 3 · Locked · emitFace Right
- **Flame s** @Punch3(Part 4,4,4) — tex `13145063652` (4x4 OneShot) · VelPar · LE -2 · life 0.5..1 · EmitCount 20 · speed 0..400 · drag 5 · size 0:0, 0.2:6, 1:3 · transp 0:1, 0.234:0, 0.75:0, 1:1 · color #ff8418 · Z 0.2 · squash -2 · Locked · emitFace Right
- **Flame s** @Punch3(Part 4,4,4) — tex `11794599322` (4x4 OneShot) · VelPar · LE -2 · life 0.5..1 · EmitCount 20 · speed 0..400 · drag 5 · size 0:0, 0.2:6, 1:3 · transp 0:1, 0.234:0, 0.75:0, 1:1 · color #ff8418 · Z 0.2 · Locked · emitFace Right
- **Flame s** @Punch3(Part 4,4,4) — tex `14496415643` (4x4 OneShot) · VelPar · LE -2 Br 5 · life 0.5..1 · EmitCount 30 · speed 0..400 · drag 5 · size 0:0, 0.2:6, 1:3 · transp 0:1, 0.234:0, 0.75:0, 1:1 · color #ff8418 · rot -1000..1000 · rotSpeed -100..100 · Z 0.2 · Locked · emitFace Right
- **Flame s** @Punch3(Part 4,4,4) — tex `12104767407` · VelPerp · LE -2 Br 5 · life 0.5..1 · EmitCount 30 · speed 0..400 · drag 5 · size 0:0, 0.2:6, 1:3 · transp 0:1, 0.234:0, 0.75:0, 1:1 · color #ff8418 · rot -1000..1000 · rotSpeed -360 · Z 0.2 · Locked · emitFace Right
- **Flame s** @Punch3(Part 4,4,4) — tex `13773336783` (4x4 OneShot) · VelPar · LE -2 Br 10 · life 0.5..1 · EmitCount 20 · speed 0..400 · drag 5 · size 0:0, 0.2:6, 1:3 · transp 0:1, 0.234:0, 0.75:0, 1:1 · color #ff4111 · rot -180..180 · Z 0.2 · Locked · emitFace Right
- **ParticleEmitter** @Attachment — tex `13700216973` · VelPerp · LE 1 · life 0.175..0.46 · EmitCount 8 · speed 6.336..117.349 · spread 15,15 · drag 3.456 · size 11.997 > 29.994±13.633 · transp 0:1, 0.502:0.906, 1:1 · color #ff631a · rot 0..360 · rotSpeed -1369.513..1369.513 · Locked
- **ParticleEmitter** @Attachment — tex `14789777643` (4x4 OneShot) · VelPerp · LE 1 · life 0.379..0.994 · EmitCount 15 · speed 4.401..81.493 · drag 3.456 · size 0:0, 0.123:6.75±2.283, 0.178:9.562±2.283, 0.236:12±2.283, 0.317:15.938±2.283, 0.379:17.812±2.283, 0.468:20.438±2.283, 0.557:22.688±2.283, 0.648:24.75±2.283, 0.736:26.25±2.283, 0.816:27±2.283, 0.884:27±2.283, 0.938:27±2.283, 1:27.188±2.283 · transp 0:1, 0.502:0.906, 1:1 · color #ff631a · rot 0..360 · Locked
- **ParticleEmitter (2)** ×2 @Attachment (2) — tex `13700216973` · VelPerp · LE 1 · life 0.175..0.46 · EmitCount 8 · speed 6.336..117.349 · spread 15,15 · drag 3.456 · size 11.997 > 29.994±13.633 · transp 0:1, 0.498:0.756, 1:1 · color #ff631a · rot 0..360 · rotSpeed -1369.513..1369.513 · Locked
- **Whirl** @Attachment — tex `14776719669` (8x8 OneShot) · VelPerp · LE 0.4 · life 0.5 · EmitCount 1 · speed 0.375 · size 18.75 · transp 0 · color #ff631a · Z 1
- **Circle1** @Attachment — tex `13712004355` (4x4 OneShot) · VelPerp · LE 1 Br 3 · life 0.15 · EmitCount 2 · speed 0.037 · spread 20,20 · size 18.75 · transp 0:1, 0.5:0, 1:1 · color #ff631a · Z 1 · Locked
- **Flare1** @Attachment — tex `10598374841` · VelPerp · LE 1 Br 3 · life 0.15 · EmitCount 2 · speed 0.037 · spread 20,20 · size 0:37.5, 0.7:37.5, 1:0 · transp 0:1, 0.5:0, 1:1 · color #ff631a · Z 1 · Locked
- **Fire** @Attachment — tex `12693242441` (4x4 OneShot) · VelPar · LE 2 Br 2 · life 0.15..0.45 · EmitCount 15 · speed 375 · spread 65,65 · drag 20 · size 0:0, 0.102:15.349±3.401, 1:0 · transp 0.9 · color #ff631a · rot 90 · squash 0:0, 0.22:0.412, 0.584:0.787, 1:3 · Locked
- **Fire2** @Attachment — tex `12693242441` (4x4 OneShot) · VelPar · LE 2 Br 2 · life 0.1..0.3 · EmitCount 15 · speed 375..562.5 · spread 30,30 · drag 20 · size 0:0, 0.125:30.267±26.828, 1:0 · transp 0.9 · color #ff631a · rot 80..100 · squash 0:0, 0.22:0.412, 0.595:0.825, 1:2.025 · Locked
- **Crescent5** @Attachment — tex `10316078099` · VelPerp · LE 0.3 Br 3 · life 0.3..0.8 · EmitCount 10 · speed 3.75..468.75 · spread 2,2 · drag 10 · size 0:0±3.75, 0.1:4.775±3.75, 0.2:8.427±3.75, 0.3:11.28±3.75, 0.4:13.523±3.75, 0.5:15.274±3.75, 0.6:16.615±3.75, 0.7:17.6±3.75, 0.8:18.269±3.75, 0.9:18.646±3.75, 1:18.75±3.75 · transp 0:1, 0.181:0.72, 1:1 · color #ff631a · rot -360..360 · rotSpeed -150..150 · Z 2 · Locked
- **Crescent4** @Attachment — tex `14939747257` · VelPerp · LE 0.3 Br 3 · life 0.3..0.8 · EmitCount 10 · speed 0.938..46.875 · spread 10,10 · drag 2 · size 0:0, 0.431:9.119±3.777, 1:14.434±3.508 · transp 0:1, 0.181:0.72, 1:1 · color #ff631a · rot -360..360 · rotSpeed -150..150 · Z 2 · Locked
- **Crescent3** @Attachment — tex `10316078099` · VelPerp · LE 0.3 Br 3 · life 0.3..0.8 · EmitCount 10 · speed 0.938..46.875 · spread 10,10 · drag 2 · size 0:0, 0.431:9.119±3.777, 1:14.434±3.508 · transp 0:1, 0.181:0.72, 1:1 · color #ff631a · rot -360..360 · rotSpeed -150..150 · Z 2 · Locked
- **Crescent2** @Attachment — tex `14939747257` · VelPerp · LE 0.3 Br 3 · life 0.3..0.8 · EmitCount 30 · speed 0.938..1.875 · spread 10,10 · drag 2 · size 0:0, 0.459:18.026±7.04, 1:27.647±8.703 · transp 0:1, 0.158:0.869, 1:1 · color #ff631a · rot -360..360 · rotSpeed -150..150 · Z 2 · Locked
- **Circ1** @Attachment — tex `15825519468` · VelPerp · LE 0.5 · life 0.5 · EmitCount 1 · speed 0.001 · size 0:0, 0.1:9.277, 0.2:15.699, 0.3:20.339, 0.4:23.728, 0.5:26.18, 0.6:27.899, 0.7:29.03, 0.8:29.688, 0.9:29.978, 1:30.03 · transp 0:0, 0.1:0.005, 0.2:0.021, 0.3:0.051, 0.4:0.099, 0.5:0.173, 0.6:0.285, 0.7:0.457, 0.8:0.715, 0.9:0.941, 1:1 · color #ffffff · rot -360..360 · Locked
- **Circ2** @Attachment — tex `15825614984` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.5 · EmitCount 1 · speed 0.001 · size 0:0, 0.1:9.184, 0.2:15.542, 0.3:20.135, 0.4:23.491, 0.5:25.918, 0.6:27.62, 0.7:28.74, 0.8:29.391, 0.9:29.678, 1:29.73 · transp 0 · color #ffffff · rot -360..360 · Locked
- **Circ3** @Attachment — tex `15825676974` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.5 · EmitCount 2 · speed 0.001 · size 0:0, 0.1:10.205, 0.2:17.269, 0.3:22.372, 0.4:26.101, 0.5:28.798, 0.6:30.689, 0.7:31.933, 0.8:32.657, 0.9:32.976, 1:33.033 · transp 0 · color #ffffff · rot -360..360 · Locked
- **Circ4** @Attachment — tex `15825792654` · VelPerp · LE 1 · life 0.5 · EmitCount 2 · speed 0.002 · size 0:0, 0.1:12.246, 0.2:20.723, 0.3:26.847, 0.4:31.321, 0.5:34.558, 0.6:36.826, 0.7:38.319, 0.8:39.188, 0.9:39.571, 1:39.64 · transp 0:0.5, 0.1:0.682, 0.2:0.779, 0.3:0.847, 0.4:0.896, 0.5:0.932, 0.6:0.959, 0.7:0.978, 0.8:0.991, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · Locked
- **Circ5** @Attachment — tex `15825835111` · VelPerp · LE 1 · life 0.5 · EmitCount 1 · speed 0.001 · size 0:0, 0.1:7.261, 0.2:12.287, 0.3:15.918, 0.4:18.57, 0.5:20.489, 0.6:21.834, 0.7:22.72, 0.8:23.235, 0.9:23.462, 1:23.502 · transp 0:0.8, 0.1:0.873, 0.2:0.912, 0.3:0.939, 0.4:0.958, 0.5:0.973, 0.6:0.984, 0.7:0.991, 0.8:0.996, 0.9:0.999, 1:1 · color #ffffff · rot -360..360 · Locked
- **Circ6** @Attachment — tex `15825519468` · VelPerp · LE 0.5 · life 0.7..1.5 · EmitCount 5 · speed 0..250 · drag 10 · size 0:0, 0.1:9.277, 0.2:15.699, 0.3:20.339, 0.4:23.728, 0.5:26.18, 0.6:27.899, 0.7:29.03, 0.8:29.688, 0.9:29.978, 1:30.03 · transp 0:0, 0.1:0.005, 0.2:0.021, 0.3:0.051, 0.4:0.099, 0.5:0.173, 0.6:0.285, 0.7:0.457, 0.8:0.715, 0.9:0.941, 1:1 · color #ffffff · rot -360..360 · Locked
- **firepink** @Attachment — tex `12693242441` (4x4 OneShot) · VelPar · LE -2 Br 5 · life 0.22..0.65 · EmitCount 15 · speed 160 · spread 65,65 · drag 20 · size 0:0, 0.097:14.118±5, 1:0 · transp 0 · color #ff5f02 · rot 90 · squash 0:0, 0.22:0.412, 0.584:0.787, 1:3
- **15** @Shockwave1 — tex `9281305957` · VelPerp · LE 1 Br 20 · life 0.25..0.6 · EmitCount 6 · speed 0.002 · spread 10,10 · size 0:0±2.695, 0.1:7.892±2.695, 0.2:10.464±2.695, 0.3:12.148±2.695, 0.4:13.364±2.695, 0.5:14.277±2.695, 0.6:14.966±2.695, 0.7:15.479±2.695, 0.8:15.845±2.695, 0.9:16.078±2.695, 1:16.172±2.695 · transp 0:1, 0.251:0.9, 1:1 · color #ffffff · Z 4.549 · Locked
- **SlashE1** @Shockwave1 — tex `13805841956` (4x4 OneShot) · VelPerp · LE -1 Br 10 · life 0.1 · EmitCount 2 · speed 0.042 · size 0:15±9, 0.1:14.94±9, 0.2:14.88±9, 0.3:14.82±9, 0.4:14.76±9, 0.5:14.7±9, 0.6:14.64±9, 0.7:14.58±9, 0.8:14.52±9, 0.9:14.46±9, 1:14.4±9, 1:14.4±9 · transp 0:0, 0.753:0, 1:1 · color #ff3725 · rot 180 · rotSpeed -30 · Z 1 · Locked
- **ToonLightning_Contrast** @Attachment — tex `13771592635` (4x4 OneShot) · VelPar · LE -1 Br 100 · life 1 · EmitCount 1 · speed 500 · drag 16 · size 20 · transp 0 · color #c1461d · rot 90 · Z 1 · squash 0:0, 0.1:1.011, 0.2:1.334, 0.3:1.542, 0.4:1.689, 0.5:1.797, 0.6:1.876, 0.7:1.933, 0.8:1.972, 0.9:1.994, 1:2, 1:2
- **Dots** @Move 3(Part 10,1,10) — tex `9781687320` · VelPar · LE 1 Br 25 · life 0.5..2 · EmitCount 100 · speed 0..400 · spread 5,5 · drag 5.5 · size 0:0, 0.099:0.441±0.441, 0.201:0, 0.298:0.637±0.637, 0.414:0, 0.511:1.127±0.441, 0.617:0, 0.712:0.931±0.588, 0.844:0, 0.918:0.343±0.343, 1:0 · transp 0 · color #ff2d11 · rot 90 · rotSpeed -360..360 · Z 2 · squash 0±1.259 > 0.481 · Locked
- **Fire** @Move 3(Part 10,1,10) — tex `13209151224` (4x4 OneShot startRandom) · Facing · LE 1 Br 5 · life 1..2 · EmitCount 100 · speed 0..400 · spread 5,5 · drag 5.5 · acc 0,0.8,0 · size 0:1.529±1.02, 0.197:1.726±1.096, 0.492:1.49±0.914, 1:0 · transp 0 · color #ff2d11 > #ff5500 · rot -360..360 · rotSpeed -15..15 · Z 2 · Disc/Volume/Outward partial 0 · Locked
- **Sparks1** @Move 3(Part 10,1,10) — tex `7994629137` · VelPar · LE 0.3 Br 20 · life 0.45..1 · EmitCount 25 · speed 0..400 · spread 5,5 · drag 5.5 · size 0:0, 0.126:3.843, 1:0 · transp 0.5 · color #ff5500 · Z 1.2 · Disc/Volume/Outward partial 2 · Locked
- **Embers** @Move 3(Part 10,1,10) — tex `9781687320` · VelPar · LE 1 Br 25 · life 0.5..2 · EmitCount 100 · speed 0..400 · spread 5,5 · drag 5.5 · size 0:0, 0.498:0.488±0.068, 0.9:0, 1:0 · transp 0 · color #ff2d11 · rot 90 · rotSpeed -360..360 · Z 2 · squash 0±1.259 > 0.481 · Locked
- **Smoke2** @Move 3(Part 10,1,10) — tex `14770932744` (2x2 OneShot startRandom) · Facing · LE 1 · life 0.8..1.2 · EmitCount 20 · speed 5..50 · spread 0,180 · drag 3 · acc 0,-5,0 · size 5±1.569 > 9.118±0.882 · transp 0.912 > 1 · color #ffffff · rot -180..180 · rotSpeed -30..30 · Z 1 · emitFace Left
- **Smoke1** @Move 3(Part 10,1,10) — tex `13410359900` (8x8 OneShot) · Facing · LE 0.1 Br 3 · life 1..2 · EmitCount 50 · speed 1..90 · spread 15,360 · drag 5 · acc 0,-4,0 · size 0:0, 0.07:6.188, 0.135:8.562, 0.347:9.375, 1:10 · transp 0:1, 0.178:0.944, 1:1 · color #6d6d6d · rot -360..360 · Z 1 · Locked · emitFace Front

### bigslash/Part
![[rvs_photo_0074.jpg|360]]
1 emitters · 1/1 one-shot (EmitCount) · ends about 1s

- **Smoke** @Attachment — tex `12350056117` (4x4 OneShot) · Facing · LE 0.5 · life 1 · EmitCount 50 · speed 160..640 · spread 5,30 · drag 12 · size 0:8, 0.1:8.639, 0.2:9.244, 0.3:9.809, 0.4:10.329, 0.5:10.799, 0.6:11.21, 0.7:11.551, 0.8:11.807, 0.9:11.961, 1:12 · transp 0:1, 0.446:0.925, 1:1 · color #ffffff · rot -180..180 · rotSpeed -20..20 · Z 1 · Locked

### bigslash/Part#2
![[rvs_photo_0075.jpg|360]]
55 emitters · 55/55 one-shot (EmitCount) · beats 0.3s×55 · ends about 2.8s

- **Slash2** @SlashMark(ori -45,0,0) — tex `8030734851` · VelPar · LE 0.5 Br 10 LI 0.5 · life 1..2 · EmitCount 40, delay 0.3 · speed 0..300 · spread 5,0 · drag 10 · size 0:0, 0.3:4.125±0.88, 0.716:3.375±0.512, 1:0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90 · Box/Volume/InAndOut
- **Flare1** @SlashMark(ori -45,0,0) — tex `10598374841` · Facing · LE 1 Br 10 · life 0.08 · EmitCount 2, delay 0.3 · speed 0.075 · spread 20,20 · size 0:75, 0.7:75, 1:0 · transp 0:1, 0.5:0, 1:1 · color #ff631a · rot 45 · Z 3 · Locked
- **ParticleEmitter** @SlashFlash(ori 0,90,0) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.11 · EmitCount 20, delay 0.3 · speed -720..720 · spread 20,20 · drag 20 · size 0:0, 0.07:17.705±8.087, 0.223:5.902±3.497, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff2929 · rot 90 · Z 0.6 · squash 1
- **ParticleEmitter** @SlashFlash(ori 0,90,0) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.11 · EmitCount 20, delay 0.3 · speed -425.466..425.466 · drag 20 · size 13.304 > 10.591 · transp 0.858 > 1 · color #ff2929 · rot 90 · Z 0.6 · squash 0:0, 0.037:0.923, 1:2.209
- **ParticleEmitter** @SlashFlash(ori 0,90,0) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.11 · EmitCount 20, delay 0.3 · speed -720..720 · drag 20 · size 0:0, 0.03:5.465, 0.045:40, 0.132:7.65, 0.201:4.372, 0.298:1.967, 0.381:1.093, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff2929 · rot 90 · Z 0.6
- **ParticleEmitter** @SlashFlash(ori 0,90,0) — tex `14960943986` · VelPar · LE -1 Br 10 · life 0.11 · EmitCount 5, delay 0.3 · speed -720..720 · drag 20 · size 0:0, 0.027:23.169±1.749, 0.057:40, 0.113:40, 0.204:19.235±2.404, 0.299:2.186±2.186, 0.387:19.235, 0.503:4.809±3.934, 0.557:13.989±3.497, 0.745:13.552±3.716, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff2929 · rot 90 · Z 0.6 · squash 0 > 0.791±1.385
- **ParticleEmitter** @SlashFlash(ori 0,90,0) — tex `15431912045` · VelPar · LE 0 Br 0 · life 0.11 · EmitCount 20, delay 0.3 · speed -425.466..425.466 · drag 20 · size 13.304 > 10.591 · transp 0 > 1 · color #000000 · rot 90 · Z -3 · squash 0:0, 0.037:0.923, 1:2.209
- **ParticleEmitter (3)** ×3 @SlashFlash(ori 0,90,0) (3) — tex `15431912045` · VelPar · LE -2 Br 8 · life 0.11 · EmitCount 20, delay 0.3 · speed -720..720 · spread 360,360 · drag 20 · size 0:0, 0.07:17.705±8.087, 0.223:5.902±3.497, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff2929 · rot 90 · Z 0.6
- **ParticleEmitter** @SlashFlash(ori 0,90,0) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.11 · EmitCount 20, delay 0.3 · speed -720..720 · drag 20 · size 0:0, 0.07:17.705±8.087, 0.223:5.902±3.497, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff2929 · rot 90 · Z 0.6 · squash 1
- **ParticleEmitter** @SlashFlash(ori 0,90,0) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.11 · EmitCount 20, delay 0.3 · speed -720..720 · drag 20 · size 0:40, 0.102:8.306±8.306, 1:8.743±8.743 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff4040 · rot 90 · Z 0.6
- **ParticleEmitter** @SlashFlash(ori 0,90,0) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.11 · EmitCount 20, delay 0.3 · speed -720..720 · drag 20 · size 0:0, 0.07:17.705±8.087, 0.223:5.902±3.497, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff2929 · rot 90 · Z 0.6
- **ParticleEmitter (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 8 · life 1 · EmitCount 20, delay 0.3 · speed -297.826..297.826 · drag 20 · size 9.313 > 7.414 · transp 0.858 > 1 · color #ff2626 · rot 90 · Z 0.6 · squash 0:0, 0.037:0.923, 1:2.209
- **ParticleEmitter (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.31..0.66 · EmitCount 20, delay 0.3 · speed -504..504 · drag 20 · size 0:28, 0.102:5.814±5.814, 1:6.12±6.12 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff2626 · rot 90 · Z 0.6
- **ParticleEmitter (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.31..0.6 · EmitCount 20, delay 0.3 · speed -504..504 · drag 20 · size 0:0, 0.07:12.393±5.661, 0.223:4.131±2.448, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff2626 · rot 90 · Z 0.6 · squash 1
- **ParticleEmitter (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `16156625487` · Facing · LE 0 Br 0 · life 0.3..1.6 · EmitCount 10, delay 0.3 · speed 364 · spread 2360,2360 · drag 20 · acc 0,-56,0 · size 2.601±2.601 > 0 · transp 0 · color #000000 · rot -360..360 · rotSpeed -10..10
- **ParticleEmitter (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `16156625487` · Facing · LE 0 Br 0 · life 0.3..0.7 · EmitCount 10, delay 0.3 · speed 364 · spread 2360,2360 · drag 20 · acc 0,-56,0 · size 0:5.661±5.661, 0.115:8.874±4.437, 0.24:1.53±1.53, 1:0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..360 · rotSpeed -10..10
- **ParticleEmitter (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 70 · life 0.4..1 · EmitCount 25, delay 0.3 · speed -504..504 · drag 20 · size 0:0, 0.07:12.393±5.661, 0.223:4.131±2.448, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff2929 · rot 90 · Z 1
- **ParticleEmitter (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.31..0.6 · EmitCount 20, delay 0.3 · speed -504..504 · spread 20,20 · drag 20 · size 0:0, 0.07:12.393±5.661, 0.223:4.131±2.448, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90 · Z 0.6 · squash 1
- **ParticleEmitter (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 0 · life 1 · EmitCount 20, delay 0.3 · speed -297.826..297.826 · drag 20 · size 9.313 > 7.414 · transp 0 > 1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90 · Z -3 · squash 0:0, 0.037:0.923, 1:2.209
- **ParticleEmitter (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `15431912045` · VelPar · LE -2 Br 8 · life 0.31..0.6 · EmitCount 20, delay 0.3 · speed -504..504 · spread 10,10 · drag 20 · size 0:0, 0.07:12.393±5.661, 0.223:4.131±2.448, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90 · Z 0.6
- **SpecFlare (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `14960943986` · VelPar · LE -1 Br 10 · life 0.31..1.66 · EmitCount 14, delay 0.3 · speed -504..504 · drag 20 · size 0:0, 0.027:5.25, 0.057:5.25, 0.113:5.25, 0.204:5.049±0.201, 0.299:0.574±0.574, 0.387:5.049, 0.503:1.262±1.033, 0.558:2.822±0.918, 0.748:2.592±0.975, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90 · Z 0.6 · squash 0 > 0.791±1.385
- **ParticleEmitter (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.31..0.6 · EmitCount 20, delay 0.3 · speed -504..504 · drag 20 · size 0:0, 0.03:3.825, 0.045:28, 0.132:5.355, 0.201:3.06, 0.298:1.377, 0.381:0.765, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90 · Z 0.6
- **SpecFlare (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `14960943986` · VelPar · LE 1 Br 10 · life 0.31..1.66 · EmitCount 7, delay 0.3 · speed -504..504 · drag 20 · size 0:0, 0.027:10.5, 0.057:10.5, 0.113:10.5, 0.204:10.098±0.402, 0.299:1.147±1.147, 0.387:10.098, 0.503:2.525±2.066, 0.558:5.644±1.836, 0.748:5.184±1.951, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 45 · Z 0.6 · squash 0 > 0.791±1.385
- **SpecFlare (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `13455668887` (4x4 OneShot) · VelPar · LE -0.5 Br 10 · life 1..1.6 · EmitCount 20, delay 0.3 · speed -504..504 · drag 20 · size 0:5.6±1.4, 0.1:4.927±1.4, 0.2:4.291±1.4, 0.3:3.697±1.4, 0.4:3.15±1.4, 0.5:2.656±1.4, 0.6:2.224±1.4, 0.7:1.867±1.4, 0.8:1.599±1.4, 0.9:1.44±1.4, 1:1.4±1.4 · transp 0:1, 0:0, 0.382:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 80..100 · Z -1 · squash 1
- **Smoke1 (2)** ×2 @SlashCut Upper(ori 0,90,-45),  @SlashCut Lower(ori 0,90,-45) — tex `13410359900` (8x8 OneShot) · Facing · LE 0.1 Br 3 · life 1.5..2.5 · EmitCount 50, delay 0.3 · speed -448..448 · spread 10,10 · drag 13 · acc 0,-6.72,0 · size 0:0, 0.07:10.395, 0.135:14.385, 0.347:15.75, 1:16.8 · transp 0:1, 0.178:0.944, 1:1 · color #6d4747 · rot -360..360 · Z 1 · Locked
- **ParticleEmitter** @SlashCut(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 8 · life 1 · EmitCount 20, delay 0.3 · speed -425.466..425.466 · drag 20 · size 13.304 > 10.591 · transp 0.858 > 1 · color #ff2626 · rot 90 · Z 0.6 · squash 0:0, 0.037:0.923, 1:2.209
- **ParticleEmitter** @SlashCut(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.31..0.66 · EmitCount 20, delay 0.3 · speed -720..720 · drag 20 · size 0:40, 0.102:8.306±8.306, 1:8.743±8.743 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff2626 · rot 90 · Z 0.6
- **ParticleEmitter** @SlashCut(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.31..0.6 · EmitCount 20, delay 0.3 · speed -720..720 · drag 20 · size 0:0, 0.07:17.705±8.087, 0.223:5.902±3.497, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff2626 · rot 90 · Z 0.6 · squash 1
- **ParticleEmitter** @SlashCut(ori 0,90,-45) — tex `16156625487` · Facing · LE 0 Br 0 · life 0.3..1.6 · EmitCount 10, delay 0.3 · speed 520 · spread 2360,2360 · drag 20 · acc 0,-80,0 · size 3.716±3.716 > 0 · transp 0 · color #000000 · rot -360..360 · rotSpeed -10..10
- **ParticleEmitter** @SlashCut(ori 0,90,-45) — tex `16156625487` · Facing · LE 0 Br 0 · life 0.3..0.7 · EmitCount 10, delay 0.3 · speed 520 · spread 2360,2360 · drag 20 · acc 0,-80,0 · size 0:8.087±8.087, 0.115:12.678±6.339, 0.24:2.186±2.186, 1:0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..360 · rotSpeed -10..10
- **ParticleEmitter** @SlashCut(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 70 · life 0.4..1 · EmitCount 25, delay 0.3 · speed -720..720 · drag 20 · size 0:0, 0.07:17.705±8.087, 0.223:5.902±3.497, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ff2929 · rot 90 · Z 1
- **ParticleEmitter** @SlashCut(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.31..0.6 · EmitCount 20, delay 0.3 · speed -720..720 · spread 20,20 · drag 20 · size 0:0, 0.07:17.705±8.087, 0.223:5.902±3.497, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90 · Z 0.6 · squash 1
- **ParticleEmitter** @SlashCut(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 0 · life 1 · EmitCount 20, delay 0.3 · speed -425.466..425.466 · drag 20 · size 13.304 > 10.591 · transp 0 > 1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90 · Z -3 · squash 0:0, 0.037:0.923, 1:2.209
- **ParticleEmitter** @SlashCut(ori 0,90,-45) — tex `15431912045` · VelPar · LE -2 Br 8 · life 0.31..0.6 · EmitCount 20, delay 0.3 · speed -720..720 · spread 10,10 · drag 20 · size 0:0, 0.07:17.705±8.087, 0.223:5.902±3.497, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90 · Z 0.6
- **SpecFlare** @SlashCut(ori 0,90,-45) — tex `14960943986` · VelPar · LE -1 Br 10 · life 0.31..1.66 · EmitCount 14, delay 0.3 · speed -720..720 · drag 20 · size 0:0, 0.027:7.5, 0.057:7.5, 0.113:7.5, 0.204:7.213±0.287, 0.299:0.82±0.82, 0.387:7.213, 0.503:1.803±1.475, 0.558:4.031±1.312, 0.748:3.703±1.393, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90 · Z 0.6 · squash 0 > 0.791±1.385
- **ParticleEmitter** @SlashCut(ori 0,90,-45) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.31..0.6 · EmitCount 20, delay 0.3 · speed -720..720 · drag 20 · size 0:0, 0.03:5.465, 0.045:40, 0.132:7.65, 0.201:4.372, 0.298:1.967, 0.381:1.093, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90 · Z 0.6
- **SpecFlare** @SlashCut(ori 0,90,-45) — tex `14960943986` · VelPar · LE 1 Br 10 · life 0.31..1.66 · EmitCount 7, delay 0.3 · speed -720..720 · drag 20 · size 0:0, 0.027:15, 0.057:15, 0.113:15, 0.204:14.426±0.574, 0.299:1.639±1.639, 0.387:14.426, 0.503:3.607±2.951, 0.558:8.062±2.623, 0.748:7.406±2.787, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 45 · Z 0.6 · squash 0 > 0.791±1.385
- **SpecFlare** @SlashCut(ori 0,90,-45) — tex `13455668887` (4x4 OneShot) · VelPar · LE -0.5 Br 10 · life 1..1.6 · EmitCount 20, delay 0.3 · speed -720..720 · drag 20 · size 0:8±2, 0.1:7.039±2, 0.2:6.131±2, 0.3:5.282±2, 0.4:4.499±2, 0.5:3.794±2, 0.6:3.178±2, 0.7:2.667±2, 0.8:2.284±2, 0.9:2.058±2, 1:2±2 · transp 0:1, 0:0, 0.382:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 80..100 · Z -1 · squash 1
- **Smoke1** @SlashCut(ori 0,90,-45) — tex `13410359900` (8x8 OneShot) · Facing · LE 0.1 Br 3 · life 1.5..2.5 · EmitCount 50, delay 0.3 · speed -640..640 · spread 10,10 · drag 13 · acc 0,-9.6,0 · size 0:0, 0.07:14.85, 0.135:20.55, 0.347:22.5, 1:24 · transp 0:1, 0.178:0.944, 1:1 · color #6d4747 · rot -360..360 · Z 1 · Locked

### bigslash/Part#3
![[rvs_photo_0076.jpg|360]]
36 emitters · 36/36 one-shot (EmitCount) · beats 1.1s×11, 3.25s×25 · ends about 5.25s

- **SlashE1** @Part(Part 4,1,2) — tex `13805841956` (4x4 OneShot) · VelPerp · LE -1 Br 10 · life 0.1 · EmitCount 0, delay 1.1, duration 2, Rate 50 (off) · speed 0.056 · spread 180,180 · size 0:20±12, 0.1:19.92±12, 0.2:19.84±12, 0.3:19.76±12, 0.4:19.68±12, 0.5:19.6±12, 0.6:19.52±12, 0.7:19.44±12, 0.8:19.36±12, 0.9:19.28±12, 1:19.2±12, 1:19.2±12 · transp 0:0, 0.753:0, 1:1 · color #ff3725 · rot 180 · rotSpeed -30 · Z 1 · Locked
- **SlashE2** @Part(Part 4,1,2) — tex `12817881196` (4x4 OneShot) · VelPerp · LE -5 Br 20 · life 0.1 · EmitCount 0, delay 1.1, duration 2, Rate 50 (off) · speed 0.056 · spread 180,180 · size 0:18.75±9.375, 0.1:18.75±9.375, 0.2:18.75±9.375, 0.3:18.75±9.375, 0.4:18.75±9.375, 0.5:18.75±9.375, 0.6:18.75±9.375, 0.7:18.75±9.375, 0.8:18.75±9.375, 0.9:18.75±9.375, 1:18.75±9.375 · transp 0:0, 0.753:0, 1:1 · color #ff3725 · rot 180 · rotSpeed -30 · Z 1 · Locked
- **SlashE1** @Part(Part 4,1,2) — tex `13805841956` (4x4 OneShot) · VelPerp · LE -2 Br 10 · life 0.1 · EmitCount 0, delay 1.1, duration 2, Rate 50 (off) · speed 0.07 · spread 180,180 · size 0:25±15, 0.1:24.9±15, 0.2:24.8±15, 0.3:24.7±15, 0.4:24.6±15, 0.5:24.5±15, 0.6:24.4±15, 0.7:24.3±15, 0.8:24.2±15, 0.9:24.1±15, 1:24±15, 1:24±15 · transp 0:0, 0.753:0, 1:1 · color #ff3725 · rot -180..180 · rotSpeed -30 · Locked
- **CUTS** @Part(Part 4,1,2) — tex `10536350143` (8x8 OneShot) · VelPerp · LE 1 Br 0.5 · life 1..2 · EmitCount 0, delay 1.1, duration 2, Rate 20 (off) · speed 0.03 · spread -360,360 · size 48±6 > 48±6 · transp 0 > 1 · color #ff3725 · rot -360..360 · Z 1 · Locked
- **Shockwave1** @Part(Part 4,1,2) — tex `15726457027` · VelPerp · LE 0 Br 3 · life 0.1..0.2 · EmitCount 0, delay 1.1, duration 2, Rate 100 (off) · speed 0.009 · spread -360,360 · size 0:0±12.129, 0.1:35.513±12.129, 0.2:47.087±12.129, 0.3:54.664±12.129, 0.4:60.14±12.129, 0.5:64.244±12.129, 0.6:67.346±12.129, 0.7:69.657±12.129, 0.8:71.304±12.129, 0.9:72.353±12.129, 1:72.772±12.129 · transp 0:1, 0.254:0.944, 1:1 · color #ffffff · rot -360..360 · Z -3 · Locked · emitFace Left
- **Cut1** @Part(Part 4,1,2) — tex `12390165968` (8x8 OneShot) · VelPerp · LE 1 Br 3 · life 0.5..1 · EmitCount 0, delay 1.1, duration 2, Rate 30 (off) · speed 0.016 · spread -360,360 · size 32±4 > 32±4 · transp 0.5 > 1 · color #ff3725 · rot -360..360 · Z 1 · Locked
- **Cut2** @Part(Part 4,1,2) — tex `13805841956` (4x4 OneShot) · VelPerp · LE -1 Br 10 · life 0.1 · EmitCount 0, delay 1.1, duration 2, Rate 50 (off) · speed 0.016 · spread -360,360 · size 0:20±14, 0.1:19.92±14, 0.2:19.84±14, 0.3:19.76±14, 0.4:19.68±14, 0.5:19.6±14, 0.6:19.52±14, 0.7:19.44±14, 0.8:19.36±14, 0.9:19.28±14, 1:19.2±14, 1:19.2±14 · transp 0 > 1 · color #ff3725 · rot -360..360 · Z 1 · Locked
- **Dots2** @Part(Part 4,1,2) — tex `9781687320` · Facing · LE 1 Br 20 · life 0.1..1 · EmitCount 0, delay 1.1, duration 2, Rate 100 (off) · speed 80..300 · spread 360,-360 · drag 10 · size 0:0, 0.099:3.529±3.529, 0.201:0, 0.298:5.098±5.098, 0.414:0, 0.511:9.02±3.529, 0.617:0, 0.712:7.451±4.706, 0.844:0, 0.918:2.745±2.745, 1:0 · transp 0 · color #ff360e · Z 0.35 · Locked
- **15** @Part(Part 4,1,2) — tex `9281305957` · VelPerp · LE 0 Br 5 · life 0.25..0.6 · EmitCount 0, delay 1.1, duration 2, Rate 20 (off) · speed 0.008 · spread -360,360 · size 0:0±11.04, 0.1:32.325±11.04, 0.2:42.859±11.04, 0.3:49.757±11.04, 0.4:54.741±11.04, 0.5:58.476±11.04, 0.6:61.3±11.04, 0.7:63.403±11.04, 0.8:64.903±11.04, 0.9:65.857±11.04, 1:66.239±11.04 · transp 0:1, 0.251:0.9, 1:1 · color #ffffff · rot -360..360 · Z 4.549 · Locked · emitFace Front
- **Fire** @Part(Part 4,1,2) — tex `14961587118` (4x4 OneShot) · VelPerp · LE 0.3 Br 2 · life 0.1..0.3 · EmitCount 0, delay 1.1, duration 2, Rate 40 (off) · speed 0.015 · spread 180,180 · size 12.941±5.646 > 12.941±6.588 · transp 0 · color #ffffff · rot -360..360 · Z 2 · squash 0:-0.3±0.5, 0.1:-0.365±0.5, 0.2:-0.425±0.5, 0.3:-0.483±0.5, 0.4:-0.541±0.5, 0.5:-0.601±0.5, 0.6:-0.664±0.5, 0.7:-0.732±0.5, 0.8:-0.807±0.5, 0.9:-0.894±0.5, 1:-1±0.5, 1:-1±0.5 · Locked
- **RealisticRippleLoop** @Part(Part 4,1,2) — tex `11865187518` (8x8 OneShot) · Facing · LE -1 Br 3 · life 1.2 · EmitCount 0, delay 1.1, duration 2, Rate 10 (off) · speed 0.16 · size 36 · transp 0 > 1 · color #ffd12b · rot -180..180 · Z -2 · Locked
- **15** @s — tex `9281305957` · VelPerp · LE 0 Br 5 · life 0.25..0.6 · EmitCount 4, delay 3.25 · speed 0.024 · spread -360,360 · size 0:0±31.05, 0.1:90.913±31.05, 0.2:120.542±31.05, 0.3:139.94±31.05, 0.4:153.958±31.05, 0.5:164.465±31.05, 0.6:172.405±31.05, 0.7:178.322±31.05, 0.8:182.539±31.05, 0.9:185.224±31.05, 1:186.297±31.05 · transp 0:1, 0.251:0.9, 1:1 · color #ffffff · rot -360..360 · Z 4.549
- **Crescents** @s — tex `15314650876` (4x4 OneShot) · VelPerp · LE -2 Br 20 · life 0.35..0.55 · EmitCount 10, delay 3.25 · speed 0.007 · spread 180,180 · drag 3.5 · size 0:0±3.75, 0.1:34.734±3.75, 0.2:50.826±3.75, 0.3:61.922±3.75, 0.4:70.312±3.75, 0.5:76.909±3.75, 0.6:82.183±3.75, 0.7:86.404±3.75, 0.8:89.73±3.75, 0.9:92.231±3.75, 1:93.75±3.75 · transp 0 · color #ff672b > #ff2915 · rot -360..360 · Z 6 · Locked
- **Exploding** @s — tex `13374130611` · VelPar · LE 2 Br 15 · life 0.2..0.6 · EmitCount 20, delay 3.25 · speed 379.688..506.25 · spread 180,180 · drag 12 · size 0:0, 0.084:14.634, 1:0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90
- **Fire** @s — tex `15314376121` (4x4 OneShot) · Facing · LE 0.35 Br 5 · life 0.45..0.75 · EmitCount 20, delay 3.25 · speed 168.75..180 · spread 180,180 · drag 4 · size 0:0±3.75, 0.1:5.315±3.75, 0.2:7.651±3.75, 0.3:9.023±3.75, 0.4:9.892±3.75, 0.5:10.456±3.75, 0.6:10.818±3.75, 0.7:11.043±3.75, 0.8:11.171±3.75, 0.9:11.233±3.75, 1:11.25±3.75 · transp 0 · color #ff672b > #ff4719 · rot -360..360 · Z -2 · Locked
- **Fire1** @s — tex `15314394993` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.45..0.55 · EmitCount 20, delay 3.25 · speed 168.75..180 · spread 180,180 · drag 3 · size 0:0±3.75, 0.1:9.726±3.75, 0.2:14.231±3.75, 0.3:17.338±3.75, 0.4:19.687±3.75, 0.5:21.535±3.75, 0.6:23.011±3.75, 0.7:24.193±3.75, 0.8:25.124±3.75, 0.9:25.825±3.75, 1:26.25±3.75 · transp 0:0, 0.601:0, 1:1 · color #ff672b > #ff4719 · rot -360..360 · Z -2 · Locked
- **Fire2** @s — tex `15314545396` (4x4 OneShot) · Facing · LE -3 Br 5 · life 0.35..0.45 · EmitCount 20, delay 3.25 · speed 225..285 · spread 180,180 · drag 3 · size 0:0±3.75, 0.1:9.726±3.75, 0.2:14.231±3.75, 0.3:17.338±3.75, 0.4:19.687±3.75, 0.5:21.535±3.75, 0.6:23.011±3.75, 0.7:24.193±3.75, 0.8:25.124±3.75, 0.9:25.825±3.75, 1:26.25±3.75 · transp 0:0, 0.802:0, 1:1 · color #ff672b > #ff2b18 · rot -360..360 · Z -2 · squash 0.2 · Locked
- **Flare** @s — tex `10556525755` · Facing · LE 1 Br 15 · life 0.125..0.25 · EmitCount 30, delay 3.25 · speed 0.025 · spread -360,360 · size 0:0, 0.2:26.652, 0.398:19.323±7.329, 0.6:26.652, 1:0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..360 · squash 0:-1.5±0.25, 0.045:1.688±0.125, 0.064:-3, 0.123:2.475, 0.156:-3, 1:1.5±0.25 · Locked
- **Flare2** @s — tex `10598374841` · Facing · LE 0 Br 5 · life 0.3..1 · EmitCount 20, delay 3.25 · speed 0.042 · spread 180,180 · drag 40 · size 0:0, 0.426:1.412, 0.502:116.323, 0.559:0, 1:0 · transp 0:1, 0.5:0, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -180..180 · Z -10 · squash -0.6 · Locked
- **Impact** @s — tex `15407160710` (2x2 OneShot) · Facing · LE 1 Br 5 · life 0.25 · EmitCount 3, delay 3.25 · speed 0 · size 67.5 · transp 0 > 1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -180..180 · Z 2
- **Impact2** @s — tex `15407092070` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.75 · EmitCount 3, delay 3.25 · speed 0.084 · spread 180,180 · size 0:75.938±21.094, 0.333:75.938±21.094, 0.667:75.938±21.094, 1:75.938±21.094 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · Z 2
- **ParticleEmitter** @s — tex `15840292831` · VelPerp · LE 1 Br 8 · life 0.45..1.46 · EmitCount 2, delay 3.25 · speed 0.016 · spread 360,360 · size 0:0, 0.075:35.183, 0.287:78.283±7.916, 0.524:101.152±10.555, 1:121.382±17.592 · transp 0.934 > 1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rotSpeed -10..10 · TimeScale 0.9
- **ParticleEmitter (2)** ×2 @s (2) — tex `13722228396` (4x4 OneShot startRandom) · Facing · LE 0 Br 0 · life 0.45..1.46 · EmitCount 20, delay 3.25 · speed 225..810 · spread 360,360 · drag 20 · acc 0,90,0 · size 0:0, 0.053:17, 0.105:19.191, 0.158:20.317, 0.21:21.004, 0.263:21.457, 0.316:21.77, 0.368:21.989, 0.421:22.146, 0.474:22.259, 0.526:22.339, 0.579:22.396, 0.632:22.436, 0.684:22.462, 0.737:22.48, 0.789:22.49, 0.842:22.496, 0.895:22.499, 0.947:22.5, 1:22.5 · transp 0:0.847, 0.114:0.798, 0.226:0.798, 0.337:0.809, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..360
- **ParticleEmitter** @s — tex `14619765617` (4x4 OneShot) · VelPar · LE 1 Br 9 · life 0.3..1 · EmitCount 4, delay 3.25 · speed 825.845 · spread 360,360 · drag 20 · size 0:43.248±25.573, 0.166:4.137±4.137, 0.436:34.598±23.692, 0.632:0, 1:0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90
- **ParticleEmitter** @s — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.1..0.3 · EmitCount 10, delay 3.25 · speed 188.238 · spread 360,360 · size 0:94.633±34.973, 0.086:246.87±102.862, 0.205:63.775±25.886, 1:0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90
- **ParticleEmitter** @s — tex `15852721014` · Facing · LE 1 Br 8 · life 0.11 · EmitCount 1, delay 3.25 · speed 0.025 · size 0:0, 0.04:39.01, 0.081:246.168, 0.126:246.168, 0.142:246.168, 0.159:246.168, 0.199:246.168, 0.245:127.792, 0.338:71.295, 0.592:0, 1:0 · transp 0:0.481, 0.211:0.497, 0.368:0.432, 0.51:0.208, 0.619:0.104, 0.747:0.027, 0.9:0, 1:0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -3060..360 · rotSpeed 175 · squash 0 > 1.385±1.615 · TimeScale 0.95
- **ParticleEmitter** @s — tex `15020647902` · Facing · LE 1 Br 8 · life 0.25..0.67 · EmitCount 3, delay 3.25 · speed 0.004 · size 0:0, 0.053:68.002, 0.105:76.764, 0.158:81.268, 0.21:84.016, 0.263:85.83, 0.316:87.078, 0.368:87.958, 0.421:88.585, 0.474:89.035, 0.526:89.357, 0.579:89.584, 0.632:89.742, 0.684:89.849, 0.737:89.918, 0.789:89.961, 0.842:89.984, 0.895:89.996, 0.947:89.999, 1:90 · transp 0.749 > 1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..306 · rotSpeed -10..10 · TimeScale 0.9
- **ParticleEmitter** @s — tex `14619765617` (4x4 OneShot) · Facing · LE 1 Br 9 · life 0.45..0.46 · EmitCount 10, delay 3.25 · speed 825.845 · spread 360,360 · drag 20 · acc 0,-137.641,0 · size 0:68.82, 0.059:15.795±15.795, 1:15.795±15.795 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..360 · rotSpeed -10..10
- **ParticleEmitter** @s — tex `16010661934` · VelPerp · LE 1 · life 1..2 · EmitCount 5, delay 3.25 · speed 0.007 · spread 360,360 · size 0:0, 0.053:88.398, 0.105:99.789, 0.158:105.644, 0.21:109.216, 0.263:111.574, 0.316:113.196, 0.368:114.34, 0.421:115.156, 0.474:115.741, 0.526:116.159, 0.579:116.454, 0.632:116.66, 0.684:116.799, 0.737:116.889, 0.789:116.944, 0.842:116.975, 0.895:116.989, 0.947:116.994, 1:116.995 · transp 0.716 > 1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..360 · rotSpeed -10..10
- **ParticleEmitter** @s — tex `15098067965` · VelPerp · LE 1 Br 8 · life 0.25..0.67 · EmitCount 3, delay 3.25 · speed 0.004 · spread 200,200 · size 0:0, 0.053:68.002, 0.105:76.764, 0.158:81.268, 0.21:84.016, 0.263:85.83, 0.316:87.078, 0.368:87.958, 0.421:88.585, 0.474:89.035, 0.526:89.357, 0.579:89.584, 0.632:89.742, 0.684:89.849, 0.737:89.918, 0.789:89.961, 0.842:89.984, 0.895:89.996, 0.947:89.999, 1:90 · transp 0 > 1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..306 · rotSpeed -10..10 · TimeScale 0.9
- **ParticleEmitter** @s — tex `15269685466` · VelPerp · LE 1 Br 8 · life 0.3..1.6 · EmitCount 2, delay 3.25 · speed 0.016 · spread 20,20 · size 0:0, 0.075:35.183, 0.287:78.283±7.916, 0.524:101.152±10.555, 1:121.382±17.592 · transp 0.814 > 1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..3600 · rotSpeed -999..300 · TimeScale 0.9
- **ParticleEmitter** @s — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.31..0.4 · EmitCount 10, delay 3.25 · speed 825.845 · spread 360,360 · drag 20 · size 0:17.299±6.393, 0.086:45.128±18.803, 0.205:11.658±4.732, 1:0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90
- **ParticleEmitter** @s — tex `8030760338` · Facing · LE 1 Br 40 · life 0.3..0.6 · EmitCount 10, delay 3.25 · speed 855 · spread 360,360 · drag 20 · size 5.656 > 0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..360
- **Shockwave** @s — tex `15314587909` · VelPar · LE 0 Br 5 · life 0.15..0.25 · EmitCount 5, delay 3.25 · speed 0.007 · spread -360,360 · size 0:0±3.75, 0.1:43.071±3.75, 0.2:63.024±3.75, 0.3:76.784±3.75, 0.4:87.187±3.75, 0.5:95.367±3.75, 0.6:101.907±3.75, 0.7:107.141±3.75, 0.8:111.265±3.75, 0.9:114.367±3.75, 1:116.25±3.75 · transp 0:1, 0.135:0, 0.367:0.581, 0.621:0.863, 1:1 · color #ff3a20 · rot -360..360 · Z -3 · squash 0.15 · Locked
- **ShockwaveGround1** @s — tex `15314730915` · VelPerp · LE 0.25 Br 2.75 · life 0.1..0.25 · EmitCount 10, delay 3.25 · speed 0.007 · spread 180,180 · drag 3.5 · size 0:0±3.75, 0.1:33.507±3.75, 0.2:59.075±3.75, 0.3:79.567±3.75, 0.4:96.411±3.75, 0.5:110.433±3.75, 0.6:122.149±3.75, 0.7:131.887±3.75, 0.8:139.841±3.75, 0.9:146.059±3.75, 1:150±3.75 · transp 0:0, 0.5:0, 0.6:0.5, 0.785:0.8, 1:1 · color #ff5c2b > #ff2617 · rot -360..360 · Z 3 · Locked


## blackhole_texture

### blackhole_texture
![[rvs_photo_0077.jpg|360]]
25 emitters · 25/25 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `95140503372994` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `91696463049195` (4x4 OneShot) · Facing · LE 1 Br 5 · life 2 · EmitCount 0, Rate 1 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `132161450209006` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `129749938018855` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `86293310836408` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot 0..360 · Locked
- **ParticleEmitter** @Attachment — tex `117784751087297` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `70513431100180` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `135971617705259` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot 0..360 · Locked
- **ParticleEmitter** @Attachment — tex `86084100736490` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `75781711823358` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `99398524036719` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot 0..360 · Locked
- **ParticleEmitter** @Attachment — tex `95304904398822` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `116167345196456` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `76562233925062` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot 0..360 · Locked
- **ParticleEmitter** @Attachment — tex `124749291708895` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot 0..360 · Locked
- **ParticleEmitter** @Attachment — tex `80103256348315` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `137710412554130` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `109017652253159` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `83109627968100` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `128488005243516` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot 0..360 · Locked
- **ParticleEmitter** @Attachment — tex `112175595505809` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot 0..360 · Locked
- **ParticleEmitter** @Attachment — tex `137168315504594` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot 0..360 · Locked
- **ParticleEmitter** @Attachment — tex `86779984483816` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `138491107245490` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Attachment — tex `117453741701172` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.75 · EmitCount 0, Rate 2.8 · speed 0.001 · size 8 · transp 0:1, 0.502:0, 1:1 · color #ffffff · Locked


## blue thing

### blue thing
![[rvs_photo_0078.jpg|360]]
10 emitters, 1 lights · 0/10 one-shot (EmitCount) · ends about 1.4s

- **Circle71** @Attachment — tex `16989931959` (8x8 OneShot) · Facing · LE 0 Br 6 · life 1.1..1.4 · Rate 6 · speed 0 · size 3.1 · transp 0:1, 0.5:0, 1:1 · color 0:#5482ff, 0.447:#78a3ff, 1:#5482ff · rot -360..360 · Z -0.1
- **Star12** @Attachment — tex `17062452122` · Facing · LE 0 Br 3 · life 1..1.3 · Rate 6 · speed 0 · size 4 · transp 0:1, 0.148:0, 0.621:0, 1:1 · color 0:#5482ff, 0.447:#78a3ff, 1:#5482ff · Z 0.1 · squash -2
- **Star12** @Attachment — tex `17062452122` · Facing · LE 0 Br 5 · life 1..1.3 · Rate 6 · speed 0 · size 2 · transp 0:1, 0.148:0, 0.621:0, 1:1 · color 0:#5482ff, 0.447:#78a3ff, 1:#5482ff · rot 45 · Z -0.2 · squash -3
- **Flares12** @Attachment — tex `86170160520422` · Facing · LE 0 Br 2 · life 1..1.3 · Rate 6 · speed 0 · size 4 > 5.562 · transp 0:1, 0.41:0.891, 1:1 · color 0:#5482ff, 0.447:#78a3ff, 1:#5482ff · rot -360..360 · rotSpeed -25..25 · Z -0.2
- **Flares14** @Attachment — tex `100867860580185` · Facing · LE 0 Br 5 · life 1 · Rate 3 · speed 0 · size 4.5 > 5.188±0.375 · transp 0:1, 0.5:0, 1:1 · color 0:#5482ff, 0.447:#78a3ff, 1:#5482ff · rot -20..20 · Z -0.3
- **Rainbow2** @Attachment — tex `138111953688137` · Facing · LE 1 · life 1 · Rate 3 · speed 0 · size 2.625 > 6.75±0.375 · transp 0:1, 0.5:0.809, 1:1 · color 0:#5482ff, 0.447:#78a3ff, 1:#5482ff · rot -360..360 · Z -0.4
- **Rainbow3** @Attachment — tex `85664013418740` · Facing · LE 1 Br 2 · life 1 · Rate 3 · speed 0 · size 7 · transp 0:1, 0.5:0.809, 1:1 · color 0:#5482ff, 0.447:#78a3ff, 1:#5482ff · rot -45 · Z -0.4
- **Rainbow4** @Attachment — tex `86314095034017` · Facing · LE 1 · life 1..1.3 · Rate 6 · speed 0 · size 10 · transp 0:1, 0.5:0.8, 1:1 · color 0:#5482ff, 0.447:#78a3ff, 1:#5482ff · rot -360..360 · Z -0.3
- **Water23** @Attachment — tex `70822501255068` (4x4 Loop 25fps startRandom) · Facing · LE 0 Br 6 · life 1..1.3 · Rate 60 · speed 0 · size 2.812±0.562 > 0 · transp 1 > 0 · color 0:#5482ff, 0.447:#78a3ff, 1:#5482ff · rot -360..360
- **Spec19** @Attachment — tex `16879789169` · Facing · LE 0 Br 2 · life 1.1..1.4 · Rate 6 · speed 0 · size 25 · transp 0:1, 0.5:0.9, 1:1 · color 0:#5482ff, 0.447:#78a3ff, 1:#5482ff · rot -360..360 · Z -0.4
- PointLight **PointLight** — #5784ff brightness 2 range 12


## bow thingiemajig

### bow thingiemajig
![[rvs_photo_0079.jpg|360]]
16 emitters, 3 beams, 2 lights · 0/16 one-shot (EmitCount) · ends about 2s

- **Star12** @Middle — tex `17062452122` · FacingWorldUp · LE 0 Br 6 · life 2 · Rate 2 · speed 0 · size 1 · transp 0:1, 0.1:0, 0.9:0, 1:1 · color #5454ff · rot 45 · Z 1
- **Star12** @Middle — tex `17062452122` · FacingWorldUp · LE 0 Br 0.1 · life 2 · Rate 2 · speed 0 · size 1.5 · transp 0:1, 0.1:0, 0.9:0, 1:1 · color #5454ff · rot 45 · Z 0.5 · squash -2
- **Spec19** @Middle — tex `16879789169` · FacingWorldUp · LE 1 Br 0.5 · life 2 · Rate 2 · speed 0 · size 13 · transp 0:1, 0.5:0.849, 1:1 · color #5454ff · rot 45 · Z -2
- **Flare25New** @Middle — tex `96748443160245` · Facing · LE 1 Br 2 · life 2 · Rate 2 · speed 0 · size 3.6 · transp 0:1, 0.5:0.849, 1:1 · color #5454ff · rotSpeed -15..15 · Z 2
- **Flare45New** @Middle — tex `125763891971628` · Facing · LE 1 Br 2 · life 2 · Rate 2 · speed 0 · size 0 > 3.6±0.562 · transp 0:1, 0.5:0.849, 1:1 · color #5454ff · rot -360..360 · rotSpeed -15..15 · Z 1.9
- **Flares12** @Middle — tex `86170160520422` · Facing · LE 0 Br 0.05 · life 2 · Rate 1 · speed 0 · size 0 > 6.062±0.562 · transp 0:1, 0.5:0.6, 1:1 · color #5454ff · rot -360..360 · rotSpeed -15..15 · Z -5
- **Rainbow5** @Middle — tex `126685678214657` · Facing · LE 1 Br 0.01 · life 2 · Rate 15 · speed 0 · size 0 > 8.25±0.562 · transp 0:1, 0.5:0.6, 1:1 · color #5454ff · rot -360..360 · rotSpeed -15..15 · Z -6
- **Star12 (3)** ×3 @3 parents — tex `17062452122` · FacingWorldUp · LE 0 Br 15 · life 0.5..1 · Rate 60 · speed 0 · size 0:0, 0.069:0.25±0.25, 0.166:0, 0.25:0.25±0.25, 0.351:0, 0.43:0.375±0.375, 0.548:0, 0.636:0.25±0.25, 0.775:0, 0.882:0.25±0.25, 1:0 · transp 0 · color #5454ff · rot -360..360
- **Star12 (3)** ×3 @3 parents — tex `17062452122` · FacingWorldUp · LE 0 Br 0.5 · life 0.5..1 · Rate 60 · speed 0 · size 0:0, 0.069:0.25±0.25, 0.166:0, 0.25:0.25±0.25, 0.351:0, 0.43:0.375±0.375, 0.548:0, 0.636:0.25±0.25, 0.775:0, 0.882:0.25±0.25, 1:0 · transp 0.8 · color #5454ff · rot -360..360 · Z -0.5
- **fine-smoke1** @Body(Part 1.88,6.15,2) — tex `128124707976588` · Facing · LE 0 · life 1..2 · Rate 60 · speed 0 · size 1±0.375 > 0 · transp 0:1, 0.177:0.489, 1:1 · color #5454ff · rot -360..360 · rotSpeed -50..50 · Z -1
- **fine-smoke1** @Body(Part 1.88,6.15,2) — tex `128124707976588` · Facing · LE 0 Br 0.05 · life 1..2 · Rate 60 · speed 0 · size 1±0.375 > 0 · transp 0:1, 0.177:0.489, 1:1 · color #5454ff · rot -360..360 · rotSpeed -50..50 · Z -1.1
- **Smoke27** @Body(Part 1.88,6.15,2) — tex `16867460128` (8x8 OneShot) · Facing · LE -1 Br 15 · life 1..2 · Rate 60 · speed 0 · size 1±0.375 > 0 · transp 0:1, 0.154:0.973, 1:1 · color #5454ff · rot -360..360 · rotSpeed -50..50 · Z -2.1
- Beam **Beam94** — tex `76397637545058` · Static len 15 speed 1 · width 3 > 2 · length 6 · seg 10 · LE 0 Br 15 · transp 0:1, 0.2:0, 0.7:0, 1:1 · color #5454ff · FaceCamera · Z -0.1
- Beam **Beam94** — tex `76397637545058` · Static len 5 speed 0.6 · width 3 > 2 · length 6 · seg 10 · LE 0 Br 0.1 · transp 0:1, 0.2:0, 0.7:0, 1:1 · color #5454ff · FaceCamera · Z -0.15
- Beam **Beam127** — tex `135482100082072` · Static len 50 speed 0.1 · width 3 > 3 · length 6 · seg 10 · LE 0 Br 0.15 · transp 0:1, 0.198:0.716, 1:1 · color #5454ff · FaceCamera
- PointLight **PointLight** — #9479ff brightness 15 range 5
- PointLight **PointLight#2** — #1078ff brightness 0.5 range 12


## Christmas eve

### Christmas eve
![[rvs_photo_0080.jpg|360]]
1 emitters, 7 meshes · 0/1 one-shot (EmitCount) · ends about 0.75s

- **ParticleEmitter** @Attachment — tex `14124153904` · Facing · LE 1 Br 5 · life 0.75 · Rate 3 · speed 0 · size 2 > 3.688 · transp 0:1, 0.494:0, 1:1 · color #70ffff · Z 1 · Locked
- Mesh **Head** — SpecialMesh Head mesh `-` tex `none` scale 1.25,1.25,1.25 part #eab892 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `319337852` tex `376189070` scale 0.55,0.55,0.55 part #a3a2a5 Plastic transp 0
- Mesh **Meshes_222_Sphere** — mesh `83153462590663` tex `none` size 0.393,2.757,1.944 Neon #80bbdb transp 0.35
- Mesh **Meshes_222_Cylinder.001** — mesh `71602299389997` tex `none` size 0.368,2.176,2.841 Metal #e7e7ec transp 0
- Mesh **Meshes_222_Cylinder** — mesh `108287658583351` tex `none` size 0.634,0.634,7.011 Metal #5b5d69 transp 0
- Mesh **Meshes_222_Plane.004** — mesh `113176034118823` tex `none` size 0.911,3.802,11.324 Metal #5b5d69 transp 0
- Mesh **Meshes_222_Cylinder.003** — mesh `137711024302501` tex `none` size 0.74,1.984,8.62 Metal #e7e7ec transp 0


## Chromatic's Spinners

### Chromatic's Spinners
![[rvs_photo_0081.jpg|360]]
8 emitters, 4 trails, 1 meshes, 1 sounds · 2/8 one-shot (EmitCount) · ends about 2.5s

- **Star (2)** ×2 @Spinning2(ori 5,-94.997,0) (2) — tex `6909741538` · Facing · LE 0.7 · life 1 · Rate 7 · speed 0 · size 1.703 > 1.257 · transp 0:1, 0.5:0, 1:1 · color #ffffff · rotSpeed -2..2 · Z 0.001 · squash 0.518 > -1.037 · Disc/Surface/Outward · Locked
- **Vortex (2)** ×2 @Spinning2(ori 5,-94.997,0) (2) — tex `14004151283` (4x4 OneShot) · Facing · LE 0 Br 10 · life 1 · Rate 10 · speed 0.002 · size 0 > 1.585 · transp 0:1, 0.501:0.75, 1:1 · color #ffffff · rot -360..360 · Z 0.005 · Locked · TimeScale 0.4
- **dots (2)** ×2 @Spinning2(ori 5,-94.997,0) (2) — tex `16171528032` · Facing · LE 1 Br 10 LI 1 · life 0.5 · EmitCount 5, Rate 100 · speed 3..23 · spread 50,50 · drag 90 · size 0:0, 0.2:0.164, 1:0 · transp 0 · color #ffffff · rot -360..360 · rotSpeed -150..150
- **Star (2)** ×2 @Spinning2(ori 5,-94.997,0) (2) — tex `6909741538` · Facing · LE 0 · life 1 · Rate 7 · speed 0 · size 0.659 > 1.257 · transp 0:1, 0.5:0, 1:1 · color #ffffff · rotSpeed -2..2 · Z 1 · squash 0.518 > -1.037 · Disc/Surface/Outward · Locked
- Trail **Trail (2)** ×2 — tex `127327609726837` · Stretch len 0.1 · life 0.3 · width 0.679 · widthScale 0.963 > 0 · minLen 0.1 · LE 1 Br 5 · transp 0:1, 0.501:0.5, 1:1 · color #ffffff · FaceCamera
- Trail **Trail2 (2)** ×2 — tex `84752823708639` · Stretch len 0.1 · life 0.3 · width 0.679 · widthScale 0.963 > 0 · minLen 0.1 · LE 1 Br 5 · transp 0:1, 0.501:0.5, 1:1 · color #ffffff · FaceCamera
- Mesh **Head** — SpecialMesh Head mesh `-` tex `none` scale 1.25,1.25,1.25 part #a3a2a5 Plastic transp 0
- Sounds: `73553350036437`


## Clash

### Clash
![[rvs_photo_0082.jpg|360]]
33 emitters · 33/33 one-shot (EmitCount) · beats 0s×32, 3s×1 · ends about 3.8s

- **Wind crescents 1 (6) (2)** ×2 @Attachment (2) — tex `133406139219651` · VelPerp · LE 1 LI 1 · life 0.2..0.4 · EmitCount 0, Rate 15 · speed 0.001 · spread 360,360 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.201:0.844, 1:1 · color #717171 · rot -360..360 · Locked
- **Wind crescents 1 (6)** @Attachment — tex `88845681403526` · VelPerp · LE 1 Br 5 · life 0.2..0.4 · EmitCount 0, Rate 15 · speed 0.001 · spread 360,360 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.216:0.3, 0.771:0.781, 1:1 · color #717171 · rot -360..360 · Locked
- **Wind detail 2 (3)** @Attachment — tex `131734519886520` · VelPerp · LE 1 Br 15 · life 0.2..0.4 · EmitCount 0, Rate 15 · speed 0.001 · spread 360,360 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.108:1, 0.208:0, 0.55:0.306, 1:1 · color #717171 · rot -360..360 · Locked
- **ss** @Attachment — tex `10859315454` · VelPerp · LE 1 Br 7 · life 0.2..0.4 · EmitCount 0, Rate 15 · speed 0.001 · spread 360,360 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.108:1, 0.208:0, 0.55:0.306, 1:1 · color #717171 · rot -360..360 · Locked
- **winds (2)** ×2 @Attachment (2) — tex `15008670938` · VelPerp · LE 1 Br 2 · life 0.2..0.4 · EmitCount 0, Rate 15 · speed 0.001 · spread 360,360 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.142:0.812, 0.311:0.694, 0.696:0.85, 1:1 · color #717171 · rot -360..360 · Disc/Volume/Outward partial 0
- **winds** @Attachment — tex `15021706755` · VelPerp · LE 1 Br 2 · life 0.2..0.4 · EmitCount 0, Rate 15 · speed 0.001 · spread 360,360 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.142:0.812, 0.311:0.694, 0.696:0.85, 1:1 · color #717171 · rot -360..360 · Disc/Volume/Outward partial 0
- **winds** @Attachment — tex `15021706755` · VelPerp · LE 1 Br 2 · life 0.2..0.4 · EmitCount 0, Rate 15 · speed 0.001 · spread 360,360 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.168:0.056, 0.612:0.369, 1:1 · color #717171 · rot -360..360 · rotSpeed 150 · Disc/Volume/Outward partial 0
- **ParticleEmitterw** @Attachment — tex `18919350112` (4x4 OneShot) · VelPerp · LE 0 Br 3 · life 0.2..0.4 · EmitCount 0, Rate 15 · speed 0.001 · spread 360,360 · drag 5 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.212:0.863, 1:1 · color #717171 · rot 0..360
- **impact2** @Attachment — tex `14734416823` · Facing · LE 0 Br 5 · life 0.2 · EmitCount 1, Rate 7 · speed 0.001 · size 0 > 8.771 · transp 0:0, 0.679:0, 1:1 · color #ffffff · rot -360..360 · Locked
- **sa** @Attachment — tex `14590086212` · Facing · LE 0 Br 2 · life 0.8 · EmitCount 3, delay 3, Rate 15 · speed 0.003 · size 0:31.24, 0.187:0, 1:0 · transp 0 · color #ffffff · rot 90 · Z 7 · Locked
- **rayo** @Attachment — tex `15823517398` (8x8 OneShot) · VelPar · LE 0 Br 15 · life 0.2..0.4 · EmitCount 2, Rate 15 · speed 0.023 · spread 360,360 · size 25 · transp 0:1, 0.09:0, 0.75:0.847, 1:1 · color #ffffff · rot -360..360 · rotSpeed -25..25 · Z 0.2 · Locked · TimeScale 0.9
- **FlameWisps (2)** ×2 @Attachment (2) — tex `8099980096` · Facing · LE 1 Br 10 · life 1 · EmitCount 50, Rate 45 · speed 15 · spread 360,360 · size 1 · transp 0 · color #ffffff · rot 0..360 · rotSpeed -200..200
- **ParticleEmitter** @Attachment — tex `18707464177` (4x4 OneShot) · VelPerp · LE 0 Br 8 · life 0.2..0.6 · EmitCount 7, Rate 20 · speed 0.001 · spread 360,360 · size 0:0, 0.253:13.078, 1:22.035 · transp 0 · color #ffffff · rot -999..99 · Locked
- **Shockwave2** @Attachment — tex `15315925771` · VelPerp · LE 0 Br 3 · life 0.2 · EmitCount 5, Rate 10 · speed 0.01 · spread -360,360 · size 0:0, 0.215:16.367, 1:29.002 · transp 0:1, 0.135:0, 0.338:0, 0.449:0.544, 0.621:0.863, 1:1 · color #ffffff · rot -360..360 · Z 2
- **Shockwave1** @Attachment — tex `15314587909` · VelPerp · LE 0 Br 3 · life 0.2 · EmitCount 5, Rate 10 · speed 0.01 · spread -360,360 · size 0:0, 0.215:16.367, 1:29.002 · transp 0:1, 0.135:0, 0.367:0.581, 0.621:0.863, 1:1 · color #ffffff · rot -360..360 · Z -3
- **ParticleEmitter** @Attachment — tex `15667561065` (4x4 OneShot) · VelPerp · LE -3 Br 8 · life 0.2..0.6 · EmitCount 7, Rate 6 · speed 0.001 · spread 360,360 · size 0:0, 0.295:9.565, 1:19.885 · transp 0 · color #ffffff · rot -999..99 · Locked
- **ss** @FloorAT — tex `10859315454` · VelPerp · LE 1 Br 7 · life 0.2..0.4 · EmitCount 0, Rate 7.5 · speed 0.001 · spread 15,15 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.108:1, 0.208:0, 0.55:0.306, 1:1 · color #717171 · rot -360..360 · Locked
- **winds (2)** ×2 @FloorAT (2) — tex `15008670938` · VelPerp · LE 1 Br 2 · life 0.2..0.4 · EmitCount 0, Rate 7.5 · speed 0.001 · spread 15,15 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.142:0.812, 0.311:0.694, 0.696:0.85, 1:1 · color #717171 · rot -360..360 · Disc/Volume/Outward partial 0
- **winds** @FloorAT — tex `15021706755` · VelPerp · LE 1 Br 2 · life 0.2..0.4 · EmitCount 0, Rate 7.5 · speed 0.001 · spread 15,15 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.142:0.812, 0.311:0.694, 0.696:0.85, 1:1 · color #717171 · rot -360..360 · Disc/Volume/Outward partial 0
- **winds** @FloorAT — tex `15021706755` · VelPerp · LE 1 Br 2 · life 0.2..0.4 · EmitCount 0, Rate 7.5 · speed 0.001 · spread 15,15 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.168:0.056, 0.612:0.369, 1:1 · color #717171 · rot -360..360 · rotSpeed 150 · Disc/Volume/Outward partial 0
- **Wind crescents 1 (6) (2)** ×2 @FloorAT (2) — tex `133406139219651` · VelPerp · LE 1 LI 1 · life 0.2..0.4 · EmitCount 0, Rate 7.5 · speed 0.001 · spread 15,15 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.201:0.844, 1:1 · color #717171 · rot -360..360 · Locked
- **Wind crescents 1 (6)** @FloorAT — tex `88845681403526` · VelPerp · LE 1 Br 5 · life 0.2..0.4 · EmitCount 0, Rate 7.5 · speed 0.001 · spread 15,15 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.216:0.3, 0.771:0.781, 1:1 · color #717171 · rot -360..360 · Locked
- **Wind detail 2 (3)** @FloorAT — tex `131734519886520` · VelPerp · LE 1 Br 15 · life 0.2..0.4 · EmitCount 0, Rate 7.5 · speed 0.001 · spread 15,15 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.108:1, 0.208:0, 0.55:0.306, 1:1 · color #717171 · rot -360..360 · Locked
- **ParticleEmitter** @FloorAT — tex `18707464177` (4x4 OneShot) · VelPerp · LE 0 Br 15 · life 0.2..0.6 · EmitCount 7, Rate 7.5 · speed 0.001 · spread 15,15 · size 0:0, 0.253:13.078, 1:22.035 · transp 0 · color #ffffff · rot -999..99 · Locked
- **ParticleEmitterw** @FloorAT — tex `18919350112` (4x4 OneShot) · VelPerp · LE 0 Br 3 · life 0.2..0.4 · EmitCount 0, Rate 7.5 · speed 0.001 · spread 15,15 · drag 5 · size 0:1.743, 0.197:9.97±5.831, 1:19.014 · transp 0:1, 0.212:0.863, 1:1 · color #717171 · rot 0..360
- **Shockwave1** @FloorAT — tex `15314587909` · VelPerp · LE 0 Br 5 · life 0.2 · EmitCount 5, Rate 7.5 · speed 0.01 · spread 15,15 · size 0:0, 0.215:16.367, 1:29.002 · transp 0:1, 0.135:0, 0.367:0.581, 0.621:0.863, 1:1 · color #ffffff · rot -360..360 · Z -3
- **Shockwave2** @FloorAT — tex `15315925771` · VelPerp · LE 0 Br 5 · life 0.2 · EmitCount 5, Rate 7.5 · speed 0.01 · spread 15,15 · size 0:0, 0.215:16.367, 1:29.002 · transp 0:1, 0.135:0, 0.338:0, 0.449:0.544, 0.621:0.863, 1:1 · color #ffffff · rot -360..360 · Z 2
- **ParticleEmitter** @FloorAT — tex `15667561065` (4x4 OneShot) · VelPerp · LE -3 Br 15 · life 0.2..0.6 · EmitCount 7, Rate 7.5 · speed 0.001 · spread 15,15 · size 0:0, 0.295:9.565, 1:19.885 · transp 0 · color #ffffff · rot -999..99 · Locked


## Dash

### Dash/Blast Off
![[rvs_photo_0083.jpg|360]]
6 emitters · 6/6 one-shot (EmitCount) · beats 0.3s×6 · ends about 2s

- **Dust 3** @Ground — tex `17295379138` (4x4 OneShot) · Facing · LE 0 · life 0.35..1.5 · EmitCount 50, delay 0.3, duration 0.2 · speed 58.836..157.386 · spread 45,50 · drag 20 · size 0:0±0.342, 0.1:3.453±0.342, 0.2:4.578±0.342, 0.3:5.315±0.342, 0.4:5.848±0.342, 0.5:6.247±0.342, 0.6:6.548±0.342, 0.7:6.773±0.342, 0.8:6.933±0.342, 0.9:7.035±0.342, 1:7.076±0.342 · transp 0:0.863, 0.087:0.9, 0.21:0.944, 0.311:0.938, 0.4:0.944, 0.496:0.963, 0.602:0.969, 0.703:0.981, 0.795:1, 0.9:0.996, 1:1 · color #ffffff · rot 0..360 · Z -1
- **Dust 2** @Ground — tex `17166195691` (4x4 OneShot) · Facing · LE 0 · life 0.2..0.35 · EmitCount 50, delay 0.3, duration 0.2 · speed 119.319..319.178 · spread 45,50 · drag 20 · acc 0,15.655,0 · size 0:0, 0.1:3.453±0.847, 0.2:4.578±0.847, 0.3:5.315±0.847, 0.402:5.999±0.594, 0.5:6.247±0.594, 0.6:6.548±0.594, 0.7:6.773±0.721, 0.798:7.01±0.658, 0.9:7.035±0.721, 1:7.076±0.658 · transp 0:1, 0.129:0.838, 1:1 · color #ffffff · rot 0..360 · rotSpeed -100..100 · Z -1
- **Shine** @Ground — tex `17166215657` · VelPerp · LE 1 Br 50 · life 0.5 · EmitCount 1, delay 0.3 · speed 0.04 · drag 5 · size 0:-41.208, 0.053:-12.077, 0.105:-2.101, 0.158:4.712, 0.21:9.885, 0.263:14.005, 0.316:17.377, 0.368:20.179, 0.421:22.53, 0.474:24.51, 0.526:26.18, 0.579:27.586, 0.632:28.762, 0.684:29.74, 0.737:30.544, 0.789:31.196, 0.842:31.722, 0.895:32.148, 0.947:32.522, 1:32.966 · transp 0.713 > 1 · color #ffffff > #6fff43
- **Shine 2 ** @Ground — tex `17166215657` · Facing · LE 1 Br 50 · life 0.5 · EmitCount 1, delay 0.3 · speed 0.04 · drag 5 · size 0:-41.208, 0.053:-12.077, 0.105:-2.101, 0.158:4.712, 0.21:9.885, 0.263:14.005, 0.316:17.377, 0.368:20.179, 0.421:22.53, 0.474:24.51, 0.526:26.18, 0.579:27.586, 0.632:28.762, 0.684:29.74, 0.737:30.544, 0.789:31.196, 0.842:31.722, 0.895:32.148, 0.947:32.522, 1:32.966 · transp 0.713 > 1 · color #ffffff > #6fff43
- **Fog Lightning** @Impact(Part 5.055,5.055,5.055) — tex `14582813693` (4x4 OneShot) · Facing · LE 1 Br 20 · life 0.3..0.75 · EmitCount 15, delay 0.3 · speed 23.797..104.707 · spread 0,75 · drag 6 · size 2.75±0.952 > 5.875±1.011 · transp 0:0, 0.608:0.95, 1:1 · color 0:#a5ff9b, 0.356:#7dff6e, 0.747:#010304, 1:#000000 · rot -360..360 · Z 1 · squash 0.2 · Locked · emitFace Right
- **ToonLightning** @Impact(Part 5.055,5.055,5.055) — tex `13973467824` (4x4 OneShot) · Facing · LE 1 Br 20 · life 0.3..0.75 · EmitCount 15, delay 0.3 · speed 23.797..104.707 · spread 0,75 · drag 6 · size 2.75±0.952 > 5.875±1.011 · transp 0:0, 0.608:0.95, 1:1 · color 0:#a5ff9b, 0.356:#7dff6e, 0.747:#010304, 1:#000000 · rot -360..360 · Z 1 · squash 0.2 · Locked · emitFace Right

### Dash/Dash
![[rvs_photo_0084.jpg|360]]
20 emitters · 20/20 one-shot (EmitCount) · beats 0.3s×20 · ends about 1s

- **Lightning 3** @Particles(Part 3.229,1.326,1.615) — tex `12859225448` (4x4 OneShot) · Facing · LE 0 Br 15 · life 0.2..0.7 · EmitCount 5, delay 0.3 · speed 43.816..102.53 · drag 5 · size 0 > 2.55±2.55 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #79ff8f · rot 0..130 · Z 0.5 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Debris 2** @Particles(Part 3.229,1.326,1.615) — tex `76816188348239` (4x4 OneShot startRandom) · VelPar · LE 0 Br 7.5 · life 0.2..0.7 · EmitCount 2, delay 0.3 · speed 43.816..102.53 · drag 5 · size 0:0, 0.263:2.938±1.679, 1:0 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #fff570 · rot 90 · Z 0.5 · squash 0.5±0.36 > 0.5±0.36 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Sticks 2** @Particles(Part 3.229,1.326,1.615) — tex `10439119562` · VelPar · LE 0 Br 10 · life 0.2..0.7 · EmitCount 10, delay 0.3 · speed 43.816..102.53 · drag 5 · size 0:0, 0.263:2.938±1.679, 1:0 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #86ff9e · rot 90 · squash 0.5±0.36 > 0.5±0.36 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Lighting 2** @Particles(Part 3.229,1.326,1.615) — tex `12859278620` (4x4 OneShot startRandom) · Facing · LE 0 Br 25 · life 0.2..0.7 · EmitCount 10, delay 0.3 · speed 43.816..102.53 · drag 5 · size 0 > 2.55±2.55 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #79ff8f · rot 90 · Z 0.5 · squash 0.5±0.36 > 0.5±0.36 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Lightning** @Particles(Part 3.229,1.326,1.615) — tex `13780092154` (4x4 OneShot startRandom) · Facing · LE 0 Br 25 · life 0.2..0.7 · EmitCount 5, delay 0.3 · speed 43.816..102.53 · drag 5 · size 0 > 2.55±2.55 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #79ff8f · rot 0..90 · Z 0.5 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Lightning 3** @Particles(Part 5.08,2.086,2.54) — tex `12859225448` (4x4 OneShot) · Facing · LE 1 Br 30 · life 0.2..0.7 · EmitCount 5, delay 0.3 · speed 13.312..161.643 · drag 5 · size 0 > 4.011±4.011 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #79ff8f · rot 0..130 · Z 0.5 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Debris 2** @Particles(Part 5.08,2.086,2.54) — tex `76816188348239` (4x4 OneShot startRandom) · VelPar · LE 0 Br 7.5 · life 0.2..0.7 · EmitCount 2, delay 0.3 · speed 13.312..161.643 · drag 5 · size 0:0, 0.263:4.623±2.642, 1:0 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #fff570 · rot 90 · Z 0.5 · squash 0.5±0.36 > 0.5±0.36 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Sticks 2** @Particles(Part 5.08,2.086,2.54) — tex `10439119562` · VelPar · LE 0 Br 10 · life 0.2..0.7 · EmitCount 10, delay 0.3 · speed 13.312..161.643 · drag 5 · size 0:0, 0.263:4.623±2.642, 1:0 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #86ff9e · rot 90 · squash 0.5±0.36 > 0.5±0.36 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Lighting 2** @Particles(Part 5.08,2.086,2.54) — tex `12859278620` (4x4 OneShot startRandom) · Facing · LE 0 Br 25 · life 0.2..0.7 · EmitCount 10, delay 0.3 · speed 13.312..161.643 · drag 5 · size 0 > 4.011±4.011 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #79ff8f · rot 90 · Z 0.5 · squash 0.5±0.36 > 0.5±0.36 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Lightning** @Particles(Part 5.08,2.086,2.54) — tex `13780092154` (4x4 OneShot startRandom) · Facing · LE 0 Br 25 · life 0.2..0.7 · EmitCount 5, delay 0.3 · speed 13.312..161.643 · drag 5 · size 0 > 4.011±4.011 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #79ff8f · rot 0..90 · Z 0.5 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Lightning 3** @Particles(Part 12.06,4.953,6.03) — tex `12859225448` (4x4 OneShot) · Facing · LE 1 Br 30 · life 0.2..0.7 · EmitCount 5, delay 0.3 · speed 31.601..383.73 · drag 5 · size 0 > 9.523±9.523 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #79ff8f · rot 0..130 · Z 0.5 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Debris 2** @Particles(Part 12.06,4.953,6.03) — tex `76816188348239` (4x4 OneShot startRandom) · VelPar · LE 0 Br 7.5 · life 0.2..0.7 · EmitCount 2, delay 0.3 · speed 31.601..383.73 · drag 5 · size 0:0, 0.263:10.975±6.271, 1:0 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #fff570 · rot 90 · Z 0.5 · squash 0.5±0.36 > 0.5±0.36 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Sticks 2** @Particles(Part 12.06,4.953,6.03) — tex `10439119562` · VelPar · LE 0 Br 10 · life 0.2..0.7 · EmitCount 10, delay 0.3 · speed 31.601..383.73 · drag 5 · size 0:0, 0.263:10.975±6.271, 1:0 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #86ff9e · rot 90 · squash 0.5±0.36 > 0.5±0.36 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Lighting 2** @Particles(Part 12.06,4.953,6.03) — tex `12859278620` (4x4 OneShot startRandom) · Facing · LE 0 Br 25 · life 0.2..0.7 · EmitCount 10, delay 0.3 · speed 31.601..383.73 · drag 5 · size 0 > 9.523±9.523 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #79ff8f · rot 90 · Z 0.5 · squash 0.5±0.36 > 0.5±0.36 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Lightning** @Particles(Part 12.06,4.953,6.03) — tex `13780092154` (4x4 OneShot startRandom) · Facing · LE 0 Br 25 · life 0.2..0.7 · EmitCount 5, delay 0.3 · speed 31.601..383.73 · drag 5 · size 0 > 9.523±9.523 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #79ff8f · rot 0..90 · Z 0.5 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Lightning 3** @Particles(Part 7.665,3.148,3.833) — tex `12859225448` (4x4 OneShot) · Facing · LE 1 Br 30 · life 0.2..0.7 · EmitCount 5, delay 0.3 · speed 20.087..243.907 · drag 5 · size 0 > 6.053±6.053 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #79ff8f · rot 0..130 · Z 0.5 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Debris 2** @Particles(Part 7.665,3.148,3.833) — tex `76816188348239` (4x4 OneShot startRandom) · VelPar · LE 0 Br 7.5 · life 0.2..0.7 · EmitCount 2, delay 0.3 · speed 20.087..243.907 · drag 5 · size 0:0, 0.263:6.976±3.986, 1:0 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #fff570 · rot 90 · Z 0.5 · squash 0.5±0.36 > 0.5±0.36 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Sticks 2** @Particles(Part 7.665,3.148,3.833) — tex `10439119562` · VelPar · LE 0 Br 10 · life 0.2..0.7 · EmitCount 10, delay 0.3 · speed 20.087..243.907 · drag 5 · size 0:0, 0.263:6.976±3.986, 1:0 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #86ff9e · rot 90 · squash 0.5±0.36 > 0.5±0.36 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Lighting 2** @Particles(Part 7.665,3.148,3.833) — tex `12859278620` (4x4 OneShot startRandom) · Facing · LE 0 Br 25 · life 0.2..0.7 · EmitCount 10, delay 0.3 · speed 20.087..243.907 · drag 5 · size 0 > 6.053±6.053 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #79ff8f · rot 90 · Z 0.5 · squash 0.5±0.36 > 0.5±0.36 · Disc/Volume/Outward partial 0 · Locked · emitFace Left
- **Lightning** @Particles(Part 7.665,3.148,3.833) — tex `13780092154` (4x4 OneShot startRandom) · Facing · LE 0 Br 25 · life 0.2..0.7 · EmitCount 5, delay 0.3 · speed 20.087..243.907 · drag 5 · size 0 > 6.053±6.053 · transp 0:0, 0.602:0.006, 0.711:0.894, 1:1 · color #79ff8f · rot 0..90 · Z 0.5 · Disc/Volume/Outward partial 0 · Locked · emitFace Left

### Dash/Dust 1
![[rvs_photo_0085.jpg|360]]
4 emitters · 4/4 one-shot (EmitCount) · beats 0.3s×4 · ends about 2.55s

- **Smoke1** @Dust(Part 105.069,3.783,3.039) — tex `12350056117` (4x4 OneShot) · Facing · LE 0 Br 0.45 · life 0.35..2 · EmitCount 60, delay 0.3, duration 0.25 · speed 20..600 · spread 5,10 · drag 10 · acc 100,10,-10 · size 8±3.25 > 16.875±2.125 · transp 0:1, 0.03:0.963, 1:1 · color #e5e5e5 · rot -180..180 · rotSpeed -20..20 · Z 1 · Locked · emitFace Right
- **Smoke2** @Dust(Part 105.069,3.783,3.039) — tex `11866744589` (4x4 OneShot) · Facing · LE 0 Br 0.45 · life 0.35..2 · EmitCount 60, delay 0.3, duration 0.25 · speed 20..600 · spread 5,10 · drag 10 · acc 100,10,-10 · size 8±3.25 > 16.875±2.125 · transp 0:1, 0.03:0.963, 1:1 · color #e5e5e5 · rot -180..180 · rotSpeed -20..20 · Z 1 · Locked · emitFace Right
- **Smoke3** @Dust(Part 105.069,3.783,3.039) — tex `11867375448` (4x4 OneShot) · Facing · LE 0 Br 0.45 · life 0.35..2 · EmitCount 60, delay 0.3, duration 0.25 · speed 20..600 · spread 5,10 · drag 10 · acc 100,10,-10 · size 8±3.25 > 16.875±2.125 · transp 0:1, 0.03:0.963, 1:1 · color #e5e5e5 · rot -180..180 · rotSpeed -20..20 · Z 1 · Locked · emitFace Right
- **Dust** @Dust — tex `108371835821592` (4x4 OneShot) · VelPerp · LE 0 LI 1 · life 0.9..1.2 · EmitCount 2, delay 0.3 · speed 0.016 · size 0:40±15, 0.333:40±15, 0.667:40±15, 1:40±15, 1:40±15 · transp 0:1, 0.198:0.85±0.05, 1:1 · color #ffffff · squash -1 · Locked

### Dash/Dust 2
![[rvs_photo_0086.jpg|360]]
Same layers as **Dash/Dust 1**.

### Dash/Effects
![[rvs_photo_0087.jpg|360]]
23 emitters · 23/23 one-shot (EmitCount) · beats 0.3s×23 · ends about 3.3s

- **Sticks** @Line — tex `10439119562` · VelPar · LE 1 Br 10 · life 0.4..0.75 · EmitCount 80, delay 0.3 · speed 131.448..569.61 · drag 8 · size 0:0, 0.263:3.987±2.278, 1:0 · transp 0 · color #63ff6d · rot 90 · Z 0.5 · squash 2.362±0.623 > 2.288±0.713 · Disc/Surface/Outward partial 0
- **Circle 1** @Wind 2 — tex `16477162837` (4x4 OneShot) · VelPerp · LE 0 Br 50 · life 1..1.75 · EmitCount 2, delay 0.3, duration 0.3 · speed 43.816..262.897 · drag 4.75 · size 0:10.695±5.759, 0.333:12.615±5.759, 0.667:14.535±5.759, 1:16.454±5.759, 1:16.454±5.759 · transp 0.7 > 1 · color 0:#d1ffc0, 0.199:#83fc87, 0.396:#1fd534, 0.484:#050000, 1:#000000 · rot -360..360 · Z 1 · Disc/Surface/Outward partial 0
- **Circle 1 (no drag)** @Wind 2 — tex `16477162837` (4x4 OneShot) · VelPerp · LE 0 Br 50 · life 0.575 · EmitCount 2, delay 0.3, duration 0.3 · speed 35.053..219.081 · size 0:12.892±1.611, 0.1:12.247±1.611, 0.2:11.603±1.611, 0.3:10.958±1.611, 0.4:10.314±1.611, 0.5:9.669±1.611, 0.6:9.024±1.611, 0.7:8.38±1.611, 0.8:7.735±1.611, 0.9:7.091±1.611, 1:6.446±1.611, 1:6.446±1.611 · transp 0.7 > 1 · color 0:#c6ffb5, 0.138:#b3ffa5, 1:#6fff67 · rot -360..360 · Z 1 · Disc/Surface/Outward partial 0 · Locked
- **Wind 1** @Wind 2 — tex `75465085136894` · VelPerp · LE 0 Br 10 · life 0.6..1.2 · EmitCount 2, delay 0.3 · speed 43.816..438.161 · drag 6 · size 14.137 > 26.072 · transp 0:1, 0.052:0.925, 1:1 · color 0:#b7ff95, 0.701:#474141, 1:#434343 · rot -180..180 · rotSpeed -60..60 · Z 1 · Locked
- **Circle 1** @Wind — tex `16477162837` (4x4 OneShot) · VelPerp · LE 0 Br 50 · life 1..1.75 · EmitCount 2, delay 0.3, duration 0.3 · speed 27.418..88.129 · drag 4.75 · size 0:7.13±3.839, 0.333:8.41±3.839, 0.667:9.69±3.839, 1:10.97±3.839, 1:10.97±3.839 · transp 0.7 > 1 · color 0:#d1ffc0, 0.199:#83fc87, 0.396:#1fd534, 0.484:#050000, 1:#000000 · rot -360..360 · Z 1 · Disc/Surface/Outward partial 0
- **Circle 1 (no drag)** @Wind — tex `16477162837` (4x4 OneShot) · VelPerp · LE 0 Br 50 · life 0.575 · EmitCount 2, delay 0.3, duration 0.3 · speed 19.197..109.695 · size 0:8.595±1.074, 0.1:8.165±1.074, 0.2:7.735±1.074, 0.3:7.306±1.074, 0.4:6.876±1.074, 0.5:6.446±1.074, 0.6:6.016±1.074, 0.7:5.587±1.074, 0.8:5.157±1.074, 0.9:4.727±1.074, 1:4.297±1.074, 1:4.297±1.074 · transp 0.7 > 1 · color 0:#c6ffb5, 0.138:#b3ffa5, 1:#6fff67 · rot -360..360 · Z 1 · Disc/Surface/Outward partial 0 · Locked
- **Wind 1** @Wind — tex `75465085136894` · VelPerp · LE 0 Br 10 · life 0.6..1.2 · EmitCount 2, delay 0.3 · speed 9.792..107.713 · drag 6 · size 9.425 > 17.381 · transp 0:1, 0.052:0.925, 1:1 · color 0:#b7ff95, 0.701:#474141, 1:#434343 · rot -180..180 · rotSpeed -60..60 · Z 1 · Locked
- **Shockwave2** @Effect(ori 0,0,85) — tex `16477162837` (4x4 OneShot) · VelPar · LE 1 Br 10 · life 0.3..0.6 · EmitCount 10, delay 0.3 · speed 0.007 · spread 360,-360 · size 0:5.999, 0.333:21.996, 0.667:37.993, 1:53.989, 1:53.989 · transp 0 > 1 · color 0:#ffffff, 0.467:#64ff53, 1:#80ff59 · rot -360..360 · Z 1.5 · Locked
- **Gust 1** @Effect(ori 0,0,85) — tex `16026345008` (4x4 OneShot) · VelPerp · LE 1 Br 0.15 · life 0.75..3 · EmitCount 3.5, delay 0.3 · speed 0.017 · spread 22,22 · size 0:0±8.31, 0.1:16.789±8.31, 0.2:20.226±8.31, 0.3:21.921±8.31, 0.4:22.881±8.31, 0.5:23.47±8.31, 0.6:23.865±8.31, 0.7:24.162±8.31, 0.8:24.419±8.31, 0.9:24.676±8.31, 1:24.956±8.31, 1:24.956±8.31 · transp 0:0.5, 0.1:0.586, 0.2:0.665, 0.3:0.738, 0.4:0.803, 0.5:0.861, 0.6:0.91, 0.7:0.95, 0.8:0.979, 0.9:0.996, 1:1 · color #fdfdfd · rot 0..360
- **Air ** @Effect(ori 0,0,85) — tex `17533636711` · VelPerp · LE 1 · life 0.3..0.58 · EmitCount 8, delay 0.3 · speed 3.949..33.968 · drag 5 · size 0:-36.162, 0.053:-10.598, 0.105:-1.844, 0.158:4.135, 0.21:8.674, 0.263:12.29, 0.316:15.249, 0.368:17.708, 0.421:19.771, 0.474:21.509, 0.526:22.974, 0.579:24.208, 0.632:25.24, 0.684:26.098, 0.737:26.803, 0.789:27.376, 0.842:27.837, 0.895:28.212, 0.947:28.539, 1:28.93 · transp 0:0.3, 0.1:0.413, 0.2:0.519, 0.3:0.618, 0.4:0.71, 0.5:0.792, 0.6:0.864, 0.7:0.923, 0.8:0.967, 0.9:0.993, 1:1 · color #ffffff · rot 0..360 · rotSpeed -50..50
- **Gust 2** @Effect(ori 0,0,85) — tex `14006234837` (4x4 OneShot) · VelPerp · LE 1 Br 0.15 · life 0.75..3 · EmitCount 7, delay 0.3 · speed 0.017 · spread 22,22 · size 0:0±8.31, 0.1:16.789±8.31, 0.2:20.226±8.31, 0.3:21.921±8.31, 0.4:22.881±8.31, 0.5:23.47±8.31, 0.6:23.865±8.31, 0.7:24.162±8.31, 0.8:24.419±8.31, 0.9:24.676±8.31, 1:24.956±8.31, 1:24.956±8.31 · transp 0:0.5, 0.1:0.586, 0.2:0.665, 0.3:0.738, 0.4:0.803, 0.5:0.861, 0.6:0.91, 0.7:0.95, 0.8:0.979, 0.9:0.996, 1:1 · color #fdfdfd · rot 0..360
- **Sticks** @Effect(ori 0,0,85) — tex `10439119562` · VelPar · LE 1 Br 7.5 · life 0.4..1 · EmitCount 100, delay 0.3 · speed 42.036..191.071 · spread 0,360 · drag 8 · size 0:0, 0.263:2.229±1.274, 1:0 · transp 0 · color 0:#ffffff, 0.483:#6cff5c, 1:#41ff2c · rot 90 · Z 0.5 · squash 0.5±0.36 > 0.5±0.36
- **Spots** @Effect(ori 0,0,85) — tex `8511527728` · Facing · LE 1 Br 0.1 · life 0.75..2.5 · EmitCount 75, delay 0.3 · speed 2.94..44.1 · spread 95,95 · drag 4 · size 0:0, 0.18:1.092±0.125, 1:0 · transp 0:0.25, 0.1:0.371, 0.2:0.484, 0.3:0.591, 0.4:0.689, 0.5:0.777, 0.6:0.854, 0.7:0.917, 0.8:0.965, 0.9:0.993, 1:1 · color 0:#ffffff, 0.483:#44ff2f, 1:#2cff21 · rot 0..360 · rotSpeed -166..166 · Z 1.25
- **Debris 2** @Effect(ori 0,0,85) — tex `5688488020` · VelPar · LE 1 Br 7.5 · life 0.4..1 · EmitCount 30, delay 0.3 · speed 42..132 · spread 51,360 · drag 8 · acc 0,-18,0 · size 0:0, 0.262:0.557±0.478, 1:0 · transp 0 · color 0:#ffffff, 0.483:#a3ff41, 1:#ffffff · rot 90 · Z 0.5 · squash 0.5±0.36 > 0.5±0.36
- **Debris 1** @Effect(ori 0,0,85) — tex `243664729` · VelPar · LE 1 Br 7.5 · life 0.4..1 · EmitCount 30, delay 0.3 · speed 42..132 · spread 51,360 · drag 8 · acc 0,-18,0 · size 0:0, 0.262:0.557±0.478, 1:0 · transp 0 · color 0:#ffffff, 0.483:#a3ff41, 1:#ffffff · rot 90 · Z 0.5 · squash 0.5±0.36 > 0.5±0.36
- **Circle 1** @Wind 3 — tex `16477162837` (4x4 OneShot) · VelPerp · LE 0 Br 50 · life 1..1.75 · EmitCount 5, delay 0.3, duration 0.3 · speed 6.75..54 · drag 4.75 · size 0:9.626±5.183, 0.333:11.353±5.183, 0.667:13.081±5.183, 1:14.809±5.183, 1:14.809±5.183 · transp 0.7 > 1 · color 0:#d1ffc0, 0.199:#83fc87, 0.396:#1fd534, 0.484:#050000, 1:#000000 · rot -360..360 · Z 1 · Disc/Surface/InAndOut partial 0
- **Circle 1 (no drag)** @Wind 3 — tex `16477162837` (4x4 OneShot) · VelPerp · LE 0 Br 50 · life 0.575 · EmitCount 5, delay 0.3, duration 0.3 · speed 6.75..67.5 · size 0:11.603±1.45, 0.1:11.023±1.45, 0.2:10.443±1.45, 0.3:9.862±1.45, 0.4:9.282±1.45, 0.5:8.702±1.45, 0.6:8.122±1.45, 0.7:7.542±1.45, 0.8:6.962±1.45, 0.9:6.381±1.45, 1:5.801±1.45, 1:5.801±1.45 · transp 0.7 > 1 · color 0:#c6ffb5, 0.138:#b3ffa5, 1:#6fff67 · rot -360..360 · Z 1 · Disc/Surface/InAndOut partial 0 · Locked
- **Wind 1** @Wind 3 — tex `75465085136894` · VelPerp · LE 0 Br 10 · life 0.6..1.2 · EmitCount 5, delay 0.3 · speed 5.4..60.75 · drag 6 · size 12.724 > 23.464 · transp 0:1, 0.052:0.925, 1:1 · color 0:#b7ff95, 0.701:#474141, 1:#434343 · rot -180..180 · rotSpeed -60..60 · Z 1 · Box/Volume/InAndOut · Locked
- **FWOOSH** @Attachment — tex `17166199796` · VelPar · LE 0 Br 25 · life 0.3 · EmitCount 7, delay 0.3 · speed -150 · size 16.738±4.185 > 16.738±4.185 · transp 0:0, 0.082:0.856, 0.568:1, 1:1 · color #b0ff9e · rot 90 · squash 0:1.462, 0.41:3, 1:-0.938 · Disc/Surface/Outward partial 0
- **FWOOSH2** @Attachment — tex `91401201051010` (4x4 OneShot) · VelPar · LE 0 Br 25 · life 0.55 · EmitCount 7, delay 0.3 · speed -131.448 · size 8.369±2.092 > 8.369±2.092 · transp 0:0, 0.555:1, 0.56:0, 0.561:1, 1:1 · color #65ff6f · rot -90 · squash 0:1.462, 0.405:1.462, 1:-0.938 · Disc/Surface/Outward partial 0
- **FWOOSH3** @Attachment — tex `15719007646` (4x4 OneShot) · VelPar · LE 0 Br 25 · life 0.55 · EmitCount 7, delay 0.3 · speed -131.448 · size 8.369±2.092 > 8.369±2.092 · transp 0:0, 0.555:1, 0.56:0, 0.561:1, 1:1 · color #65ff6f · rot -90 · squash 0:1.462, 0.405:1.462, 1:-0.938 · Disc/Surface/Outward partial 0
- **FWOOSH4** @Attachment — tex `11862186106` (4x4 OneShot) · VelPar · LE 0 Br 25 · life 0.55 · EmitCount 7, delay 0.3 · speed -131.448 · size 8.369±2.092 > 8.369±2.092 · transp 0:0, 0.555:1, 0.56:0, 0.561:1, 1:1 · color #65ff6f · rot -90 · squash 0:1.462, 0.405:1.462, 1:-0.938 · Disc/Surface/Outward partial 0
- **FWOOSH5** @Attachment — tex `88093431422427` · VelPar · LE 0 Br 25 · life 0.55 · EmitCount 7, delay 0.3 · speed -131.448 · size 8.369±2.092 > 8.369±2.092 · transp 0:0, 0.555:1, 0.56:0, 0.561:1, 1:1 · color #65ff6f · rot -90 · squash 0:3, 0.403:3, 1:-0.938 · Disc/Surface/Outward partial 0

### Dash/Line
![[rvs_photo_0088.jpg|360]]
1 emitters · 1/1 one-shot (EmitCount) · ends about 0.2s

- **Line** @Line — tex `7994629137` · VelPar · LE 0 Br 50 · life 0.2 · EmitCount 1 · speed -145.977 · size 0:0, 0.333:7.412, 0.667:14.823, 1:22.235, 1:22.235 · transp 0 · color #92ff8c · Z 5 · squash 0:3, 0.19:3, 1:-1.462 · Locked


## DebrisModule

### DebrisModule
![[rvs_photo_0089.jpg|360]]
1 trails

- Trail **Trail** — tex `15337181686` · Static len 40 · life 0.5 · width 3.3 · widthScale 1 > 0 · minLen 0 · LE 0 · transp 0.65 > 1 · color #ffffff · FaceCamera


## Depth Trident

### Depth Trident
![[rvs_photo_0090.jpg|360]]
10 emitters, 22 beams · 0/10 one-shot (EmitCount) · ends about 3s

- **ParticleEmitter** @Depth Trident(Part 1.6,7.3,0.91) — tex `14200879082` (4x4 OneShot) · VelPar · LE 1 · life 0.65..1 · Rate 150 · speed 0.25..6.5 · spread 1,1 · drag 2 · acc 0,5,0 · size 0.312±0.312 > 1.438±0.875 · transp 0:1, 0.301:0.77, 1:1 · color 0:#3072ff, 0.403:#61f2ff, 0.747:#39ff7b, 1:#14ffcc · rot 90 · Z -0.35 · squash 0:0, 0.246:0.637, 1:-0.6±0.338 · Locked
- **ParticleEmitter** @Head vfx holder — tex `14937231139` (4x4 OneShot) · VelPerp · LE 1 · life 0.65..1.5 · Rate 5 · speed 0.001 · spread 5,5 · size 0:1.125±0.438, 0.197:1.875±0.438, 1:2.312±1 · transp 0:1, 0.503:0.198, 1:1 · color 0:#54d1ff, 0.379:#2694e8, 0.747:#39ff7b, 1:#14ffcc · rot -360..360 · squash 0.1 · Locked
- **ParticleEmitter** @Head vfx holder — tex `136156371157212` (4x4 OneShot) · VelPerp · LE 0.5 Br 3 · life 2 · Rate 2 · speed -0.1..0.1 · drag 3 · size 1 · transp 0:1, 0.495:0, 1:1 · color #35ff7f · Locked
- **ParticleEmitter** @Head vfx holder — tex `14850580310` (4x4 OneShot) · Facing · LE 0 LI 1 · life 1 · Rate 5 · speed -0.1..0.1 · drag 3 · size 0.6 · transp 0:1, 0.495:0, 1:1 · color #beffed > #38ff88 · rot -360..360 · Locked
- **ParticleEmitter** @Head vfx holder — tex `139973134096587` · Facing · LE 1 Br 5 · life 0.65..1.5 · Rate 5 · speed 0.25..3.5 · spread 360,5 · drag 2 · acc 0,5,0 · size 1.125±0.438 > 2.312±1 · transp 0:1, 0.296:0, 1:1 · color 0:#54d1ff, 0.747:#39ff7b, 1:#14ffcc · rot -360..360 · Locked
- **ParticleEmitter** @Head vfx holder — tex `14200879082` (4x4 OneShot) · VelPar · LE 1 · life 0.65..1 · Rate 100 · speed 0.25..6.5 · spread 360,5 · drag 2 · acc 0,5,0 · size 0.312±0.312 > 0.875±0.875 · transp 0:1, 0.301:0.77, 1:1 · color 0:#3072ff, 0.403:#61f2ff, 0.747:#39ff7b, 1:#14ffcc · rot 90 · Z -0.35 · squash 0:0, 0.246:0.637, 1:-0.6±0.338 · Locked
- **ParticleEmitter** @Bottom — tex `13271628051` · Facing · LE 0.7 Br 2 · life 0.15..0.65 · Rate 15 · speed 0 · spread 360,360 · drag 2 · size 1 · transp 0:1, 0.301:0, 0.502:0, 0.699:0, 1:1 · color #4096ff · squash 0:0, 0.519:0±3, 1:0.075±2.925 · Locked
- **ParticleEmitter** @Bottom — tex `13401485822` · Facing · LE 1 Br 2 · life 0.75..1 · Rate 25 · speed 0 · spread 360,360 · drag 2 · size 0.75±0.75 > 0 · transp 1 > 0.388 · color 0:#2097ff, 0.656:#0fff7f, 1:#26ff8b · rot -360..360 · rotSpeed 150..300 · Locked
- **ParticleEmitter** @Bottom — tex `108671638834303` · Facing · LE 1 Br 5 · life 3 · Rate 35 · speed 0 · spread 360,360 · drag 2 · size 0 > 0.875±0.875 · transp 0:0, 0.775:0, 1:1 · color #27a1ff · rot -360..360 · rotSpeed -100..-10 · Locked
- **ParticleEmitter** @Bottom — tex `14200879082` (4x4 OneShot) · VelPar · LE 1 · life 0.65..1 · Rate 55 · speed 5 · spread 15,15 · drag 2 · acc 0,-1,0 · size 0.312±0.312 > 1.438±0.875 · transp 0:1, 0.287:0.842, 1:1 · color 0:#3072ff, 0.403:#61f2ff, 0.747:#39ff7b, 1:#14ffcc · rot 90 · Z -0.35 · squash 0:0, 0.246:0.637, 1:1.012±0.338 · Locked
- Beam **Smoke** — tex `13315699616` · Stretch len 0.75 speed 1 · width 0 > 3 · length 7.968 · seg 10 · LE 1 Br 2 · transp 0:1, 0.5:0.23, 1:1 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Shine** — tex `128120435243451` · Stretch len 0.1 speed 0.5 · width 1.5 > 1.5 · length 7.968 · seg 10 · LE 1 · transp 0:1, 0.198:0, 0.803:0, 1:1 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera · Z 0.25
- Beam **Shine** — tex `115544666170781` · Stretch len 1 speed 1 · width 0.75 > 0.75 · length 7.968 · seg 10 · LE 1 Br 3 · transp 0:1, 0.198:0, 0.803:0, 1:1 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera · Z 0.25
- Beam **Beam 2** — tex `18824145778` · Stretch len 1 speed 1 · width 0.7 > 0.7 · length 7.968 · seg 10 · LE 0.35 Br 2 · transp 0:1, 0.198:0, 0.803:0, 1:1 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Beam** — tex `14261159751` · Stretch len 1 speed 1 · width 0.25 > 0.25 · length 7.968 · seg 10 · LE 0.35 Br 2 · transp 0:1, 0.217:0.254, 0.5:0, 1:1 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.735:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Shine** — tex `115544666170781` · Stretch len 1 speed 1 · width 0.5 > 0 · length 2.36 · seg 10 · LE 1 Br 5 · transp 0:1, 0.198:0, 0.803:0, 1:1 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera · Z 0.25
- Beam **Shine** — tex `128120435243451` · Stretch len 0.1 speed 0.5 · width 1 > 0 · length 2.36 · seg 10 · LE 1 · transp 0:1, 0.198:0, 0.803:0, 1:1 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera · Z 0.25
- Beam **Beam** — tex `14261159751` · Stretch len 1 speed 1 · width 0.15 > 0 · length 2.36 · seg 10 · LE 0.35 Br 2 · transp 0:1, 0.5:0, 1:1 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.735:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Beam 2** — tex `18824145778` · Stretch len 1 speed 1 · width 0.45 > 0 · length 2.36 · seg 10 · LE 0.35 Br 2 · transp 0:1, 0.198:0, 0.803:0, 1:1 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Aura** — tex `18824145778` · Stretch len 1 speed 1 · width 2 > 0.01 · length 4.857 · seg 100 · LE 0.35 Br 5 · transp 0:1, 0.189:1, 0.621:0, 1:0 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Sharp2** — tex `15827006625` · Stretch len 1 speed 1 · width 2 > 0.01 · length 4.857 · seg 100 · LE 1 Br 15 · transp 0:1, 0.617:1, 0.807:0, 1:0 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Sharp** — tex `14261159751` · Stretch len 1 speed 1 · width 0.85 > 0.01 · length 4.857 · seg 100 · LE 0.35 Br 5 · transp 0:1, 0.206:1, 0.803:0, 1:1 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Aura** — tex `18824145778` · Stretch len 1 speed 1 · width 2 > 0.01 · length 5.083 · curve 3,0 · seg 100 · LE 0.35 Br 5 · transp 0:1, 0.189:1, 0.621:0, 1:0 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Sharp** — tex `14261159751` · Stretch len 1 speed 1 · width 0.85 > 0.01 · length 5.083 · curve 3,0 · seg 100 · LE 0.35 Br 5 · transp 0:1, 0.206:1, 0.803:0, 1:1 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Sharp2** — tex `15827006625` · Stretch len 1 speed 1 · width 2 > 0.01 · length 5.083 · curve 3,0 · seg 100 · LE 1 Br 15 · transp 0:1, 0.617:1, 0.807:0, 1:0 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Aura** — tex `18824145778` · Stretch len 1 speed 1 · width 2 > 0.01 · length 5.083 · curve -3,0 · seg 100 · LE 0.35 Br 5 · transp 0:1, 0.189:1, 0.621:0, 1:0 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Sharp** — tex `14261159751` · Stretch len 1 speed 1 · width 0.85 > 0.01 · length 5.083 · curve -3,0 · seg 100 · LE 0.35 Br 5 · transp 0:1, 0.206:1, 0.803:0, 1:1 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Sharp2** — tex `15827006625` · Stretch len 1 speed 1 · width 2 > 0.01 · length 5.083 · curve -3,0 · seg 100 · LE 1 Br 15 · transp 0:1, 0.617:1, 0.807:0, 1:0 · color 0:#6ca7ff, 0.368:#0ca5d3, 0.739:#39ff7b, 1:#0effbb · FaceCamera
- Beam **Beam (4)** ×4 — tex `8098345726` · Stretch len 7 speed 0.5 · width 0.5 > 0.5 · length 6.756 · curve -1.75,-0.35 · seg 100 · LE 0.75 Br 2 · transp 0:1, 0.497:0, 1:1 · color 0:#5789ff, 0.161:#3a86ff, 0.54:#23ff7f, 0.782:#1385ff, 1:#0037ff · FaceCamera


## explosion

### explosion
![[rvs_photo_0091.jpg|360]]
23 emitters · 23/23 one-shot (EmitCount) · ends about 1.5s

- **smoke1a** @groundatt — tex `115498973868996` (4x4 OneShot) · Facing · LE 0 Br 0.5 LI 1 · life 0.5..1 · EmitCount 10 · speed 40..60 · spread 0,360 · drag 10 · acc 0,-10,0 · size 0:0±1, 0.1:1.556±1, 0.2:2.044±1, 0.3:2.353±1, 0.4:2.57±1, 0.5:2.726±1, 0.6:2.839±1, 0.7:2.917±1, 0.8:2.967±1, 0.9:2.993±1, 1:3±1, 1:3±1 · transp 0:0, 0.1:0.259, 0.2:0.341, 0.3:0.392, 0.4:0.428, 0.5:0.454, 0.6:0.473, 0.7:0.486, 0.8:0.494, 0.9:0.499, 1:0.5, 1:0.5 · color #d6d6d6 · rot -360..360 · Locked
- **smoke1b** @groundatt — tex `89287393208800` (4x4 OneShot) · Facing · LE 0 Br 0.5 LI 1 · life 0.5..1 · EmitCount 10 · speed 40..60 · spread 0,360 · drag 10 · size 0:0±1, 0.1:1.556±1, 0.2:2.044±1, 0.3:2.353±1, 0.4:2.57±1, 0.5:2.726±1, 0.6:2.839±1, 0.7:2.917±1, 0.8:2.967±1, 0.9:2.993±1, 1:3±1, 1:3±1 · transp 0:0, 0.1:0.259, 0.2:0.341, 0.3:0.392, 0.4:0.428, 0.5:0.454, 0.6:0.473, 0.7:0.486, 0.8:0.494, 0.9:0.499, 1:0.5, 1:0.5 · color #d6d6d6 · rot -360..360 · Locked
- **smoke1c** @groundatt — tex `111074155179460` (4x4 OneShot) · Facing · LE 0 Br 0.5 LI 1 · life 0.5..1 · EmitCount 10 · speed 40..60 · spread 0,360 · drag 10 · acc 0,-15,0 · size 0:0±1, 0.1:1.556±1, 0.2:2.044±1, 0.3:2.353±1, 0.4:2.57±1, 0.5:2.726±1, 0.6:2.839±1, 0.7:2.917±1, 0.8:2.967±1, 0.9:2.993±1, 1:3±1, 1:3±1 · transp 0:0, 0.1:0.259, 0.2:0.341, 0.3:0.392, 0.4:0.428, 0.5:0.454, 0.6:0.473, 0.7:0.486, 0.8:0.494, 0.9:0.499, 1:0.5, 1:0.5 · color #c0c0c0 · rot -360..360 · Locked
- **groundslash** @groundatt — tex `72840733104917` (8x8 OneShot) · VelPerp · LE 0 Br 30 · life 0.1..0.3 · EmitCount 10 · speed 0.001 · size 0:0±5, 0.1:2.514±5, 0.2:3.319±5, 0.3:3.839±5, 0.4:4.208±5, 0.5:4.481±5, 0.6:4.681±5, 0.7:4.827±5, 0.8:4.925±5, 0.9:4.982±5, 1:5±5, 1:5±5 · transp 0 · color #ff311a · rot -360..360 · Z 0.2 · Locked
- **groundshade1** @groundatt — tex `1075864321` · VelPerp · LE 0.5 Br 10 · life 0.5 · EmitCount 1 · speed 0.001 · size 0:4, 0.1:9.531, 0.2:11.302, 0.3:12.445, 0.4:13.258, 0.5:13.857, 0.6:14.299, 0.7:14.618, 0.8:14.835, 0.9:14.961, 1:15, 1:15 · transp 0:0, 0.1:0.503, 0.2:0.664, 0.3:0.768, 0.4:0.842, 0.5:0.896, 0.6:0.936, 0.7:0.965, 0.8:0.985, 0.9:0.996, 1:1 · color 0:#ee4d25, 0.235:#e14823, 1:#4e130e · rot -360..360 · Locked
- **groundsphere1** @groundatt — tex `14480839965` (4x4 OneShot) · VelPerp · LE 0.5 Br 20 · life 0.2 · EmitCount 1 · speed 0.001 · size 6 · transp 0:0, 0.1:0.004, 0.2:0.015, 0.3:0.035, 0.4:0.066, 0.5:0.11, 0.6:0.171, 0.7:0.256, 0.8:0.374, 0.9:0.554, 1:1 · color #f62c14 · rot -30 · Z 0.3 · Locked
- **cracka1** @groundatt — tex `13782458713` (4x4 OneShot) · VelPerp · LE 0.4 Br 2 · life 1 · EmitCount 1 · speed 0.001 · size 5.5 · transp 0.5 · color 0:#ee4d25, 0.242:#8f2b17, 1:#4e130e · rot -360..360 · Z 0.8 · Locked
- **crackb1** @groundatt — tex `14163275307` · VelPerp · LE 0.2 Br 10 LI 1 · life 1.5 · EmitCount 1 · speed 0.001 · size 15 · transp 0:0, 0.081:0, 0.1:0.48, 0.2:0.638, 0.3:0.742, 0.4:0.818, 0.5:0.875, 0.6:0.919, 0.7:0.952, 0.8:0.976, 0.9:0.993, 1:1 · color #5e5e5e · rot -360..360 · Z 0.4 · Locked
- **groundsmoke1** @groundatt — tex `16172858603` (4x4 OneShot) · VelPerp · LE 0.5 Br 0 · life 1.3 · EmitCount 3 · speed 0.001 · size 0:0, 0.1:4.799, 0.2:6.378, 0.3:7.418, 0.4:8.177, 0.5:8.75, 0.6:9.189, 0.7:9.521, 0.8:9.763, 0.9:9.925, 1:10, 1:10 · transp 0:0, 0.1:0.48, 0.2:0.638, 0.3:0.742, 0.4:0.818, 0.5:0.875, 0.6:0.919, 0.7:0.952, 0.8:0.976, 0.9:0.993, 1:1 · color #531912 > #000000 · rot -360..360 · Z 0.1 · Locked
- **groundflash1** @groundatt — tex `12363771712` · VelPerp · LE 1 Br 50 · life 0.4 · EmitCount 2 · speed 0.001 · size 10 · transp 0:0, 0.1:0.461, 0.2:0.625, 0.3:0.734, 0.4:0.812, 0.5:0.872, 0.6:0.917, 0.7:0.951, 0.8:0.976, 0.9:0.993, 1:1 · color #fe3b1f · rot -360..360 · Z 2 · Locked
- **crackc1** @groundatt — tex `11705672210` · VelPerp · LE 0.2 Br 10 LI 1 · life 1.5 · EmitCount 1 · speed 0.001 · size 10 · transp 0:0, 0.1:0.482, 0.2:0.64, 0.3:0.744, 0.4:0.82, 0.5:0.877, 0.6:0.92, 0.7:0.953, 0.8:0.977, 0.9:0.993, 1:1 · color #5e5e5e · rot -360..360 · Z 0.8 · Locked
- **sparks1a** @centeratt — tex `18777652007` (8x8 OneShot startRandom) · VelPar · LE 0.3 Br 30 · life 0.2..0.3 · EmitCount 20 · speed 20..100 · spread 30,360 · drag 5 · size 0:5±1, 0.1:2.366±1, 0.2:1.743±1, 0.3:1.416±1, 0.4:1.228±1, 0.5:1.117±1, 0.6:1.054±1, 0.7:1.021±1, 0.8:1.006±1, 0.9:1.001±1, 1:1±1 · transp 0 · color 0:#ff2a14, 0.907:#fd2a14, 1:#652615 · rot 90 · squash 0:3, 0.1:0.519±0.5, 0.2:0.681±0.5, 0.3:0.784±0.5, 0.4:0.857±0.5, 0.5:0.909±0.5, 0.6:0.946±0.5, 0.7:0.972±0.5, 0.8:0.989±0.5, 0.9:0.998±0.5, 1:1±0.5 · Locked
- **sphere1a** @centeratt — tex `15314450862` (8x8 OneShot) · Facing · LE 0 Br 50 · life 0.15 · EmitCount 1 · speed 0.001 · size 0:3, 0.1:3.96, 0.2:4.276, 0.3:4.484, 0.4:4.635, 0.5:4.75, 0.6:4.838, 0.7:4.904, 0.8:4.953, 0.9:4.985, 1:5, 1:5 · transp 0 · color #f62c14 · rot -180 · Z 0.3 · squash -0.5 · Locked
- **specs1a** @centeratt — tex `15011464541` (8x8 OneShot) · VelPerp · LE 0 Br 0.5 LI 1 · life 0.5..1 · EmitCount 5 · speed 0.001 · spread 10,10 · size 0:0±5, 0.1:4.799±5, 0.2:6.378±5, 0.3:7.418±5, 0.4:8.177±5, 0.5:8.75±5, 0.6:9.189±5, 0.7:9.521±5, 0.8:9.763±5, 0.9:9.925±5, 1:10±5, 1:10±5 · transp 0:0.391, 0.378:0.929, 0.495:1, 1:1 · color #c0c0c0 · rot -360..360 · Locked
- **wind1a** @centeratt — tex `15314650876` (4x4 OneShot) · VelPerp · LE 0 Br 0.5 LI 1 · life 0.5..1 · EmitCount 5 · speed 0.001 · spread 10,10 · size 0:0±5, 0.1:4.799±5, 0.2:6.378±5, 0.3:7.418±5, 0.4:8.177±5, 0.5:8.75±5, 0.6:9.189±5, 0.7:9.521±5, 0.8:9.763±5, 0.9:9.925±5, 1:10±5, 1:10±5 · transp 0:0.391, 0.378:0.929, 0.495:1, 1:1 · color #c0c0c0 · rot -360..360 · Locked
- **wind2a** @centeratt — tex `15314650876` (4x4 OneShot) · VelPerp · LE 0 Br 0.5 LI 1 · life 0.7..1.2 · EmitCount 10 · speed 0.001 · spread 50,50 · size 0:0±5, 0.1:4.799±5, 0.2:6.378±5, 0.3:7.418±5, 0.4:8.177±5, 0.5:8.75±5, 0.6:9.189±5, 0.7:9.521±5, 0.8:9.763±5, 0.9:9.925±5, 1:10±5, 1:10±5 · transp 0:0.391, 0.378:0.929, 0.495:1, 1:1 · color #464646 · rot -360..360 · Locked
- **flash1a** @centeratt — tex `15314495414` · Facing · LE 0.5 Br 50 · life 0.1 · EmitCount 1 · speed 0.001 · size 0:0, 0.1:3.293, 0.2:4.071, 0.3:4.48, 0.4:4.715, 0.5:4.853, 0.6:4.932, 0.7:4.974, 0.8:4.993, 0.9:4.999, 1:5, 1:5 · transp 0 · color #f62c14 · Z 0.3 · Locked
- **flash1b** @centeratt — tex `15314495414` · Facing · LE 0 · life 0.1 · EmitCount 1 · speed 0.001 · size 0:0, 0.1:2.634, 0.2:3.257, 0.3:3.584, 0.4:3.772, 0.5:3.883, 0.6:3.946, 0.7:3.979, 0.8:3.994, 0.9:3.999, 1:4, 1:4 · transp 0 · color #f62c14 · Z 0.4 · Locked
- **sparks2** @centeratt — tex `18777652007` (8x8 OneShot startRandom) · VelPar · LE 1 Br 5 · life 0.1..0.2 · EmitCount 30 · speed 20..100 · spread 30,360 · drag 5 · size 0:5±1, 0.1:2.366±1, 0.2:1.743±1, 0.3:1.416±1, 0.4:1.228±1, 0.5:1.117±1, 0.6:1.054±1, 0.7:1.021±1, 0.8:1.006±1, 0.9:1.001±1, 1:1±1 · transp 0 · color 0:#ff2a14, 0.907:#fd2a14, 1:#652615 · rot -90 · squash 3 · Locked
- **sparks1b** @centeratt — tex `18777652007` (8x8 OneShot startRandom) · VelPar · LE 0 Br 0 · life 0.2..0.3 · EmitCount 20 · speed 20..100 · spread 30,360 · drag 5 · size 0:5±1, 0.1:2.366±1, 0.2:1.743±1, 0.3:1.416±1, 0.4:1.228±1, 0.5:1.117±1, 0.6:1.054±1, 0.7:1.021±1, 0.8:1.006±1, 0.9:1.001±1, 1:1±1 · transp 0.9 · color 0:#ff2a14, 0.907:#fd2a14, 1:#652615 · rot 90 · squash 0:3, 0.1:0.519±0.5, 0.2:0.681±0.5, 0.3:0.784±0.5, 0.4:0.857±0.5, 0.5:0.909±0.5, 0.6:0.946±0.5, 0.7:0.972±0.5, 0.8:0.989±0.5, 0.9:0.998±0.5, 1:1±0.5 · Locked
- **specs2a** @centeratt — tex `10747986900` · Facing · LE 0 Br 0.5 LI 1 · life 0.5..1 · EmitCount 20 · speed 40..80 · spread 0,360 · drag 10 · size 0:0, 0.1:0.289±0.289, 0.2:0.384±0.384, 0.3:0.446±0.446, 0.4:0.492±0.492, 0.5:0.526±0.526, 0.6:0.552±0.552, 0.7:0.572±0.572, 1:0 · transp 0:0.3, 0.1:0.302, 0.2:0.31, 0.3:0.325, 0.4:0.346, 0.5:0.377, 0.6:0.421, 0.7:0.48, 0.8:0.565, 0.9:0.693, 1:1 · color #c0c0c0 · rot -360..360 · rotSpeed -360..360 · Locked
- **specs2b** @centeratt — tex `10747986900` · Facing · LE 0 Br 30 · life 0.4..0.6 · EmitCount 20 · speed 40..80 · spread 0,360 · drag 10 · size 0:0, 0.1:0.482±0.482, 0.2:0.64±0.6, 0.3:0.744±0.6, 0.4:0.82±0.6, 0.5:0.877±0.6, 0.6:0.92±0.6, 0.7:0.953±0.6, 1:0 · transp 0 · color #ff1c00 · rot -360..360 · rotSpeed -360..360 · Z 0.3 · Locked
- **fire** @centeratt — tex `15314376121` (4x4 OneShot) · Facing · LE 0.5 Br 20 · life 0.2..0.5 · EmitCount 10 · speed 20 · spread 0,360 · drag 10 · size 0:0±1, 0.1:0.963±1, 0.2:1.279±1, 0.3:1.488±1, 0.4:1.639±1, 0.5:1.753±1, 0.6:1.841±1, 0.7:1.906±1, 0.8:1.954±1, 0.9:1.986±1, 1:2±1, 1:2±1 · transp 0 · color #fe300f · rot -360..360 · Z 0.6


## Explosion Practice

### Explosion Practice
![[rvs_photo_0092.jpg|360]]
28 emitters · 25/28 one-shot (EmitCount) · beats 0s×27, 0.05s×1 · ends about 2.05s

- **Impact** @Attachment — tex `13417032203` · VelPerp · LE 1 Br 15 · life 0.05..0.1 · EmitCount 5 · speed 0.001 · spread -360,360 · size 30±3 > 0 · transp 0 · color #ff7315 · rot -360..360 · Z 2 · squash -0.1 · Locked
- **Glow** @Attachment — tex `12160798454` · Facing · LE 0 Br 5 · life 0.25 · EmitCount 1 · speed 0.001 · spread 2,2 · size 0:0, 0.1:7.463, 0.2:11.321, 0.3:13.181, 0.4:14.109, 0.5:14.583, 0.6:14.822, 0.7:14.936, 0.8:14.984, 0.9:14.998, 1:15, 1:15 · transp 0:1, 0.499:0.806, 1:1 · color #ff590c · rot 160 · Z 2 · Locked
- **ShockWave** @Attachment — tex `13450910969` (2x2 OneShot) · Facing · LE 0 Br 10 · life 0.25 · EmitCount 8 · speed 0.001 · size 0:0, 0.1:7.463, 0.2:11.321, 0.3:13.181, 0.4:14.109, 0.5:14.583, 0.6:14.822, 0.7:14.936, 0.8:14.984, 0.9:14.998, 1:15, 1:15 · transp 0 · color #ff4d11 · rot -360..360 · Z 3 · Locked
- **Fire** @Attachment — tex `11822996479` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.2..0.4 · EmitCount 15 · speed 0..50 · spread -360,360 · drag 5 · size 0:0±3, 0.1:1.99±3, 0.2:3.019±3, 0.3:3.515±3, 0.4:3.762±3, 0.5:3.889±3, 0.6:3.953±3, 0.7:3.983±3, 0.8:3.996±3, 0.9:3.999±3, 1:4±3, 1:4±3 · transp 0:0, 0.76:0, 1:1 · color #ff893a · rot -360..360 · Z 2 · Locked
- **burst** @Attachment — tex `13401773376` · VelPar · LE 1 Br 10 · life 0.1..0.2 · EmitCount 5 · speed 0.001 · spread -360,360 · size 0:0±3, 0.1:7.961±3, 0.2:12.076±3, 0.3:14.06±3, 0.4:15.049±3, 0.5:15.555±3, 0.6:15.81±3, 0.7:15.932±3, 0.8:15.982±3, 0.9:15.998±3, 1:16±3, 1:16±3 · transp 0:1, 0.395:0.826, 0.593:0.923, 0.727:0.949, 1:1 · color #ff4810 · rot -360..360 · squash 0.3 · Locked
- **ParticleEmitter** @Attachment — tex `12817881196` (4x4 OneShot) · VelPar · LE 1 Br 6 · life 0.3..0.5 · EmitCount 5 · speed 0.01 · spread 360,360 · drag 7 · size 0:0±5, 0.1:6.195±5, 0.2:10.396±5, 0.3:13.067±5, 0.4:14.76±5, 0.5:15.861±5, 0.6:16.601±5, 0.7:17.116±5, 0.8:17.49±5, 0.9:17.774±5, 1:18±5 · transp 0:0, 0.405:0.063, 1:1 · color #ff5b0f · rot -360..360 · rotSpeed -350..-10
- **Fire** @Attachment — tex `13765238618` (4x4 OneShot) · Facing · LE 0 Br 15 · life 0.2..0.8 · EmitCount 25 · speed 0..100 · spread -360,360 · drag 10 · size 0:0±3, 0.1:2.985±3, 0.2:4.529±3, 0.3:5.272±3, 0.4:5.644±3, 0.5:5.833±3, 0.6:5.929±3, 0.7:5.974±3, 0.8:5.993±3, 0.9:5.999±3, 1:6±3, 1:6±3 · transp 0:0, 0.76:0, 1:1 · color 0:#ff640b, 0.799:#000000, 1:#000000 · rot -360..360 · Z 1 · Locked
- **Spread1** @Attachment — tex `196969716` · VelPar · LE 1 Br 10 · life 0.2..0.3 · EmitCount 25 · speed 80..180 · spread 360,360 · drag 18 · size 0:0, 0.299:0.684±0.423, 1:0 · transp 0 · color #ff4406 · rot 90 · squash 0.7 > 0 · Locked
- **Flare** @Attachment — tex `13909361910` · Facing · LE 1 · life 0.1..0.3 · EmitCount 5 · speed 0.002 · size 0:0, 0.1:8.956, 0.2:13.586, 0.3:15.817, 0.4:16.93, 0.5:17.499, 0.6:17.787, 0.7:17.923, 0.8:17.98, 0.9:17.998, 1:18, 1:18 · transp 0:1, 0.014:0.845, 1:1 · color #ff3f05 · Z 8
- **Crescents** @Attachment — tex `10176632695` · VelPerp · LE 0 Br 5 · life 0.2..0.4 · EmitCount 3 · speed 0.1 · spread 360,360 · size 0:0±3, 0.1:7.463±3, 0.2:11.321±3, 0.3:13.181±3, 0.4:14.109±3, 0.5:14.583±3, 0.6:14.822±3, 0.7:14.936±3, 0.8:14.984±3, 0.9:14.998±3, 1:15±3, 1:15±3 · transp 0.575 > 1 · color #ff5c0a · rot 0..400
- **Crescents** @Attachment — tex `10176632695` · VelPerp · LE 0 Br 15 · life 0.2..0.4 · EmitCount 3 · speed 0.1 · spread 360,360 · size 0:0±3, 0.1:7.463±3, 0.2:11.321±3, 0.3:13.181±3, 0.4:14.109±3, 0.5:14.583±3, 0.6:14.822±3, 0.7:14.936±3, 0.8:14.984±3, 0.9:14.998±3, 1:15±3, 1:15±3 · transp 0.575 > 1 · color #000000 · rot 0..400
- **Shards** @Attachment — tex `16171607099` · VelPar · LE 1 Br 5 · life 0.2..0.4 · EmitCount 15 · speed 50..150 · spread 360,360 · drag 10 · size 0:0, 0.13:5.472±1.284, 1:0 · transp 0 · color #ff430a · rot 90 · Locked
- **Smoke** @Attachment — tex `13712007292` (4x4 Loop 5..8fps startRandom) · Facing · LE 0 · life 0.2..2 · EmitCount 15, delay 0.05 · speed 13.566..40.699 · spread 360,360 · drag 5 · size 0:0±5.427, 0.1:3.479±5.427, 0.2:6.767±5.427, 0.3:9.839±5.427, 0.4:12.669±5.427, 0.5:15.22±5.427, 0.6:17.448±5.427, 0.7:19.293±5.427, 0.8:20.677±5.427, 0.9:21.498±5.427, 1:21.706±5.427, 1:21.706±5.427 · transp 0:1, 0.076:0.471, 1:1 · color #000000 · rot -360..360
- **Mist2** @Attachment — tex `14727016281` (8x8 OneShot) · Facing · LE 0 Br 15 · life 0.2..0.4 · EmitCount 15 · speed 20..160 · spread 360,360 · drag 20 · size 0:0±3, 0.1:5.971±3, 0.2:9.057±3, 0.3:10.545±3, 0.4:11.287±3, 0.5:11.666±3, 0.6:11.858±3, 0.7:11.949±3, 0.8:11.987±3, 0.9:11.999±3, 1:12±3, 1:12±3 · transp 0 > 1 · color #ff4f0a · rot -1000..1000 · rotSpeed -10..10 · Z -1 · Box/Volume/InAndOut · TimeScale 0.5
- **Specs** @Attachment — tex `16171528032` · Facing · LE 1 Br 15 · life 0.5..1 · EmitCount 30 · speed 50..150 · spread 360,-360 · drag 12 · size 0:0, 0.28:0.619±0.3, 1:0 · transp 0 · color #ff7c30 > #ff3e03 · rot -360..360 · rotSpeed -1000..1000 · Z 4
- **Whirls2** @Attachment — tex `14006234837` (4x4 OneShot) · VelPerp · LE 0 Br 100 · life 0.5..0.7 · EmitCount 5 · speed 0.001 · spread 360,360 · size 0:0±3, 0.1:6.966±3, 0.2:10.567±3, 0.3:12.302±3, 0.4:13.168±3, 0.5:13.611±3, 0.6:13.834±3, 0.7:13.94±3, 0.8:13.985±3, 0.9:13.998±3, 1:14±3, 1:14±3 · transp 0:0, 0.5:0, 1:1 · color #ff5703 · rot -500..500 · rotSpeed 50
- **Aura** @Attachment — tex `8133065785` · VelPerp · LE 0 Br 5 · life 1 · EmitCount 1 · speed 0.004 · size 25 · transp 0.375 > 1 · color #000000 · rot 0..360 · Locked · TimeScale 0.6
- **Aura** @Attachment — tex `10357935135` · VelPerp · LE 0 Br 5 · life 1 · EmitCount 1 · speed 0.004 · size 15 · transp 0.375 > 1 · color #000000 · rot 0..360 · Locked · TimeScale 0.6
- **Shad3** @Attachment — tex `15107926359` (4x4 OneShot) · VelPerp · LE 0 · life 1 · EmitCount 2 · speed 0.001 · size 15 · transp 0:0, 0.248:0.021, 0.388:0.417, 0.559:0.765, 1:1 · color #000000 · rot -360..360
- **Fire** @Attachment — tex `13765238618` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.4..0.7 · Rate 150 · speed 0..20 · spread -360,360 · drag 15 · size 0:0±1, 0.1:0.249±1, 0.2:0.377±1, 0.3:0.439±1, 0.4:0.47±1, 0.5:0.486±1, 0.6:0.494±1, 0.7:0.498±1, 0.8:0.499±1, 0.9:0.5±1, 1:0.5±1, 1:0.5±1 · transp 0 · color #ff7c30 > #ff3503 · rot -360..360 · squash 0.2
- **Fire** @Attachment — tex `11822996479` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.4..0.7 · Rate 150 · speed 0..20 · spread -360,360 · drag 15 · size 0:0±1, 0.1:0.249±1, 0.2:0.377±1, 0.3:0.439±1, 0.4:0.47±1, 0.5:0.486±1, 0.6:0.494±1, 0.7:0.498±1, 0.8:0.499±1, 0.9:0.5±1, 1:0.5±1, 1:0.5±1 · transp 0 > 1 · color #ff7c30 > #ff3503 · rot -360..360 · Z -1 · squash 0.2
- **Whirls** @Attachment — tex `12817881196` (4x4 OneShot) · VelPerp · LE 0 Br 15 · life 0.3..0.8 · EmitCount 5, Rate 30 · speed 0.01 · spread 20,20 · drag 7 · size 0:0±1, 0.1:1.244±1, 0.2:1.887±1, 0.3:2.197±1, 0.4:2.351±1, 0.5:2.43±1, 0.6:2.47±1, 0.7:2.489±1, 0.8:2.497±1, 0.9:2.5±1, 1:2.5±1, 1:2.5±1 · transp 0:0, 0.405:0.063, 1:1 · color #ff791a · rot -360..360 · rotSpeed -350..-10
- **Whirls2** @Attachment — tex `14006234837` (4x4 OneShot) · VelPerp · LE 0 Br 100 · life 0.5..0.7 · EmitCount 10, Rate 30 · speed 0.001 · spread 20,20 · size 0:0±1, 0.1:1.244±1, 0.2:1.887±1, 0.3:2.197±1, 0.4:2.351±1, 0.5:2.43±1, 0.6:2.47±1, 0.7:2.489±1, 0.8:2.497±1, 0.9:2.5±1, 1:2.5±1, 1:2.5±1 · transp 0:0, 0.5:0, 1:1 · color #ff5703 · rot -500..500 · rotSpeed 50
- **Specs** @Attachment — tex `16171528032` · Facing · LE 1 Br 15 · life 0.5..1 · EmitCount 30, Rate 50 · speed 10..40 · spread 360,-360 · drag 18 · size 0:0, 0.279:0.261±0.142, 1:0 · transp 0 · color #ff7c30 > #ff3e03 · rot -360..360 · rotSpeed -1000..1000 · Z 4
- **BG2** @Attachment — tex `12403112662` · VelPerp · LE 0 · life 0.2..0.4 · EmitCount 10, Rate 45 · speed 0.001 · spread 20,20 · size 0:0±1, 0.1:1.493±1, 0.2:2.264±1, 0.3:2.636±1, 0.4:2.822±1, 0.5:2.917±1, 0.6:2.964±1, 0.7:2.987±1, 0.8:2.997±1, 0.9:3±1, 1:3±1, 1:3±1 · transp 0:1, 0.1:0.7, 0.502:0.7, 1:1 · color #ff5a08 · rot 0..460 · rotSpeed -100..100
- **Crescents** @Attachment — tex `10176632695` · VelPerp · LE 0 · life 0.2..0.4 · EmitCount 5, Rate 10 · speed 0.1 · spread 20,20 · size 0:0±1, 0.1:1.493±1, 0.2:2.264±1, 0.3:2.636±1, 0.4:2.822±1, 0.5:2.917±1, 0.6:2.964±1, 0.7:2.987±1, 0.8:2.997±1, 0.9:3±1, 1:3±1, 1:3±1 · transp 0.406 > 1 · color #ff430a · rot 0..400
- **Glow** @Attachment — tex `9973574373` · Facing · LE 1 · life 0.4 · Rate 20 · speed 0.01 · size 3.5 · transp 0:1, 0.499:0.812±0.069, 1:1 · color #ff4d07 · Z 0.5
- **Mist2** @Attachment — tex `14727016281` (8x8 OneShot) · Facing · LE 0 Br 15 · life 0.4..0.5 · EmitCount 15, Rate 35 · speed 10..20 · spread 360,360 · drag 20 · size 0:0±1, 0.1:1.493±1, 0.2:2.264±1, 0.3:2.636±1, 0.4:2.822±1, 0.5:2.917±1, 0.6:2.964±1, 0.7:2.987±1, 0.8:2.997±1, 0.9:3±1, 1:3±1, 1:3±1 · transp 0 > 1 · color #ff4f0a · rot -1000..1000 · rotSpeed -10..10 · Z -1 · Box/Volume/InAndOut · TimeScale 0.5


## fireee

### fireee/Comet
![[rvs_photo_0093.jpg|360]]
29 emitters, 3 beams · 26/29 one-shot (EmitCount) · beats 0s×16, 0.2s×8, 2.1s×4, 10s×1 · ends about 11.01s

- **Glow** @Attachment — tex `13875556025` · Facing · LE 1 Br 0.25 · life 0.8 · EmitCount 3, delay 0.2, Rate 22 · speed 0.002 · size 0:0, 0.068:2.137±0.284, 0.194:4.62±0.342, 0.402:6.127±0.396, 1:7.877±0.399 · transp 0:1, 0.06:0.837, 0.139:0.505, 0.852:0.891, 1:1 · color #5c90ff > #0004ff · rot -360..360 · Locked
- **Glow** @Attachment — tex `8030760338` · Facing · LE 1 Br 4 · life 1 · EmitCount 4, delay 0.2, Rate 15 · speed 7.075 · spread -360,360 · drag 18.75 · size 12.577 · transp 0:1, 0.46:0, 0.584:0.521, 0.758:0.856, 1:1 · color 0:#ff474a, 0.249:#8945ff, 0.711:#b3d244, 1:#ff474a · Z 2.5 · Locked · TimeScale 0.8
- **ParticleEmitter** @Attachment — tex `14791203530` · Facing · LE 1 LI 1 · life 1 · Rate 2 · speed 0.027 · size 8.049 · transp 0:1, 0.202:0.625, 0.699:0.6, 1:1 · color #ffffff · Z 1
- **Shockwave0** @Attachment — tex `10529371971` · Facing · LE 1 Br 0.01 · life 0.65 · EmitCount 5, Rate 10 · speed 0.006 · size 0:0.88, 0.1:5.24, 0.2:7.057, 0.3:8.249, 0.4:9.106, 0.5:9.743, 0.6:10.218, 0.7:10.566, 0.8:10.807, 0.9:10.953, 1:11.005 · transp 0:1, 0.233:0.606, 0.481:0.569, 0.639:0.806, 0.745:0.887, 0.84:0.925, 0.913:0.95, 1:1 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot 37..999 · velInherit 1
- **Circle1** @Front — tex `10269309720` · VelPerp · LE 1 Br 0.05 · life 0.8 · EmitCount 3, delay 0.2, Rate 4.2 · speed 5.702 · spread 1,1 · size 0:0, 0.056:1.523, 0.166:2.691, 0.304:3.514, 0.48:4.203, 0.7:4.853, 1:5.641±0.2 · transp 0:0, 0.471:0, 0.621:0.082, 0.697:0.217, 0.746:0.418, 0.806:0.728, 0.872:0.875, 1:1 · color #4513d8 · rot -360..360 · Locked
- **Shockwave** @Front — tex `13875556025` · VelPerp · LE 1 Br 0.07 · life 0.8 · EmitCount 3, delay 0.2 · speed 8.385 · size 0:0, 0.068:1.709±0.228, 0.246:5.12±0.274, 0.528:7.765±0.317, 1:10.313±0.319 · transp 0:1, 0.06:0.837, 0.139:0.505, 0.203:0, 0.413:0.272, 0.566:0.391, 0.677:0.522, 0.752:0.761, 0.852:0.891, 1:1 · color #641bd8 · rot -360..360
- **Shockwave1** @Front — tex `10269759573` · VelPerp · LE 1 Br 0.2 · life 0.8 · EmitCount 3, delay 0.2 · speed 8.385 · size 0:0, 0.17:2.781±0.228, 0.51:5.731±0.274, 1:8.163±0.319 · transp 0:1, 0.06:0.837, 0.139:0.505, 0.203:0, 0.429:0, 0.571:0.158, 0.685:0.375, 0.757:0.641, 0.852:0.891, 1:1 · color #8e23d8 · rot -360..360 · Z 0.7
- **Shockwave2** @Front — tex `12216496300` · VelPerp · LE 1 Br 0.05 · life 0.7 · EmitCount 3, delay 0.2, Rate 4.2 · speed 5.702 · spread 1,1 · size 0:0, 0.056:1.523, 0.166:2.691, 0.304:3.514, 0.48:4.203, 0.7:4.853, 1:5.641±0.2 · transp 0:0, 0.471:0, 0.621:0.082, 0.697:0.217, 0.746:0.418, 0.806:0.728, 0.872:0.875, 1:1 · color #3e38d7 · rot -360..360 · rotSpeed 20 · Locked
- **Shard** @Front — tex `7545397747` · VelPar · LE 0.5 Br 8 · life 0.7 · EmitCount 3, delay 0.2, Rate 40 · speed 16.769 · spread 0,360 · drag 6 · acc 0,167.694,0 · size 0:0, 0.212:0.365±0.073, 0.331:1.349±0.219, 0.429:2.771±0.292, 0.636:3.901±0.438, 1:5.395±0.474 · transp 0:1, 0.143:1, 0.222:0.37, 0.339:0.147, 0.471:0, 0.621:0.082, 0.697:0.217, 0.746:0.418, 0.815:0.679, 0.887:0.875, 1:1 · color #000000 · rot -100 · rotSpeed 20 · Z -1 · squash 0 > 0.554±0.261 · Locked
- **Shard1** @Front — tex `7545397747` · VelPar · LE 0.5 Br 8 · life 0.7 · EmitCount 3, delay 0.2, Rate 40 · speed 16.769 · spread 0,360 · drag 2 · acc 0,167.694,0 · size 0:0, 0.212:0.729±0.146, 0.331:2.698±0.438, 0.429:5.541±0.583, 0.636:7.801±0.875, 1:10.791±0.948 · transp 0:1, 0.143:1, 0.222:0.37, 0.339:0.147, 0.471:0, 0.621:0.082, 0.697:0.217, 0.746:0.418, 0.815:0.679, 0.887:0.875, 1:1 · color #000000 · rot -90 · rotSpeed 20 · Z -1 · squash 0 > 0.554±0.261 · Locked
- **Embers2** @Front — tex `14229909590` (2x2 OneShot) · Facing · LE 1 · life 1..2 · EmitCount 70, delay 2.1, Rate 50 · speed 0..33.539 · spread 0,180 · drag 5 · acc 0,50.308,0 · size 0:0, 0.195:0.44±0.293, 1:0 · transp 0 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot -360..360 · rotSpeed -125..125 · Z 1.1 · Locked
- **Embers2** @Front — tex `14229909590` (2x2 OneShot) · Facing · LE 1 Br 5 · life 1..2 · EmitCount 70, delay 2.1, Rate 20 · speed 16.769..25.154 · spread 0,180 · drag 5 · acc 0,33.539,0 · size 0:0, 0.195:0.549±0.366, 1:0 · transp 0 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot -360..360 · rotSpeed -125..125 · Z 1.1 · Locked
- **Smoke1** @Front — tex `14201241100` (8x8 OneShot) · Facing · LE 1 · life 1..2 · EmitCount 70, delay 2.1, Rate 50 · speed 0..33.539 · spread 0,180 · drag 5 · acc 0,50.308,0 · size 0:0, 0.195:4.396±2.931, 1:0 · transp 0 > 1 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot -360..360 · rotSpeed -125..125 · Z 1.1 · Locked
- **Dots1** @Front — tex `10598374841` · Facing · LE 1 Br 20 · life 1..2 · EmitCount 70, delay 2.1, Rate 50 · speed 0..33.539 · spread 0,180 · drag 5 · acc 0,50.308,0 · size 0:0, 0.099:0.296±0.296, 0.201:0, 0.298:0.427±0.427, 0.414:0, 0.511:0.756±0.296, 0.617:0, 0.712:0.625±0.395, 0.844:0, 0.918:0.23±0.23, 1:0 · transp 0:0.444, 0.475:0.694, 1:1 · color #8687dc · rot -180..180 · rotSpeed -125..125 · Z 1.1 · Locked
- **Sparks** @Front — tex `8271975883` · VelPar · LE 0.1 Br 20 · life 0.75..0.8 · EmitCount 10, Rate 10 · speed 33.539 · spread 0,180 · drag 4 · acc 0,167.694,0 · size 0:0, 0.299:0.819, 0.531:0, 0.726:0.049, 1:0 · transp 0:1, 0.075:0.4, 0.175:0, 0.55:0, 0.75:0.25, 0.992:1, 1:1 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot -90 · Z 0.5 · squash 0.787 > 1.5 · Box/Volume/Outward partial 0 · Locked
- **Sparks** @Front — tex `8271975883` · VelPar · LE 0.1 Br 13 · life 0.4..0.5 · EmitCount 8, Rate 35 · speed 13.734..18.312 · spread 0,180 · drag 6 · acc 0,67.078,0 · size 0:0.03, 0.021:0.629, 0.221:0.324, 0.6:0.03, 0.726:0.008, 1:0 · transp 0:1, 0.075:0.4, 0.175:0, 0.55:0, 0.75:0.25, 0.992:1, 1:1 · color #5c72ff · rot -90 · Z 0.91 · squash 0.787 > 1.5 · Box/Volume/Outward partial 0 · Locked
- **Shockwave0** @Front — tex `10529371971` · VelPerp · LE 1 Br 0.1 · life 0.5 · EmitCount 3, Rate 4 · speed 0.003 · size 0:1.342, 0.1:3.506, 0.2:4.525, 0.3:5.198, 0.4:5.681, 0.5:6.037, 0.6:6.299, 0.7:6.488, 0.8:6.614, 0.9:6.687, 1:6.708 · transp 0:1, 0.233:0.606, 0.481:0.569, 0.639:0.806, 0.745:0.887, 0.84:0.925, 0.913:0.95, 1:1 · color #ffffff · rot 37..999 · velInherit 1
- **Shockwave2** @Front — tex `10529371971` · VelPerp · LE 1 Br 0.005 · life 0.65 · EmitCount 1, Rate 5 · speed 0 · size 0:0.88, 0.1:5.24, 0.2:7.057, 0.3:8.249, 0.4:9.106, 0.5:9.743, 0.6:10.218, 0.7:10.566, 0.8:10.807, 0.9:10.953, 1:11.005 · transp 0:1, 0.233:0.606, 0.481:0.569, 0.639:0.806, 0.745:0.887, 0.84:0.925, 0.913:0.95, 1:1 · color #ffffff · rot 37..999 · Z -1 · velInherit 1
- **Star** @Front — tex `2038571567` · Facing · LE 1 Br 10 · life 1.01 · EmitCount 1, delay 10, Rate 2 · speed 0 · size 1.677 · transp 0 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · Z 8 · squash -1 · Disc/Volume/Outward · Locked
- **Wind1** @Comet(MeshPart 7.546,7.546,7.546) — tex `10558425570` · VelPerp · LE 1 · life 0.25 · Rate 45 · speed 0.01 · spread 360,-360 · drag 5 · acc 0,125.77,0 · size 7.483 > 10.062 · transp 0:1, 0.5:0.869±0.087, 1:1 · color #ffffff · rot -360..360 · rotSpeed -655..655 · Z 3 · Locked
- **1** @Smoke(Part 7.546,0.168,7.546) — tex `13712000835` (8x8 OneShot) · Facing · LE 0 · life 0.8..1.2 · EmitCount 20, Rate 20 · speed 0..100.616 · drag 6 · size 5.031 > 10.062 · transp 0.394 > 1 · color #383838 · rot -180..180
- **2** @Smoke(Part 7.546,0.168,7.546) — tex `11397993418` (4x4 OneShot) · Facing · LE 0 · life 0.8..1.2 · EmitCount 20, Rate 25 · speed 0..125.77 · drag 6 · size 0:0±1.677, 0.1:1.893±1.677, 0.2:3.68±1.677, 0.3:5.348±1.677, 0.4:6.881±1.677, 0.5:8.261±1.677, 0.6:9.462±1.677, 0.7:10.454±1.677, 0.8:11.194±1.677, 0.9:11.629±1.677, 1:11.739±1.677, 1:11.739±1.677 · transp 0:0, 0.802:0.325, 1:1 · color #111111 · rot -180..180
- **Top** @Smoke(Part 7.546,0.168,7.546) — tex `13410359900` (8x8 OneShot) · FacingWorldUp · LE -1 Br 3 · life 2..4 · EmitCount 10, Rate 37.5 · speed 0.002 · spread 90,90 · drag 6 · acc 0,83.847,0 · size 0:2.515±1.677, 0.1:3.462±1.677, 0.2:4.355±1.677, 0.3:5.189±1.677, 0.4:5.956±1.677, 0.5:6.646±1.677, 0.6:7.247±1.677, 0.7:7.742±1.677, 0.8:8.112±1.677, 0.9:8.33±1.677, 1:8.385±1.677, 1:8.385±1.677 · transp 0.831 > 1 · color #302f2c · Z 0.5 · squash 0:1±1, 0.1:1.161±1, 0.2:1.313±1, 0.3:1.456±1, 0.4:1.586±1, 0.5:1.704±1, 0.6:1.806±1, 0.7:1.891±1, 0.8:1.954±1, 0.9:1.991±1, 1:2±1, 1:2±1 · Locked
- **1** @Smoke(Part 7.546,0.168,7.546) — tex `13712000835` (8x8 OneShot) · Facing · LE 1 · life 0.8..1.2 · EmitCount 20, Rate 20 · speed 0..100.616 · drag 6 · size 5.031 > 10.062 · transp 0.394 > 1 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · squash 1
- **lines** @Smoke(Part 7.546,0.168,7.546) — tex `8599882518` · VelPar · LE 1 Br 10 · life 0.25..0.4 · Rate 60 · speed 33.539..67.078 · drag 4 · acc 0,26.831,0 · size 0:0, 0.169:1.22±1.22, 1:0 · transp 0 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot 90 · Z 2 · squash 5
- **2** @Attachment — tex `13712000835` (8x8 OneShot) · Facing · LE -0.5 · life 0.8..1.2 · EmitCount 20, Rate 40 · speed 0..167.694 · spread 5,5 · drag 6 · size 0:5.031, 0.1:6.924, 0.2:8.711, 0.3:10.378, 0.4:11.912, 0.5:13.291, 0.6:14.493, 0.7:15.485, 0.8:16.224, 0.9:16.66, 1:16.769, 1:16.769 · transp 0.744 > 1 · color #383838 · rot -180..180
- **Specs** @Smoke(Part 5.031,5.031,5.031) — tex `8030760338` · Facing · LE 0 Br 7 · life 0.3..0.5 · EmitCount 15, Rate 5 · speed 49.118..147.355 · drag 20 · size 0:0, 0.315:2.701±0.786, 1:0 · transp 0 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · Z 2 · Locked · emitFace Bottom
- **Specs** @Smoke(Part 5.031,5.031,5.031) — tex `9997556038` · Facing · LE 0 Br 4.25 · life 0.5..0.9 · EmitCount 0, Rate 8 · speed 29.471..68.766 · spread 4,4 · drag 5 · size 0:0, 0.294:1.228±0.597, 1:0 · transp 0 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot -360..360 · rotSpeed -200..200 · Locked · emitFace Bottom
- **SparkDebris2** @Smoke(Part 5.031,5.031,5.031) — tex `7483357409` · VelPar · LE 0 Br 5 · life 0.25..0.5 · EmitCount 5, Rate 8 · speed 25.378..38.066 · spread 20000,0 · drag 20 · acc 1132.928,0,0 · size 0:0, 0.139:1.745, 0.568:0.362, 1:0 · transp 0:1, 0.018:0, 0.35:0, 1:1 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot 90 · Box/Volume/Outward partial 0 · Locked
- Beam **Wind** — tex `12823611043` · Stretch len 1 speed 1.45 · width 16.769 > 8.385 · length 77.177 · seg 20 · LE 1 Br 0.2 · transp 0:1, 0.137:0.475, 0.533:0, 0.654:0.136, 0.704:0.332, 0.76:0.641, 0.881:0.924, 1:1 · color 0:#6111f6, 0.39:#2600ef, 1:#6111f6 · FaceCamera · Z -5 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Wind1** — tex `13105589524` · Stretch len 1 speed 1.45 · width 18.866 > 8.385 · length 77.177 · seg 20 · LE 1 Br 0.2 · transp 0:1, 0.137:0.475, 0.533:0, 0.654:0.136, 0.704:0.332, 0.76:0.641, 0.881:0.924, 1:1 · color 0:#6111f6, 0.39:#2600ef, 1:#6111f6 · FaceCamera · Z -5 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Wind2** — tex `12191903502` · Stretch len 1 speed 1.45 · width 13.835 > 8.385 · length 77.177 · seg 20 · LE 1 Br 0.2 · transp 0:1, 0.137:0.475, 0.533:0, 0.654:0.136, 0.704:0.332, 0.76:0.641, 0.881:0.924, 1:1 · color #722fef · FaceCamera · Z -5 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### fireee/Layer 1
![[rvs_photo_0094.jpg|360]]
8 beams

- Beam **2** — tex `12171850345` · Stretch len 2 speed 5 · width 4.025 > 3.354 · length 12.819 · curve 5.366,-0.335 · seg 20 · LE 1 · transp 0:1, 0.262:0.756, 0.774:0.9, 1:1, 1:1 · color #ffffff · Z 0.6
- Beam **2 (3)** ×3 — tex `12171850345` · Stretch len 2 speed 5 · width 4.025 > 3.354 · length 12.819 · curve 5.366,-0.335 · seg 20 · LE 1 · transp 0:1, 0.262:0.756, 0.774:0.9, 1:1, 1:1 · color #ffffff · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1 (4)** ×4 — tex `12171850345` · Stretch len 2 speed 5 · width 4.025 > 3.354 · length 12.755 · curve 5.366,-1.342 · seg 20 · LE 1 · transp 0:1, 0.262:0.756, 0.774:0.9, 1:1, 1:1 · color #ffffff · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### fireee/Layer 1#2
![[rvs_photo_0095.jpg|360]]
Same layers as **fireee/Layer 1**.

### fireee/Layer 2(disabled)
![[rvs_photo_0096.jpg|360]]
8 beams

- Beam **2** — tex `12171850345` · Stretch len 2 speed 5 · width 8.049 > 6.708 · length 36.199 · curve 10.732,-0.671 · seg 20 · LE 0 Br 10 · transp 0:1, 0.262:0.756, 0.774:0.9, 1:1, 1:1 · color #17104f · Z 0.6 · off
- Beam **2 (3)** ×3 — tex `12171850345` · Stretch len 2 speed 5 · width 8.049 > 6.708 · length 36.199 · curve 10.732,-0.671 · seg 20 · LE 0 Br 10 · transp 0:1, 0.262:0.756, 0.774:0.9, 1:1, 1:1 · color #17104f · Z 0.6 · off · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1 (4)** ×4 — tex `12171850345` · Stretch len 2 speed 5 · width 8.049 > 6.708 · length 36.177 · curve 10.732,-2.683 · seg 20 · LE 0 Br 10 · transp 0:1, 0.262:0.756, 0.774:0.9, 1:1, 1:1 · color #17104f · Z 0.6 · off · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### fireee/Layer 2(disabled)#2
![[rvs_photo_0097.jpg|360]]
Same layers as **fireee/Layer 2(disabled)**.

### fireee/Layer 3
![[rvs_photo_0098.jpg|360]]
8 beams

- Beam **2** — tex `13712011229` · Stretch len 3 speed 5 · width 16.099 > 13.415 · length 17.982 · curve 6.708,-1.342 · seg 20 · LE 1 Br 3 · transp 0:1, 0.215:0.794, 0.44:0.412, 0.762:0.812, 1:1, 1:1 · color #17104f · Z 0.6
- Beam **2 (3)** ×3 — tex `13712011229` · Stretch len 3 speed 5 · width 16.099 > 13.415 · length 17.982 · curve 6.708,-1.342 · seg 20 · LE 1 Br 3 · transp 0:1, 0.215:0.794, 0.44:0.412, 0.762:0.812, 1:1, 1:1 · color #17104f · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1 (4)** ×4 — tex `13703813488` · Stretch len 3 speed 5 · width 16.099 > 13.415 · length 17.878 · curve -1.342,6.708 · seg 20 · LE 1 Br 3 · transp 0:1, 0.215:0.794, 0.44:0.412, 0.762:0.812, 1:1, 1:1 · color #17104f · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### fireee/Layer 3#2
![[rvs_photo_0099.jpg|360]]
Same layers as **fireee/Layer 3**.

### fireee/Layer 4
![[rvs_photo_0100.jpg|360]]
8 beams

- Beam **2** — tex `15318023961` · Stretch len 2 speed 2 · width 16.099 > 13.415 · length 27.22 · curve 21.465,-1.342 · seg 20 · LE 1 Br 0.1 · transp 0:0.994, 0.299:0.85, 0.775:1, 1:1, 1:1 · color #ffffff · Z 0.6
- Beam **2 (3)** ×3 — tex `15318023961` · Stretch len 2 speed 2 · width 16.099 > 13.415 · length 27.22 · curve 21.465,-1.342 · seg 20 · LE 1 Br 0.1 · transp 0:0.994, 0.299:0.85, 0.775:1, 1:1, 1:1 · color #ffffff · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1 (4)** ×4 — tex `15318023961` · Stretch len 2 speed 2 · width 16.099 > 13.415 · length 27.19 · curve 21.465,-5.366 · seg 20 · LE 1 Br 0.1 · transp 0:0.994, 0.299:0.85, 0.775:1, 1:1, 1:1 · color #ffffff · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0


## flowre

### flowre
![[rvs_photo_0101.jpg|360]]
8 emitters, 17 beams · 5/8 one-shot (EmitCount) · beats 0s×7, 0.3s×1 · ends about 4s

- **dotsbig** @start — tex `16171528032` · Facing · LE 1 Br 3.905 · life 4 · EmitCount 15, Rate 1 · speed 3..7 · spread 10,10 · size 0.75 · transp 0 · color #a9a9ff · rot -360..360 · rotSpeed -300..300 · squash 0.25 · Locked
- **dots** @start — tex `16171528032` · Facing · LE 1 Br 4 · life 3 · EmitCount 5, Rate 5 · speed 3..23 · spread 10,10 · drag 1 · size 0:0, 0.487:0.4, 1:0 · transp 0 · color #474e90 · rot -360..360 · squash -0.3 · Locked
- **dotsbig** @middle — tex `16171528032` · Facing · LE 1 Br 3.905 · life 4 · EmitCount 15, Rate 2 · speed 3..7 · spread 10,10 · size 0.75 · transp 0 · color #a9a9ff · rot -360..360 · rotSpeed -300..300 · squash 0.25 · Locked
- **ParticleEmitter** @op — tex `3052949762` · Facing · LE 1 Br 5 · life 2.01 · Rate 0.5 · speed 0 · size 1.5 · transp 0 · color #ac97ff · Z 5 · squash 0:-1, 0.138:-1.5±0.751, 0.223:-1.65±0.313, 0.338:-1.688±0.705, 0.454:-1.575±0.341, 0.553:-1.725±0.822, 0.681:-1.5±0.524, 0.766:-1.575±0.413, 0.8:-1.425±0.715, 0.817:-1.425±0.705, 0.868:-1.613±0.33, 0.939:-1.575±0.59, 1:-1 · Locked
- **dots** @op — tex `16171528032` · Facing · LE 1 Br 4 · life 3 · EmitCount 5, Rate 5 · speed 3..23 · spread 10,10 · drag 1 · size 0:0, 0.487:0.688, 1:0 · transp 0 · color #474e90 · rot -360..360 · squash -0.3 · Locked
- **dagger** @op — tex `14590086212` · Facing · LE -1 Br 3 · life 1.01 · Rate 1 (off) · speed 0 · size 5 · transp 0 · color #a77bff · Z 2 · squash 0:0, 0.1:0.263±0.263, 0.2:0.15±0.138, 0.343:0.3±0.3, 0.455:0.15±0.115, 0.589:0.45±0.385, 0.675:0.263±0.163, 0.754:0.412±0.385, 1:0 · Locked
- **Glow 1** @Attachment — tex `13712004045` · Facing · LE 1 Br 3 · life 1.011 · EmitCount 1, delay 0.3, Rate 1 · speed 0 · size 2 · transp 0.5 · color #8073c2 · Locked
- **flower** @Attachment — tex `18906350210` · Facing · LE 0 · life 1.011 · Rate 2 · speed 0.01 · size 1.5 · transp 0 · color #ffffff · Z 0.1 · squash -0.1 · Locked
- Beam **blue** — tex `18905298660` · Stretch len 1.75 speed 1 · width 1.5 > 1.5 · length 28 · seg 10 · LE 0 Br 10 · transp 0.5 · color #756fe3 · Z 0.01
- Beam **around** — tex `11829306338` · Stretch len 0.1 speed 0 · width 11 > 11 · length 28 · seg 10 · LE 1 LI 1 · transp 0.5 · color #464187 · Z 0.02
- Beam **black (6)** ×6 — tex `18877217892` · Stretch len 0.75 speed 1 · width 4 > 4 · length 28 · seg 10 · LE 0 · transp 0.5 · color #000000
- Beam **white (2)** ×2 — tex `11829306338` · Stretch len 0.1 speed 0 · width 10 > 10 · length 28.005 · seg 10 · LE 1 LI 1 · transp 0.5 · color 0:#ffffa7, 0.514:#ffffff, 1:#ffffa7 · Z 0.03
- Beam **blue** — tex `18905298660` · Stretch len 1.75 speed 1 · width 3 > 3 · length 28 · seg 10 · LE 0 · transp 0.5 · color #000000 · Z 0.01
- Beam **middle (2)** ×2 — tex `18877217892` · Stretch len 2.5 speed 3 · width 3 > 3 · length 22 · seg 10 · LE 0 · transp 0:1, 0.22:0, 0.426:0, 0.702:0.744, 1:1 · color 0:#67629c, 0.524:#201f30, 1:#232535 · FaceCamera · Z 0.2
- Beam **middle (2), e** ×3 — tex `18877340066` · Stretch len 2.5 speed 3 · width 3 > 3 · length 22 · seg 10 · LE 0 · transp 0:1, 0.22:0, 0.426:0, 0.702:0.744, 1:1 · color 0:#67629c, 0.524:#201f30, 1:#232535 · FaceCamera · Z 0.2
- Beam **medium** — tex `11829306338` · Stretch len 0.875 speed 1.5 · width 4 > 1 · length 7 · seg 10 · LE 0 Br 5 · transp 0:1, 0.2:0.006, 0.415:0, 0.922:0, 1:1 · color 0:#ab9ae5, 0.354:#313049, 1:#2f314a · FaceCamera · Z 2


## Front

### Front
![[rvs_photo_0102.jpg|360]]
20 emitters · 17/20 one-shot (EmitCount) · ends about 1.46s

- **Sparks2** @Front(Part 30,30,3) — tex `8030734851` · VelPar · LE 0 Br 4 · life 0.05..0.2 · Rate 50 · speed 80..200 · drag 5 · size 0:0, 0.209:2.222±0.463, 1:0 · transp 0 · color #000000 · rot 90 · squash 0.5 · Disc/Volume/Outward · emitFace Back
- **Sparks** @Front(Part 30,30,3) — tex `8030734851` · VelPar · LE 0 · life 0.1..0.2 · Rate 25 · speed 45..55 · drag 5 · size 0:0, 0.209:3.875±1.188, 1:0 · transp 0 · color #ffffff · rot 90 · Z -1 · squash 2 · Disc/Volume/Outward · emitFace Back
- **spikes** @Front(Part 30,30,3) — tex `8599882518` · VelPar · LE 0 Br 100 · life 0.2..0.5 · Rate 70 · speed 50..300 · drag 10 · size 0:0, 0.169:0.32±0.32, 1:0 · transp 0 · color #ffffff · rot 90 · Z 2 · Disc/Volume/Outward · emitFace Back
- **impact** @Emit2 — tex `16431771159` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 0.25..0.35 · EmitCount 5 · speed 0.001 · spread 25,25 · size 0:0±20, 0.1:10.755±20, 0.2:17.878±20, 0.3:22.177±20, 0.4:24.798±20, 0.5:26.478±20, 0.6:27.618±20, 0.7:28.438±20, 0.8:29.063±20, 0.9:29.568±20, 1:30±20, 1:30±20 · transp 0 > 1 · color #ffffff · rot 0..360
- **mainimpact** @Emit2 — tex `14674577220` · VelPerp · LE 0 Br 5 · life 0.04 · EmitCount 130 · speed 0.001 · spread 360,360 · size 0:156±35, 0.1:155.406±35, 0.2:153.496±35, 0.3:150.034±35, 0.4:144.698±35, 0.5:137.034±35, 0.6:126.353±35, 0.7:111.514±35, 0.8:90.353±35, 0.9:57.528±35, 1:0±35 · transp 0.969 > 1 · color #ffffff
- **shockwave** @Emit2 — tex `14674845469` · VelPerp · LE 0 · life 0.25..1.2 · EmitCount 15 · speed 0.001 · spread 25,25 · size 0:0±15, 0.1:17.08±15, 0.2:22.646±15, 0.3:26.291±15, 0.4:28.924±15, 0.5:30.898±15, 0.6:32.39±15, 0.7:33.502±15, 0.8:34.294±15, 0.9:34.798±15, 1:35±15 · transp 0.8 > 1 · color #ffffff · rot 0..360
- **starsmoke** @Emit2 — tex `14674577220` · VelPerp · LE 0 · life 0.5..0.7 · EmitCount 50 · speed 0.001 · spread 360,360 · size 0:0±15, 0.1:22.448±15, 0.2:29.764±15, 0.3:34.554±15, 0.4:38.015±15, 0.5:40.609±15, 0.6:42.57±15, 0.7:44.031±15, 0.8:45.072±15, 0.9:45.735±15, 1:46±15 · transp 0.969 > 1 · color #ffffff
- **wind** @Emit2 — tex `10316078099` · VelPerp · LE 0 · life 0.56..0.89 · EmitCount 6 · speed -30..-2 · acc 0,0,50 · size 0:0±15, 0.1:12.2±15, 0.2:16.176±15, 0.3:18.779±15, 0.4:20.66±15, 0.5:22.07±15, 0.6:23.136±15, 0.7:23.93±15, 0.8:24.496±15, 0.9:24.856±15, 1:25±15 · transp 0.8 > 1 · color #ffffff · rotSpeed 360
- **EmitDots** @Emit — tex `8030760338` · Facing · LE 0 Br 40 · life 0.3..0.6 · EmitCount 40 · speed 855 · spread 360,360 · drag 20 · size 5.656 > 0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..360
- **EmitFire** @Emit — tex `15314376121` (4x4 OneShot) · Facing · LE 0 Br 10 · life 0.45..0.75 · EmitCount 20 · speed 40..180 · spread 30,30 · drag 4 · size 0:0±3.75, 0.1:5.315±3.75, 0.2:7.651±3.75, 0.3:9.023±3.75, 0.4:9.892±3.75, 0.5:10.456±3.75, 0.6:10.818±3.75, 0.7:11.043±3.75, 0.8:11.171±3.75, 0.9:11.233±3.75, 1:11.25±3.75 · transp 0 · color #ff672b > #ff4719 · rot -360..360 · Z -2
- **EmitFlare** @Emit — tex `10556525755` · Facing · LE 1 Br 15 · life 0.125..0.25 · EmitCount 30 · speed 0.025 · spread -360,360 · size 0:0, 0.2:26.652, 0.398:19.323±7.329, 0.6:26.652, 1:0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..360 · squash 0:-1.5±0.25, 0.045:1.688±0.125, 0.064:-3, 0.123:2.475, 0.156:-3, 1:1.5±0.25
- **EmitFlare3** @Emit — tex `15852721014` · Facing · LE 1 Br 20 · life 0.11 · EmitCount 1 · speed 0.025 · size 0:0, 0.04:39.01, 0.081:246.168, 0.126:246.168, 0.142:246.168, 0.159:246.168, 0.199:246.168, 0.245:127.792, 0.338:71.295, 0.592:0, 1:0 · transp 0:0.481, 0.211:0.497, 0.368:0.432, 0.51:0.208, 0.619:0.104, 0.747:0.027, 0.9:0, 1:0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -3060..360 · rotSpeed 175 · squash 0 > 1.385±1.615 · TimeScale 0.95
- **EmitImpact** @Emit — tex `15407160710` (2x2 OneShot) · Facing · LE 0 Br 5 · life 0.25 · EmitCount 3 · speed 0 · size 0:0±20, 0.1:14.34±20, 0.2:23.837±20, 0.3:29.569±20, 0.4:33.064±20, 0.5:35.304±20, 0.6:36.824±20, 0.7:37.917±20, 0.8:38.75±20, 0.9:39.424±20, 1:40±20, 1:40±20 · transp 0:0, 0.742:0.069, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff7300 · rot -180..180 · Z 2
- **EmitImpact2** @Emit — tex `15407092070` (4x4 OneShot) · VelPerp · LE 0 Br 20 · life 0.3 · EmitCount 3 · speed 0.084 · spread 180,180 · size 0:0±20, 0.1:14.34±20, 0.2:23.837±20, 0.3:29.569±20, 0.4:33.064±20, 0.5:35.304±20, 0.6:36.824±20, 0.7:37.917±20, 0.8:38.75±20, 0.9:39.424±20, 1:40±20, 1:40±20 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · Z 2
- **EmitOrangeWind** @Emit — tex `15269685466` · VelPerp · LE 1 Br 8 · life 0.3..0.4 · EmitCount 10 · speed 5..50 · spread 20,20 · size 0:0±20, 0.1:14.34±20, 0.2:23.837±20, 0.3:29.569±20, 0.4:33.064±20, 0.5:35.304±20, 0.6:36.824±20, 0.7:37.917±20, 0.8:38.75±20, 0.9:39.424±20, 1:40±20, 1:40±20 · transp 0.814 > 1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 0..360 · rotSpeed 300..500 · TimeScale 0.9
- **EmitShards** @Emit — tex `13374130611` · VelPar · LE 0 Br 15 · life 0.2..0.6 · EmitCount 20 · speed 500..600 · spread 90,90 · drag 12 · size 0:0, 0.084:14.634, 1:0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90
- **EmitShockwave** @Emit — tex `15314587909` · VelPar · LE 0 Br 10 · life 0.15..0.25 · EmitCount 5 · speed 0.007 · spread -360,360 · size 0:0±20, 0.1:14.34±20, 0.2:23.837±20, 0.3:29.569±20, 0.4:33.064±20, 0.5:35.304±20, 0.6:36.824±20, 0.7:37.917±20, 0.8:38.75±20, 0.9:39.424±20, 1:40±20, 1:40±20 · transp 0:1, 0.135:0, 0.367:0.581, 0.621:0.863, 1:1 · color #ff6701 · rot -360..360 · Z -3 · squash 0.15
- **EmitSlash** @Emit — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.1..0.3 · EmitCount 10 · speed 188.238 · spread 360,360 · size 0:94.633±34.973, 0.086:246.87±102.862, 0.205:63.775±25.886, 1:0 · transp 0 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot 90
- **EmitSmoke2** @Emit — tex `13013256540` (4x4 OneShot startRandom) · Facing · LE 0 Br 0 · life 0.45..1.46 · EmitCount 20 · speed 225..810 · spread 360,360 · drag 20 · acc 0,90,0 · size 0:0±5, 0.1:8.505±5, 0.2:14.992±5, 0.3:19.832±5, 0.4:23.455±5, 0.5:26.297±5, 0.6:28.748±5, 0.7:31.132±5, 0.8:33.694±5, 0.9:36.611±5, 1:40±5, 1:40±5 · transp 0:0.847, 0.114:0.798, 0.226:0.798, 0.337:0.809, 1:1 · color 0:#ff0000, 0.405:#ff5b1a, 1:#ff0000 · rot -360..360
- **EmitWind** @Emit — tex `9281305957` · VelPerp · LE 0 Br 5 · life 0.25..0.6 · EmitCount 4 · speed 0.024 · spread -360,360 · size 0:0±20, 0.1:14.34±20, 0.2:23.837±20, 0.3:29.569±20, 0.4:33.064±20, 0.5:35.304±20, 0.6:36.824±20, 0.7:37.917±20, 0.8:38.75±20, 0.9:39.424±20, 1:40±20, 1:40±20 · transp 0:1, 0.251:0.9, 1:1 · color #ffffff · rot -360..360 · Z 4.549


## Front#2

### Front#2
![[rvs_photo_0103.jpg|360]]
8 emitters · 6/8 one-shot (EmitCount) · ends about 1.2s

- **Sparks2** @Front(Part 30,30,3) — tex `8030734851` · VelPar · LE 0 Br 4 · life 0.05..0.2 · Rate 50 · speed 80..200 · drag 5 · size 0:0, 0.209:2.222±0.463, 1:0 · transp 0 · color #000000 · rot 90 · squash 0.5 · Disc/Volume/Outward · emitFace Back
- **Sparks** @Front(Part 30,30,3) — tex `8030734851` · VelPar · LE 0 · life 0.1..0.2 · Rate 25 · speed 45..55 · drag 5 · size 0:0, 0.209:3.875±1.188, 1:0 · transp 0 · color #ffffff · rot 90 · Z -1 · squash 2 · Disc/Volume/Outward · emitFace Back
- **mainimpact** @Emit2 — tex `14674577220` · VelPerp · LE 0 Br 5 · life 0.04 · EmitCount 130 · speed 0.001 · spread 360,360 · size 0:156±35, 0.1:155.406±35, 0.2:153.496±35, 0.3:150.034±35, 0.4:144.698±35, 0.5:137.034±35, 0.6:126.353±35, 0.7:111.514±35, 0.8:90.353±35, 0.9:57.528±35, 1:0±35 · transp 0.969 > 1 · color #ffffff
- **shockwave** @Emit2 — tex `14674845469` · VelPerp · LE 0 · life 0.25..1.2 · EmitCount 15 · speed 0.001 · spread 25,25 · size 0:0±25, 0.1:16.113±25, 0.2:25.721±25, 0.3:32.243±25, 0.4:36.917±25, 0.5:40.372±25, 0.6:42.991±25, 0.7:45.045±25, 0.8:46.755±25, 0.9:48.328±25, 1:50±25, 1:50±25 · transp 0.938 > 1 · color #ffffff · rot 0..360
- **starsmoke** @Emit2 — tex `14674577220` · VelPerp · LE 0 · life 0.5..0.7 · EmitCount 50 · speed 0.001 · spread 360,360 · size 0:0±15, 0.1:22.448±15, 0.2:29.764±15, 0.3:34.554±15, 0.4:38.015±15, 0.5:40.609±15, 0.6:42.57±15, 0.7:44.031±15, 0.8:45.072±15, 0.9:45.735±15, 1:46±15 · transp 0.969 > 1 · color #ffffff
- **EmitOrangeWind** @Emit2 — tex `15269685466` · VelPerp · LE 1 Br 8 · life 0.3..1 · EmitCount 10 · speed 5..50 · spread 20,20 · size 0:0±20, 0.1:14.34±20, 0.2:23.837±20, 0.3:29.569±20, 0.4:33.064±20, 0.5:35.304±20, 0.6:36.824±20, 0.7:37.917±20, 0.8:38.75±20, 0.9:39.424±20, 1:40±20, 1:40±20 · transp 0.938 > 1 · color #fdfdff · rot 0..360 · rotSpeed 300..500 · TimeScale 0.9
- **EmitFlare** @Emit — tex `10556525755` · Facing · LE 1 Br 0.1 · life 0.125..0.25 · EmitCount 30 · speed 0.025 · spread -360,360 · size 0:0, 0.2:26.652, 0.398:19.323±7.329, 0.6:26.652, 1:0 · transp 0 · color #fcfffd · rot -360..360 · squash 0:-1.5±0.25, 0.045:1.688±0.125, 0.064:-3, 0.123:2.475, 0.156:-3, 1:1.5±0.25
- **EmitImpact2** @Emit — tex `15407092070` (4x4 OneShot) · VelPerp · LE 0 · life 0.3 · EmitCount 3 · speed 0.084 · spread 180,180 · size 0:0±20, 0.1:14.34±20, 0.2:23.837±20, 0.3:29.569±20, 0.4:33.064±20, 0.5:35.304±20, 0.6:36.824±20, 0.7:37.917±20, 0.8:38.75±20, 0.9:39.424±20, 1:40±20, 1:40±20 · transp 0.838 > 0.688 · color #612d00 · Z 2


## GayMonkeyESex

### GayMonkeyESex
![[rvs_photo_0175.jpg|360]]
4 emitters · 0/4 one-shot (EmitCount) · ends about 0.3s

- **GayMonkeyESex** @GayMonkeyESex — tex `125627415267513` (8x8 OneShot) · VelPar · LE 0 Br 15 · life 0.1..0.3 · Rate 60 · speed 227.669 · spread 25,25 · drag 15 · size 0:0, 0.451:3.548±5.25, 1:0 · transp 0 · color #e76f51 > #6a0572 · rot 90 · squash 1
- **GayMonkeyESex** @GayMonkeyESex — tex `125622804106191` (4x4 OneShot) · VelPar · LE 0 Br 15 · life 0.1..0.3 · Rate 60 · speed 227.669 · spread 25,25 · drag 15 · size 0:0, 0.451:3.548±5.25, 1:0 · transp 0 · color #e76f51 > #6a0572 · rot 90 · squash 1
- **GayMonkeyESex** @GayMonkeyESex — tex `16845552820` (4x4 OneShot) · VelPar · LE 0 Br 15 · life 0.1..0.3 · Rate 60 · speed 227.669 · spread 25,25 · drag 15 · size 0:0, 0.451:3.548±5.25, 1:0 · transp 0 · color #e76f51 > #6a0572 · rot 90 · squash 1
- **GayMonkeyESex** @GayMonkeyESex — tex `16845552820` (4x4 OneShot) · VelPar · LE 0 Br 15 · life 0.1..0.3 · Rate 60 · speed 227.669 · drag 5 · size 0:0, 0.451:3.548±5.25, 1:0 · transp 0 · color #e76f51 > #6a0572 · rot 90 · squash 1


## hakaribarrage

### hakaribarrage
![[rvs_photo_0176.jpg|360]]
9 emitters · 0/9 one-shot (EmitCount) · ends about 10s

- **ParticleEmitter** @hakaribarrage(Part 5.6,5.3,1.6) — tex `15459014793` · VelPerp · LE 1 · life 0.15 · Rate 40 · speed 0.001 · spread 10,10 · size 0:0±1, 0.1:1.439±1, 0.2:2.188±1, 0.3:2.703±1, 0.4:3.086±1, 0.5:3.378±1, 0.6:3.603±1, 0.7:3.772±1, 0.8:3.894±1, 0.9:3.971±1, 1:4±1 · transp 0:0, 0.669:0, 1:1 · color #00ff48 · rot -360..360 · rotSpeed 2000 · TimeScale 0.1 · emitFace Front
- **ParticleEmitter** @hakaribarrage(Part 5.6,5.3,1.6) — tex `15813057055` (4x4 OneShot) · VelPar · LE 1 · life 0.15 · Rate 40 · speed 60 · size 0:0±0.6, 0.1:1.439±0.6, 0.2:2.188±0.6, 0.3:2.703±0.6, 0.4:3.086±0.6, 0.5:3.378±0.6, 0.6:3.603±0.6, 0.7:3.772±0.6, 0.8:3.894±0.6, 0.9:3.971±0.6, 1:4±0.6 · transp 0:0, 0.669:0, 1:1 · color #00ff48 · rot 90 · squash 1 · TimeScale 0.1 · emitFace Front
- **ParticleEmitter** @hakaribarrage(Part 5.6,5.3,1.6) — tex `15382024737` · VelPar · LE 1 · life 0.1 · Rate 40 · speed 120 · drag 9 · size 0:0±0.48, 0.1:1.151±0.48, 0.2:1.751±0.48, 0.3:2.163±0.48, 0.4:2.469±0.48, 0.5:2.703±0.48, 0.6:2.882±0.48, 0.7:3.018±0.48, 0.8:3.115±0.48, 0.9:3.177±0.48, 1:3.2±0.48 · transp 0:0, 0.669:0, 1:1 · color #00ff48 · rot -90 · squash 0 > 2.513 · TimeScale 0.1 · emitFace Front
- **ParticleEmitter** @hakaribarrage(Part 5.6,5.3,1.6) — tex `15382024737` · VelPar · LE 0 Br 0 · life 0.1 · Rate 40 · speed 120 · size 0:0±0.48, 0.1:1.151±0.48, 0.2:1.751±0.48, 0.3:2.163±0.48, 0.4:2.469±0.48, 0.5:2.703±0.48, 0.6:2.882±0.48, 0.7:3.018±0.48, 0.8:3.115±0.48, 0.9:3.177±0.48, 1:3.2±0.48 · transp 0:0, 0.669:0, 1:1 · color #00ff48 · rot -90 · squash 0 > 2.513 · TimeScale 0.1 · emitFace Front
- **ParticleEmitter** @hakaribarrage(Part 5.6,5.3,1.6) — tex `15813057055` (4x4 OneShot) · VelPar · LE 0 Br 0 · life 0.15 · Rate 40 · speed 60 · drag 3 · size 0:0±0.6, 0.1:1.439±0.6, 0.2:2.188±0.6, 0.3:2.703±0.6, 0.4:3.086±0.6, 0.5:3.378±0.6, 0.6:3.603±0.6, 0.7:3.772±0.6, 0.8:3.894±0.6, 0.9:3.971±0.6, 1:4±0.6 · transp 0:0.4, 0.1:0.616, 0.2:0.728, 0.3:0.805, 0.4:0.863, 0.5:0.907, 0.6:0.94, 0.7:0.966, 0.8:0.984, 0.9:0.996, 1:1 · color #00ff48 · rot 90 · Z -0.1 · squash 1 · TimeScale 0.1 · emitFace Front
- **ParticleEmitter** @hakaribarrage(Part 5.6,5.3,1.6) — tex `15459014793` · VelPerp · LE 0 Br 0 · life 0.15 · Rate 40 · speed 0.001 · spread 10,10 · size 0:0±1, 0.1:1.439±1, 0.2:2.188±1, 0.3:2.703±1, 0.4:3.086±1, 0.5:3.378±1, 0.6:3.603±1, 0.7:3.772±1, 0.8:3.894±1, 0.9:3.971±1, 1:4±1 · transp 0:0.4, 0.1:0.616, 0.2:0.728, 0.3:0.805, 0.4:0.863, 0.5:0.907, 0.6:0.94, 0.7:0.966, 0.8:0.984, 0.9:0.996, 1:1 · color #00ff48 · rot -360..360 · rotSpeed 2000 · TimeScale 0.1 · emitFace Front
- **ParticleEmitter** @hakaribarrage(Part 5.6,5.3,1.6) — tex `15382024368` · Facing · LE 1 Br 9 · life 1 · Rate 40 · speed 10..40 · spread 30,30 · drag 3 · size 0:0, 0.137:0.1, 1:0 · transp 0 · color #00ff48 · rot -360..360 · TimeScale 0.1 · emitFace Front
- **ParticleEmitter** @hakaribarrage(Part 5.6,5.3,1.6) — tex `15382024368` · Facing · LE 0 Br 0 · life 1 · Rate 40 · speed 10..40 · spread 30,30 · drag 3 · size 0:0, 0.137:0.1, 1:0 · transp 0 · color #00ff48 · rot -360..360 · TimeScale 0.1 · emitFace Front
- **ParticleEmitter** @hakaribarrage(Part 5.6,5.3,1.6) — tex `15813029399` · VelPerp · LE 0 · life 0.3..0.5 · Rate 90 · speed 0.01 · spread 20,20 · size 0:0.8±0.3, 0.1:3.158±0.3, 0.2:4.019±0.3, 0.3:4.588±0.3, 0.4:5.002±0.3, 0.5:5.316±0.3, 0.6:5.556±0.3, 0.7:5.738±0.3, 0.8:5.87±0.3, 0.9:5.959±0.3, 1:6±0.3 · transp 0:0.8, 0.1:0.891, 0.2:0.924, 0.3:0.946, 0.4:0.962, 0.5:0.974, 0.6:0.983, 0.7:0.99, 0.8:0.995, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · rotSpeed -200..-90 · TimeScale 0.1 · emitFace Front


## IAMATOMIC

### IAMATOMIC
![[rvs_photo_0177.jpg|360]]
20 emitters, 49 beams · 17/20 one-shot (EmitCount) · ends about 1.2s

- **Fire2** @IAMATOMIC(Part 75,1,75) — tex `16846880120` (4x4 OneShot) · VelPar · LE 0.4 Br 5 · life 0.5..0.8 · EmitCount 25, Rate 250 · speed 100..250 · size 0:0.71, 0.179:4.809±4.005, 1:5±3.443 · transp 0:1, 0.216:0.406, 0.716:0.675, 1:1 · color #8c66ff > #5500ff · rot 90 · Z 1 · squash 1 · Disc/Volume/Outward · Locked
- **Fire2** @IAMATOMIC(Part 75,1,75) — tex `16867492882` (4x4 OneShot) · Facing · LE 0.4 Br 5 · life 0.5..0.8 · EmitCount 25, Rate 250 · speed 100..250 · size 10 · transp 0:1, 0.216:0.406, 0.716:0.675, 1:1 · color #8c66ff > #5500ff · rot -360..360 · Z 1 · Disc/Volume/Outward · Locked
- **Fire3** @IAMATOMIC(Part 75,1,75) — tex `16848303531` (4x4 OneShot) · VelPar · LE 0.4 Br 5 · life 0.5..0.8 · EmitCount 25, Rate 250 · speed 100..250 · size 0:0.71, 0.179:4.809±4.005, 1:5±3.443 · transp 0:1, 0.216:0.406, 0.716:0.675, 1:1 · color #8c66ff > #5500ff · rot 90 · Z 1 · squash 1 · Disc/Volume/Outward · Locked
- **Fire4** @IAMATOMIC(Part 75,1,75) — tex `16860424478` (4x4 OneShot) · VelPar · LE 0.4 Br 5 · life 0.5..0.8 · EmitCount 25, Rate 250 · speed 100..250 · size 0:0.71, 0.179:4.809±4.005, 1:5±3.443 · transp 0:1, 0.216:0.406, 0.716:0.675, 1:1 · color #8c66ff > #5500ff · rot 90 · Z 1 · squash 1 · Disc/Volume/Outward · Locked
- **Sparks3** @IAMATOMIC(Part 75,1,75) — tex `16878191468` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.6..1.2 · EmitCount 25, Rate 150 · speed 25..125 · spread 50,50 · drag 2 · size 0:0, 0.142:1.475±1.475, 1:0 · transp 0 · color #8c66ff > #5500ff · rot -360..360 · Z 1 · Disc/Volume/Outward partial 0.7 · Locked
- **Sparks3** @IAMATOMIC(Part 75,1,75) — tex `8114157061` · VelPar · LE 1 Br 5 · life 0.6..1.2 · EmitCount 25, Rate 150 · speed 25..125 · spread 50,50 · drag 2 · size 0:0, 0.142:1.475±1.475, 1:0 · transp 0 · color #8c66ff > #5500ff · rot 90 · Z 1 · Disc/Volume/Outward partial 0.7 · Locked
- **Fire1** @IAMATOMIC(Part 75,1,75) — tex `16843373901` (4x4 OneShot) · VelPar · LE 0.4 Br 5 · life 0.5..0.8 · EmitCount 25, Rate 250 · speed 100..250 · size 0:0.71, 0.179:4.809±4.005, 1:5±3.443 · transp 0:1, 0.216:0.406, 0.716:0.675, 1:1 · color #8c66ff > #5500ff · rot 90 · Z 1 · squash 1 · Disc/Volume/Outward · Locked
- **Sparks3** @IAMATOMIC(Part 75,1,75) — tex `16878191468` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.6..1.2 · EmitCount 25, Rate 150 · speed 100..350 · spread 50,50 · drag 5 · acc 0,50,0 · size 0:0, 0.142:3±2, 1:0 · transp 0 · color #8c66ff > #5500ff · rot -360..360 · Z 1 · Disc/Volume/Outward partial 0.7 · Locked
- **Sparks3** @IAMATOMIC(Part 75,1,75) — tex `8114157061` · VelPar · LE 1 Br 5 · life 0.6..1.2 · EmitCount 25, Rate 150 · speed 100..350 · spread 50,50 · drag 5 · acc 0,50,0 · size 0:0, 0.142:3±2, 1:0 · transp 0 · color #8c66ff > #5500ff · rot 90 · Z 1 · Disc/Volume/Outward partial 0.7 · Locked
- **Smoke1** @IAMATOMIC(Part 75,1,75) — tex `14066311352` (8x8 OneShot) · Facing · LE 0.5 Br 4 · life 0.5..1 · EmitCount 10, Rate 250 · speed 100..800 · spread 10,10 · drag 8 · size 0:0, 0.205:21.054±13.103, 0.533:31.252±19.204, 1:33.227±22.884 · transp 0:1, 0.19:0.644, 1:1 · color #9345ff · rot -360..360 · Z -1 · Disc/Volume/Outward · Locked
- **ParticleEmitter** @Core — tex `11895782540` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.5 · Rate 25 · speed 0.01 · size 75±49.99 > 75±49.99 · transp 0.8 · color #9539ff · rot -360..360
- **ParticleEmitter** @Core — tex `12906276200` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 0.5 · Rate 40 · speed 0.01 · size 75±49.99 > 75±49.99 · transp 0:0, 0.747:0.856, 1:1 · color #000000 · rot -360..360 · Z 1
- **ParticleEmitter** @Core — tex `12906276200` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.5 · Rate 40 · speed 0.01 · size 75±49.99 > 75±49.99 · transp 0:0, 0.747:0.856, 1:1 · color #9539ff · rot -360..360 · Z 1
- **Pulse** @Core — tex `14762708319` (4x4 OneShot) · VelPerp · LE 0.8 Br 2 · life 0.15..0.4 · EmitCount 2, Rate 10 · speed 5 · size 0:0, 0.175:48.759±37.192, 0.584:87.307±49.98, 1:97.1±26.719 · transp 0 · color #7d26ff · rot -360..360 · Locked
- **Pulse** @Core — tex `14762708319` (4x4 OneShot) · VelPerp · LE 0 Br 2 · life 0.15..0.4 · EmitCount 2, Rate 6 · speed 5 · size 0:0, 0.175:48.759±37.192, 0.584:87.307±49.98, 1:97.1±26.719 · transp 0 · color #000000 · rot -360..360 · Locked
- **Smoke1** @Core — tex `14066311352` (8x8 OneShot) · Facing · LE -1 Br 4 · life 0.5..1 · EmitCount 10, Rate 250 · speed 350..800 · spread 10,180 · drag 8 · size 0:0, 0.205:21.054±13.103, 0.533:31.252±19.204, 1:33.227±22.884 · transp 0:1, 0.203:0.381, 0.793:0.031, 1:1 · color #5d5d5d · rot -360..360 · Z -1 · Disc/Volume/Outward · Locked
- **Smoke1** @Core — tex `16867447521` (4x4 OneShot) · Facing · LE -1 Br 4 · life 0.5..1 · EmitCount 10, Rate 250 · speed 350..800 · spread 10,180 · drag 8 · size 0:0, 0.205:21.054±13.103, 0.533:31.252±19.204, 1:33.227±22.884 · transp 0:1, 0.203:0.381, 0.793:0.031, 1:1 · color #5d5d5d · rot -360..360 · Z -1 · Disc/Volume/Outward · Locked
- **Pulse** @Part(Part 124.7,0.1,0.1) — tex `14762708319` (4x4 OneShot) · VelPerp · LE 0.8 Br 2 · life 0.15..0.3 · EmitCount 2, Rate 15 · speed 25..100 · spread 5,5 · size 0:0, 0.175:48.759±37.192, 0.584:87.307±49.98, 1:97.1±26.719 · transp 0 · color #7d26ff · rot -360..360 · Locked · emitFace Right
- **Pulse** @Part(Part 124.7,0.1,0.1) — tex `16877839414` (4x4 OneShot) · VelPerp · LE 0.8 Br 2 · life 0.15..0.3 · EmitCount 2, Rate 15 · speed 25..100 · spread 5,5 · size 0:0, 0.175:48.759±37.192, 0.584:87.307±49.98, 1:97.1±26.719 · transp 0 · color #7d26ff · rot -360..360 · Locked · emitFace Right
- **Pulse** @Part(Part 124.7,0.1,0.1) — tex `78623973396197` (4x4 OneShot) · VelPerp · LE 0.8 Br 2 · life 0.15..0.3 · EmitCount 2, Rate 15 · speed 25..100 · spread 5,5 · size 0:0, 0.175:48.759±37.192, 0.584:87.307±49.98, 1:97.1±26.719 · transp 0 · color #7d26ff · rot -360..360 · Locked · emitFace Right
- Beam **Beam (16)** ×16 — tex `12781774532` · Stretch len 3 speed 8 · width 10 > 10 · length 135.9 · seg 10 · LE 0 · transp 0:1, 0.133:0.45, 0.778:0.481, 1:1 · color #000000 · Z 1
- Beam **Real (16)** ×16 — tex `16892453445` · Stretch len 0.5 speed 5 · width 12.5 > 12.5 · length 135.9 · seg 10 · LE 1 Br 2 · transp 0:1, 0.133:0.45, 0.778:0.481, 1:1 · color #a641ff
- Beam **Real2 (16)** ×16 — tex `16892386886` · Stretch len 1 speed 5 · width 12.5 > 12.5 · length 135.9 · seg 10 · LE 1 Br 2 · transp 0:1, 0.197:0.75, 0.717:0.869, 1:1 · color #5500ff
- Beam **Beam** — tex `112808149793034` · Stretch len 0.8 speed 2 · width 150 > 200 · length 144 · seg 10 · LE 0.5 · transp 0:0.6, 0.767:0.637, 1:1 · color #9b29ff · FaceCamera


## Ichigo Mugetsu

### Ichigo Mugetsu
![[rvs_photo_0178.jpg|360]]
9 emitters, 8 beams, 6 meshes · 1/9 one-shot (EmitCount) · ends about 2.2s

- **ParticleEmitter** @Aura(Part 4,1,2) — tex `16847032740` (4x4 OneShot) · VelPar · LE 0 Br 0 · life 1 · Rate 20 · speed 5..15 · spread 12.5,12.5 · drag 1 · size 1.5 · transp 0:1, 0.128:0.4, 1:1 · color #000000 · rot 90 · Z -0.5 · squash 0.25 · Locked
- **ParticleEmitter** @Aura(Part 4,1,2) — tex `16846880120` (4x4 OneShot) · VelPar · LE 0 Br 0 · life 1 · Rate 20 · speed 5..15 · spread 12.5,12.5 · drag 1 · size 1.5 · transp 0:1, 0.128:0.4, 1:1 · color #000000 · rot 90 · Z -0.5 · squash 0.25 · Locked
- **ParticleEmitter** @Aura(Part 4,1,2) — tex `16860424478` (4x4 OneShot) · VelPar · LE 0 Br 0 · life 1 · Rate 20 · speed 5..15 · spread 12.5,12.5 · drag 1 · size 1.5 · transp 0:1, 0.128:0.4, 1:1 · color #000000 · rot 90 · Z -0.5 · squash 0.25 · Locked
- **Sparks1** @Aura(Part 4,1,2) — tex `16879608903` (4x4 Loop 1fps) · VelPar · LE 0 Br 25 LI 1 · life 0.3..0.6 · EmitCount 25, Rate 100 · speed 25..50 · spread 45,45 · drag 8 · acc 0,25,0 · size 0:0, 0.033:0.874±0.874, 1:0 · transp 0 · color #000000 · rot -90 · Z -1 · squash -0.1 · Locked · TimeScale 0.5
- **ParticleEmitter** @0 — tex `15011478368` (4x4 OneShot) · VelPerp · LE 0 Br 0 · life 1..2.2 · Rate 12 · speed 0.5 · drag 1 · size 8±6 > 8±6 · transp 0:1, 0.504:0.719, 1:1 · color #000000 · rot -360..360 · Z 1 · Locked
- **ParticleEmitter** @0 — tex `12906276200` (4x4 OneShot) · VelPerp · LE 0 Br 0 · life 0.7..1.25 · Rate 25 · speed 0.5 · drag 1 · size 5±5 > 5±5 · transp 0:1, 0.502:0.425, 1:1 · color #000000 · rot -360..360 · Z 1 · Locked
- **ParticleEmitter** @Sword(MeshPart 0.225,0.231,6.799) — tex `16846880120` (4x4 OneShot) · VelPar · LE 0 · life 1 · Rate 20 · speed 5 · spread 5,5 · size 1 · transp 0:1, 0.128:0.4, 1:1 · color #000000 · rot 90 · Z 0.5 · squash 1 · Locked · emitFace Front
- **ParticleEmitter** @Sword(MeshPart 0.225,0.231,6.799) — tex `16847032740` (4x4 OneShot) · VelPar · LE 0 · life 1 · Rate 20 · speed 5 · spread 5,5 · size 1 · transp 0:1, 0.128:0.4, 1:1 · color #000000 · rot 90 · Z 0.5 · squash 1 · Locked · emitFace Front
- **ParticleEmitter** @Sword(MeshPart 0.225,0.231,6.799) — tex `16860267787` (4x4 OneShot) · VelPar · LE 0 · life 1 · Rate 20 · speed 5 · spread 12,12 · size 1 · transp 0:1, 0.128:0.4, 1:1 · color #000000 · rot 90 · Z 0.5 · squash 0.5 · Locked · emitFace Front
- Beam **Beam** — tex `112808149793034` · Stretch len 0.5 speed 0.8 · width 8 > 12 · length 8.1 · seg 10 · LE 0 · transp 0:1, 0.059:0.469, 0.733:0.606, 1:1 · color #000000 · FaceCamera
- Beam **Beam2** — tex `112808149793034` · Stretch len 0.5 speed 0.8 · width 10 > 15 · length 7.1 · seg 10 · LE 0 · transp 0.6 > 1 · color #000000 · FaceCamera · Z -0.25
- Beam **Beam** — tex `112808149793034` · Stretch len 0.3 speed 0.5 · width 15 > 25 · length 12.1 · seg 10 · LE 0 · transp 0:1, 0.059:0.469, 0.733:0.606, 1:1 · color #000000 · FaceCamera · Z -0.5
- Beam **Beam** — tex `112808149793034` · Stretch len 0.7 speed 1 · width 0.5 > 2 · length 7.401 · seg 10 · LE 0 · transp 0:1, 0.102:0.1, 0.838:0.456, 1:1 · color #000000 · FaceCamera
- Beam **Beam2** — tex `112808149793034` · Stretch len 1 speed 1 · width 0.5 > 3 · length 5.901 · seg 10 · LE 0 · transp 0:1, 0.102:0.1, 0.838:0.456, 1:1 · color #000000 · FaceCamera
- Beam **Beam** — tex `112808149793034` · Stretch len 0.7 speed 1 · width 1 > 5 · length 7.401 · seg 10 · LE 0 · transp 0:1, 0.059:0.469, 0.733:0.606, 1:1 · color #000000 · FaceCamera
- Beam **Beam** — tex `112808149793034` · Stretch len 1 speed 1 · width 1 > 2 · length 6.875 · seg 10 · LE 0 · transp 0:1, 0.108:0.506, 0.838:0.456, 1:1 · color #000000 · FaceCamera
- Beam **Beam2** — tex `112808149793034` · Stretch len 1 speed 2 · width 1 > 3 · length 6.875 · seg 10 · LE 0 · transp 0:1, 0.108:0.506, 0.838:0.456, 1:1 · color #000000 · FaceCamera
- Mesh **Head** — SpecialMesh Head mesh `-` tex `none` scale 1.25,1.25,1.25 part #eab892 Plastic transp 0
- Mesh **fakehead** — mesh `10665473248` tex `none` size 1.372,1.359,1.356 Plastic #a3a2a5 transp 1
- Mesh **Sword** — mesh `11611917397` tex `666106331` size 0.225,0.231,6.799 Metal #a3a2a5 transp 0
- Mesh **Face** — mesh `11566957434` tex `none` size 1.373,0.935,1.373 Plastic #635f62 transp 0
- Mesh **Hair** — mesh `6373419949` tex `none` size 3.997,4.976,3.48 SmoothPlastic #111111 transp 0
- Mesh **fakehead2** — SpecialMesh Head mesh `-` tex `none` scale 1.25,1.25,1.25 part #eab892 Plastic transp 1


## ImpactFlash

### ImpactFlash
![[rvs_photo_0179.jpg|360]]
12 emitters · 12/12 one-shot (EmitCount) · ends about 0.11s

- **1** @Flash — tex `10598374841` · Facing · LE 1 Br 10 · life 0.08 · EmitCount 2 · speed 0.075 · spread 20,20 · size 0:75, 0.7:75, 1:0 · transp 0:1, 0.5:0, 1:1 · color #ffffff · rot 45 · Z 3 · Locked
- **2** @Flash — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.11 · EmitCount 20 · speed -720..720 · spread 180,180 · drag 20 · size 0:0, 0.07:17.705±8.087, 0.223:5.902±3.497, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ffffff · rot 90 · Z 0.6
- **3, 6, 9** ×3 @Flash (3) — tex `15431912045` · VelPar · LE -2 Br 8 · life 0.11 · EmitCount 20 · speed -720..720 · spread 180,180 · drag 20 · size 0:0, 0.07:17.705±8.087, 0.223:5.902±3.497, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ffffff · rot 90 · Z 0.6
- **4** @Flash — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.11 · EmitCount 20 · speed -720..720 · spread 180,180 · drag 20 · size 0:0, 0.03:5.465, 0.045:40, 0.132:7.65, 0.201:4.372, 0.298:1.967, 0.381:1.093, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ffffff · rot 90 · Z 0.6
- **5** @Flash — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.11 · EmitCount 20 · speed -720..720 · spread 180,180 · drag 20 · size 0:40, 0.102:8.306±8.306, 1:8.743±8.743 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ffffff · rot 90 · Z 0.6
- **7** @Flash — tex `14960943986` · VelPar · LE -1 Br 10 · life 0.11 · EmitCount 5 · speed -720..720 · spread 180,180 · drag 20 · size 0:0, 0.027:23.169±1.749, 0.057:40, 0.113:40, 0.204:19.235±2.404, 0.299:2.186±2.186, 0.387:19.235, 0.503:4.809±3.934, 0.557:13.989±3.497, 0.745:13.552±3.716, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ffffff · rot 90 · Z 0.6 · squash 0 > 0.791±1.385
- **8** @Flash — tex `15431912045` · VelPar · LE 0 Br 0 · life 0.11 · EmitCount 20 · speed -425.466..425.466 · spread 180,180 · drag 20 · size 13.304 > 10.591 · transp 0 > 1 · color #ffffff · rot 90 · Z -3 · squash 0:0, 0.037:0.923, 1:2.209
- **10, 11** ×2 @Flash (2) — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.11 · EmitCount 20 · speed -720..720 · spread 180,180 · drag 20 · size 0:0, 0.07:17.705±8.087, 0.223:5.902±3.497, 1:0 · transp 0:1, 0:0, 0.382:0, 1:1 · color #ffffff · rot 90 · Z 0.6 · squash 1
- **12** @Flash — tex `15431912045` · VelPar · LE 0 Br 8 · life 0.11 · EmitCount 20 · speed -425.466..425.466 · spread 180,180 · drag 20 · size 13.304 > 10.591 · transp 0.858 > 1 · color #ffffff · rot 90 · Z 0.6 · squash 0:0, 0.037:0.923, 1:2.209


## Lightning Thing

### Lightning Thing
![[rvs_photo_0180.jpg|360]]
12 emitters · 12/12 one-shot (EmitCount) · ends about 2s

- **Dust Wave** @GroundFx — tex `86965530099016` · VelPerp · LE 0 LI 1 · life 0.1..0.95 · EmitCount 15 · speed 0.023..2.313 · spread 15,-15 · size 0:7.989±2.752, 0.272:16.506±3.577, 1:23.051±5.002 · transp 0.749±0.36 > 1 · color #aa9374
- **Dust Wave** @GroundFx — tex `103720348370302` · VelPerp · LE 0 Br 5 LI 0.15 · life 0.1..1 · EmitCount 15 · speed 0.023..2.313 · spread 15,-15 · size 0:7.989±2.752, 0.272:16.506±3.577, 1:23.051±5.002 · transp 0.749±0.36 > 1 · color #83755c · rot -500..500
- **Smoke Dust** @GroundFx — tex `97915851442680` · Facing · LE 0.25 Br 2 · life 0.1..1 · EmitCount 65 · speed 85.963..145.475 · spread 15,500 · drag 15 · size 2.645 · transp 0:1, 0.418:0.513±0.153, 1:1 · color #6c654e · rot -500..500 · rotSpeed -15..15
- **Smoke Dust** @GroundFx — tex `93664055593757` · Facing · LE 0.25 Br 2 · life 0.1..1 · EmitCount 65 · speed 85.963..145.475 · spread 15,500 · drag 15 · size 2.645 · transp 0:1, 0.418:0.513±0.153, 1:1 · color #6c654e · rot -500..500 · rotSpeed -15..15
- **Air Wave** @Extras — tex `89549145262314` (4x4 OneShot) · VelPerp · LE 1 Br 15 · life 0.1..1 · EmitCount 110 · speed 70..85 · spread 5,200 · drag 15 · size 5 · transp 0:1, 0.406:0.976±0.038, 1:1 · color #ffffff
- **Air Wave** @Extras — tex `90308712766170` (4x4 OneShot) · VelPerp · LE 1 Br 15 · life 0.1..1 · EmitCount 110 · speed 70..85 · spread 5,200 · drag 15 · size 5 · transp 0:1, 0.406:0.976±0.038, 1:1 · color #ffffff · squash 1
- **Lightning** @Extras — tex `134727453410277` (4x4 OneShot) · Facing · LE 1 Br 15 · life 0.1..0.2 · EmitCount 5 · speed 35..90 · spread 100,-100 · drag 5 · size 4.39 > 15±4.642 · transp 0 · color #7070ff · rot -500..500 · squash 0.15
- **Shockwave** @Fx — tex `102506323802085` · VelPerp · LE 1 Br 3 · life 0.1..1 · EmitCount 15 · speed 0.013 · spread 15,-15 · size 0:5.913±3.418, 0.362:10.813±2.848, 1:15.032±4.116 · transp 0:1, 0.402:0.673±0.287, 1:1 · color #999999 · rot -500..500 · rotSpeed -50..50
- **Shockwave** @Fx — tex `102063172782166` · VelPerp · LE 1 Br 3 · life 0.1..1 · EmitCount 5 · speed 0.02 · spread 15,-15 · size 0:8.993±5.199, 0.362:16.445±4.332, 1:22.862±6.261 · transp 0:1, 0.426:0.923±0.145, 1:1 · color #999999 · rot -500..500 · rotSpeed -50..50
- **Line** @Fx — tex `112193382181313` (4x4 OneShot) · FacingWorldUp · LE 0 Br 15 · life 0.15 · EmitCount 1 · speed 0.01 · size 0:50.437, 0.476:0, 1:0 · transp 0:1, 0.524:0, 1:1 · color #667dff · squash 0:1, 0.562:1.047, 1:2.866
- **Shockwave** @Fx — tex `98956404387215` (4x4 OneShot) · VelPerp · LE 1 Br 15 · life 0.1..1 · EmitCount 3 · speed 0.02 · spread 15,-15 · size 0:6.561±5.199, 0.31:13.809±4.332, 1:19.909±5.015 · transp 0 · color #817dff · rot -500..500 · rotSpeed -50..50
- **Specs** @Lightning Thing(Part 5,0.15,5) — tex `88904784684287` · Facing · LE 1 Br 15 · life 0.1..2 · EmitCount 75 · speed 45..160 · spread 100,-100 · drag 15 · acc 0,-20,0 · size 0:0.437±0.555, 0.394:0.954±0.657, 1:0 · transp 0 · color #a1aaff · rot -500..500 · rotSpeed -150..150


## Loretta Arrow (????)

### Loretta Arrow (????)
![[rvs_photo_0181.jpg|360]]
12 emitters, 12 beams, 1 trails, 1 lights · 0/12 one-shot (EmitCount) · ends about 3.5s

- **Fire** @Loretta Arrow (????)(Part 4.96,4.95,9.35) — tex `11844017484` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.6..1 · Rate 5 · speed 5..10 · spread 5,5 · size 1.879±1.657 > 0 · transp 0:1, 0.194:0.618, 0.311:0, 1:0 · color #8fb1ff · rot -90 · squash 0 > 2.574±0.426 · Locked · emitFace Front
- **Aura** @Loretta Arrow (????)(Part 4.96,4.95,9.35) — tex `14054642335` · Facing · LE 1 Br 15 · life 2..3.5 · Rate 25 · speed 0.5..3 · spread 2,2 · acc 0,1,0 · size 0 > 2.044±1.16 · transp 0:1, 0.333:0, 0.455:0, 1:1 · color #8fb1ff · rot -360..360 · rotSpeed -25..25 · emitFace Front
- **Spec** @Loretta Arrow (????)(Part 4.96,4.95,9.35) — tex `14197920028` · VelPar · LE 0 Br 5 · life 0.6..1 · Rate 15 · speed 5..10 · spread 5,5 · size 0.442±0.442 > 0 · transp 0:1, 0.194:0.618, 0.311:0, 1:0 · color #8fb1ff · rot -90 · squash 0 > 1.262±1.016 · Locked · emitFace Front
- **Aura main** @Loretta Arrow (????)(Part 4.96,4.95,9.35) — tex `14054642335` · Facing · LE 1 Br 15 · life 2..3.5 · Rate 25 · speed 0.5..3 · spread 2,2 · size 0 > 2.044±1.16 · transp 0:1, 0.333:0, 0.455:0, 1:1 · color #8fb1ff · rot -360..360 · rotSpeed -25..25 · Locked · emitFace Front
- **Star** @Head — tex `14197583306` · Facing · LE 0.5 · life 0.25 · Rate 25 · speed 0 · size 1 · transp 0.65 · color #8fb1ff · Locked
- **Radiant** @Head — tex `14032901187` · Facing · LE 1 · life 1 · Rate 4 · speed 0 · size 3±0.497 > 4.033 · transp 0:1, 0.498:0.842±0.022, 1:1 · color #ffffff · Locked
- **Aura** @Head — tex `14050526759` (2x2 Loop 0fps startRandom) · VelPar · LE 0 Br 5 · life 0.6..1 · Rate 25 · speed 10..15 · spread 2,2 · size 4.641±1.657 > 0 · transp 1 > 0.803 · color #8fb1ff · squash 0 > -0.607±0.459 · Locked
- **Glow** @Head — tex `1075864321` · Facing · LE 1 · life 1.25 · Rate 2 · speed 0 · size 3±0.497 > 4.309 · transp 0:1, 0.498:0.219±0.019, 1:1 · color #6996ff · Z -1 · Locked
- **Radiant** @Head — tex `12105193694` · Facing · LE 1 · life 0.25 · Rate 25 · speed 0 · size 3±0.497 > 3.978 · transp 0:1, 0.499:0.902, 1:1 · color #ffffff · Locked
- **Glow** @Attachment — tex `1075864321` · VelPar · LE 1 · life 1.25 · Rate 2 · speed 0.001 · size 7 · transp 0:1, 0.502:0.508±0.019, 1:1 · color #6996ff · Z -1 · squash -0.5 · Locked
- **Radiant** @Attachment — tex `14032901187` · VelPar · LE 1 · life 1 · Rate 4 · speed 0.001 · size 6 · transp 0:1, 0.498:0.929±0.022, 1:1 · color #ffffff · squash -0.6 · Locked
- **Radiant** @Attachment — tex `12105193694` · VelPar · LE 1 · life 0.25 · Rate 25 · speed 0.001 · size 6 · transp 0:1, 0.498:0.929±0.022, 1:1 · color #ffffff · squash -0.6 · Locked
- Beam **Main 2** — tex `5259486177` · Stretch len 0.25 speed 0.5 · width 5 > 25 · length 9.492 · seg 1000 · LE 1 Br 7 · transp 0:1, 0.374:0, 0.62:0, 1:1 · color #5d90ff
- Beam **Head** — tex `5889857268` · Stretch len 1 speed 1 · width 0 > 2 · seg 100 · LE 1 Br 2 · transp 0:0, 0.619:0.531, 1:1 · color #5d90ff
- Beam **Head 2** — tex `5889857268` · Stretch len 1 speed 1 · width 0 > 2 · length 2.854 · seg 100 · LE 1 Br 2 · transp 0:0, 0.619:0.531, 1:1 · color #5d90ff
- Beam **Head 3** — tex `5889857268` · Stretch len 1 speed 1 · width 0 > 2 · length 4.003 · seg 100 · LE 1 Br 2 · transp 0:0, 0.619:0.531, 1:1 · color #5d90ff
- Beam **Head 4** — tex `5889857268` · Stretch len 1 speed 1 · width 0 > 2 · length 4.61 · seg 100 · LE 1 Br 2 · transp 0:0, 0.619:0.531, 1:1 · color #5d90ff
- Beam **Main** — tex `5259486177` · Stretch len 0.25 speed 0.5 · width 5 > 25 · length 8.33 · seg 1000 · LE 1 Br 7 · transp 0:1, 0.374:0, 0.62:0, 1:1 · color #5d90ff
- Beam **Arrow Main** — tex `14093901492` · Stretch len 0.5 speed 2 · width 1 > 4 · length 10.164 · seg 100 · LE 1 · transp 0:1, 0.503:0, 1:1 · color #5d90ff · FaceCamera
- Beam **Arrow Main** — tex `457102813` · Stretch len 2 speed 2 · width 4 > 1 · length 10.164 · seg 100 · LE 1 · transp 0:1, 0.525:0.607, 1:1 · color #5d90ff · FaceCamera
- Beam **Accel 3, Accel 4** ×2 — tex `14093926877` · Stretch len 0.5 speed 2 · width 1.5 > 1 · length 11.184 · curve -2.5,0 · seg 100 · LE 1 · transp 0:1, 0.105:0.891, 0.43:0, 0.56:0, 0.749:0.792, 1:1 · color #5d90ff
- Beam **Accel 2, Accel** ×2 — tex `14093926877` · Stretch len 0.5 speed 2 · width 1.5 > 1 · length 11.184 · curve 2.5,0 · seg 100 · LE 1 · transp 0:1, 0.105:0.891, 0.43:0, 0.56:0, 0.749:0.792, 1:1 · color #5d90ff
- Trail **Trail** — tex `3517446796` · Wrap len 5 · life 1.5 · width 9.179 · widthScale 0.202 > 0.825 · minLen 0 · LE 1 Br 5 · transp 0 > 1 · color #597dff · FaceCamera
- PointLight **PointLight** — #8ec1ff brightness 3 range 15


## meteors

### meteors/Comet
![[rvs_photo_0182.jpg|360]]
29 emitters, 3 beams · 26/29 one-shot (EmitCount) · beats 0s×16, 0.2s×8, 2.1s×4, 10s×1 · ends about 11.01s

- **Glow** @Attachment — tex `13875556025` · Facing · LE 1 Br 0.25 · life 0.8 · EmitCount 3, delay 0.2, Rate 22 · speed 0.013 · size 0:0, 0.068:12.741±1.696, 0.194:27.547±2.039, 0.402:36.537±2.362, 1:46.971±2.376 · transp 0:1, 0.06:0.837, 0.139:0.505, 0.852:0.891, 1:1 · color #5c90ff > #0004ff · rot -360..360 · Locked
- **Glow** @Attachment — tex `8030760338` · Facing · LE 1 Br 4 · life 1 · EmitCount 4, delay 0.2, Rate 15 · speed 42.188 · spread -360,360 · drag 18.75 · size 75 · transp 0:1, 0.46:0, 0.584:0.521, 0.758:0.856, 1:1 · color 0:#ff474a, 0.249:#8945ff, 0.711:#b3d244, 1:#ff474a · Z 2.5 · Locked · TimeScale 0.8
- **ParticleEmitter** @Attachment — tex `14791203530` · Facing · LE 1 LI 1 · life 1 · Rate 2 · speed 0.16 · size 48 · transp 0:1, 0.202:0.625, 0.699:0.6, 1:1 · color #ffffff · Z 1
- **Shockwave0** @Attachment — tex `10529371971` · Facing · LE 1 Br 0.01 · life 0.65 · EmitCount 5, Rate 10 · speed 0.035 · size 0:5.25, 0.1:31.248, 0.2:42.084, 0.3:49.191, 0.4:54.301, 0.5:58.098, 0.6:60.932, 0.7:63.006, 0.8:64.445, 0.9:65.316, 1:65.625 · transp 0:1, 0.233:0.606, 0.481:0.569, 0.639:0.806, 0.745:0.887, 0.84:0.925, 0.913:0.95, 1:1 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot 37..999 · velInherit 1
- **Circle1** @Front — tex `10269309720` · VelPerp · LE 1 Br 0.05 · life 0.8 · EmitCount 3, delay 0.2, Rate 4.2 · speed 34 · spread 1,1 · size 0:0, 0.056:9.084, 0.166:16.046, 0.304:20.953, 0.48:25.062, 0.7:28.942, 1:33.642±1.191 · transp 0:0, 0.471:0, 0.621:0.082, 0.697:0.217, 0.746:0.418, 0.806:0.728, 0.872:0.875, 1:1 · color #4513d8 · rot -360..360 · Locked
- **Shockwave** @Front — tex `13875556025` · VelPerp · LE 1 Br 0.07 · life 0.8 · EmitCount 3, delay 0.2 · speed 50 · size 0:0, 0.068:10.193±1.357, 0.246:30.53±1.631, 0.528:46.302±1.889, 1:61.497±1.901 · transp 0:1, 0.06:0.837, 0.139:0.505, 0.203:0, 0.413:0.272, 0.566:0.391, 0.677:0.522, 0.752:0.761, 0.852:0.891, 1:1 · color #641bd8 · rot -360..360
- **Shockwave1** @Front — tex `10269759573` · VelPerp · LE 1 Br 0.2 · life 0.8 · EmitCount 3, delay 0.2 · speed 50 · size 0:0, 0.17:16.585±1.357, 0.51:34.177±1.631, 1:48.677±1.901 · transp 0:1, 0.06:0.837, 0.139:0.505, 0.203:0, 0.429:0, 0.571:0.158, 0.685:0.375, 0.757:0.641, 0.852:0.891, 1:1 · color #8e23d8 · rot -360..360 · Z 0.7
- **Shockwave2** @Front — tex `12216496300` · VelPerp · LE 1 Br 0.05 · life 0.7 · EmitCount 3, delay 0.2, Rate 4.2 · speed 34 · spread 1,1 · size 0:0, 0.056:9.084, 0.166:16.046, 0.304:20.953, 0.48:25.062, 0.7:28.942, 1:33.642±1.191 · transp 0:0, 0.471:0, 0.621:0.082, 0.697:0.217, 0.746:0.418, 0.806:0.728, 0.872:0.875, 1:1 · color #3e38d7 · rot -360..360 · rotSpeed 20 · Locked
- **Shard** @Front — tex `7545397747` · VelPar · LE 0.5 Br 8 · life 0.7 · EmitCount 3, delay 0.2, Rate 40 · speed 100 · spread 0,360 · drag 6 · acc 0,1000,0 · size 0:0, 0.212:2.174±0.435, 0.331:8.043±1.304, 0.429:16.522±1.739, 0.636:23.261±2.609, 1:32.174±2.826 · transp 0:1, 0.143:1, 0.222:0.37, 0.339:0.147, 0.471:0, 0.621:0.082, 0.697:0.217, 0.746:0.418, 0.815:0.679, 0.887:0.875, 1:1 · color #000000 · rot -100 · rotSpeed 20 · Z -1 · squash 0 > 0.554±0.261 · Locked
- **Shard1** @Front — tex `7545397747` · VelPar · LE 0.5 Br 8 · life 0.7 · EmitCount 3, delay 0.2, Rate 40 · speed 100 · spread 0,360 · drag 2 · acc 0,1000,0 · size 0:0, 0.212:4.348±0.87, 0.331:16.087±2.609, 0.429:33.044±3.478, 0.636:46.522±5.217, 1:64.348±5.652 · transp 0:1, 0.143:1, 0.222:0.37, 0.339:0.147, 0.471:0, 0.621:0.082, 0.697:0.217, 0.746:0.418, 0.815:0.679, 0.887:0.875, 1:1 · color #000000 · rot -90 · rotSpeed 20 · Z -1 · squash 0 > 0.554±0.261 · Locked
- **Embers2** @Front — tex `14229909590` (2x2 OneShot) · Facing · LE 1 · life 1..2 · EmitCount 70, delay 2.1, Rate 50 · speed 0..200 · spread 0,180 · drag 5 · acc 0,300,0 · size 0:0, 0.195:2.621±1.748, 1:0 · transp 0 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot -360..360 · rotSpeed -125..125 · Z 1.1 · Locked
- **Embers2** @Front — tex `14229909590` (2x2 OneShot) · Facing · LE 1 Br 5 · life 1..2 · EmitCount 70, delay 2.1, Rate 20 · speed 100..150 · spread 0,180 · drag 5 · acc 0,200,0 · size 0:0, 0.195:3.277±2.184, 1:0 · transp 0 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot -360..360 · rotSpeed -125..125 · Z 1.1 · Locked
- **Smoke1** @Front — tex `14201241100` (8x8 OneShot) · Facing · LE 1 · life 1..2 · EmitCount 70, delay 2.1, Rate 50 · speed 0..200 · spread 0,180 · drag 5 · acc 0,300,0 · size 0:0, 0.195:26.214±17.476, 1:0 · transp 0 > 1 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot -360..360 · rotSpeed -125..125 · Z 1.1 · Locked
- **Dots1** @Front — tex `10598374841` · Facing · LE 1 Br 20 · life 1..2 · EmitCount 70, delay 2.1, Rate 50 · speed 0..200 · spread 0,180 · drag 5 · acc 0,300,0 · size 0:0, 0.099:1.765±1.765, 0.201:0, 0.298:2.549±2.549, 0.414:0, 0.511:4.51±1.765, 0.617:0, 0.712:3.725±2.353, 0.844:0, 0.918:1.373±1.373, 1:0 · transp 0:0.444, 0.475:0.694, 1:1 · color #8687dc · rot -180..180 · rotSpeed -125..125 · Z 1.1 · Locked
- **Sparks** @Front — tex `8271975883` · VelPar · LE 0.1 Br 20 · life 0.75..0.8 · EmitCount 10, Rate 10 · speed 200 · spread 0,180 · drag 4 · acc 0,1000,0 · size 0:0, 0.299:4.882, 0.531:0, 0.726:0.293, 1:0 · transp 0:1, 0.075:0.4, 0.175:0, 0.55:0, 0.75:0.25, 0.992:1, 1:1 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot -90 · Z 0.5 · squash 0.787 > 1.5 · Box/Volume/Outward partial 0 · Locked
- **Sparks** @Front — tex `8271975883` · VelPar · LE 0.1 Br 13 · life 0.4..0.5 · EmitCount 8, Rate 35 · speed 81.9..109.2 · spread 0,180 · drag 6 · acc 0,400,0 · size 0:0.182, 0.021:3.754, 0.221:1.934, 0.6:0.182, 0.726:0.045, 1:0 · transp 0:1, 0.075:0.4, 0.175:0, 0.55:0, 0.75:0.25, 0.992:1, 1:1 · color #5c72ff · rot -90 · Z 0.91 · squash 0.787 > 1.5 · Box/Volume/Outward partial 0 · Locked
- **Shockwave0** @Front — tex `10529371971` · VelPerp · LE 1 Br 0.1 · life 0.5 · EmitCount 3, Rate 4 · speed 0.018 · size 0:8, 0.1:20.904, 0.2:26.982, 0.3:30.998, 0.4:33.877, 0.5:36, 0.6:37.565, 0.7:38.689, 0.8:39.444, 0.9:39.874, 1:40 · transp 0:1, 0.233:0.606, 0.481:0.569, 0.639:0.806, 0.745:0.887, 0.84:0.925, 0.913:0.95, 1:1 · color #ffffff · rot 37..999 · velInherit 1
- **Shockwave2** @Front — tex `10529371971` · VelPerp · LE 1 Br 0.005 · life 0.65 · EmitCount 1, Rate 5 · speed 0.002 · size 0:5.25, 0.1:31.248, 0.2:42.084, 0.3:49.191, 0.4:54.301, 0.5:58.098, 0.6:60.932, 0.7:63.006, 0.8:64.445, 0.9:65.316, 1:65.625 · transp 0:1, 0.233:0.606, 0.481:0.569, 0.639:0.806, 0.745:0.887, 0.84:0.925, 0.913:0.95, 1:1 · color #ffffff · rot 37..999 · Z -1 · velInherit 1
- **Star** @Front — tex `2038571567` · Facing · LE 1 Br 10 · life 1.01 · EmitCount 1, delay 10, Rate 2 · speed 0 · size 10 · transp 0 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · Z 8 · squash -1 · Disc/Volume/Outward · Locked
- **Wind1** @Comet(MeshPart 45,45,45) — tex `10558425570` · VelPerp · LE 1 · life 0.25 · Rate 45 · speed 0.06 · spread 360,-360 · drag 5 · acc 0,750,0 · size 44.625 > 60 · transp 0:1, 0.5:0.869±0.087, 1:1 · color #ffffff · rot -360..360 · rotSpeed -655..655 · Z 3 · Locked
- **1** @Smoke(Part 45,1,45) — tex `13712000835` (8x8 OneShot) · Facing · LE 0 · life 0.8..1.2 · EmitCount 20, Rate 20 · speed 0..600 · drag 6 · size 30 > 60 · transp 0.394 > 1 · color #383838 · rot -180..180
- **2** @Smoke(Part 45,1,45) — tex `11397993418` (4x4 OneShot) · Facing · LE 0 · life 0.8..1.2 · EmitCount 20, Rate 25 · speed 0..750 · drag 6 · size 0:0±10, 0.1:11.29±10, 0.2:21.944±10, 0.3:31.889±10, 0.4:41.032±10, 0.5:49.259±10, 0.6:56.425±10, 0.7:62.339±10, 0.8:66.75±10, 0.9:69.348±10, 1:70±10, 1:70±10 · transp 0:0, 0.802:0.325, 1:1 · color #111111 · rot -180..180
- **Top** @Smoke(Part 45,1,45) — tex `13410359900` (8x8 OneShot) · FacingWorldUp · LE -1 Br 3 · life 2..4 · EmitCount 10, Rate 37.5 · speed 0.01 · spread 90,90 · drag 6 · acc 0,500,0 · size 0:15±10, 0.1:20.645±10, 0.2:25.972±10, 0.3:30.944±10, 0.4:35.516±10, 0.5:39.63±10, 0.6:43.212±10, 0.7:46.169±10, 0.8:48.375±10, 0.9:49.674±10, 1:50±10, 1:50±10 · transp 0.831 > 1 · color #302f2c · Z 0.5 · squash 0:1±1, 0.1:1.161±1, 0.2:1.313±1, 0.3:1.456±1, 0.4:1.586±1, 0.5:1.704±1, 0.6:1.806±1, 0.7:1.891±1, 0.8:1.954±1, 0.9:1.991±1, 1:2±1, 1:2±1 · Locked
- **1** @Smoke(Part 45,1,45) — tex `13712000835` (8x8 OneShot) · Facing · LE 1 · life 0.8..1.2 · EmitCount 20, Rate 20 · speed 0..600 · drag 6 · size 30 > 60 · transp 0.394 > 1 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · squash 1
- **spikes** @Smoke(Part 45,1,45) — tex `8599882518` · VelPar · LE 1 Br 10 · life 0.25..0.4 · Rate 60 · speed 200..400 · drag 4 · acc 0,160,0 · size 0:0, 0.169:7.273±7.273, 1:0 · transp 0 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot 90 · Z 2 · squash 5
- **2** @Attachment — tex `13712000835` (8x8 OneShot) · Facing · LE -0.5 · life 0.8..1.2 · EmitCount 20, Rate 40 · speed 0..1000 · spread 5,5 · drag 6 · size 0:30, 0.1:41.29, 0.2:51.944, 0.3:61.889, 0.4:71.032, 0.5:79.259, 0.6:86.425, 0.7:92.339, 0.8:96.75, 0.9:99.348, 1:100, 1:100 · transp 0.744 > 1 · color #383838 · rot -180..180
- **Specs** @Smoke(Part 30,30,30) — tex `8030760338` · Facing · LE 0 Br 7 · life 0.3..0.5 · EmitCount 15, Rate 5 · speed 292.904..878.713 · drag 20 · size 0:0, 0.315:16.11±4.686, 1:0 · transp 0 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · Z 2 · Locked · emitFace Bottom
- **Specs** @Smoke(Part 30,30,30) — tex `9997556038` · Facing · LE 0 Br 4.25 · life 0.5..0.9 · EmitCount 0, Rate 8 · speed 175.743..410.066 · spread 4,4 · drag 5 · size 0:0, 0.294:7.323±3.562, 1:0 · transp 0 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot -360..360 · rotSpeed -200..200 · Locked · emitFace Bottom
- **SparkDebris2** @Smoke(Part 30,30,30) — tex `7483357409` · VelPar · LE 0 Br 5 · life 0.25..0.5 · EmitCount 5, Rate 8 · speed 151.333..226.999 · spread 20000,0 · drag 20 · acc 6755.923,0,0 · size 0:0, 0.139:10.404, 0.568:2.159, 1:0 · transp 0:1, 0.018:0, 0.35:0, 1:1 · color 0:#dc484b, 0.225:#ce3adc, 0.502:#2b2bd1, 0.787:#8a7521, 1:#dc2225 · rot 90 · Box/Volume/Outward partial 0 · Locked
- Beam **Wind** — tex `12823611043` · Stretch len 1 speed 1.45 · width 100 > 50 · length 270 · seg 20 · LE 1 Br 0.2 · transp 0:1, 0.137:0.475, 0.533:0, 0.654:0.136, 0.704:0.332, 0.76:0.641, 0.881:0.924, 1:1 · color 0:#6111f6, 0.39:#2600ef, 1:#6111f6 · FaceCamera · Z -5 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Wind1** — tex `13105589524` · Stretch len 1 speed 1.45 · width 112.5 > 50 · length 270 · seg 20 · LE 1 Br 0.2 · transp 0:1, 0.137:0.475, 0.533:0, 0.654:0.136, 0.704:0.332, 0.76:0.641, 0.881:0.924, 1:1 · color 0:#6111f6, 0.39:#2600ef, 1:#6111f6 · FaceCamera · Z -5 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Wind2** — tex `12191903502` · Stretch len 1 speed 1.45 · width 82.5 > 50 · length 270 · seg 20 · LE 1 Br 0.2 · transp 0:1, 0.137:0.475, 0.533:0, 0.654:0.136, 0.704:0.332, 0.76:0.641, 0.881:0.924, 1:1 · color #722fef · FaceCamera · Z -5 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### meteors/Layer 1
![[rvs_photo_0183.jpg|360]]
8 beams

- Beam **2** — tex `12171850345` · Stretch len 2 speed 5 · width 24 > 20 · length 76.446 · curve 32,-2 · seg 20 · LE 1 · transp 0:1, 0.262:0.756, 0.774:0.9, 1:1, 1:1 · color #ffffff · Z 0.6
- Beam **2 (3)** ×3 — tex `12171850345` · Stretch len 2 speed 5 · width 24 > 20 · length 76.446 · curve 32,-2 · seg 20 · LE 1 · transp 0:1, 0.262:0.756, 0.774:0.9, 1:1, 1:1 · color #ffffff · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1 (4)** ×4 — tex `12171850345` · Stretch len 2 speed 5 · width 24 > 20 · length 76.061 · curve 32,-8 · seg 20 · LE 1 · transp 0:1, 0.262:0.756, 0.774:0.9, 1:1, 1:1 · color #ffffff · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### meteors/Layer 1#2
![[rvs_photo_0184.jpg|360]]
Same layers as **meteors/Layer 1**.

### meteors/Layer 2(disabled)
![[rvs_photo_0185.jpg|360]]
8 beams

- Beam **2** — tex `12171850345` · Stretch len 2 speed 5 · width 48 > 40 · length 215.866 · curve 64,-4 · seg 20 · LE 0 Br 10 · transp 0:1, 0.262:0.756, 0.774:0.9, 1:1, 1:1 · color #17104f · Z 0.6 · off
- Beam **2 (3)** ×3 — tex `12171850345` · Stretch len 2 speed 5 · width 48 > 40 · length 215.866 · curve 64,-4 · seg 20 · LE 0 Br 10 · transp 0:1, 0.262:0.756, 0.774:0.9, 1:1, 1:1 · color #17104f · Z 0.6 · off · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1 (4)** ×4 — tex `12171850345` · Stretch len 2 speed 5 · width 48 > 40 · length 215.73 · curve 64,-16 · seg 20 · LE 0 Br 10 · transp 0:1, 0.262:0.756, 0.774:0.9, 1:1, 1:1 · color #17104f · Z 0.6 · off · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### meteors/Layer 2(disabled)#2
![[rvs_photo_0186.jpg|360]]
Same layers as **meteors/Layer 2(disabled)**.

### meteors/Layer 3
![[rvs_photo_0187.jpg|360]]
8 beams

- Beam **2** — tex `13712011229` · Stretch len 3 speed 5 · width 96 > 80 · length 107.231 · curve 40,-8 · seg 20 · LE 1 Br 3 · transp 0:1, 0.215:0.794, 0.44:0.412, 0.762:0.812, 1:1, 1:1 · color #17104f · Z 0.6
- Beam **2 (3)** ×3 — tex `13712011229` · Stretch len 3 speed 5 · width 96 > 80 · length 107.231 · curve 40,-8 · seg 20 · LE 1 Br 3 · transp 0:1, 0.215:0.794, 0.44:0.412, 0.762:0.812, 1:1, 1:1 · color #17104f · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1 (4)** ×4 — tex `13703813488` · Stretch len 3 speed 5 · width 96 > 80 · length 106.608 · curve -8,40 · seg 20 · LE 1 Br 3 · transp 0:1, 0.215:0.794, 0.44:0.412, 0.762:0.812, 1:1, 1:1 · color #17104f · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0

### meteors/Layer 3#2
![[rvs_photo_0188.jpg|360]]
Same layers as **meteors/Layer 3**.

### meteors/Layer 4
![[rvs_photo_0189.jpg|360]]
8 beams

- Beam **2** — tex `15318023961` · Stretch len 2 speed 2 · width 96 > 80 · length 162.321 · curve 128,-8 · seg 20 · LE 1 Br 0.1 · transp 0:0.994, 0.299:0.85, 0.775:1, 1:1, 1:1 · color #ffffff · Z 0.6
- Beam **2 (3)** ×3 — tex `15318023961` · Stretch len 2 speed 2 · width 96 > 80 · length 162.321 · curve 128,-8 · seg 20 · LE 1 Br 0.1 · transp 0:0.994, 0.299:0.85, 0.775:1, 1:1, 1:1 · color #ffffff · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1 (4)** ×4 — tex `15318023961` · Stretch len 2 speed 2 · width 96 > 80 · length 162.14 · curve 128,-32 · seg 20 · LE 1 Br 0.1 · transp 0:0.994, 0.299:0.85, 0.775:1, 1:1, 1:1 · color #ffffff · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0


## Model#2

### Model#2
![[rvs_photo_0190.jpg|360]]
17 emitters, 3 beams, 9 meshes · 0/17 one-shot (EmitCount) · ends about 10s

- **ParticleEmitter** @down(Part 77.513,0.001,44.05) — tex `12942158384` · Facing · LE 0.45 Br 80 · life 0.3..0.4 · Rate 65 · speed 300..450 · drag 4 · size 0:0, 0.27:4.062, 1:0 · transp 0 · color 0:#ff1014, 0.396:#5922ff, 0.684:#ff2529, 1:#641cff · rot -360..360 · rotSpeed -250..250 · Z 1.665
- **ParticleEmitter** @down(Part 77.513,0.001,44.05) — tex `17050858819` · VelPar · LE 0.65 Br 22 · life 0.15..0.2 · Rate 60 · speed 400..800 · size 12 · transp 0 · color #5b1aff · rot -90 · Z 1.55 · squash 1
- **ParticleEmitter** @Attachment — tex `11518019293` (4x4 OneShot) · Facing · LE 0.65 Br 26 · life 0.3..0.35 · Rate 6 · speed 0.001 · size 0:6±2, 0.1:6.321±2, 0.2:6.624±2, 0.3:6.907±2, 0.4:7.168±2, 0.5:7.402±2, 0.6:7.607±2, 0.7:7.777±2, 0.8:7.905±2, 0.9:7.981±2, 1:8±2 · transp 0 · color #7119ff · rot -360..360 · Z -1.55
- **ParticleEmitter** @Attachment — tex `11518019293` (4x4 OneShot) · Facing · LE 0.45 Br 22 · life 0.3..0.35 · Rate 6 · speed 0.001 · size 0:8±2, 0.1:8.642±2, 0.2:9.248±2, 0.3:9.814±2, 0.4:10.335±2, 0.5:10.805±2, 0.6:11.215±2, 0.7:11.555±2, 0.8:11.809±2, 0.9:11.961±2, 1:12±2 · transp 0 · color #d0181c · rot -360..360 · Z -1.55
- **ParticleEmitter** @Attachment — tex `17062452122` · VelPar · LE 0.65 Br 45 · life 0.25..0.3 · Rate 6 · speed 80..100 · spread -360,360 · drag 60 · size 0:0, 0.1:6.062, 0.501:0, 0.825:5.875, 1:0 · transp 0 · color #791aff · Z 4
- **ParticleEmitter** @Attachment — tex `17062452122` · VelPar · LE 0.65 Br 45 · life 0.25..0.3 · Rate 6 · speed 80..100 · spread -360,360 · drag 80 · size 0:0, 0.1:6.062, 0.501:0, 0.825:5.875, 1:0 · transp 0 · color #ff1519 · Z 3.55
- **ParticleEmitter** @Attachment — tex `10803191201` · Facing · LE 0.55 Br 6.6 · life 0.6..0.8 · Rate 22 · speed 12..45 · spread -360,360 · drag 8 · size 0:1±2, 0.1:1.321±2, 0.2:1.624±2, 0.3:1.907±2, 0.4:2.168±2, 0.5:2.402±2, 0.6:2.607±2, 0.7:2.777±2, 0.8:2.905±2, 0.9:2.981±2, 1:3±2 · transp 0:1, 0.17:0.681, 1:1 · color #ff1424 · rot -306..360 · rotSpeed -40..40 · Z -2.1
- **ParticleEmitter** @Attachment — tex `10803191201` · Facing · LE 0.55 Br 6.6 · life 0.6..0.8 · Rate 22 · speed 12..45 · spread -360,360 · drag 8 · size 0:1±2, 0.1:1.321±2, 0.2:1.624±2, 0.3:1.907±2, 0.4:2.168±2, 0.5:2.402±2, 0.6:2.607±2, 0.7:2.777±2, 0.8:2.905±2, 0.9:2.981±2, 1:3±2 · transp 0:1, 0.17:0.681, 1:1 · color #511cff · rot -306..360 · rotSpeed -40..40 · Z -2.2
- **ParticleEmitter** @Attachment — tex `14762708319` (4x4 OneShot) · Facing · LE 0.65 Br 22 · life 0.25..0.33 · Rate 4 · speed 0.001 · size 0:0, 0.284:4.562±1, 1:6.312±0.938 · transp 0 · color 0:#5f15ff, 0.484:#ff0c10, 1:#5f15ff · rot -360..360 · Z -1.45
- **ParticleEmitter** @Attachment — tex `16892258895` · VelPerp · LE 0.45 Br 12 · life 0.2..0.22 · Rate 22 · speed 0.001 · spread -360,36 · size 0:1±1, 0.1:2.765±1, 0.2:4.432±1, 0.3:5.989±1, 0.4:7.422±1, 0.5:8.713±1, 0.6:9.841±1, 0.7:10.775±1, 0.8:11.476±1, 0.9:11.893±1, 1:12±1 · transp 0:1, 0.117:0.581, 1:1 · color #ff1014 > #4f1aff · rot -360..360 · Z -0.45
- **ParticleEmitter** @Attachment — tex `12817881196` (4x4 OneShot) · Facing · LE 0.65 Br 45 · life 0.25..0.8 · Rate 4 · speed 0.001 · size 0:3±2, 0.1:3.802±2, 0.2:4.56±2, 0.3:5.268±2, 0.4:5.919±2, 0.5:6.506±2, 0.6:7.019±2, 0.7:7.443±2, 0.8:7.762±2, 0.9:7.951±2, 1:8±2 · transp 0 · color #ff1519 · rot -360..360 · Z 0.455
- **ParticleEmitter** @Attachment — tex `12817881196` (4x4 OneShot) · Facing · LE 0.65 Br 45 · life 0.25..0.8 · Rate 4 · speed 0.001 · size 0:6±2, 0.1:6.321±2, 0.2:6.624±2, 0.3:6.907±2, 0.4:7.168±2, 0.5:7.402±2, 0.6:7.607±2, 0.7:7.777±2, 0.8:7.905±2, 0.9:7.981±2, 1:8±2 · transp 0 · color #4719ff · rot -360..360 · Z 0.55
- **ParticleEmitter** @down2(Part 10.66,0.001,11.203) — tex `16879573368` (4x4 OneShot) · Facing · LE 0.25 Br 22 · life 0.4..0.45 · Rate 28 · speed 22..65 · spread -45,45 · drag 6 · size 0:0.5±0.5, 0.1:0.58±0.5, 0.2:0.656±0.5, 0.3:0.727±0.5, 0.4:0.792±0.5, 0.5:0.851±0.5, 0.6:0.902±0.5, 0.7:0.944±0.5, 0.8:0.976±0.5, 0.9:0.995±0.5, 1:1±0.5 · transp 0 · color #5218ff · rot -360..360 · Z 0.655
- **ParticleEmitter** @down2(Part 10.66,0.001,11.203) — tex `16879573368` (4x4 OneShot) · Facing · LE 0.25 Br 22 · life 0.4..0.45 · Rate 28 · speed 22..65 · spread -45,45 · drag 6 · size 0:0.5±0.5, 0.1:0.58±0.5, 0.2:0.656±0.5, 0.3:0.727±0.5, 0.4:0.792±0.5, 0.5:0.851±0.5, 0.6:0.902±0.5, 0.7:0.944±0.5, 0.8:0.976±0.5, 0.9:0.995±0.5, 1:1±0.5 · transp 0 · color #ff1c20 · rot -360..360 · Z 0.688
- **ParticleEmitter** @up2(Part 10.66,8.997,11.203) — tex `17062454366` · Facing · LE 0 LI 1 · life 5..10 · Rate 20 (off) · speed 5 · size 1 · transp 0 · color #ffffff · Z 0.655
- **ParticleEmitter** @up2(Part 10.66,8.997,11.203) — tex `17062491564` (4x4 OneShot) · Facing · LE 0.88 Br 22 · life 0.45..0.6 · Rate 3 · speed 0.001 · spread -360,360 · size 0:0.5±0.5, 0.1:0.66±0.5, 0.2:0.812±0.5, 0.3:0.954±0.5, 0.4:1.084±0.5, 0.5:1.201±0.5, 0.6:1.304±0.5, 0.7:1.389±0.5, 0.8:1.452±0.5, 0.9:1.49±0.5, 1:1.5±0.5 · transp 0 · color #5f15ff · rot -360..360 · Z 0.2
- **ParticleEmitter** @up2(Part 10.66,8.997,11.203) — tex `17062491564` (4x4 OneShot) · Facing · LE 0.88 Br 28 · life 0.45..0.6 · Rate 3 · speed 0.001 · spread -360,360 · size 0:0.5±0.5, 0.1:0.66±0.5, 0.2:0.812±0.5, 0.3:0.954±0.5, 0.4:1.084±0.5, 0.5:1.201±0.5, 0.6:1.304±0.5, 0.7:1.389±0.5, 0.8:1.452±0.5, 0.9:1.49±0.5, 1:1.5±0.5 · transp 0 · color #ff1115 · rot -360..360 · Z 0.22
- Beam **Beam** — tex `15824238175` · Stretch len 0.6 speed 4 · width 100 > 100 · length 129.392 · seg 10 · LE 1 Br 6.6 · transp 0:1, 0.185:0, 0.77:0, 1:1 · color #853eff · FaceCamera · Z -1.85
- Beam **Beam** — tex `15824130839` · Stretch len 0.22 speed 2 · width 100 > 100 · length 129.392 · seg 10 · LE 1 Br 8.8 · transp 0:1, 0.215:0, 0.689:0, 1:1 · color #ff1519 · FaceCamera · Z -0.96
- Beam **Beam** — tex `14919963322` · Stretch len 0.6 speed 4 · width 120 > 120 · length 129.392 · seg 10 · LE 1 Br 22 · transp 0:1, 0.185:0, 0.77:0, 1:1 · color #ff1014 · FaceCamera · Z -1.2
- Mesh **Head** — SpecialMesh FileMesh mesh `14606419979` tex `14606288060` scale 1,1,1 part #7c5c46 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `14131645053` tex `14124516650` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `14146338364` tex `14146338497` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `15014438476` tex `15014443369` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `17224069459` tex `17224085052` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `17730280802` tex `17730269535` scale 0.01,0.01,0.01 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `18538734231` tex `18538739528` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `18650038999` tex `18650039156` scale 1.14,1.126,1.126 part #a3a2a5 Plastic transp 0
- Mesh **Handle** — SpecialMesh FileMesh mesh `18966777670` tex `18966777769` scale 1,1,1 part #a3a2a5 Plastic transp 0

