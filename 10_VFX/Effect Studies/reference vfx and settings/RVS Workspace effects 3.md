---
aliases: []
tags: [roblox, vfx, particles, beams, reference, reverse-engineering, measured]
type: reference
last_updated: 2026-11-12
status: complete
---
# RVS Workspace effects 3

Layer-by-layer settings read from `UNSORTED_OS_RESOURCES.rbxl` (Measured 2026-11-12). Part of [[reference vfx and settings]]: read that note first for the method and the shorthand.

Shorthand: `tex` = texture id (`rbxassetid://<id>`); `(4x4 OneShot)` = flipbook; Facing / VelPerp / VelPar = Orientation; LE = LightEmission, Br = Brightness, LI = LightInfluence; `a > b` = start > end, `t:v` lists = keypoints, `±e` = envelope; `EmitCount / delay / duration` = the EmitCount / EmitDelay / EmitDuration attributes; `Rate n (off)` = Enabled false; `Z` = ZOffset; `@Name` = the attachment or part that holds the layer; `×N` = N identical layers. Defaults are left out (spread 0, drag 0, acc 0, rotation 0, Z 0, Br 1, LI 0, Box emitter, not locked, TimeScale 1).


## Star

### Star
![[rvs_photo_0234.jpg|360]]
25 emitters · 0/25 one-shot (EmitCount) · ends about 8s

- **Burst** @VFX — tex `12906276200` (4x4 Loop 0fps startRandom) · Facing · LE 1 Br 0.4 · life 4 · Rate 4 · speed 0.001 · size 0 > 15.3 · transp 0:1, 0.5:0.9, 1:1 · color #cea278 > #ffc481 · rot -1000..1000 · Locked
- **Burst_Cont** @VFX — tex `15333819074` (4x4 Loop 0fps startRandom) · Facing · LE 0.4 Br 0 · life 4 · Rate 6 · speed 0.001 · size 0 > 15.3 · transp 0:1, 0.503:0.863, 1:1 · color #cea278 > #ffc481 · rot -1000..1000 · Z -0.002 · Locked
- **Contrast** @VFX — tex `1075864321` · Facing · LE 0.55 Br 0 · life 4 · Rate 6 · speed 0.001 · size 0 > 15.3 · transp 0:1, 0.503:0.863, 1:1 · color #cea278 > #ffc481 · rot -1000..1000 · Z -0.001 · Locked
- **Debris** @VFX — tex `13712004045` · Facing · LE 1 Br 0.5 · life 8 · Rate 8 · speed 1.275..2.55 · spread 180,180 · size 0.255 > 0 · transp 0:1, 0.5:0.8, 1:1 · color #cea278 > #ffc481 · rot -1000..1000 · Locked
- **Debris_2** @VFX — tex `15501811581` · Facing · LE 1 Br 15 · life 8 · Rate 144 · speed 1.275..2.55 · spread 180,180 · size 0.025±0.025 > 0 · transp 0:1, 0.5:0, 1:1 · color #cea278 > #ffc481 · rot -1000..1000 · Locked
- **Detail** @VFX — tex `836060185` · VelPar · LE 1 Br 2.25 · life 4 · Rate 4 · speed 0.001 · spread 360,360 · size 0 > 12.75 · transp 0:1, 0.5:0.8, 1:1 · color #cea278 > #ffc481 · rot -1000..1000 · Locked
- **Detail_2** @VFX — tex `18887369317` · Facing · LE 1 Br 0.15 · life 4 · Rate 2 · speed 0.001 · size 10.2 · transp 0:1, 0.5:0.9, 1:1 · color #ceb299 > #ffb481 · Locked
- **Detail_3** @VFX — tex `11037539631` · Facing · LE 1 Br 0.1 · life 4 · Rate 2 · speed 0.001 · size 8 · transp 0:1, 0.5:0.9, 1:1 · color #ceb299 > #ffb481 · Locked
- **Detail_3** @VFX — tex `11037539631` · Facing · LE 1 Br 0.01 · life 4 · Rate 2 · speed 0.001 · size 12 · transp 0:1, 0.5:0.9, 1:1 · color #ceb299 > #ffb481 · rot 180 · Locked
- **Flare** @VFX — tex `122259936757749` · Facing · LE 1 Br 0.05 · life 4 · Rate 1 · speed 0.002 · size 42 · transp 0:1, 0.495:0.856, 1:1 · color #cea278 > #ffc481 · Locked
- **Flare** @VFX — tex `95755389807942` · Facing · LE 1 Br 0.15 · life 4 · Rate 1 · speed 0.002 · size 38.728 · transp 0:1, 0.495:0.956, 1:1 · color #cea278 > #ffc481 · Locked
- **Flare** @VFX — tex `18684571895` · Facing · LE 1 Br 0.15 · life 4 · Rate 1 · speed 0.001 · size 15.3 · transp 0:1, 0.5:0.6, 1:1 · color #cea278 > #ffc481 · Locked
- **Flare_2** @VFX — tex `18684571895` · Facing · LE 1 Br 0.6 · life 4 · Rate 1 · speed 0.001 · size 7.65 > 15.3 · transp 0:1, 0.5:0.8, 1:1 · color #cea278 > #ffc481 · Locked
- **Fog** @VFX — tex `16924329976` (8x8 Loop 0fps startRandom) · Facing · LE 1 Br 0.15 · life 4 · Rate 1 · speed 0.001 · size 0 > 15.3 · transp 0:1, 0.5:0.8, 1:1 · color #ceb299 > #ffb981 · rot -1000..1000 · Locked
- **Glow** @VFX — tex `1075864321` · Facing · LE 1 Br 0.1 · life 4 · Rate 2 · speed 0.001 · size 0 > 16.83 · transp 0:1, 0.503:0.863, 1:1 · color #5e4d42 · rot -1000..1000 · Z 0.001 · Locked
- **Glow** @VFX — tex `13712004045` · Facing · LE 1 Br 0.1 · life 4 · Rate 1 · speed 0.001 · size 15.3 · transp 0:1, 0.5:0.9, 1:1 · color #cea278 > #ffc481 · Locked
- **Glow_2** @VFX — tex `13712004045` · Facing · LE 1 Br 0.1 · life 4 · Rate 1 · speed 0.001 · size 22.95 · transp 0:1, 0.5:0.9, 1:1 · color #d2a39e · Locked
- **Lens** @VFX — tex `14128174572` · Facing · LE 1 Br 0.02 · life 4 · Rate 1 · speed 0.001 · size 14.025 > 15.3 · transp 0:1, 0.5:0.6, 1:1 · color #bf9670 · rot 25 · Locked
- **Light** @VFX — tex `15501782488` · Facing · LE 1 Br 0.1 · life 4 · Rate 1 · speed 0.001 · size 15.3 · transp 0:1, 0.5:0.9, 1:1 · color #cea278 > #ffc481 · Locked
- **Light_2** @VFX — tex `15501782488` · Facing · LE 1 Br 0.75 · life 4 · Rate 1 · speed 0.001 · size 22.95 · transp 0:1, 0.5:0.9, 1:1 · color #cea278 > #ffc481 · rot 60 · Locked
- **Noise** @VFX — tex `18556873558` (8x8 Loop 0fps startRandom) · Facing · LE 1 Br 0.1 · life 4 · Rate 11 · speed 0.001 · size 0 > 15.3 · transp 0:1, 0.497:0.963, 1:1 · color #cea278 > #ffc481 · rot -1000..1000 · Locked
- **Star** @VFX — tex `101814758956321` (2x2 OneShot) · Facing · LE 1 Br 0.8 · life 1..1.2 · Rate 6 · speed 0.001 · size 0 > 8.925±1.275 · transp 0:1, 0.5:0, 1:1 · color #cea278 > #ffc481 · Locked
- **Star** @VFX — tex `87009648602330` · Facing · LE 1 Br 0.02 · life 1..1.2 · Rate 6 · speed 0.002 · size 0:0, 0.1:2.331, 0.2:4.533, 0.3:6.59, 0.4:8.484, 0.5:10.191, 0.6:11.681, 0.7:12.916, 0.8:13.842, 0.9:14.394, 1:14.535, 1:14.535 · transp 0:1, 0.5:0, 1:1 · color #cea278 > #ffc481 · rot 45 · Locked
- **Star_2** @VFX — tex `3052949762` · Facing · LE 1 Br 0.3 · life 1..1.2 · Rate 6 · speed 0.001 · size 0 > 30.6±1.275 · transp 0:1, 0.5:0, 1:1 · color #d89e8d · rot 180 · Locked
- **Star_3** @VFX — tex `13368682130` · Facing · LE 1 Br 0.1 · life 1..1.2 · Rate 6 · speed 0.001 · size 0 > 30.6±1.275 · transp 0:1, 0.5:0.6, 1:1 · color #d2bb9e > #ffc481 · rot 180 · Locked


## strengthdifferece

### strengthdifferece/Drag
![[rvs_photo_0235.jpg|360]]
5 emitters · 1/5 one-shot (EmitCount) · ends about 1.4s

- **Spark** @Center — tex `8059358838` · Facing · LE 1 Br 5 · life 0.13..0.2 · Rate 55 · speed 0 · size 0:0, 0.163:2.188±0.875, 0.357:1.062±0.723, 0.586:1.75±0.649, 1:0 · transp 0:0, 0.083:0.492±0.116, 0.419:0.884±0.097, 1:1 · color #fff946 · rot 10..35 · Z 2 · squash 0:2.288, 0.107:0.15±0.038, 1:-1.012±0.338 · Locked
- **Stripes** @Center — tex `6763679282` · VelPar · LE 1 Br 5 · life 0.07..0.13 · Rate 120 · speed 21..82 · spread 20,35 · drag 1 · size 0:0, 0.091:4±1.438, 0.385:0.938±0.938, 1:0 · transp 0 · color #ffee6f · rot 90
- **Rocks** @Center — tex `6730730442` · Facing · LE 0 · life 0.31..1.1 · EmitCount 0, Rate 0 · speed 34..55 · spread 90,90 · drag 8 · acc 0,-23,0 · size 0:0, 0.043:0.5±0.108, 0.256:0.188±0.188, 1:0 · transp 0 · color #484239 · rot -360..360
- **Dust** @Center — tex `14491843775` · Facing · LE 0 · life 0.31..1.4 · Rate 150 · speed 10..20 · spread 13,180 · drag 4 · size 0:0.5±0.5, 0.149:1.062±0.5, 1:2.062±0.688 · transp 0:0.566±0.127, 0.178:0.889±0.111, 0.585:0.968±0.032, 1:1 · color #ffffff · rot -360..360
- **DustStretch** @Under(Part 1,0.1,1) — tex `13464599286` (4x4 Loop 13..20fps startRandom) · VelPar · LE 0 · life 0.35..0.7 · Rate 250 · speed 1..3 · spread 5,13 · size 0:0.562±0.562, 0.239:1.812±0.85, 1:3.625±1.188 · transp 0:0.598±0.111, 0.301:0.862±0.097, 0.629:0.963±0.037, 1:1 · color #ffffff · rot 90 · squash 0:0, 0.116:0.225±0.369, 0.373:0.75±0.402, 1:1.387±0.525 · emitFace Bottom

### strengthdifferece/FinalEffects/BatGlint
![[rvs_photo_0236.jpg|360]]
5 emitters · 2/5 one-shot (EmitCount) · ends about 0.55s

- **Sparks** @Root(Part 0.387,5.368,0.387) — tex `8059358838` · Facing · LE 1 Br 5 · life 0.13..0.23 · Rate 55 · speed 0 · size 0:0, 0.333:0.188, 0.374:1.062, 0.515:0.375, 1:0 · transp 0 · color #ffffff · rot -360..360 · Z 2 · Locked
- **Aura** @Center — tex `11197617950` · Facing · LE 0 · life 0.3 · Rate 35 · speed 0 · size 0 > 6.25 · transp 0:1, 0.348:0.725±0.062, 0.646:0.806±0.056, 1:1 · color #ffffff · rot -360..360 · Locked
- **Stripes** @Bottom(Part 0.55,3.7,0.55) — tex `1315202524` · VelPar · LE 0 · life 0.07..0.11 · Rate 130 (off) · speed 34..130 · drag 11 · size 0:0, 0.119:1.812±0.237, 0.211:0.375±0.176, 1:0 · transp 0 · color #000000 · rot 90 · Z 4 · squash 2
- **Rings** @Handle — tex `14876269002` · VelPerp · LE 0 Br 25 · life 0.23..0.55 · EmitCount 10, Rate 0 · speed 2..35 · spread 8,8 · drag 7 · size 0:0, 0.236:1.25±0.526, 0.667:1.375±0.562, 1:0 · transp 0 · color #ff7878 · rot -360..360 · rotSpeed 920..1100 · Locked
- **RingsR** @Handle — tex `14876269002` · VelPerp · LE 0 Br 25 · life 0.23..0.55 · EmitCount 10, Rate 0 · speed 2..35 · spread 8,8 · drag 7 · size 0:0, 0.236:1.25±0.526, 0.667:1.375±0.562, 1:0 · transp 0 · color #ff7878 · rot -360..360 · rotSpeed -1100..-920 · Locked

### strengthdifferece/FinalEffects/BatLand
![[rvs_photo_0237.jpg|360]]
2 emitters · 2/2 one-shot (EmitCount) · ends about 3.5s

- **Dust** @Center — tex `12473124995` (4x4 OneShot) · Facing · LE 0 · life 0.31..3.5 · EmitCount 23 · speed 5.899..45.224 · spread 21,180 · drag 5 · size 0:0.615±0.615, 0.13:5.899±1.352, 1:12.289±1.966 · transp 0:0.661±0.116, 0.11:0.772±0.112, 0.309:0.868±0.101, 0.613:0.947±0.053, 1:1 · color #ffffff · rot -360..360
- **Shock** @Center — tex `11198241185` · VelPerp · LE 0 · life 0.07..0.1 · EmitCount 2 · speed 0.001 · spread 8,8 · size 0 > 9.36±2.88 · transp 0:0.582±0.217, 0.29:0.809±0.188, 0.691:0.91±0.09, 1:1 · color #ffffff · rot -360..360

### strengthdifferece/FinalEffects/ChargeCharacter
![[rvs_photo_0238.jpg|360]]
3 emitters · 0/3 one-shot (EmitCount) · ends about 0.2s

- **Stripes** @ChargeCharacter(Part 15,8,15) — tex `1315202524` · VelPar · LE 0 · life 0.09..0.1 · Rate 120 · speed -110..110 · size 0:0, 0.194:3.138±0.932, 0.412:0.932±0.794, 1:0 · transp 0.7 · color #000000 · rot 90 · squash 0.5 · Disc/Volume/Outward
- **StripeGroups** @ChargeCharacter(Part 15,8,15) — tex `3074825547` · VelPar · LE 0 · life 0.07..0.1 · Rate 155 · speed -100..100 · size 0:2.375±1.375, 0.352:4.375±1.287, 0.69:5.562±1.179, 1:6.125±0.938 · transp 0:0.783±0.069, 0.22:0.889±0.063, 0.625:0.952±0.046, 1:1 · color #000000 · rot 90 · squash 0:1.762±1.125, 0.207:0.188±1.119, 1:0.15±1.05 · Disc/Volume/Outward
- **Aura** @Center — tex `11197617950` · Facing · LE 0 · life 0.2 · Rate 35 · speed 0 · size 0 > 22.9 · transp 0:0.423, 0.27:0.709, 0.64:0.894, 1:1 · color #ffffff · rot -360..360

### strengthdifferece/FinalEffects/Drag
![[rvs_photo_0239.jpg|360]]
Same layers as **strengthdifferece/Drag**.

### strengthdifferece/FinalEffects/FinalHitEffect
![[rvs_photo_0240.jpg|360]]
19 emitters · 19/19 one-shot (EmitCount) · ends about 2.4s

- **Shock** @Center — tex `13478831328` · VelPerp · LE 0 · life 0.13..0.3 · EmitCount 4 · speed 0.004 · spread 23,23 · size 0:0, 0.253:16.322±6.151, 0.679:25.823±7.854, 1:29.477±9.501 · transp 0:0.556±0.164, 0.195:0.778±0.152, 0.612:0.921±0.079, 1:1 · color #ffffff · rot -360..360
- **Shockwave** @Center — tex `11102624427` · VelPerp · LE 0 · life 0.23..0.55 · EmitCount 3 · speed 0.009 · spread 13,13 · size 0:0, 0.246:11.807±6.336, 0.637:17.135±5.904, 1:19.295±3.744 · transp 0:0.556±0.164, 0.195:0.778±0.152, 0.612:0.921±0.079, 1:1 · color #ffffff · rot -360..360 · rotSpeed -55..55
- **WindRings** @Center — tex `13417315284` · VelPerp · LE 0 · life 0.31..2.1 · EmitCount 21 · speed 0.004 · spread 25,25 · size 0:0, 0.152:9.514±9.514, 0.558:20.578±14.825, 1:24.56±10.842 · transp 0:0.624±0.138, 0.177:0.772±0.127, 0.609:0.942±0.058, 1:1 · color #ffffff · rot -360..360 · rotSpeed -350..350
- **WindRings2** @Center — tex `13417315210` · VelPerp · LE 0 · life 0.35..1.8 · EmitCount 15 · speed 0.004 · spread 25,25 · size 0:0, 0.152:11.575±11.575, 0.558:25.034±18.035, 1:29.879±13.19 · transp 0:0.624±0.138, 0.177:0.772±0.127, 0.609:0.942±0.058, 1:1 · color #ffffff · rot -360..360 · rotSpeed -320..320
- **Flash** @Center — tex `8189326437` · Facing · LE 1 Br 5 · life 0.04 · EmitCount 1 · speed 0 · size 0:15.442, 0.231:13.223, 0.712:8.204, 0.895:4.15, 1:0 · transp 0 · color #ffffff · Z 3.088
- **Stripes** @Center — tex `15131713917` · VelPar · LE 1 Br 5 · life 0.08..0.15 · EmitCount 13 · speed 183.495..444.25 · spread 55,55 · size 0:1.931±1.931, 0.233:10.865±4.949, 0.456:2.294±2.294, 1:0 · transp 0 · color #ffffff · rot 90 · squash 0:0, 0.364:0.713±0.225, 1:0
- **StripesBack** @Center — tex `15131713917` · VelPar · LE 1 Br 5 · life 0.08..0.25 · EmitCount 13 · speed 183.495..444.25 · spread 25,25 · size 0:1.931±1.931, 0.233:10.865±4.949, 0.456:2.294±2.294, 1:0 · transp 0 · color #ffffff · rot 90 · squash 0:0, 0.364:0.713±0.225, 1:0
- **ShockCenter** @Center — tex `11536435403` · VelPerp · LE 0 · life 0.1..0.14 · EmitCount 7 · speed 0.005 · spread 360,360 · size 0:3.793±3.793, 0.23:18.332±10.152, 0.676:33.819±9.99, 1:40.772±9.798 · transp 0:0.603±0.143, 0.252:0.794±0.125, 0.68:0.963±0.037, 1:1 · color #ffffff · rot -360..360
- **StripesOut** @Center — tex `15131713917` · VelPar · LE 1 Br 5 · life 0.08..0.15 · EmitCount 18 · speed 183.495..444.25 · spread 35,180 · size 0:1.931±1.931, 0.233:10.865±4.949, 0.456:2.294±2.294, 1:0 · transp 0 · color #ffffff · rot 90 · Z 2 · squash 0:0, 0.364:0.713±0.225, 1:0
- **RingAround** @Root(Part 1,1,1) — tex `6946066099` · VelPerp · LE 1 · life 0.1..0.4 · EmitCount 8 · speed 0.007 · spread 34,34 · size 0:2.271±2.271, 0.284:10.483±7.688, 0.639:18.695±9.085, 1:21.84±6.115 · transp 0 > 1 · color #ffffff · rot -360..360 · rotSpeed -2100..-1300 · emitFace Front
- **Orbs** @Root(Part 1,1,1) — tex `8030760338` · Facing · LE 1 Br 5 · life 0.23..0.3 · EmitCount 21 · speed 23..230 · spread 360,360 · drag 5 · size 0:0, 0.116:0.875±0.688, 0.206:7.5±2.5, 0.408:2±2, 1:0 · transp 0 · color #ffffff · Z 2
- **Smoke** @Root(Part 1,1,1) — tex `12473124995` (4x4 OneShot) · Facing · LE 0 · life 0.44..1.7 · EmitCount 13 · speed 13..55 · spread 360,360 · drag 7 · size 0:2.736±2.736, 0.191:9.405±6.422, 0.634:15.731±6.954, 1:18.125±7.524 · transp 0:0.682±0.148, 0.242:0.836±0.126, 0.655:0.942±0.058, 1:1 · color #ffffff · rot -360..360
- **SideOrbs** @Root(Part 1,1,1) — tex `6910301489` · Facing · LE 1 Br 5 · life 0.23..1.55 · EmitCount 18 · speed 23..150 · spread 360,360 · drag 5 · size 0:4.812±1.688, 0.107:2.312±1.562, 0.321:1.125±1.125, 1:0 · transp 0 · color #ffffff · rot -360..360 · rotSpeed -250..250 · Z 2
- **Flip** @Root(Part 1,1,1) — tex `12293565430` (4x4 OneShot) · Facing · LE 0 · life 0.34..1.2 · EmitCount 23 · speed 13..130 · spread 360,360 · drag 5 · size 0:0.125±0.125, 0.076:3.25±1.734, 0.25:4.75±1.887, 0.453:1.438±1.438, 1:0 · transp 0:0.582±0.169, 0.361:0.857±0.134, 0.737:0.942±0.058, 1:1 · color #ffffff · rot -360..360
- **Stripes** @Back(Part 11,11,1) — tex `8599882518` · VelPar · LE 1 Br 5 · life 0.07..0.17 · EmitCount 23 · speed 21..350 · drag 4 · size 0:0.438±0.438, 0.088:8.625±1.375, 0.301:2.625±1.587, 0.533:1.75±1.75, 1:0 · transp 0 · color #ffffff · rot 90 · squash 0:0, 0.096:1.087±0.525, 0.243:0.188±0.126, 1:0 · Disc/Volume/Outward · emitFace Front
- **Dust** @Ground(Part 1,1,1) — tex `14491843775` · Facing · LE 0 · life 0.31..2.4 · EmitCount 55 · speed 23.561..170 · spread 13,180 · drag 8 · size 0:0.68±0.68, 0.202:2.379±2.265, 0.606:4.418±2.945, 1:6.003±3.285 · transp 0:0.571±0.18, 0.161:0.767±0.165, 0.518:0.931±0.069, 1:1 · color #ffffff · rot -360..360 · emitFace Front
- **WindRings** @Center — tex `13417315284` · VelPerp · LE 0 · life 0.31..1.7 · EmitCount 21 · speed 0.005 · spread 25,25 · size 0:0, 0.152:13.275±13.275, 0.558:28.712±20.685, 1:34.269±15.128 · transp 0:0.624±0.138, 0.177:0.772±0.127, 0.609:0.942±0.058, 1:1 · color #ffffff · rot -360..360 · rotSpeed -350..350
- **Rocks** @Center — tex `6730730442` · Facing · LE 0 · life 0.13..1.5 · EmitCount 0, Rate 0 (off) · speed -210..350 · spread 25,55 · drag 7 · acc 0,-34,0 · size 0:0, 0.073:0.312±0.25, 0.13:1.062±0.426, 0.259:0.312±0.312, 1:0 · transp 0 · color #645850 · rot -360..360 · rotSpeed -190..190
- **Ground** @Center — tex `13479316785` · VelPerp · LE 0 · life 0.9 · EmitCount 1 · speed 0.002 · size 0:0, 0.04:15.905, 0.099:19.133, 1:19.133 · transp 0:0, 0.091:0.518, 0.372:0.804, 1:1 · color #000000 · rot -360..360 · Z 0.1

### strengthdifferece/FinalEffects/FinalTrail
![[rvs_photo_0241.jpg|360]]
1 trails

- Trail **Trail** — tex `none` · Stretch len 1 · life 0.33 · width 3 · widthScale 1 > 0 · minLen 0 · LE 0 · transp 0:0.169, 0.315:0.55, 0.749:0.889, 1:1 · color #ffffff · FaceCamera

### strengthdifferece/FinalEffects/FirstLand
![[rvs_photo_0242.jpg|360]]
3 emitters · 3/3 one-shot (EmitCount) · ends about 1.7s

- **Dust** @Center — tex `14491843775` · Facing · LE 0 · life 0.31..1.4 · EmitCount 23 · speed 3..55 · spread 23,180 · drag 7 · size 0:0.375±0.375, 0.225:1.188±1.012, 1:2.625±1.625 · transp 0:0.661±0.116, 0.11:0.772±0.112, 0.309:0.868±0.101, 0.613:0.947±0.053, 1:1 · color #ffffff · rot -360..360
- **WindRings** @Center — tex `13417315284` · VelPerp · LE 0 · life 0.31..1.7 · EmitCount 17 · speed 0.001 · spread 18,18 · size 0:1.336±1.336, 0.23:6.178±2.834, 0.614:9.517±2.722, 1:10.853±2.504 · transp 0:0.492±0.138, 0.173:0.72±0.125, 0.635:0.905±0.093, 1:1 · color #ffffff · rot -360..360 · rotSpeed -310..310
- **Shock** @Center — tex `13478831328` · VelPerp · LE 0 · life 0.09..0.14 · EmitCount 7 · speed 0.003 · spread 11,11 · size 0 > 12.373±4.833 · transp 0:0.593±0.164, 0.239:0.804±0.137, 0.73:0.931±0.069, 1:1 · color #ffffff · rot -360..360

### strengthdifferece/FinalEffects/HeadEffect
![[rvs_photo_0243.jpg|360]]
2 emitters, 2 beams, 1 meshes · 0/2 one-shot (EmitCount) · ends about 0.31s

- **Glint (2)** ×2 @REye,  @LEye — tex `8059358838` · Facing · LE 1 · life 0.31 · Rate 20 · speed 0 · size 0:0, 0.174:0.592, 0.296:1.342, 0.493:0.612, 0.702:0.059, 1:0 · transp 0 · color #ff2525 · Z 1 · Locked
- Beam **RBeam** — tex `10242551912` · Static len 4 speed 1.5 · width 0.1 > 2 · length 1.284 · curve 0.7,0 · seg 10 · LE 1 Br 5 · transp 0:1, 0.266:0, 0.791:0.344, 0.902:0.878, 1:1 · color #ff5555
- Beam **LBeam** — tex `10242551912` · Static len 4 speed 1.5 · width 0.1 > 2 · length 1.283 · curve -0.7,0 · seg 10 · LE 1 Br 5 · transp 0:1, 0.266:0, 0.791:0.344, 0.902:0.878, 1:1 · color #ff5555
- Mesh **HeadEffect** — SpecialMesh FileMesh mesh `14927122172` tex `none` scale 1,1,1 part #a3a2a5 Plastic transp 1

### strengthdifferece/FinalEffects/LastLand
![[rvs_photo_0244.jpg|360]]
3 emitters · 3/3 one-shot (EmitCount) · ends about 2.3s

- **Dust** @Center — tex `14491843775` · Facing · LE 0 · life 0.31..1.8 · EmitCount 35 · speed 9.335..79.349 · spread 13,180 · drag 7 · size 0:0.546±0.546, 0.225:1.728±1.472, 1:3.821±2.365 · transp 0:0.661±0.116, 0.11:0.772±0.112, 0.309:0.868±0.101, 0.613:0.947±0.053, 1:1 · color #ffffff · rot -360..360
- **Rocks** @Center — tex `6730730442` · Facing · LE 0 · life 0.31..2.3 · EmitCount 0, Rate 0 (off) · speed 32.673..51.344 · spread 90,90 · drag 4 · acc 0,-31.74,0 · size 0:0, 0.104:0.562±0.117, 0.276:0.175, 1:0 · transp 0 · color #4d433d · rot -360..360 · rotSpeed -230..230
- **WindRings** @Center — tex `13417315210` · VelPerp · LE 0 · life 0.55..2.1 · EmitCount 13 · speed 0.003 · spread 18,18 · size 0:1.694±1.694, 0.22:9.857±4.367, 0.653:15.709±4.946, 1:18.789±5.852 · transp 0:0.667±0.032, 0.189:0.804±0.064, 0.515:0.915±0.04, 1:1 · color #ffffff · rot -360..360 · rotSpeed -340..340

### strengthdifferece/FinalEffects/SpinEffect
![[rvs_photo_0245.jpg|360]]
5 emitters · 5/5 one-shot (EmitCount) · ends about 2.1s

- **Rings** @Center — tex `13417315210` · VelPerp · LE 0 · life 0.31..2.1 · EmitCount 13 · speed 0.001 · spread 23,23 · size 0:0.693±0.693, 0.186:4.079±2.559, 0.645:7.927±2.783, 1:9.39±2.925 · transp 0:0.682±0.116, 0.271:0.884±0.106, 0.671:0.963±0.037, 1:1 · color #ffffff · rot -360..360 · rotSpeed -820..820
- **Shockwave** @Center — tex `11820076505` · VelPerp · LE 0 · life 0.1..0.21 · EmitCount 3 · speed 0.002 · spread 13,13 · size 1.514±1.514 > 12.494±2.65 · transp 0:0.603±0.164, 0.326:0.825±0.14, 0.839:0.963±0.037, 1:1 · color #ffffff · rot -360..360
- **Rings2** @Center — tex `13417315284` · VelPerp · LE 0 · life 0.31..2.1 · EmitCount 13 · speed 0.002 · spread 23,23 · size 0:0.935±0.935, 0.186:5.509±3.457, 0.645:10.707±3.758, 1:12.682±3.95 · transp 0:0.682±0.116, 0.271:0.884±0.106, 0.671:0.963±0.037, 1:1 · color #ffffff · rot -360..360 · rotSpeed -820..820
- **WindRings** @Center — tex `12356382511` · VelPerp · LE 0 · life 0.2..1.7 · EmitCount 7 · speed 0.002 · spread 23,23 · size 0:0, 0.189:8.653±3.794, 0.6:15.461±4.085, 1:18.157±4.539 · transp 0:0.614±0.143, 0.211:0.783±0.129, 0.664:0.942±0.058, 1:1 · color #ffffff · rot -360..360 · rotSpeed -550..550
- **Shock2** @Center — tex `13478831328` · VelPerp · LE 0 · life 0.13..0.19 · EmitCount 3 · speed 0.002 · spread 20,20 · size 1.91±1.91 > 15.758±3.343 · transp 0:0.439±0.164, 0.187:0.619±0.158, 0.297:0.889±0.111, 0.796:0.963±0.037, 1:1 · color #ffffff · rot -360..360

### strengthdifferece/FinalEffects/SwingUp
![[rvs_photo_0246.jpg|360]]
4 emitters · 4/4 one-shot (EmitCount) · ends about 1.5s

- **Rings** @Attachment — tex `13417315284` · VelPerp · LE 0 · life 0.8..1.5 · EmitCount 17 · speed 0.001 · spread 23,23 · size 0:0, 0.138:5.487±1.802, 0.471:8.23±2.371, 1:9.844±3.066 · transp 0:0.556±0.143, 0.346:0.815±0.118, 0.72:0.936±0.064, 1:1 · color #ffffff · rot -360..360 · rotSpeed -450..450
- **Slash** @Attachment — tex `7216847656` · VelPerp · LE 1 Br 5 · life 0.13..0.35 · EmitCount 13 · speed 0.001 · spread 21,21 · size 0:1.41±1.41, 0.215:4.231±2.398, 0.577:6.698±2.71, 1:7.932±3.261 · transp 0:0.561±0.164, 0.258:0.778±0.141, 0.73:0.921±0.079, 1:1 · color #ffffff · rot -360..360 · rotSpeed 550..1100
- **Shock** @Attachment — tex `13478831328` · VelPerp · LE 0 · life 0.11..0.17 · EmitCount 8 · speed 0.001 · spread 15,15 · size 0:0.97±0.97, 0.254:5.817±2.883, 0.667:8.814±3.182, 1:10.576±3.525 · transp 0:0.545±0.132, 0.329:0.836±0.074, 0.668:0.942±0.038, 1:1 · color #ffffff · rot -360..360
- **WindRings** @Attachment — tex `12356382511` · VelPerp · LE 0 · life 0.8..1.5 · EmitCount 13 · speed 0.002 · spread 23,23 · size 0:0, 0.171:6.46±5.727, 0.484:9.332±3.43, 1:10.608±2.154 · transp 0:0.556±0.143, 0.091:0.751±0.138, 0.246:0.905±0.095, 0.714:0.963±0.037, 1:1 · color #ffffff · rot -360..360 · rotSpeed 550..720

### strengthdifferece/FinalEffects/VictimHit
![[rvs_photo_0247.jpg|360]]
13 emitters · 12/13 one-shot (EmitCount) · ends about 3.4s

- **SlowRings** @Center — tex `13417315210` · VelPerp · LE 0 · life 0.9..1.5 · EmitCount 4 · speed 0.002 · spread 13,13 · size 0:1.857±1.857, 0.186:8.589±3.721, 0.524:13.464±3.561, 1:15.437±3.134 · transp 0:0.577±0.101, 0.289:0.82±0.089, 0.756:0.968±0.032, 1:1 · color #ffffff · rot -360..360 · rotSpeed -310..310
- **SlowRings2** @Center — tex `13417315284` · VelPerp · LE 0 · life 0.9..2.3 · EmitCount 13 · speed 0.002 · spread 13,13 · size 0:2.397±2.397, 0.186:11.088±4.803, 0.524:17.382±4.597, 1:19.929±4.046 · transp 0:0.577±0.101, 0.289:0.82±0.089, 0.756:0.968±0.032, 1:1 · color #ffffff · rot -360..360 · rotSpeed -310..310
- **Shock2** @Center — tex `13478831328` · VelPerp · LE 1 Br 5 · life 0.13..0.17 · EmitCount 8 · speed 0.002 · spread 23,23 · size 0:2.155±2.155, 0.248:7.812±4.786, 0.614:12.93±4.76, 1:16.836±4.714 · transp 0:0.656±0.132, 0.152:0.889±0.111, 0.671:0.968±0.032, 1:1 · color #ffffff · rot -360..360
- **Shock** @Center — tex `11198241185` · VelPerp · LE 1 Br 5 · life 0.09..0.14 · EmitCount 3 · speed 0.002 · spread 11,11 · size 0:2.155±2.155, 0.248:7.812±4.786, 0.614:12.93±4.76, 1:16.836±4.714 · transp 0:0.418±0.132, 0.188:0.704±0.106, 0.542:0.878±0.026, 1:1 · color #ffffff · rot -360..360
- **Stripes** @Center — tex `15131713917` · VelPar · LE 1 Br 5 · life 0.1..0.15 · EmitCount 13 · speed 230..250 · spread 30,180 · drag 3 · size 0:0, 0.091:5.114±0.49, 0.14:17.58±1.918, 0.324:4.795±1.579, 1:0 · transp 0 · color #ffffff · rot 90 · Z 5.114 · squash 0.4
- **Shockwave** @Center — tex `11820076505` · VelPerp · LE 1 Br 5 · life 0.11..0.2 · EmitCount 4 · speed 0.003 · spread 15,15 · size 0:2.91±2.91, 0.248:10.55±6.464, 0.614:17.463±6.429, 1:22.738±6.367 · transp 0:0.656±0.132, 0.152:0.889±0.111, 0.671:0.968±0.032, 1:1 · color #ffffff · rot -360..360
- **SideOrbs** @Center — tex `6910301489` · Facing · LE 1 · life 0.8..2.3 · EmitCount 20 · speed 23..130 · spread 360,360 · drag 4 · size 0:6.938±0.875, 0.098:3.688±0.848, 0.24:1.812±0.795, 1:0 · transp 0 · color #ffffff · rot -360..360 · rotSpeed -350..350 · Disc/Volume/Outward
- **Orbs** @Center — tex `8030760338` · Facing · LE 1 Br 5 · life 0.13..0.3 · EmitCount 13 · speed 34..130 · spread 360,360 · drag 4 · size 0:0, 0.115:6.438±1.938, 0.279:2.25±1.697, 1:0 · transp 0 · color #ffffff · Z 2
- **Dust** @Center — tex `14491843775` · Facing · LE 0 · life 0.35..1.8 · EmitCount 55 · speed 13..130 · spread 23,180 · drag 7 · size 0:0.875±0.875, 0.237:2.25±1.605, 0.639:3.25±1.836, 1:3.75±2.062 · transp 0:0.614±0.185, 0.235:0.841±0.155, 0.706:0.942±0.058, 1:1 · color #ffffff · rot -360..360
- **Rocks** @Center — tex `6730730442` · Facing · LE 0 · life 0.31..3.4 · EmitCount 0, Rate 0 (off) · speed 34..230 · spread 90,90 · drag 4 · acc 0,-34,0 · size 0:0, 0.022:1.875±0.438, 0.108:0.688±0.362, 0.327:0.25±0.062, 1:0 · transp 0 · color #3e352e · rot -360..360 · rotSpeed -210..210
- **Shockwave** @Center — tex `11820076505` · VelPerp · LE 1 Br 5 · life 0.11..0.45 · EmitCount 5 · speed 0.004 · spread 11,11 · size 0:3.757±3.757, 0.248:13.621±8.345, 0.614:22.545±8.3, 1:29.355±8.22 · transp 0:0.656±0.132, 0.149:0.936±0.064, 0.416:0.974±0.026, 1:1 · color #ffffff · rot -360..360 · rotSpeed -210..210
- **StripesUp** @Ground(Part 23,1,23) — tex `10176110062` · VelPar · LE 1 · life 0.31..0.55 · Rate 20 (off) · speed 3..340 · drag 5 · size 0:0, 0.115:1.75±1, 0.181:5.625±1.728, 0.388:1.375±1.352, 1:0 · transp 0 · color #ffffff · rot 90 · Disc/Volume/Outward
- **WaveUp** @Ground(Part 23,1,23) — tex `13235750188` · VelPar · LE 1 · life 0.31..0.55 · EmitCount 34 · speed 23..230 · drag 5 · size 0:2.812±1.625, 0.248:4.688±1.838, 1:6.562±2.5 · transp 0:0.714±0.132, 0.248:0.899±0.101, 0.709:0.968±0.032, 1:1 · color #ffffff · rot -90 · squash 0:0, 0.117:0.713±0.375, 1:0

### strengthdifferece/FinalEffects/WindTrail
![[rvs_photo_0248.jpg|360]]
1 trails

- Trail **Trail** — tex `none` · Stretch len 1 · life 0.31 · width 0.6 · widthScale 1 > 0 · minLen 0 · LE 0 · transp 0:0.645, 0.195:0.868, 0.565:0.974, 1:1 · color #ffffff · FaceCamera


## sukuna

### sukuna
![[rvs_photo_0249.jpg|360]]
22 emitters, 1 highlights · 22/22 one-shot (EmitCount) · ends about 1.25s

- **skibidil7** @Attachment — tex `17268306825` · Facing · LE -1.5 Br 10 · life 0.05..0.1 · EmitCount 3 · speed 0 · spread 35,-35 · drag 5 · size 0:0, 0.501:8.232±4.197, 1:0 · transp 0 · color #fe4747 · rot -360..360 · Z -0.15 · Disc/Volume/Outward partial 0.1
- **Shards** @Attachment — tex `17614951268` (4x4 OneShot) · VelPar · LE 0 Br 10 · life 0.2..0.4 · EmitCount 1 · speed 0.015 · drag 5 · size 0:0, 0.061:9.82, 1:10 · transp 0 · color #fefefe > #fe3434 · Z 0.5 · squash 0:3.725, 0.205:-1.166, 0.785:-1.186, 1:-2.99
- **Shard.1** @Attachment — tex `15308453552` (4x4 OneShot) · Facing · LE -5 Br 10 · life 0.05..1.15 · EmitCount 40 · speed -90..90 · spread 12,-12 · drag 5 · acc 0,1.5,0 · size 0:0, 0.275:0.777±0.821, 1:0 · transp 0 · color 0:#fefefe, 0.5:#fe5757, 1:#fe3434 · rot 360..720 · rotSpeed 200..400 · Z 0.455
- **b6** @Attachment — tex `16753579629` · Facing · LE 0 Br 6 · life 0.03..0.04 · EmitCount 10 · speed 0.055 · spread 30,30 · size 0:0, 0.501:12.942±20.672, 1:0 · transp 0 · color #fe4747 · rot 0..360 · Z -0.015 · squash 0:0, 0.499:-0.338±0.264, 1:-2.362±0.45
- **RedOutward** @Attachment — tex `17570908601` · Facing · LE -5 Br 12 · life 0.05 · EmitCount 1 · speed 0 · size 0:0, 0.217:6.55±0.301, 1:0 · transp 0 · color #fe4747 · rot -180..180 · Z -0.148
- **9f0** @Attachment — tex `17473158932` (4x4 OneShot startRandom) · Facing · LE 1 Br 10 · life 0.05..0.95 · EmitCount 35 · speed 5..40 · spread 360,-360 · drag 5 · acc 0,-5,0 · size 0:0, 0.381:2.927, 1:3.857 · transp 0:1, 0.301:0.932, 1:1 · color #ffffff · rot -360..360
- **dw** @Attachment — tex `17473158932` (4x4 OneShot startRandom) · Facing · LE 1 Br 10 · life 0.05..0.95 · EmitCount 55 · speed -95..95 · spread 15,-15 · drag 5 · acc 0,-5,0 · size 0:0, 0.381:2.927, 1:3.857 · transp 0:1, 0.301:0.932, 1:1 · color #ffffff · rot -360..360
- **Stars** @Attachment — tex `13829407968` · Facing · LE -10 Br 12 · life 0.25..0.6 · EmitCount 12 · speed -84..84 · spread 9,-9 · drag 5 · size 0:0, 0.255:0.485±0.29, 1:0 · transp 0 · color 0:#fefefe, 0.5:#fe3d3d, 1:#fe3434 · rot -360..360 · rotSpeed -100..10 · Z 0.02
- **Shard.1** @Attachment — tex `17614951268` (4x4 OneShot) · VelPar · LE 0 Br 10 · life 0.05..0.65 · EmitCount 20 · speed -90..90 · drag 5 · acc 0,2,0 · size 0:0, 0.287:0.415±0.821, 1:0 · transp 0 · color 0:#fefefe, 0.5:#fe5757, 1:#fe3434 · Z 0.455 · squash 0:-0.5, 0.803:-0.503, 1:0.011
- **Shard.1** @Attachment — tex `13829407968` · VelPar · LE -5 Br 10 · life 0.05..0.85 · EmitCount 20 · speed -90..90 · spread 4,-4 · drag 5 · acc 0,2.5,0 · size 0:0, 0.287:0.415±0.821, 1:0 · transp 0 · color 0:#fefefe, 0.5:#fe5757, 1:#fe3434 · rot -360..360 · Z 0.455
- **b7** @Attachment — tex `17847568292` (4x4 OneShot) · VelPerp · LE 0 Br 12 · life 0.08 · EmitCount 4 · speed 0.1..0.2 · spread 360,-360 · drag 4.85 · size 0:0±6, 0.1:4.721±6, 0.2:6.588±6, 0.3:7.985±6, 0.4:9.14±6, 0.5:10.142±6, 0.6:11.036±6, 0.7:11.851±6, 0.8:12.607±6, 0.9:13.318±6, 1:14±6, 1:14±6 · transp 0 · color #fefefe > #fe3434 · rot -360..360 · Z 0.05 · Box/Volume/Outward partial 0 · Locked
- **glints** @Attachment — tex `17268306825` · VelPar · LE -1 Br 12 · life 0.1..1.2 · EmitCount 55 · speed -80..80 · drag 5 · size 0:5.024±0.5, 0.083:1.215±0.25, 0.309:0.722±0.388, 0.705:0.52±0.194, 1:0 · transp 0 · color #fefefe > #fe3434 · rot 90 · Z 0.355 · squash 0.75 · Locked
- **wdwd** @Attachment — tex `17268306825` · VelPar · LE 0 Br 12 · life 0.25..0.45 · EmitCount 35 · speed -95..95 · drag 5 · size 0:0, 0.195:0.898±1.787, 0.402:0.007, 0.499:1.084±2.159, 0.6:0.004, 0.799:0.834±1.657, 1:0 · transp 0 · color #fefefe > #fe3434 · Z 0.425 · Locked
- **RedOutward** @Attachment — tex `17570908601` · VelPerp · LE 0 Br 12 · life 0.05..0.5 · EmitCount 2 · speed 0.01 · spread 360,-360 · size 0:0.433±0.857, 0.395:10.376±1.036, 1:11.014±1.5 · transp 0:1, 0.297:0.962, 1:1 · color #fefefe · rot -180..180 · Z -0.148
- **1fp** @Attachment — tex `8296960342` · VelPar · LE 0 Br 2 · life 0.15..0.95 · EmitCount 25, Rate 0 · speed -76..76 · spread 25,-25 · drag 5 · acc 0,-5,0 · size 0:0, 0.191:0.269±0.527, 1:0 · transp 0 · color #350001 > #160001 · rot 90 · Z 0.65 · squash 0:0, 0.289:0.5, 1:0
- **11.n** @Attachment — tex `17428903284` (4x4 OneShot) · VelPar · LE -0.5 Br 2 · life 0.15..1.25 · EmitCount 25 · speed -85..85 · spread 7,-7 · drag 5 · size 0:0.16±0.31, 0.305:1.22±0.223, 1:1.509±0.223 · transp 0:1, 0.289:0.168, 1:1 · color #350001 > #160001 · rot -90 · squash 0:0.5, 0.599:0.504, 1:0.831
- **11.n** @Attachment — tex `17847780390` (4x4 OneShot) · VelPar · LE -0.5 Br 2 · life 0.15..1.25 · EmitCount 25 · speed -85..85 · spread 7,-7 · drag 5 · size 0:0.16±0.31, 0.305:1.22±0.223, 1:1.509±0.223 · transp 0:1, 0.289:0.168, 1:1 · color #350001 > #160001 · rot 90 · squash 0:0.5, 0.599:0.504, 1:0.831
- **11.n** @Attachment — tex `11846119288` (4x4 OneShot) · VelPar · LE -0.5 Br 2 · life 0.15..1.25 · EmitCount 10 · speed -85..85 · spread 7,-7 · drag 5 · size 0:0.16±0.31, 0.305:1.22±0.223, 1:1.509±0.223 · transp 0:1, 0.289:0.168, 1:1 · color #350001 > #160001 · rot -90 · squash 0:0.788, 0.399:0.789, 1:1.877
- **3fp** @Attachment — tex `8030734851` · VelPar · LE 0 Br 2 · life 0.35..1.15 · EmitCount 25 · speed -85..85 · drag 5 · size 0:0, 0.265:1.493±0.658, 1:0 · transp 0 · color #350001 > #160001 · rot 90 · Z 0.25 · squash 0.1 > 0.811±0.328
- **11.n** @Attachment — tex `17428903284` (4x4 OneShot) · VelPar · LE -0.5 Br 2 · life 0.05..0.4 · EmitCount 25 · speed 5..20 · spread 360,-360 · drag 5 · size 0:0.16±0.31, 0.301:1.54±0.223, 1:1.867±0.223 · transp 0:1, 0.289:0.168, 1:1 · color #350001 > #160001 · rot -90 · squash 0:0.5, 0.599:0.504, 1:0.831
- **11.n** @Attachment — tex `17847780390` (4x4 OneShot) · VelPar · LE -0.5 Br 2 · life 0.05..0.4 · EmitCount 25 · speed 5..20 · spread 360,-360 · drag 5 · size 0:0.16±0.31, 0.301:1.54±0.223, 1:1.867±0.223 · transp 0:1, 0.289:0.168, 1:1 · color #350001 > #160001 · rot 90 · squash 0:0.5, 0.599:0.504, 1:0.831
- **11.n** @Attachment — tex `11846119288` (4x4 OneShot) · VelPar · LE -0.5 Br 2 · life 0.05..0.4 · EmitCount 10 · speed 5..20 · spread 360,-360 · drag 5 · size 0:0.16±0.31, 0.301:1.54±0.223, 1:1.867±0.223 · transp 0:1, 0.289:0.168, 1:1 · color #350001 > #160001 · rot -90 · squash 0:0.788, 0.399:0.789, 1:1.877
- Highlight — fill #ffffff 1, outline #ffffff 0, Occluded


## Sukuna

### Sukuna/HumanoidRootPart
![[rvs_photo_0250.jpg|360]]
45 emitters · 45/45 one-shot (EmitCount) · beats 0s×2, 1.2s×43 · ends about 3.7s

- **ParticleEmitter** @Attachment — tex `119149479674037` · VelPerp · LE -3 Br 35 · life 3 · EmitCount 5 · speed 0.01 · size 0:0, 0.1:6.913, 0.2:9.668, 0.3:10.864, 0.4:11.444, 0.5:11.739, 0.6:11.888, 0.7:11.96, 0.8:11.99, 0.9:11.999, 1:12 · transp 0 > 1 · color 0:#ffffff, 0.311:#ff3f3f, 1:#ff3131 · Locked
- **par** @Attachment — tex `119149479674037` · VelPerp · LE 1 Br 5 · life 3 · EmitCount 15 · speed 0.01..1.3 · drag 4 · size 0:0, 0.1:6.913, 0.2:9.668, 0.3:10.864, 0.4:11.444, 0.5:11.739, 0.6:11.888, 0.7:11.96, 0.8:11.99, 0.9:11.999, 1:12 · transp 0:1, 0.277:0.749, 0.37:0.88, 0.434:0.94, 1:1 · color 0:#ffffff, 0.311:#ff3f3f, 1:#ff3131 · Locked
- **w (5)** ×5 @Attachment (5) — tex `18958922849` (4x4 OneShot) · VelPerp · LE -12 Br 12 · life 1..2 · EmitCount 5, delay 1.2 · speed 0.01 · size 0:0, 0.1:1.498, 0.2:2.095, 0.3:2.354, 0.4:2.479, 0.5:2.543, 0.6:2.576, 0.7:2.591, 0.8:2.598, 0.9:2.6, 1:2.6 · transp 0:1, 0.23:0, 0.49:0, 0.668:0, 1:1 · color #ffffff > #ff0b0b · Z 0.2 · squash 0:1, 0.1:-0.971, 0.2:-1.595, 0.3:-1.814, 0.4:-1.911, 0.5:-1.959, 0.6:-1.983, 0.7:-1.994, 0.8:-1.998, 0.833:-3, 0.933:-3, 1:-3 · Box/Volume/InAndOut · Locked
- **ParticleEmitter_708 (6)** ×6 @6 parents — tex `15640022727` (4x4 Loop 50..150fps) · VelPerp · LE -3 Br 45 · life 0.05..0.5 · EmitCount 12, delay 1.2 · speed 0.01 · spread 35,35 · drag 3 · size 0:0±1, 0.1:1.775±1, 0.2:2.432±1, 0.3:2.742±1, 0.4:2.911±1, 0.5:3.028±1, 0.6:3.141±1, 0.7:3.278±1, 0.8:3.458±1, 0.9:3.696±1, 1:4±1 · transp 0:1, 0.043:0, 0.595:0, 0.966:0, 1:1 · color 0:#ffffff, 0.218:#ff7676, 1:#ff0b0b · rot -360..360 · rotSpeed -600 · Z 0.5 · Box/Volume/InAndOut · Locked · emitFace Front
- **h (6)** ×6 @6 parents — tex `79044974072680` · VelPar · LE 0.1 LI 1 · life 0.5..2 · EmitCount 15, delay 1.2 · speed 3..35 · spread 15,15 · drag 5 · acc 0,-1,0 · size 0:0±1, 0.1:1.728±1, 0.2:2.417±1, 0.3:2.716±1, 0.4:2.861±1, 0.5:2.935±1, 0.6:2.972±1, 0.7:2.99±1, 0.8:2.997±1, 0.9:3±1, 1:3±1 · transp 0:1, 0.257:0.792, 0.304:0.634, 0.491:0, 0.578:0.191, 0.599:0.399, 0.645:1, 1:1 · color #626262 · rot -360..360 · rotSpeed -15..15 · Z 0.1 · Locked
- **ParticleEmitter_699 (6)** ×6 @6 parents — tex `16047509150` · VelPar · LE -1 Br 65 · life 0.075..0.5 · EmitCount 12, delay 1.2, duration 2 · speed 5..25 · spread 5,5 · drag 5 · size 0:1.062, 0.087:0, 0.202:1, 0.303:0, 0.401:0.688±0.188, 0.499:0, 0.601:0.312±0.312, 0.701:0.125±0.125, 0.8:0.625, 0.893:0, 1:0 · transp 0 · color 0:#ffffff, 0.476:#fff1f1, 1:#ff0b0b · rot -360..360 · Z 0.1 · squash 0:1.275, 0.101:-0.787, 0.202:0, 1:0 · Locked
- **hh (6)** ×6 @6 parents — tex `13233046382` (4x4 OneShot) · VelPar · LE 1 · life 0.5..1 · EmitCount 15, delay 1.2 · speed 0.1..35 · drag 5 · size 0:0±1, 0.1:1.728±1, 0.2:2.417±1, 0.3:2.716±1, 0.4:2.861±1, 0.5:2.935±1, 0.6:2.972±1, 0.7:2.99±1, 0.8:2.997±1, 0.9:3±1, 1:3±1 · transp 0:1, 0.257:0.792, 0.304:0.634, 0.498:0.224, 0.659:0.77, 0.665:0.694, 1:1 · color #ff0b0b · rot 90 · Z 0.1 · squash 1.425 > 2.925 · Locked
- **ParticleEmitter_14341** @Middle(Part 10.655,0.079,0.001) — tex `18958922849` (4x4 OneShot) · VelPar · LE -4 Br 12 · life 0.075..0.6 · EmitCount 15, delay 1.2 · speed 35 · drag 7 · size 0:1.625, 0.062:0, 0.101:0.875±0.216, 0.2:0.865±0.865, 0.3:0.938±0.938, 0.4:0.971±0.971, 0.5:0.986±0.986, 0.7:0.998±0.998, 0.792:1.125±0.998, 0.83:1.25±1.25, 0.9:1.25±1.25, 1:1±1 · transp 0:1, 0.23:0, 0.49:0, 0.668:0, 1:1 · color #ffffff > #ff0b0b · Z 0.1 · squash 0:1, 0.1:-0.971, 0.2:-1.595, 0.3:-1.814, 0.4:-1.911, 0.5:-1.959, 0.6:-1.983, 0.7:-1.994, 0.735:-3, 0.818:-3, 0.909:-3, 1:-3 · Locked
- **ParticleEmitter_1434** @Middle(Part 10.655,0.079,0.001) — tex `18958922849` (4x4 OneShot) · VelPar · LE -35 Br 35 · life 0.05..0.075 · EmitCount 35, delay 1.2 · speed 15 · drag 7 · size 0:0±1, 0.1:1.728±1, 0.2:2.417±1, 0.3:2.716±1, 0.4:2.861±1, 0.5:2.935±1, 0.6:2.972±1, 0.7:2.99±1, 0.8:2.997±1, 0.9:3±1, 1:3±1 · transp 0:1, 0.23:0, 0.49:0, 0.668:0, 1:1 · color #ffffff > #ff0b0b · Z 0.1 · squash 0:1, 0.1:-0.971, 0.2:-1.595, 0.3:-1.814, 0.4:-1.911, 0.5:-1.959, 0.6:-1.983, 0.7:-1.994, 0.735:-3, 0.735:3, 0.858:3, 1:3 · Locked
- **ParticleEmitter_1434 (5)** ×5 @5 parents — tex `18958922849` (4x4 OneShot) · VelPar · LE -35 Br 35 · life 0.05..0.075 · EmitCount 35, delay 1.2 · speed 5 · drag 7 · size 0:0±1, 0.1:1.728±1, 0.2:2.417±1, 0.3:2.716±1, 0.4:2.861±1, 0.5:2.935±1, 0.6:2.972±1, 0.7:2.99±1, 0.8:2.997±1, 0.9:3±1, 1:3±1 · transp 0:1, 0.23:0, 0.49:0, 0.668:0, 1:1 · color #ffffff > #ff0b0b · Z 0.1 · squash 0:1, 0.1:-0.971, 0.2:-1.595, 0.3:-1.814, 0.4:-1.911, 0.5:-1.959, 0.6:-1.983, 0.7:-1.994, 0.735:-3, 0.735:3, 0.858:3, 1:3 · Locked
- **ParticleEmitter_14341 (3)** ×3 @3 parents — tex `18958922849` (4x4 OneShot) · VelPar · LE -4 Br 12 · life 0.075..0.6 · EmitCount 15, delay 1.2 · speed 25 · drag 7 · size 0:1.625, 0.062:0, 0.101:0.875±0.216, 0.2:0.865±0.865, 0.3:0.938±0.938, 0.4:0.971±0.971, 0.5:0.986±0.986, 0.7:0.998±0.998, 0.792:1.125±0.998, 0.83:1.25±1.25, 0.9:1.25±1.25, 1:1±1 · transp 0:1, 0.23:0, 0.49:0, 0.668:0, 1:1 · color #ffffff > #ff0b0b · Z 0.1 · squash 0:1, 0.1:-0.971, 0.2:-1.595, 0.3:-1.814, 0.4:-1.911, 0.5:-1.959, 0.6:-1.983, 0.7:-1.994, 0.735:-3, 0.818:-3, 0.909:-3, 1:-3 · Locked
- **ParticleEmitter_14341 (2)** ×2 @Left2(Part 12.05,0.079,0.001),  @Right2(Part 11.977,0.079,0.001) — tex `18958922849` (4x4 OneShot) · VelPar · LE -4 Br 12 · life 0.075..0.6 · EmitCount 15, delay 1.2 · speed 15 · drag 7 · size 0:1.625, 0.062:0, 0.101:0.875±0.216, 0.2:0.865±0.865, 0.3:0.938±0.938, 0.4:0.971±0.971, 0.5:0.986±0.986, 0.7:0.998±0.998, 0.792:1.125±0.998, 0.83:1.25±1.25, 0.9:1.25±1.25, 1:1±1 · transp 0:1, 0.23:0, 0.49:0, 0.668:0, 1:1 · color #ffffff > #ff0b0b · Z 0.1 · squash 0:1, 0.1:-0.971, 0.2:-1.595, 0.3:-1.814, 0.4:-1.911, 0.5:-1.959, 0.6:-1.983, 0.7:-1.994, 0.735:-3, 0.818:-3, 0.909:-3, 1:-3 · Locked
- **w** @Attachment — tex `18958922849` (4x4 OneShot) · VelPerp · LE -12 Br 12 · life 1..2 · EmitCount 5, delay 1.2 · speed 0.01 · size 0:0, 0.1:2.304, 0.2:3.223, 0.3:3.621, 0.4:3.815, 0.5:3.913, 0.6:3.963, 0.7:3.987, 0.8:3.997, 0.9:4, 1:4 · transp 0:1, 0.23:0, 0.49:0, 0.668:0, 1:1 · color #ffffff > #ff0b0b · Z 0.2 · squash 0:1, 0.1:-0.971, 0.2:-1.595, 0.3:-1.814, 0.4:-1.911, 0.5:-1.959, 0.6:-1.983, 0.7:-1.994, 0.8:-1.998, 0.833:-3, 0.933:-3, 1:-3 · Box/Volume/InAndOut · Locked
- **h** @Big(Part 19.992,5.265,10.681) — tex `79044974072680` · VelPar · LE 0.1 LI 1 · life 0.5..2 · EmitCount 15, delay 1.2 · speed 0.01 · spread 15,15 · drag 5 · acc 0,-1,0 · size 0:0±1, 0.1:4.032±1, 0.2:5.639±1, 0.3:6.337±1, 0.4:6.676±1, 0.5:6.848±1, 0.6:6.935±1, 0.7:6.976±1, 0.8:6.994±1, 0.9:6.999±1, 1:7±1 · transp 0:1, 0.202:0.486, 0.231:0.322, 0.245:0.197, 0.268:0, 0.325:0, 0.491:0, 0.578:0.191, 0.599:0.399, 0.645:1, 1:1 · color #626262 · rot -360..360 · rotSpeed -15..15 · Z 0.1 · Locked

### Sukuna/Right Arm
![[rvs_photo_0251.jpg|360]]
1 emitters · 1/1 one-shot (EmitCount) · ends about 0.3s

- **Ch** @Attachment — tex `16009847884` · Facing · LE 1 Br 10 · life 0.3 · EmitCount 1 · speed 0 · spread 5,5 · size 0:12, 0.1:6.674, 0.2:4.705, 0.3:3.773, 0.4:3.266, 0.5:2.915, 0.6:2.578, 0.7:2.167, 0.8:1.626, 0.9:0.913, 1:0 · transp 0:0, 0.815:0, 1:1 · color #ffffff > #ff0b0b · Z 6 · squash 0 > -3 · Locked


## Sword Aura - Purple

### Sword Aura - Purple
![[rvs_photo_0252.jpg|360]]
16 emitters, 16 beams, 1 meshes, 1 highlights · 0/16 one-shot (EmitCount) · ends about 4s

- **Fire** @Sword Aura - Purple(Part 2,2,2) — tex `90696890222274` (4x4 OneShot) · Facing · LE 1 Br 0.01 · life 1..3 · Rate 20 · speed 0 · size 0 > 4.012±4 · transp 0 > 1 · color #7b3eff · rot -360..360
- **Rings (2)** ×2 @Sword Aura - Purple(Part 2,2,2),  @MainGlow — tex `124837014390239` · VelPerp · LE 1 Br 0.025 · life 4 · Rate 10 · speed 0.001 · spread 360,360 · size 0 > 2±2 · transp 0 > 1 · color #7b3eff · rot -360..360 · Z 1
- **glow** @Glow — tex `137584878259178` · Facing · LE 1 Br 3 · life 0.75 · Rate 5 · speed 0 · size 0:0.4, 0.5:0.45, 1:0.4 · transp 0:1, 0.5:0, 1:1 · color #6d49ff · rotSpeed -1..1 · Z 0.75 · Locked
- **flare** @Glow — tex `97923591368525` · Facing · LE 1 Br 0.5 · life 0.75 · Rate 5 · speed 0 · size 0.8 > 0.9 · transp 0:1, 0.5:0, 1:1 · color #6d49ff · rotSpeed -1..1 · Z 0.75 · Locked
- **glow** @MainGlow — tex `137584878259178` · Facing · LE 1 Br 3 · life 0.75 · Rate 5 · speed 0 · size 0:0.75, 0.5:0.8, 1:0.75 · transp 0:1, 0.5:0, 1:1 · color #6d49ff · rotSpeed -1..1 · Z 1 · Locked
- **flare** @MainGlow — tex `93978664690636` · Facing · LE 1 Br 0.5 · life 0.75 · Rate 5 · speed 0 · size 3 · transp 0:1, 0.5:0, 1:1 · color #6d49ff · rotSpeed -1..1 · Z 1 · Locked
- **glow** @Glow — tex `137584878259178` · Facing · LE 1 Br 3 · life 0.75 · Rate 5 · speed 0 · size 0:0.3, 0.5:0.35, 1:0.3 · transp 0:1, 0.5:0, 1:1 · color #6d49ff · rotSpeed -1..1 · Z 0.75 · Locked
- **flare** @Glow — tex `97923591368525` · Facing · LE 1 Br 0.5 · life 0.75 · Rate 5 · speed 0 · size 0.5 · transp 0:1, 0.5:0, 1:1 · color #6d49ff · rotSpeed -1..1 · Z 0.75 · Locked
- **flare** @BladeStar — tex `132670911900130` · Facing · LE 1 Br 10 · life 0.25 · Rate 10 · speed 0 · size 1 · transp 0:1, 0.5:0, 1:1 · color #6d49ff · rot 15 · rotSpeed -1..1 · Z 1 · Locked
- **fg** @Smoke(ori 0,0,-136.653) — tex `130370813266693` (4x4 OneShot) · Facing · LE 1 Br 0.02 · life 3..4 · Rate 20 · speed 1..3 · size 0:0.233, 0.032:0.465, 0.082:0.698, 0.157:0.465, 0.733:1.512±0.233, 0.884:1.337±0.291, 1:0 · transp 0 · color #8952ff · rot -360..360 · Locked
- **bg** @Smoke(ori 0,0,-136.653) — tex `130370813266693` (4x4 OneShot) · Facing · LE 0.25 Br 0.25 · life 2 · Rate 10 · speed 4 · size 0:0.233, 0.032:0.465, 0.082:0.698, 0.157:0.465, 0.733:1.512±0.233, 0.884:1.337±0.291, 1:0 · transp 0:0, 0.698:0.184, 0.757:0.232, 0.82:0.327, 0.872:0.458, 1:1 · color #8952ff · rot -360..360 · Z -0.1 · Locked
- **specs** @Smoke(ori 0,0,-136.653) — tex `16543943176` · Facing · LE 1 Br 25 · life 2.5..4 · Rate 5 · speed 1..3 · size 0:0, 0.045:0.349±0.164, 0.095:0.523±0.291, 0.896:0.233±0.033, 0.924:0.233±0.027, 0.946:0.174±0.019, 1:0 · transp 0 · color #6b3eff · rot -360..360 · Z 1
- **specsBG** @Smoke(ori 0,0,-136.653) — tex `16543943176` · Facing · LE 1 · life 2 · Rate 10 · speed 5 · size 0:0, 0.045:0.349±0.164, 0.095:0.523±0.291, 0.896:0.233±0.033, 0.924:0.233±0.027, 0.946:0.174±0.019, 1:0 · transp 0 · color #6b3eff · rot -360..360 · Z 1
- **fg** @HandleSmoke(ori 0,0,-141.524) — tex `130370813266693` (4x4 OneShot) · Facing · LE 1 Br 0.1 · life 1 · Rate 100 · speed 1.5 · size 0.1 · transp 0:1, 0.5:0, 1:1 · color #8952ff · rot -360..360 · Z 1 · Locked
- **bg** @HandleSmoke(ori 0,0,-141.524) — tex `130370813266693` (4x4 OneShot) · Facing · LE 0.75 Br 0 · life 2 · Rate 100 · speed 0.75 · size 0.1 · transp 0:1, 0.5:0, 1:1 · color #8952ff · rot -360..360 · Z 0.9 · Locked
- Beam **Beam** — tex `111280588078944` · Stretch len 1 speed 2 · width 0.1 > 0.1 · length 1.831 · curve 0.75,-0.25 · seg 100 · LE 1 Br 100 · transp 0:1, 0.128:0.452, 0.167:0.327, 0.228:0.232, 1:0 · color #5f2aff · FaceCamera
- Beam **BeamBG** — tex `89669426298430` · Stretch len 5 speed 1 · width 0.4 > 0.4 · length 1.831 · curve 0.75,-0.25 · seg 100 · LE 0 Br 3 · transp 0:1, 0.128:0.452, 0.167:0.327, 0.228:0.232, 1:0 · color #5f2aff · FaceCamera · Z -0.1
- Beam **BeamBG** — tex `89669426298430` · Stretch len 1 speed 1 · width 0.75 > 0.75 · length 1.831 · curve 0.75,-0.25 · seg 100 · LE 0 Br 0 · transp 0:1, 0.128:0.452, 0.167:0.327, 0.228:0.232, 1:0 · color #000000 · FaceCamera · Z -0.2
- Beam **Beam** — tex `111280588078944` · Stretch len 1 speed 2 · width 0.1 > 0.1 · length 2.016 · curve -0.75,0.75 · seg 100 · LE 1 Br 100 · transp 0:0, 0.671:0.357, 0.71:0.399, 0.751:0.458, 1:1 · color #5f2aff · FaceCamera
- Beam **BeamBG** — tex `89669426298430` · Stretch len 5 speed 1 · width 0.4 > 0.4 · length 2.016 · curve -0.75,0.75 · seg 100 · LE 0 Br 3 · transp 0:0, 0.671:0.357, 0.71:0.399, 0.751:0.458, 1:1 · color #5f2aff · FaceCamera · Z -0.1
- Beam **BeamBG** — tex `89669426298430` · Stretch len 1 speed 1 · width 0.75 > 0.75 · length 2.016 · curve -0.75,0.75 · seg 100 · LE 0 Br 0 · transp 0:0, 0.671:0.357, 0.71:0.399, 0.751:0.458, 1:1 · color #000000 · FaceCamera · Z -0.2
- Beam **Beam** — tex `111280588078944` · Stretch len 1 speed 2 · width 0.1 > 0.1 · length 1.79 · curve 0.75,-0.25 · seg 100 · LE 1 Br 100 · transp 0:1, 0.128:0.452, 0.167:0.327, 0.228:0.232, 1:0 · color #5f2aff · FaceCamera
- Beam **BeamBG** — tex `89669426298430` · Stretch len 5 speed 1 · width 0.4 > 0.4 · length 1.79 · curve 0.75,-0.25 · seg 100 · LE 0 Br 3 · transp 0:1, 0.128:0.452, 0.167:0.327, 0.228:0.232, 1:0 · color #5f2aff · FaceCamera · Z -0.1
- Beam **BeamBG** — tex `89669426298430` · Stretch len 1 speed 1 · width 0.75 > 0.75 · length 1.79 · curve 0.75,-0.25 · seg 100 · LE 0 Br 0 · transp 0:1, 0.128:0.452, 0.167:0.327, 0.228:0.232, 1:0 · color #000000 · FaceCamera · Z -0.2
- Beam **Beam** — tex `111280588078944` · Stretch len 1 speed 2 · width 0.1 > 0.1 · length 1.842 · curve -0.75,0.75 · seg 100 · LE 1 Br 100 · transp 0:0, 0.671:0.357, 0.71:0.399, 0.751:0.458, 1:1 · color #5f2aff · FaceCamera
- Beam **BeamBG** — tex `89669426298430` · Stretch len 5 speed 1 · width 0.4 > 0.4 · length 1.842 · curve -0.75,0.75 · seg 100 · LE 0 Br 3 · transp 0:0, 0.671:0.357, 0.71:0.399, 0.751:0.458, 1:1 · color #5f2aff · FaceCamera · Z -0.1
- Beam **BeamBG** — tex `89669426298430` · Stretch len 1 speed 1 · width 0.75 > 0.75 · length 1.842 · curve -0.75,0.75 · seg 100 · LE 0 Br 0 · transp 0:0, 0.671:0.357, 0.71:0.399, 0.751:0.458, 1:1 · color #000000 · FaceCamera · Z -0.2
- Beam **Beam** — tex `111280588078944` · Stretch len 1 speed 2 · width 0.1 > 0.1 · length 1.639 · curve 0.5,-0.25 · seg 100 · LE 1 Br 100 · transp 0:1, 0.128:0.452, 0.167:0.327, 0.228:0.232, 1:0 · color #5f2aff · FaceCamera
- Beam **BeamBG** — tex `89669426298430` · Stretch len 5 speed 1 · width 0.4 > 0.4 · length 1.639 · curve 0.5,-0.25 · seg 100 · LE 0 Br 3 · transp 0:1, 0.128:0.452, 0.167:0.327, 0.228:0.232, 1:0 · color #5f2aff · FaceCamera · Z -0.1
- Beam **BeamBG** — tex `89669426298430` · Stretch len 1 speed 1 · width 0.75 > 0.75 · length 1.639 · curve 0.5,-0.25 · seg 100 · LE 0 Br 0 · transp 0:1, 0.128:0.452, 0.167:0.327, 0.228:0.232, 1:0 · color #000000 · FaceCamera · Z -0.2
- Beam **Beam** — tex `111280588078944` · Stretch len 1 speed 2 · width 0.1 > 0.1 · length 1.916 · curve -0.75,0.75 · seg 10 · LE 1 Br 100 · transp 0:0, 0.671:0.357, 0.71:0.399, 0.751:0.458, 1:1 · color #5f2aff · FaceCamera
- Mesh **Sword Aura - Purple** — SpecialMesh FileMesh mesh `14897479339` tex `14897479500` scale 1,1,1 part #a3a2a5 Plastic transp 0
- Highlight — fill #8800ff 1, outline #a238ff 0, Occluded


## SwordHit

### SwordHit
![[rvs_photo_0253.jpg|360]]
67 emitters · 67/67 one-shot (EmitCount) · beats 0s×7, 0.055s×25, 0.1s×35 · ends about 2.1s

- **F** @Attachment2(ori 0,0,27.567) — tex `11871320339` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.3..0.6 · EmitCount 5, delay 0.1 · speed 1..155 · drag 6 · size 5.6 · transp 0 · color #260300 · rot 100 · Z 1.35 · squash 0 > 0.6±0.45 · Box/Volume/InAndOut
- **F** @Attachment2(ori 0,0,27.567) — tex `11871320339` (4x4 OneShot) · VelPar · LE 0 Br 5 · life 0.3..0.6 · EmitCount 5, delay 0.1 · speed 1..155 · drag 6 · size 5.6 · transp 0 · color #260300 · Z 1.35 · squash 0 > -0.6±0.45 · Box/Volume/InAndOut
- **F** @Attachment2(ori 0,0,27.567) — tex `14068629763` (4x4 OneShot) · VelPar · LE 0 Br 2 · life 0.3..0.6 · EmitCount 5, delay 0.1 · speed 1..155 · drag 6 · size 5.6 · transp 0 · color #260300 · Z 1.35 · squash -0.5 · Box/Volume/InAndOut
- **FLAME SHARDS** @Attachment2(ori 0,0,27.567) — tex `15413764911` (4x4 OneShot) · VelPar · LE 0.45 Br 7 · life 1..2 · EmitCount 2, delay 0.1 · speed 1..155 · spread 15,15 · drag 7 · size 3.5 · transp 0:0, 0.583:0, 1:1 · color #3957ff · rot -90 · Z 0.2 · squash 0:0.3, 0.446:1.387, 1:0 · Box/Volume/InAndOut
- **FLAME SHARDS** @Attachment2(ori 0,0,27.567) — tex `15413764911` (4x4 OneShot) · VelPar · LE 0.45 Br 7 · life 1..2 · EmitCount 4, delay 0.1 · speed 1..155 · spread 15,15 · drag 7 · size 3.5 · transp 0:0, 0.583:0, 1:1 · color #ff5f29 · rot -90 · Z 0.1 · squash 0:0.3, 0.446:1.387, 1:0 · Box/Volume/InAndOut
- **Fire 2** @Attachment2(ori 0,0,27.567) — tex `11846119288` (4x4 OneShot) · Facing · LE 0 Br 15 · life 0.2..0.5 · EmitCount 9, delay 0.1 · speed 1..75 · spread 45,45 · drag 2 · size 1 · transp 0 · color #6c220b · rot -180..180 · Z 2 · Box/Volume/InAndOut partial 3.2 · Locked
- **Fire 2** @Attachment2(ori 0,0,27.567) — tex `11846119288` (4x4 OneShot) · Facing · LE -3 Br 15 · life 0.2..0.5 · EmitCount 9, delay 0.1 · speed 1..75 · spread 45,45 · drag 2 · size 1 · transp 0 · color #3957ff · rot -180..180 · Z 2 · Box/Volume/InAndOut partial 3.2 · Locked
- **Fire 2** @Attachment2(ori 0,0,27.567) — tex `11846119288` (4x4 OneShot) · Facing · LE 0 Br 15 · life 0.2..0.5 · EmitCount 9, delay 0.1 · speed 1..75 · spread 45,45 · drag 2 · size 1 · transp 0 · color #ff5f29 · rot -180..180 · Z 2 · Box/Volume/InAndOut partial 3.2 · Locked
- **Fire 2** @Attachment2(ori 0,0,27.567) — tex `11846119288` (4x4 OneShot) · Facing · LE -3 Br 15 · life 0.2..0.5 · EmitCount 9, delay 0.1 · speed 1..75 · spread 45,45 · drag 2 · size 1 · transp 0 · color #ff5f29 · rot -180..180 · Z 2 · Box/Volume/InAndOut partial 3.2 · Locked
- **Fire 2** @Attachment2(ori 0,0,27.567) — tex `130504698717208` (4x4 OneShot) · Facing · LE 0 Br 2 · life 0.2..0.5 · EmitCount 9, delay 0.1 · speed 1..75 · spread 45,45 · drag 2 · size 0:0, 0.199:3.312±0.768, 0.468:3.688±2.625, 1:4.625 · transp 0 · color #2d120d · rot -180..180 · Box/Volume/InAndOut partial 3.2 · Locked
- **MAINSLASHHH** @Attachment2(ori 0,0,27.567) — tex `18227621394` · VelPar · LE 1 Br 3 · life 0.183..0.305 · EmitCount 5, delay 0.1 · speed -15..15 · drag 2 · size 13.217 > 0 · transp 0 · color #ff8c39 · rot 90 · Z -1 · squash 2
- **Particle_5** @Attachment2(ori 0,0,27.567) — tex `10556525755` · Facing · LE 1 Br 15 · life 0.2..1.2 · EmitCount 20, delay 0.1 · speed 1..155 · spread 55,55 · drag 5 · size 0:0, 0.082:1±1, 0.691:0.5±0.294, 1:0 · transp 0 · color #234bff · rot -360..360 · rotSpeed -50..50 · Z 2 · Disc/Volume/InAndOut partial 0
- **Particle_5** @Attachment2(ori 0,0,27.567) — tex `11133563100` · Facing · LE 0.5 Br 5 · life 0.2..1.2 · EmitCount 20, delay 0.1 · speed 1..155 · spread 55,55 · drag 5 · size 0:0, 0.082:1±1, 0.691:0.5±0.294, 1:0 · transp 0 · color #ff5a23 · rot -360..360 · rotSpeed -50..50 · Z 2 · Disc/Volume/InAndOut partial 0
- **Particle_5** @Attachment2(ori 0,0,27.567) — tex `10556525755` · Facing · LE 1 Br 15 · life 0.2..1.2 · EmitCount 20, delay 0.1 · speed 1..155 · spread 55,55 · drag 5 · size 0:0, 0.082:1±1, 0.691:0.5±0.294, 1:0 · transp 0 · color #ff5a23 · rot -360..360 · rotSpeed -50..50 · Z 2 · Disc/Volume/InAndOut partial 0
- **Particle_5** @Attachment2(ori 0,0,27.567) — tex `11133563100` · Facing · LE 0.5 Br 5 · life 0.2..1.2 · EmitCount 20, delay 0.1 · speed 1..155 · spread 55,55 · drag 5 · size 0:0, 0.082:1±1, 0.691:0.5±0.294, 1:0 · transp 0 · color #234bff · rot -360..360 · rotSpeed -50..50 · Z 2 · Disc/Volume/InAndOut partial 0
- **Particle_52** @Attachment2(ori 0,0,27.567) — tex `11133563100` · Facing · LE 0.5 Br 5 · life 0.2..1.2 · EmitCount 20, delay 0.1 · speed 1..155 · spread 55,55 · drag 5 · size 0:0, 0.082:1±1, 0.691:0.5±0.294, 1:0 · transp 0 · color #ffa455 · rot -360..360 · rotSpeed -50..50 · Z 2 · Disc/Volume/InAndOut partial 0
- **Particle_52** @Attachment2(ori 0,0,27.567) — tex `10556525755` · Facing · LE 1 Br 15 · life 0.2..1.2 · EmitCount 20, delay 0.1 · speed 1..155 · spread 55,55 · drag 5 · size 0:0, 0.082:1±1, 0.691:0.5±0.294, 1:0 · transp 0 · color #ffa455 · rot -360..360 · rotSpeed -50..50 · Z 2 · Disc/Volume/InAndOut partial 0
- **Smoke** @Attachment2(ori 0,0,27.567) — tex `16172858603` (4x4 OneShot) · Facing · LE 0 Br 2 · life 1..2 · EmitCount 15, delay 0.1 · speed 1..135 · spread 20,20 · drag 7 · size 0:0±1.693, 0.1:3.023±1.693, 0.2:4.24±1.693, 0.3:5.042±1.693, 0.4:5.613±1.693, 0.5:6.028±1.693, 0.6:6.327±1.693, 0.7:6.537±1.693, 0.8:6.674±1.693, 0.9:6.75±1.693, 1:6.773±1.693, 1:6.773±1.693 · transp 0:0.95±0.019, 0.326:0.775±0.011, 1:1 · color #000000 · rot -360..360 · rotSpeed -20..20 · Z -1 · Box/Volume/InAndOut · Locked
- **Smoke 2** @Attachment2(ori 0,0,27.567) — tex `16172858603` (4x4 OneShot) · Facing · LE 0 Br 2 · life 1..2 · EmitCount 15, delay 0.1 · speed 1..135 · spread 20,20 · drag 7 · size 0:0±1.693, 0.1:3.023±1.693, 0.2:4.24±1.693, 0.3:5.042±1.693, 0.4:5.613±1.693, 0.5:6.028±1.693, 0.6:6.327±1.693, 0.7:6.537±1.693, 0.8:6.674±1.693, 0.9:6.75±1.693, 1:6.773±1.693, 1:6.773±1.693 · transp 0:0.95±0.019, 0.326:0.775±0.011, 1:1 · color #000000 · rot -360..360 · rotSpeed -20..20 · Z -2 · Box/Volume/InAndOut · Locked
- **SmokyThing** @Attachment2(ori 0,0,27.567) — tex `11783806829` (8x8 OneShot) · Facing · LE -0.5 Br 6 · life 0.6..0.85 · EmitCount 15, delay 0.1 · speed 1..155 · spread 20,20 · drag 10 · size 6.375±1.905 > 4.123±0.132 · transp 0:1, 0.078:0, 0.834:0, 1:1 · color #5a1e1e · rot -360..360 · Box/Volume/InAndOut
- **SparkFlip** @Attachment2(ori 0,0,27.567) — tex `18227138407` (4x4 OneShot) · VelPar · LE 1 Br 15 · life 0.2..0.6 · EmitCount 4, delay 0.1 · speed 11..89.547 · spread 25,25 · drag 4 · size 0.225±6.626 > 0.225±6.633 · transp 0 · color #4961ff · rot -90 · Z -2 · squash 0.7 · Box/Volume/InAndOut
- **SparkFlip** @Attachment2(ori 0,0,27.567) — tex `18227138407` (4x4 OneShot) · VelPar · LE 1 Br 15 · life 0.2..0.6 · EmitCount 4, delay 0.1 · speed 11..89.547 · spread 25,25 · drag 4 · size 0.225±6.626 > 0.225±6.633 · transp 0 · color #ff5230 · rot -90 · Z -1.9 · squash 0.7 · Box/Volume/InAndOut
- **Sparkflipx2** @Attachment2(ori 0,0,27.567) — tex `13997926164` (4x4 OneShot) · VelPar · LE -2 Br 12 · life 0.401..1.2 · EmitCount 2, delay 0.1 · speed 1..155 · spread 25,25 · drag 6.765 · size 3.774±2.108 > 3.777±2.11 · transp 0 · color #ff7d49 · rot 90 · Z 1.65 · squash 0.4 · Box/Volume/InAndOut
- **Sparkflipx2** @Attachment2(ori 0,0,27.567) — tex `18226771810` (4x4 OneShot) · VelPar · LE -2 Br 15 · life 0.2 · EmitCount 2, delay 0.1 · speed 1..55 · spread 25,25 · size 10 > 3.777±2.11 · transp 0 · color #ff7d49 · rot 90 · Z 1.65 · squash 0.4 · Box/Volume/InAndOut
- **Sparkflipx2** @Attachment2(ori 0,0,27.567) — tex `13997926164` (4x4 OneShot) · VelPar · LE -2 Br 12 · life 0.401..1.2 · EmitCount 2, delay 0.1 · speed 1..155 · spread 25,25 · drag 6.765 · size 3.774±2.108 > 3.777±2.11 · transp 0 · color #4961ff · rot 90 · Z 1.65 · squash 0.4 · Box/Volume/InAndOut
- **Stars** @Attachment2(ori 0,0,27.567) — tex `13711999895` · VelPar · LE 0 Br 25 · life 0.2..0.3 · EmitCount 5, delay 0.1 · speed 1..120 · drag 1 · size 0:0, 0.127:10, 0.27:0.062, 0.326:10, 0.397:0.812, 0.479:10, 0.678:5, 0.844:2.5, 0.917:1.438, 1:0.188 · transp 0 · color #234bff · Z 2.1 · Disc/Volume/InAndOut
- **Stars** @Attachment2(ori 0,0,27.567) — tex `14834478801` · VelPar · LE 0 Br 555 · life 0.2..0.3 · EmitCount 10, delay 0.1 · speed 1..120 · drag 1 · size 0:0, 0.127:10, 0.27:0.062, 0.326:10, 0.397:0.812, 0.479:10, 0.678:5, 0.844:2.5, 0.917:1.438, 1:0.188 · transp 0 · color #ff8d67 · Z 1.8 · Disc/Volume/InAndOut
- **Stars** @Attachment2(ori 0,0,27.567) — tex `13711999895` · VelPar · LE 0 Br 25 · life 0.2..0.3 · EmitCount 5, delay 0.1 · speed 1..120 · drag 1 · size 0:0, 0.127:10, 0.27:0.062, 0.326:10, 0.397:0.812, 0.479:10, 0.678:5, 0.844:2.5, 0.917:1.438, 1:0.188 · transp 0 · color #ff300c · Z 1.8 · Disc/Volume/InAndOut
- **Stars** @Attachment2(ori 0,0,27.567) — tex `14834478801` · VelPar · LE 0 Br 555 · life 0.2..0.3 · EmitCount 10, delay 0.1 · speed 1..120 · drag 1 · size 0:0, 0.127:10, 0.27:0.062, 0.326:10, 0.397:0.812, 0.479:10, 0.678:5, 0.844:2.5, 0.917:1.438, 1:0.188 · transp 0 · color #234bff · Z 2.1 · Disc/Volume/InAndOut
- **W** @Attachment2(ori 0,0,27.567) — tex `12893271073` (4x4 OneShot startRandom) · VelPar · LE 0 Br 10 · life 0.2..1 · EmitCount 10, delay 0.1 · speed 1..105 · spread 10,10 · drag 2 · size 0:0, 0.326:10, 0.577:10, 1:10 · transp 0 · color #3957ff · rot -90 · Z 4 · squash 0:0, 0.154:1.462±0.375, 0.603:1.125±0.469, 1:1.2±0.3 · Box/Volume/InAndOut partial 0 · Locked
- **glow** @Attachment2(ori 0,0,27.567) — tex `12160798454` · VelPar · LE 1 Br 5 · life 0.2 · EmitCount 6, delay 0.1 · speed 0.001 · size 15 · transp 0.93 > 1 · color 0:#c73aff, 0.455:#ff8f10, 1:#2647ff · Z 3 · squash -1 · Locked
- **hitfx** @Attachment2(ori 0,0,27.567) — tex `10825260637` · VelPar · LE 0 Br 15 · life 0.2..0.4 · EmitCount 7, delay 0.1 · speed 1..95 · spread 15,15 · size 0:0, 0.4:3.875±1.078, 1:0 · transp 0 · color #ff5a23 · Z 0.4 · squash -0.4 > 0 · Box/Volume/InAndOut
- **s** @Attachment2(ori 0,0,27.567) — tex `12907658987` · VelPar · LE 0.5 Br 6 · life 0.2..0.3 · EmitCount 15, delay 0.1 · speed 1..125 · spread 15,15 · drag 1 · size 0:0, 0.145:2.125±2.125, 1:0 · transp 0 · color #234bff · rot 90 · Z 2.1 · squash 0:0.225, 0.222:1.2±0.45, 1:0.338 · Box/Surface/InAndOut · Locked
- **s** @Attachment2(ori 0,0,27.567) — tex `12907658987` · VelPar · LE 0.5 Br 6 · life 0.2..0.3 · EmitCount 15, delay 0.1 · speed 1..125 · spread 15,15 · drag 1 · size 0:0, 0.145:2.125±2.125, 1:0 · transp 0 · color #ffa455 · rot 90 · Z 2.1 · squash 0:0.225, 0.222:1.2±0.45, 1:0.338 · Box/Surface/InAndOut · Locked
- **s2** @Attachment2(ori 0,0,27.567) — tex `12907658987` · VelPar · LE 0.5 Br 6 · life 0.2..0.3 · EmitCount 15, delay 0.1 · speed 1..125 · spread 15,15 · drag 1 · size 0:0, 0.145:2.125±2.125, 1:0 · transp 0 · color #ff5a23 · rot 90 · Z 2.1 · squash 0:0.225, 0.222:1.2±0.45, 1:0.338 · Box/Surface/InAndOut · Locked
- **ParticleEmitter** @Attachment1(ori 0,0,27.567) — tex `15431912045` · VelPar · LE 1 Br 15 · life 0.3..0.6 · EmitCount 25, delay 0.055 · speed 55..200 · spread 50,200 · drag 20 · size 0:0, 0.123:3.5, 1:0 · transp 0 · color #234bff · rot 90
- **ParticleEmitter** @Attachment1(ori 0,0,27.567) — tex `15431912045` · VelPar · LE 1 Br 15 · life 0.3..0.6 · EmitCount 25, delay 0.055 · speed 55..200 · spread 50,200 · drag 20 · size 0:0, 0.123:3.5, 1:0 · transp 0 · color #ff4d20 · rot 90
- **Particle_5** @Attachment1(ori 0,0,27.567) — tex `11133563100` · Facing · LE 0.5 Br 5 · life 0.2..1.2 · EmitCount 15, delay 0.055 · speed 1..65 · spread 0,300 · drag 3 · size 0:0, 0.082:1±1, 0.691:0.5±0.294, 1:0 · transp 0 · color #ff5a23 · rot -360..360 · rotSpeed -50..50 · Disc/Volume/InAndOut partial 0
- **Particle_5** @Attachment1(ori 0,0,27.567) — tex `11133563100` · Facing · LE 0.5 Br 5 · life 0.2..1.2 · EmitCount 15, delay 0.055 · speed 1..65 · spread 0,300 · drag 3 · size 0:0, 0.082:1±1, 0.691:0.5±0.294, 1:0 · transp 0 · color #234bff · rot -360..360 · rotSpeed -50..50 · Disc/Volume/InAndOut partial 0
- **Particle_52** @Attachment1(ori 0,0,27.567) — tex `11133563100` · Facing · LE 0.5 Br 5 · life 0.2..1.2 · EmitCount 15, delay 0.055 · speed 1..65 · spread 0,300 · drag 3 · size 0:0, 0.082:1±1, 0.691:0.5±0.294, 1:0 · transp 0 · color #ffa455 · rot -360..360 · rotSpeed -50..50 · Disc/Volume/InAndOut partial 0
- **Stars** @Attachment1(ori 0,0,27.567) — tex `10556525755` · Facing · LE 1 Br 25 · life 0.2..0.5 · EmitCount 2, delay 0.055 · speed 1..60 · spread 0,300 · drag 1 · size 0:0, 0.114:7.312±2.688, 0.27:0.062, 0.402:7.938, 0.456:0.875, 0.587:8.562, 0.705:0.812, 0.802:6.438, 0.909:0.75, 1:7 · transp 0 · color #234bff · Z 2.1 · Disc/Volume/InAndOut
- **Stars** @Attachment1(ori 0,0,27.567) — tex `10556525755` · Facing · LE 1 Br 25 · life 0.2..0.5 · EmitCount 2, delay 0.055 · speed 1..60 · spread 0,300 · drag 1 · size 0:0, 0.114:7.312±2.688, 0.27:0.062, 0.402:7.938, 0.456:0.875, 0.587:8.562, 0.705:0.812, 0.802:6.438, 0.909:0.75, 1:7 · transp 0 · color #ff5a23 · Z 1.8 · Disc/Volume/InAndOut
- **WIDSNMW** @Attachment1(ori 0,0,27.567) — tex `10859315454` · VelPerp · LE 1 Br 7 · life 0.2..0.86 · EmitCount 1, delay 0.055 · speed 0.001 · spread 15,15 · acc 0,0.001,0 · size 0:0, 0.243:11.775, 1:22.894 · transp 0:1, 0.189:0.7, 0.554:0.156, 1:1 · color #717171 · rot -360..360 · rotSpeed -100..-45 · Z 2 · Locked
- **WIDSNMW** @Attachment1(ori 0,0,27.567) — tex `15021706755` · VelPerp · LE 1 Br 7 · life 0.2..0.86 · EmitCount 1, delay 0.055 · speed 0.001 · spread 15,15 · acc 0,0.001,0 · size 0:0, 0.243:11.775, 1:22.894 · transp 0:1, 0.189:0.7, 0.554:0.156, 1:1 · color #717171 · rot -360..360 · rotSpeed -100..-45 · Z 2 · Disc/Volume/Outward partial 0
- **WIDSNMW (2)** ×2 @Attachment1(ori 0,0,27.567) (2) — tex `133406139219651` · VelPerp · LE 1 · life 0.2..0.86 · EmitCount 1, delay 0.055 · speed 0.001 · spread 10,10 · acc 0,0.001,0 · size 0:0, 0.243:11.775, 1:22.894 · transp 0:1, 0.189:0.7, 0.554:0.156, 1:1 · color #717171 · rot -360..360 · rotSpeed -100..-45 · Z 2 · Locked
- **WIDSNMW (2)** ×2 @Attachment1(ori 0,0,27.567) (2) — tex `15008670938` · VelPerp · LE 1 Br 2 · life 0.2..0.86 · EmitCount 1, delay 0.055 · speed 0.001 · spread 15,15 · acc 0,0.001,0 · size 0:0, 0.243:11.775, 1:22.894 · transp 0:1, 0.189:0.7, 0.554:0.156, 1:1 · color #717171 · rot -360..360 · rotSpeed -100..-45 · Z 2 · Disc/Volume/Outward partial 0
- **WIDSNMW** @Attachment1(ori 0,0,27.567) — tex `15021706755` · VelPerp · LE 1 Br 2 · life 0.2..0.86 · EmitCount 1, delay 0.055 · speed 0.001 · spread 15,15 · acc 0,0.001,0 · size 0:0, 0.243:11.775, 1:22.894 · transp 0:1, 0.189:0.7, 0.554:0.156, 1:1 · color #717171 · rot -360..360 · rotSpeed -100..-45 · Z 2 · Disc/Volume/Outward partial 0
- **WIDSNMW** @Attachment1(ori 0,0,27.567) — tex `131734519886520` · VelPerp · LE 1 Br 5 · life 0.2..0.86 · EmitCount 1, delay 0.055 · speed 0.001 · spread 10,10 · acc 0,0.001,0 · size 0:0, 0.243:11.775, 1:22.894 · transp 0:1, 0.189:0.7, 0.554:0.156, 1:1 · color #717171 · rot -360..360 · rotSpeed -100..-45 · Z 2 · Locked
- **Wind crescents 1 (6) (2)** ×2 @Attachment1(ori 0,0,27.567) (2) — tex `133406139219651` · VelPerp · LE 1 · life 0.2..1 · EmitCount 2, delay 0.055 · speed 0.001 · spread 10,10 · acc 0,0.001,0 · size 0:0, 0.331:8.988, 1:15.649 · transp 0:1, 0.15:0.037, 0.545:0, 1:1 · color #717171 · rot -360..360 · rotSpeed -100..-45 · Z 2 · Locked
- **Wind detail 2 (3)** @Attachment1(ori 0,0,27.567) — tex `131734519886520` · VelPerp · LE 1 Br 5 · life 0.2..1 · EmitCount 3, delay 0.055 · speed 0.001 · spread 10,10 · acc 0,0.001,0 · size 0:0, 0.331:8.988, 1:15.649 · transp 0:1, 0.15:0.037, 0.545:0, 1:1 · color #ffa455 · rot -360..360 · rotSpeed -100..-45 · Z 2 · Locked
- **ss** @Attachment1(ori 0,0,27.567) — tex `10859315454` · VelPerp · LE 1 Br 7 · life 0.2..1 · EmitCount 7, delay 0.055 · speed 0.001 · spread 15,15 · acc 0,0.001,0 · size 0:0, 0.331:8.988, 1:15.649 · transp 0:1, 0.15:0.037, 0.545:0, 1:1 · color #ff5a23 · rot -360..360 · rotSpeed -90 · Z 2 · Locked
- **winds** @Attachment1(ori 0,0,27.567) — tex `15008670938` · VelPerp · LE 0.5 Br 2 · life 0.2..1 · EmitCount 1, delay 0.055 · speed 0.001 · spread 15,15 · acc 0,0.001,0 · size 0:0, 0.331:8.988, 1:15.649 · transp 0:1, 0.15:0.037, 0.545:0, 1:1 · color #717171 · rot -360..360 · rotSpeed -90 · Z 2 · Disc/Volume/Outward partial 0
- **winds** @Attachment1(ori 0,0,27.567) — tex `15021706755` · VelPerp · LE 0.5 Br 2 · life 0.2..1 · EmitCount 1, delay 0.055 · speed 0.001 · spread 15,15 · acc 0,0.001,0 · size 0:0, 0.331:8.988, 1:15.649 · transp 0:1, 0.15:0.037, 0.545:0, 1:1 · color #717171 · rot -360..360 · rotSpeed -250..-90 · Z 2 · Disc/Volume/Outward partial 0
- **winds** @Attachment1(ori 0,0,27.567) — tex `15124806555` (2x2 OneShot) · VelPerp · LE 0.5 Br 7 · life 0.2..1 · EmitCount 1, delay 0.055 · speed 0.001 · spread 15,15 · acc 0,0.001,0 · size 0:0, 0.295:11.962, 1:19.904 · transp 0:1, 0.15:0.037, 0.545:0, 1:1 · color #234bff · rot -360..360 · rotSpeed -250..-90 · Z 2 · Disc/Volume/Outward partial 0
- **winds** @Attachment1(ori 0,0,27.567) — tex `15124806555` (2x2 OneShot) · VelPerp · LE 0.5 Br 7 · life 0.2..1 · EmitCount 1, delay 0.055 · speed 0.001 · spread 15,15 · acc 0,0.001,0 · size 0:0, 0.295:11.962, 1:19.904 · transp 0:1, 0.15:0.037, 0.545:0, 1:1 · color #ff802c · rot -360..360 · rotSpeed -250..-90 · Z 2 · Disc/Volume/Outward partial 0
- **winds** @Attachment1(ori 0,0,27.567) — tex `15021706755` · VelPerp · LE 0.5 Br 7 · life 0.2..1 · EmitCount 1, delay 0.055 · speed 0.001 · spread 15,15 · acc 0,0.001,0 · size 0:0, 0.331:8.988, 1:15.649 · transp 0:1, 0.15:0.037, 0.545:0, 1:1 · color #234bff · rot -360..360 · rotSpeed -250..-90 · Z 2 · Disc/Volume/Outward partial 0
- **winds** @Attachment1(ori 0,0,27.567) — tex `15008670938` · VelPerp · LE 0.5 Br 2 · life 0.2..1 · EmitCount 1, delay 0.055 · speed 0.001 · spread 15,15 · acc 0,0.001,0 · size 0:0, 0.331:8.988, 1:15.649 · transp 0:1, 0.15:0.037, 0.545:0, 1:1 · color #717171 · rot -360..360 · rotSpeed -250..-90 · Z 2 · Disc/Volume/Outward partial 0
- **Bottom layer black slash(3)** @Attachment1(ori 0,0,27.567) — tex `13805841956` (4x4 OneShot) · VelPerp · LE 0 Br 15 · life 0.276 · EmitCount 8 · speed 0.001 · spread 5,5 · size 10 · transp 0 · color 0:#234bff, 0.365:#8652a1, 0.69:#ff5a2d, 1:#ffa555 · rot 100 · Z 5 · Locked
- **Bottom layer black slash1 (3)** @Attachment1(ori 0,0,27.567) — tex `88366169080988` (4x4 OneShot) · VelPerp · LE 0 Br 7 · life 0.276 · EmitCount 8 · speed 0.001 · spread 5,5 · size 12 · transp 0 · color 0:#234bff, 0.365:#8652a1, 0.69:#ff5a2d, 1:#ffa555 · rot 86 · Z 5 · Locked
- **w** @Attachment4 — tex `7231210720` · Facing · LE 1 Br 15 · life 1.5 · EmitCount 55 · speed 1..85 · spread 55,300 · drag 5 · acc 0,-15,0 · size 5 · transp 0:0, 0.578:0, 1:1 · color #765138 · rot -360..360 · Z 0.003 · Locked
- **smoke2** @Attachment4 — tex `105518239092629` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.5..1.5 · EmitCount 7 · speed 1..75 · spread 15,300 · drag 4 · size 5 · transp 0:1, 0.215:0.212, 1:1 · color #ac7552 · rot -360..360 · Z 0.3
- **smoke2** @Attachment4 — tex `74329932537598` (4x4 OneShot) · Facing · LE 0 Br 2 · life 0.5..1.5 · EmitCount 15 · speed 35 · spread 15,300 · drag 2 · size 5 · transp 0:1, 0.215:0.212, 1:1 · color #ac7552 · rot -360..360 · Z 0.3
- **smoke3** @Attachment4 — tex `120452258684031` (4x4 OneShot) · Facing · LE 0 Br 5 · life 2 · EmitCount 25 · speed 35 · spread 15,300 · drag 2 · size 5 > 10 · transp 0:1, 0.215:0.212, 1:1 · color #ac7552 · rot -360..360 · Z 0.3
- **smoke3** @Attachment4 — tex `120452258684031` (4x4 OneShot) · Facing · LE 0 Br 5 · life 2 · EmitCount 25 · speed 1..75 · spread 15,300 · drag 4 · size 5 > 10 · transp 0:1, 0.215:0.212, 1:1 · color #ac7552 · rot -360..360 · Z 0.3


## Terrain

### Terrain
![[rvs_photo_0254.jpg|360]]
8 emitters, 23 beams, 1 meshes, 1 lights · 0/8 one-shot (EmitCount) · ends about 1.5s

- **ParticleEmitter (2)** ×2 @Right,  @Left — tex `13712004045` · Facing · LE 0 Br 10 · life 0.4..1 · Rate 50 · speed 0 · size 0:0, 0.36:0.062±0.062, 1:0 · transp 0 · color #440001 · rot 0..360 · Z 1 · Locked
- **Lightning** @VFX(Part 8,13.145,24) — tex `12800312727` (4x4 OneShot) · Facing · LE 0 Br 10 · life 0.1..0.2 · Rate 17 · speed 0.002 · spread 360,360 · size 3±1.5 > 0.688 · transp 0:0, 0.655:0.006, 0.674:1, 1:1 · color #4053ff · rot -360..360 · Z 1 · Locked
- **2** @VFX(Part 8,13.145,24) — tex `11372606236` (4x4 OneShot) · Facing · LE 0 Br 10 · life 0.04..0.14 · Rate 17 · speed 0.002 · spread 360,360 · size 2±1.062 > 3.875±1.188 · transp 0 · color 0:#ffffff, 0.145:#d691ff, 0.389:#4978fa, 0.492:#ff1c20, 1:#4f69ff · rot -360..360 · Z 1 · Locked
- **Flare1** @VFX(Part 8,13.145,24) — tex `10598374841` · Facing · LE 0 Br 3 · life 0.025..0.05 · Rate 3 · speed 0 · spread 360,360 · drag 15 · size 0:1, 0.35:4.625±1.375, 1:5.312 · transp 0:0.338, 0.52:0, 1:0.569 · color #ff0000 · Z 0.1 · squash 0:1.95, 0.47:-1.125, 1:0.6 · Locked
- **flarebright** @VFX(Part 8,13.145,24) — tex `10598374841` · Facing · LE 1 Br 3 · life 0.025..0.1 · Rate 10 · speed 0 · spread 360,360 · drag 15 · size 1 · transp 0:0.338, 0.52:0, 1:0.569 · color #0303ff > #ff2929 · Z 0.2 · squash 0:1.95, 0.47:-1.125, 1:0.6 · Locked
- **Smoke** @Torso2(Part 2,3,4) — tex `13455668887` (4x4 OneShot) · Facing · LE 1 LI 0.5 · life 0.8..1.5 · Rate 10 · speed 10..60 · spread 30,30 · drag 10 · acc 0,0,100 · size 7 · transp 0:1, 0.411:0.963, 1:1 · color #ffffff · Locked
- **ParticleEmitter** @Torso2(Part 2,3,4) — tex `13455668887` (4x4 OneShot) · Facing · LE 0 Br 2.835 LI 0.5 · life 0.3..0.6 · Rate 50 · speed 6..120 · spread 50,50 · drag 6 · size 0:3±4, 0.1:3.459±4, 0.2:4.042±4, 0.3:4.764±4, 0.4:5.642±4, 0.5:6.695±4, 0.6:7.946±4, 0.7:9.415±4, 0.8:11.111±4, 0.9:13.011±4, 1:15±4, 1:15±4 · transp 0:1, 0.217:0.931±0.019, 0.633:1, 1:1 · color 0:#ffb9ec, 0.427:#ff7476, 1:#ff00bb · rot 0..360 · Z -1 · Disc/Volume/Outward · emitFace Back
- Beam **1** — tex `13703813488` · Stretch len 0.5 speed 0.3 · width 2 > 13.415 · length 12.585 · curve -4,6.708 · seg 50 · LE 0 Br 0.2 LI 0.6 · transp 0:1, 0.215:0.794, 0.44:0.412, 0.762:0.812, 1:1, 1:1 · color 0:#4f0000, 0.347:#4f0018, 1:#4f0000 · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1** — tex `13703813488` · Stretch len 0.5 speed 0.4 · width 10 > 13.416 · length 20.531 · curve -3,6.708 · seg 150 · LE 0 LI 0.6 · transp 0:1, 0.215:0.794, 0.44:0.412, 0.762:0.812, 1:1, 1:1 · color 0:#4f0000, 0.347:#4f0018, 1:#4f0000 · FaceCamera · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **21** — tex `9421376345` · Stretch len 0.2 speed 0.3 · width 10 > 10 · length 20.531 · curve -4,6.708 · seg 50 · LE 0 Br 2 LI 0.6 · transp 0:1, 0.215:0.794, 0.357:0, 0.804:0.475, 1:1, 1:1 · color 0:#4f0000, 0.098:#eb004a, 0.205:#4f0001, 1:#4f0000 · FaceCamera · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **3** — tex `13315699616` · Stretch len 0.5 speed 0.5 · width 3 > 10 · length 20.531 · curve -4,6.708 · seg 50 · LE 0 Br 3 LI 0.6 · transp 0:1, 0.168:0, 0.427:0, 0.724:0.881, 1:1, 1:1 · color 0:#4f0000, 0.098:#eb004a, 0.205:#ff0004, 0.418:#ad051b, 1:#ff0000 · FaceCamera · Z 1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1** — tex `13703813488` · Stretch len 0.5 speed 0.3 · width 2 > 13.415 · length 16.152 · curve -1.342,6.708 · seg 50 · LE 0 Br 0.2 LI 0.6 · transp 0:1, 0.215:0.794, 0.44:0.412, 0.762:0.812, 1:1, 1:1 · color 0:#4f0000, 0.347:#4f0018, 1:#4f0000 · Z 0.6 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1** — tex `9421376345` · Stretch len 0.5 speed 0.3 · width 7 > 10 · length 16.121 · curve -1.342,6.708 · seg 50 · LE 0 Br 2 LI 0.6 · transp 0:1, 0.215:0.794, 0.357:0, 0.804:0.475, 1:1, 1:1 · color 0:#4f0000, 0.098:#eb004a, 0.205:#4f0001, 1:#4f0000 · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1** — tex `9421376345` · Stretch len 0.36 speed 0.3 · width 7 > 10 · length 12.567 · curve -4,6.708 · seg 50 · LE 0 Br 2 LI 0.6 · transp 0:1, 0.215:0.794, 0.357:0, 0.804:0.475, 1:1, 1:1 · color 0:#4f0000, 0.098:#eb004a, 0.205:#4f0001, 1:#4f0000 · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1** — tex `13315699616` · Stretch len 0.6 speed 0.3 · width 4 > 10 · length 12.567 · curve -4,6.708 · seg 50 · LE 0 Br 3 LI 0.6 · transp 0:1, 0.168:0, 0.427:0, 0.724:0.881, 1:1, 1:1 · color 0:#4f0000, 0.098:#eb004a, 0.205:#ff0004, 0.354:#84052b, 1:#ff0000 · Z 1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1** — tex `13315699616` · Stretch len 0.5 speed 0.3 · width 3 > 10 · length 20.812 · curve -1.342,6.708 · seg 50 · LE 0 Br 3 LI 0.6 · transp 0:1, 0.168:0, 0.427:0, 0.724:0.881, 1:1, 1:1 · color 0:#4f0000, 0.098:#eb004a, 0.205:#ff0004, 0.354:#84052b, 1:#ff0000 · Z 1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **1 (2)** ×2 — tex `13973390393` · Static len 6 speed 1 · width 2 > 4 · length 4.123 · seg 10 · LE 0 Br 2 LI 1 · transp 0:1, 0.35:0.931, 1:1 · color #ffffff
- Beam **1 (2)** ×2 — tex `16010823598` · Static len 10 speed 1 · width 3 > 3 · length 4.123 · seg 10 · LE 0 Br 2 LI 1 · transp 0:1, 0.35:0.931, 1:1 · color #ffffff
- Beam **1 (2)** ×2 — tex `16010823598` · Static len 13 speed 1 · width 2 > 4 · length 4.123 · seg 10 · LE 0 Br 2 LI 1 · transp 0:1, 0.35:0.931, 1:1 · color #ffffff
- Beam **Beam** — tex `12191903502` · Stretch len 0.1 speed 0.23 · width 1 > 30 · length 23.584 · curve -3,0 · seg 30 · LE 0 LI 1 · transp 0:1, 0.213:0.787, 1:1 · color #ffffff
- Beam **Beam** — tex `12191903502` · Stretch len 0.1 speed 0.2 · width 1 > 30 · length 23.584 · curve 3,0 · seg 30 · LE 0 LI 1 · transp 0:1, 0.213:0.787, 1:1 · color #ffffff
- Beam **1, 2** ×2 — tex `13973390393` · Static len 58.078 speed 1 · width 4 > 17.423 · length 31.497 · seg 10 · LE 0 Br 2 LI 0.4 · transp 0:1, 0.35:0.931, 1:1 · color #ffffff
- Beam **1, 2** ×2 — tex `16010823598` · Static len 58.078 speed 1 · width 4 > 17.423 · length 31.497 · seg 10 · LE 0 Br 2 LI 0.4 · transp 0:1, 0.35:0.931, 1:1 · color #ffffff
- Beam **1, 2** ×2 — tex `16010823598` · Static len 100 speed 0.3 · width 3 > 50 · length 31.497 · seg 10 · LE 0 Br 2 LI 0.4 · transp 0:1, 0.35:0.931, 1:1 · color #ffffff
- Mesh **Head** — SpecialMesh Head mesh `-` tex `none` scale 1.25,1.25,1.25 part #7f7f7f Plastic transp 0
- PointLight **PointLight** — #ff006f brightness 1.3 range 18


## Tornado#2

### Tornado#2/Linglang
![[rvs_photo_0436.jpg|360]]
16 emitters · 14/16 one-shot (EmitCount) · ends about 8.8s

- **Windsfr** @Linglang(Part 0.1,21,0.1) — tex `139882555533361` · VelPerp · LE 1 · life 0.3..1.6 · EmitCount 8, Rate 4 · speed 0.097 · spread 15,15 · size 0:0, 0.177:22.35, 1:29.558 · transp 0:0.831, 0.164:0.756, 1:1 · color #6f6f6f · rot -360..360 · rotSpeed -250 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr** @Linglang(Part 0.1,21,0.1) — tex `15602640682` · VelPerp · LE 1 · life 0.3..1.6 · EmitCount 5, Rate 4 · speed 0.097 · spread 15,15 · size 0:0, 0.177:22.35, 1:29.558 · transp 0:0.831, 0.164:0.756, 1:1 · color #6f6f6f · rot -360..360 · rotSpeed -250 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr** @Linglang(Part 0.1,21,0.1) — tex `108126894652583` · VelPerp · LE 1 · life 0.3..1.6 · EmitCount 8, Rate 4 · speed 0.097 · spread 15,15 · size 0:0, 0.177:22.35, 1:29.558 · transp 0:0.831, 0.164:0.756, 1:1 · color #6f6f6f · rot -360..360 · rotSpeed -250 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr** @Linglang(Part 0.1,21,0.1) — tex `16877832428` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.5..1.6 · EmitCount 5, Rate 4 · speed 0.001..10 · spread 15,15 · drag 7 · size 0:0, 0.177:22.35, 1:29.558 · transp 0:0.831, 0.164:0.756, 1:1 · color #6f6f6f · rot -360..360 · rotSpeed -250 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr (2)** ×2 @Linglang(Part 0.1,21,0.1) (2) — tex `17006200673` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.5..1.6 · EmitCount 5, Rate 4 · speed 0.001..10 · spread 15,15 · drag 7 · size 0:0, 0.177:22.35, 1:29.558 · transp 0.944 > 1 · color #6f6f6f · rot -360..360 · rotSpeed -250 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr** @Linglang(Part 0.1,21,0.1) — tex `124524993547748` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.5..1.6 · EmitCount 5, Rate 4 · speed 0.001..10 · spread 15,15 · drag 7 · size 0:0, 0.177:22.35, 1:29.558 · transp 0.887 > 1 · color #6f6f6f · rot -360..360 · rotSpeed -250 · Disc/Volume/Outward partial 0 · Locked
- **Main swirl body** @Linglang(Part 0.1,21,0.1) — tex `18584658493` · VelPerp · LE 1 Br 5 · life 0.3..1.8 · EmitCount 0, duration 7, Rate 2 · speed 0 · spread 10,10 · size 30 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -250 · Z -0.01 · Locked
- **Main swirl body** @Linglang(Part 0.1,21,0.1) — tex `18584658493` · VelPerp · LE 1 Br 5 · life 0.3..1.8 · EmitCount 0, duration 7, Rate 2 · speed 0 · spread 10,10 · size 30 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -250 · Z -0.1 · Locked
- **Main swirl body** @Linglang(Part 0.1,21,0.1) — tex `18584658493` · VelPerp · LE 1 Br 5 · life 0.3..1.8 · EmitCount 0, duration 7, Rate 2 · speed 0 · spread 10,10 · size 30 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -250 · Z -0.02 · Locked
- **Main swirl effect (2)** ×2 @Linglang(Part 0.1,21,0.1) (2) — tex `8746501634` · VelPerp · LE 1 Br 5 · life 0.3..1.8 · EmitCount 0, duration 7, Rate 2 · speed 0 · spread 15,15 · size 0 > 35 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -250 · Z -1 · Locked
- **smoke1** @Linglang(Part 0.1,21,0.1) — tex `98792625311685` · Facing · LE 0.5 LI 1 · life 0.3..1.8 · EmitCount 20, Rate 25 · speed 55 · spread 300,0 · drag 8 · size 0:3.333, 0.041:3.345, 0.082:3.382, 0.121:3.443, 0.158:3.526, 0.195:3.637, 0.229:3.77, 0.264:3.932, 0.297:4.115, 0.349:4.464, 0.404:4.908, 0.452:5.356, 0.562:6.443, 0.621:6.965, 0.681:7.413, 0.74:7.755, 0.799:8.006, 0.862:8.188, 0.929:8.297, 1:8.333 · transp 0:1, 0.5:0.931, 1:1 · color #b5b5b5 · rot -360..360 · Disc/Volume/Outward partial 5 · Locked
- **smoke2** @Linglang(Part 0.1,21,0.1) — tex `13401485455` · Facing · LE 1 LI 1 · life 0.3..1.8 · EmitCount 20, Rate 25 · speed 55 · spread 300,0 · drag 8 · size 0:0.238, 0.041:0.272, 0.082:0.381, 0.121:0.561, 0.158:0.806, 0.195:1.135, 0.229:1.527, 0.264:2.007, 0.297:2.545, 0.349:3.577, 0.404:4.888, 0.452:6.21, 0.562:9.418, 0.621:10.961, 0.681:12.283, 0.74:13.291, 0.799:14.034, 0.862:14.571, 0.929:14.893, 1:15 · transp 0:1, 0.5:0.981, 1:1 · color #b5b5b5 · rot -360..360 · Disc/Volume/Outward partial 5 · Locked
- **smoke3** @Linglang(Part 0.1,21,0.1) — tex `93245648535243` · Facing · LE 1 LI 1 · life 0.3..1.8 · Rate 25 · speed 55 · spread 300,0 · drag 8 · size 0:0, 0.041:0.011, 0.082:0.046, 0.121:0.104, 0.158:0.183, 0.195:0.289, 0.229:0.416, 0.264:0.571, 0.297:0.744, 0.349:1.077, 0.404:1.5, 0.452:1.926, 0.564:2.975, 0.621:3.459, 0.681:3.885, 0.74:4.211, 0.799:4.45, 0.862:4.623, 0.929:4.727, 1:4.762 · transp 0:1, 0.5:0.869, 1:1 · color #b5b5b5 · rot -360..360 · Disc/Volume/Outward partial 5 · Locked
- **smoke4** @Linglang(Part 0.1,21,0.1) — tex `11355872735` (8x8 Loop 5..10fps) · Facing · LE 1 Br 0.1 · life 0.3..1.8 · Rate 25 · speed 55 · spread 300,0 · drag 8 · size 7.5±3.185 > 7.5±3.161 · transp 0:1, 0.102:0.594, 0.499:0.525, 0.901:0.519, 1:1 · color #b5b5b5 · rot -360..360 · Z 1.1 · Disc/Volume/Outward partial 5 · Locked

### Tornado#2/TornadoPart
![[rvs_photo_0437.jpg|360]]
9 emitters, 48 beams · 7/9 one-shot (EmitCount) · ends about 1.8s

- **Windparawindow** @Attachmentsmuke — tex `133776739912245` (4x4 OneShot) · Facing · LE 1 Br 0.5 · life 0.1..1.8 · EmitCount 0, Rate 25 (off) · speed 1..355 · spread 0,300 · drag 55 · acc 0,550,0 · size 8 · transp 0:0.9, 0.173:0.863, 1:1 · color #ffffff
- **Windparawindow** @Attachmentsmuke — tex `71104856688611` (4x4 OneShot) · Facing · LE 1 Br 0.5 · life 0.1..1.8 · EmitCount 0, Rate 25 (off) · speed 1..355 · spread 0,300 · drag 55 · acc 0,550,0 · size 8 · transp 0:0.9, 0.173:0.863, 1:1 · color #ffffff
- **Windsfr** @Attachmentsmuke — tex `139882555533361` · VelPerp · LE 1 · life 0.3..1.6 · EmitCount 8, Rate 25 · speed 0.097 · spread 16,16 · size 0:0, 0.203:33.375, 1:53.926 · transp 0:1, 0.102:0.944, 1:1 · color #ffffff · rot -360..360 · rotSpeed -350..350 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr** @Attachmentsmuke — tex `17006200673` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.5..1.6 · EmitCount 5, Rate 15 · speed 0.001..10 · spread 9,9 · drag 7 · size 0:0, 0.203:33.375, 1:53.926 · transp 0.944 > 1 · color #6c6c6c · rot -360..360 · rotSpeed -60..60 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr** @Attachmentsmuke — tex `17006200673` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.5..1.6 · EmitCount 5, Rate 25 · speed 0.001..10 · spread 9,9 · drag 7 · size 0:0, 0.203:33.375, 1:53.926 · transp 0.944 > 1 · color #6c6c6c · rot -360..360 · rotSpeed -60..60 · Disc/Volume/Outward partial 0 · Locked
- **smoke2** @TornadoPart(Part 31,2.48,31) — tex `13401485455` · Facing · LE 1 LI 1 · life 0.3..1.8 · EmitCount 20, Rate 55 · speed 55 · spread 0,300 · drag 8 · size 0:0.238, 0.041:0.272, 0.082:0.381, 0.121:0.561, 0.158:0.806, 0.195:1.135, 0.229:1.527, 0.264:2.007, 0.297:2.545, 0.349:3.577, 0.404:4.888, 0.452:6.21, 0.562:9.418, 0.621:10.961, 0.681:12.283, 0.74:13.291, 0.799:14.034, 0.862:14.571, 0.929:14.893, 1:15 · transp 0:1, 0.5:0.981, 1:1 · color #b5b5b5 · rot -360..360 · Disc/Volume/Outward partial 2 · Locked · emitFace Left
- **smoke1** @TornadoPart(Part 31,2.48,31) — tex `98792625311685` · Facing · LE 0.5 LI 1 · life 0.3..1.8 · EmitCount 20, Rate 55 · speed 55 · spread 0,300 · drag 8 · size 0:3.333, 0.041:3.345, 0.082:3.382, 0.121:3.443, 0.158:3.526, 0.195:3.637, 0.229:3.77, 0.264:3.932, 0.297:4.115, 0.349:4.464, 0.404:4.908, 0.452:5.356, 0.562:6.443, 0.621:6.965, 0.681:7.413, 0.74:7.755, 0.799:8.006, 0.862:8.188, 0.929:8.297, 1:8.333 · transp 0:1, 0.5:0.931, 1:1 · color #b5b5b5 · rot -360..360 · Disc/Volume/Outward partial 2 · Locked · emitFace Left
- **smoke3** @TornadoPart(Part 31,2.48,31) — tex `93245648535243` · Facing · LE 1 LI 1 · life 0.3..1.8 · Rate 55 · speed 55 · spread 0,300 · drag 8 · size 0:0, 0.041:0.011, 0.082:0.046, 0.121:0.104, 0.158:0.183, 0.195:0.289, 0.229:0.416, 0.264:0.571, 0.297:0.744, 0.349:1.077, 0.404:1.5, 0.452:1.926, 0.564:2.975, 0.621:3.459, 0.681:3.885, 0.74:4.211, 0.799:4.45, 0.862:4.623, 0.929:4.727, 1:4.762 · transp 0:1, 0.5:0.869, 1:1 · color #b5b5b5 · rot -360..360 · Disc/Volume/Outward partial 2 · Locked · emitFace Left
- **smoke4** @TornadoPart(Part 31,2.48,31) — tex `11355872735` (8x8 Loop 5..10fps) · Facing · LE 1 Br 0.1 · life 0.3..1.8 · Rate 55 · speed 55 · spread 0,300 · drag 8 · size 7.5±3.185 > 7.5±3.161 · transp 0:1, 0.102:0.594, 0.499:0.525, 0.901:0.519, 1:1 · color #b5b5b5 · rot -360..360 · Z 1.1 · Disc/Volume/Outward partial 2 · Locked · emitFace Left
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 29 > 29 · length 16.474 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 40 > 40 · length 16.474 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.9 · color #ffffff
- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 25 > 25 · length 16.474 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001
- Beam **Beam2 (2)** ×2 — tex `130414031179645` · Stretch len 1 speed 4 · width 29 > 29 · length 16.471 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002
- Beam **Beam3 (2)** ×2 — tex `92862385030924` · Stretch len 1 speed 5 · width 40 > 40 · length 16.471 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.9 · color #ffffff
- Beam **Beam5 (2)** ×2 — tex `138319609723740` · Stretch len 1 speed 5 · width 25 > 25 · length 16.471 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 29 > 29 · length 16.473 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 40 > 40 · length 16.473 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.9 · color #ffffff
- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 25 > 25 · length 16.473 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001
- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 11 > 11 · length 16.473 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 11 > 11 · length 16.473 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.9 · color #ffffff
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 11 > 11 · length 16.473 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002
- Beam **Beam5 (2)** ×2 — tex `138319609723740` · Stretch len 1 speed 5 · width 11 > 11 · length 16.471 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001
- Beam **Beam3 (2)** ×2 — tex `92862385030924` · Stretch len 1 speed 5 · width 11 > 11 · length 16.471 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.9 · color #ffffff
- Beam **Beam2 (2)** ×2 — tex `130414031179645` · Stretch len 1 speed 4 · width 11 > 11 · length 16.471 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002
- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 11 > 11 · length 16.474 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 11 > 11 · length 16.474 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.9 · color #ffffff
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 11 > 11 · length 16.474 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002
- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 4 > 4 · length 11.702 · curve 4,3 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 4 > 4 · length 11.702 · curve 4,3 · seg 100 · LE 0 · transp 0.9 · color #ffffff
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 4 > 4 · length 11.702 · curve 4,3 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002
- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 4 > 4 · length 11.7 · curve 4,3 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 4 > 4 · length 11.7 · curve 4,3 · seg 100 · LE 0 · transp 0.9 · color #ffffff
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 4 > 4 · length 11.7 · curve 4,3 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002
- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 4 > 4 · length 11.875 · curve 4,3 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 4 > 4 · length 11.875 · curve 4,3 · seg 100 · LE 0 · transp 0.9 · color #ffffff
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 4 > 4 · length 11.875 · curve 4,3 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002
- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 4 > 4 · length 11.877 · curve 4,3 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 4 > 4 · length 11.877 · curve 4,3 · seg 100 · LE 0 · transp 0.9 · color #ffffff
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 4 > 4 · length 11.877 · curve 4,3 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002
- Beam **Beam5 (2)** ×2 — tex `138319609723740` · Stretch len 1 speed 5 · width 11 > 11 · length 22.837 · curve 15,2 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001
- Beam **Beam3 (2)** ×2 — tex `92862385030924` · Stretch len 1 speed 5 · width 11 > 11 · length 22.837 · curve 15,2 · seg 100 · LE 0 · transp 0.9 · color #ffffff
- Beam **Beam2 (2)** ×2 — tex `130414031179645` · Stretch len 1 speed 4 · width 11 > 11 · length 22.837 · curve 15,2 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002
- Beam **Beam5 (2)** ×2 — tex `138319609723740` · Stretch len 1 speed 5 · width 11 > 11 · length 22.835 · curve 15,2 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001
- Beam **Beam3 (2)** ×2 — tex `92862385030924` · Stretch len 1 speed 5 · width 11 > 11 · length 22.835 · curve 15,2 · seg 100 · LE 0 · transp 0.9 · color #ffffff
- Beam **Beam2 (2)** ×2 — tex `130414031179645` · Stretch len 1 speed 4 · width 11 > 11 · length 22.835 · curve 15,2 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002


## Tornado(Techno Fuck You)

### Tornado(Techno Fuck You)
![[rvs_photo_0438.jpg|360]]
21 emitters, 10 beams, 1 lights · 19/21 one-shot (EmitCount) · beats 0s×20, 0.4s×1 · ends about 2.3s

- **ParticleEmitter** @Hitbox(Part 65.545,30.769,67.302) — tex `16878181512` · Facing · LE -5 Br 15 · life 1.5..2.3 · EmitCount 55, Rate 35 · speed 1.721..25.813 · spread 360,360 · size 0:0, 0.47:3.657±3.657, 1:0 · transp 0 · color #4a67e6 · Z -0.5 · Disc/Volume/Outward · emitFace Front
- **ParticleEmitter** @Hitbox(Part 65.545,30.769,67.302) — tex `16878181512` · Facing · LE -5 Br 15 · life 1.5..2.3 · EmitCount 55, Rate 35 · speed 1.721..25.813 · spread 360,360 · size 0:0, 0.468:1.721±1.721, 1:0 · transp 0 · color #2f60e6 · Z -0.5 · Disc/Volume/Outward · emitFace Front
- **Smoke** @Hitbox(Part 65.545,30.769,67.302) — tex `10180479311` · Facing · LE 0 Br 3 · life 1.5 · EmitCount 5, delay 0.4, Rate 35 · speed 0.002..94.649 · spread 360,360 · drag 8 · size 13.767 · transp 0.754 > 1 · color #4f69ff · rot -360..360 · Sphere/Volume/Outward · Locked · emitFace Right
- **sidagains2** @Inbetween(Part 4.955,26.897,2.478) — tex `98810729551344` · VelPerp · LE -0.3 Br 9 · life 0.2..0.6 · EmitCount 1, Rate 6 · speed 0.001 · spread 15,15 · size 0:9.141±18.265, 0.225:26.543, 1:48.143 · transp 0:1, 0.158:1, 0.229:0, 0.718:0, 1:1 · color #94abff · rotSpeed 350 · Locked
- **sidagains2** @Inbetween(Part 4.955,26.897,2.478) — tex `98810729551344` · VelPerp · LE -0.3 Br 15 · life 0.2..0.6 · EmitCount 1, Rate 6 · speed 0.001 · spread 15,15 · size 0:9.141±18.265, 0.225:26.543, 1:48.143 · transp 0:1, 0.158:1, 0.229:0, 0.718:0, 1:1 · color #3060ff · rotSpeed 350 · Locked
- **sidagains2** @Inbetween(Part 4.955,26.897,2.478) — tex `128566185991541` · VelPerp · LE -0.3 Br 15 · life 0.2..0.6 · EmitCount 1, Rate 6 · speed 0.001 · spread 15,15 · size 0:9.141±18.265, 0.225:26.543, 1:48.143 · transp 0:1, 0.158:1, 0.229:0, 0.718:0, 1:1 · color #3060ff · rotSpeed 350 · Locked
- **sidagains2** @Inbetween(Part 4.955,26.897,2.478) — tex `128566185991541` · VelPerp · LE -0.3 Br 9 · life 0.2..0.6 · EmitCount 1, Rate 6 · speed 0.001 · spread 15,15 · size 0:9.141±18.265, 0.225:26.543, 1:48.143 · transp 0:1, 0.158:1, 0.229:0, 0.718:0, 1:1 · color #94abff · rotSpeed 350 · Locked
- **ParticleEmitter** @Inbetween(Part 4.955,26.897,2.478) — tex `15008670938` · VelPerp · LE 0 Br 6 · life 0.2..0.6 · EmitCount 0, Rate 4 · speed 0.005 · spread 5,5 · size 35 > 50.08 · transp 0:1, 0.233:0, 0.789:0, 1:1 · color #3060ff · rotSpeed 350 · Disc/Volume/Outward partial 0
- **ParticleEmitter** @Inbetween(Part 4.955,26.897,2.478) — tex `15814288909` · VelPerp · LE 0 Br 6 · life 0.2..0.6 · EmitCount 0, Rate 4 · speed 0.005 · spread 5,5 · size 35 > 50.08 · transp 0:1, 0.233:0, 0.789:0, 1:1 · color #94abff · rotSpeed 350 · Disc/Volume/Outward partial 0
- **ParticleEmitter** @Inbetween(Part 4.955,26.897,2.478) — tex `15021706755` · VelPerp · LE 0 Br 6 · life 0.2..0.6 · EmitCount 0, Rate 4 · speed 0.005 · spread 5,5 · size 35 > 50.08 · transp 0:1, 0.233:0, 0.789:0, 1:1 · color #94abff · rotSpeed 350 · Disc/Volume/Outward partial 0
- **Black Cresents** @Inbetween(Part 4.955,26.897,2.478) — tex `17085222506` (4x4 OneShot) · VelPerp · LE 0 Br 15 · life 0.2..0.6 · EmitCount 8, duration 0.6 · speed 0.005 · spread 5,5 · drag 2 · size 35 > 50.08 · transp 0:1, 0.233:0, 0.789:0, 1:1 · color #3060ff · rotSpeed 350 · Locked
- **Glow1** @Attachment — tex `12159555294` · Facing · LE 0 Br 3 · life 0.1..0.3 · Rate 53 · speed 0 · size 60.231 · transp 0.945 > 0.809 · color #3363ff · rot -360..360 · Locked
- **shineshine4** @FloorWind(Part 73.719,3.937,93.213) — tex `14565296397` (8x8 OneShot) · Facing · LE 0 Br 5 · life 1.2..2 · EmitCount 25, Rate 10 · speed 25.813 · spread 15,15 · size 0:0, 0.466:4.702±4.702, 1:0 · transp 0 · color #4a67e6 · rot -360..360 · Disc/Volume/Outward · Locked
- **shineshine4** @FloorWind(Part 73.719,3.937,93.213) — tex `14565296397` (8x8 OneShot) · Facing · LE 0 Br 5 · life 1.2..2 · EmitCount 25, Rate 10 · speed 25.813 · spread 15,15 · size 0:0, 0.466:4.702±4.702, 1:0 · transp 0 · color #609ce6 · rot -360..360 · Disc/Volume/Outward · Locked
- **Particle_1** @FloorWind(Part 73.719,3.937,93.213) — tex `12893271073` (4x4 OneShot) · VelPar · LE -1 Br 9 · life 1 · EmitCount 10, Rate 15 · speed 25.813..94.649 · size 0:0, 0.371:10.72, 1:0 · transp 0:1, 0.041:1, 0.105:0, 1:0 · color #1540ff · rot -90 · Z 1.1 · squash 0:0, 0.154:1.462±0.375, 0.603:1.125±0.469, 1:1.2±0.3 · Disc/Volume/Outward · Locked
- **lightningkatanashine** @FloorWind(Part 73.719,3.937,93.213) — tex `14638171362` · Facing · LE -3 Br 5 · life 0.3 · Rate 55 · speed 0.002..94.649 · size 0:1.721, 0.696:0, 0.919:17.209, 1:17.209 · transp 0 · color #3e7bff · Disc/Volume/Outward · Locked
- **Shards** @FloorWind(Part 73.719,3.937,93.213) — tex `8030734851` · VelPar · LE 0 Br 9 · life 1 · EmitCount 200, Rate 27 · speed 18.582..68.133 · size 0:0, 0.202:2.843, 0.548:1.239, 1:0 · transp 0 · color #3060ff · rot 90 · Z -1 · squash 0:-0.3, 0.498:1.988, 1:0.9 · Disc/Volume/Outward · Locked
- **Shards** @FloorWind(Part 73.719,3.937,93.213) — tex `8030734851` · VelPar · LE 0 Br 9 · life 1 · EmitCount 200, Rate 27 · speed 18.582..68.133 · size 0:0, 0.202:2.843, 0.548:1.239, 1:0 · transp 0 · color #3e7bff · rot 90 · Z -1 · squash 0:-0.3, 0.498:1.988, 1:0.9 · Disc/Volume/Outward · Locked
- **shineshine4** @FloorWind(Part 73.719,3.937,93.213) — tex `14565296397` (8x8 OneShot) · Facing · LE -2 Br 5 · life 1.2..2 · EmitCount 25, Rate 10 · speed 25.813 · spread 15,15 · size 0:0, 0.466:4.702±4.702, 1:0 · transp 0 · color #609ce6 · rot -360..360 · Disc/Volume/Outward
- **shineshine4** @FloorWind(Part 73.719,3.937,93.213) — tex `14565296397` (8x8 OneShot) · Facing · LE -2 Br 5 · life 1.2..2 · EmitCount 25, Rate 10 · speed 25.813 · spread 15,15 · size 0:0, 0.466:4.702±4.702, 1:0 · transp 0 · color #4a67e6 · rot -360..360 · Disc/Volume/Outward
- **Particle_1** @FloorWind(Part 73.719,3.937,93.213) — tex `12893271073` (4x4 OneShot) · VelPar · LE -1 Br 7 · life 1 · EmitCount 10, Rate 15 · speed 25.813..94.649 · size 0:0, 0.371:10.72, 1:0 · transp 0:1, 0.041:1, 0.105:0, 1:0 · color #3e7bff · rot -90 · Z 1.1 · squash 0:0, 0.154:1.462±0.375, 0.603:1.125±0.469, 1:1.2±0.3 · Disc/Volume/Outward · Locked
- Beam **Side1** — tex `14438046728` · Stretch len 0.72 speed 2.5 · width 8.671 > 8.671 · length 37.719 · curve 25.566,-25.566 · seg 300 · LE 0.5 Br 5 · transp 0 · color #3060ff · FaceCamera
- Beam **Side2** — tex `14438046728` · Stretch len 0.72 speed 2.5 · width 8.671 > 8.671 · length 37.719 · curve -25.566,25.566 · seg 300 · LE 0.5 Br 5 · transp 0 · color #5286ff · FaceCamera
- Beam **Side1** — tex `14438046728` · Stretch len 0.72 speed 3 · width 8.671 > 8.671 · length 42.216 · curve 30.214,-30.214 · seg 300 · LE 0.5 Br 5 · transp 0 · color #5286ff · FaceCamera
- Beam **Side2** — tex `14438046728` · Stretch len 0.72 speed 3 · width 8.671 > 8.671 · length 42.216 · curve -32.538,20.918 · seg 300 · LE 0.5 Br 5 · transp 0 · color #3060ff · FaceCamera
- Beam **Side1** — tex `14438046728` · Stretch len 0.72 speed 2.5 · width 8.671 > 8.671 · length 50.042 · curve 30.214,-34.863 · seg 300 · LE 0.5 Br 5 · transp 0 · color #3060ff · FaceCamera
- Beam **Side2** — tex `14438046728` · Stretch len 0.72 speed 2.5 · width 8.671 > 8.671 · length 50.042 · curve -37.187,30.214 · seg 300 · LE 0.5 Br 5 · transp 0 · color #5286ff · FaceCamera
- Beam **Side1** — tex `14438046728` · Stretch len 0.72 speed -2.5 · width 8.671 > 8.671 · length 29.001 · curve 18.593,-18.593 · seg 300 · LE 0.5 Br 5 · transp 0 · color #5286ff · FaceCamera
- Beam **Side2** — tex `14438046728` · Stretch len 0.72 speed -2.5 · width 8.671 > 8.671 · length 29.001 · curve -18.593,18.593 · seg 300 · LE 0.5 Br 5 · transp 0 · color #3060ff · FaceCamera
- Beam **Side1** — tex `14438046728` · Stretch len 0.72 speed -3 · width 8.671 > 8.671 · length 62.638 · curve -43.357,43.357 · seg 300 · LE 0.5 Br 5 · transp 0 · color #5286ff · FaceCamera
- Beam **Side2** — tex `14438046728` · Stretch len 0.72 speed -3 · width 8.671 > 8.671 · length 62.638 · curve 43.357,-43.357 · seg 300 · LE 0.5 Br 5 · transp 0 · color #3060ff · FaceCamera
- PointLight **PointLight** — #358dff brightness 20 range 20


## Tornado

### Tornado/Linglang
![[rvs_photo_0439.jpg|360]]
21 emitters · 21/21 one-shot (EmitCount) · ends about 1.8s

- **Windsfr** @Linglang(Part 0.1,21,0.1) — tex `139882555533361` · VelPerp · LE 1 · life 0.3..1.6 · EmitCount 10 · speed 0.097 · spread 15,15 · size 0:0±20, 0.1:10.554±20, 0.2:19.12±20, 0.3:25.935±20, 0.4:31.361±20, 0.5:35.752±20, 0.6:39.398±20, 0.7:42.513±20, 0.8:45.25±20, 0.9:47.72±20, 1:50±20, 1:50±20 · transp 0:0.831, 0.164:0.756, 1:1 · color #6f6f6f · rot -360..360 · rotSpeed -500..-100 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr** @Linglang(Part 0.1,21,0.1) — tex `15602640682` · VelPerp · LE 1 · life 0.3..1.6 · EmitCount 10 · speed 0.097 · spread 15,15 · size 0:0±20, 0.1:10.554±20, 0.2:19.12±20, 0.3:25.935±20, 0.4:31.361±20, 0.5:35.752±20, 0.6:39.398±20, 0.7:42.513±20, 0.8:45.25±20, 0.9:47.72±20, 1:50±20, 1:50±20 · transp 0:0.831, 0.164:0.756, 1:1 · color #6f6f6f · rot -360..360 · rotSpeed -500..-100 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr** @Linglang(Part 0.1,21,0.1) — tex `108126894652583` · VelPerp · LE 1 · life 0.3..1.6 · EmitCount 10 · speed 0.097 · spread 15,15 · size 0:0±20, 0.1:10.554±20, 0.2:19.12±20, 0.3:25.935±20, 0.4:31.361±20, 0.5:35.752±20, 0.6:39.398±20, 0.7:42.513±20, 0.8:45.25±20, 0.9:47.72±20, 1:50±20, 1:50±20 · transp 0:0.831, 0.164:0.756, 1:1 · color #6f6f6f · rot -360..360 · rotSpeed -500..-100 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr** @Linglang(Part 0.1,21,0.1) — tex `16877832428` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.5..1.6 · EmitCount 10 · speed 0.001..10 · spread 15,15 · drag 7 · size 0:0±20, 0.1:10.554±20, 0.2:19.12±20, 0.3:25.935±20, 0.4:31.361±20, 0.5:35.752±20, 0.6:39.398±20, 0.7:42.513±20, 0.8:45.25±20, 0.9:47.72±20, 1:50±20, 1:50±20 · transp 0:0.831, 0.164:0.756, 1:1 · color #6f6f6f · rot -360..360 · rotSpeed -500..-100 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr (2)** ×2 @Linglang(Part 0.1,21,0.1) (2) — tex `17006200673` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.5..1.6 · EmitCount 10 · speed 0.001..10 · spread 15,15 · drag 7 · size 0:0±20, 0.1:10.554±20, 0.2:19.12±20, 0.3:25.935±20, 0.4:31.361±20, 0.5:35.752±20, 0.6:39.398±20, 0.7:42.513±20, 0.8:45.25±20, 0.9:47.72±20, 1:50±20, 1:50±20 · transp 0.944 > 1 · color #6f6f6f · rot -360..360 · rotSpeed -500..-100 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr** @Linglang(Part 0.1,21,0.1) — tex `124524993547748` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.5..1.6 · EmitCount 10 · speed 0.001..10 · spread 15,15 · drag 7 · size 0:0±20, 0.1:10.554±20, 0.2:19.12±20, 0.3:25.935±20, 0.4:31.361±20, 0.5:35.752±20, 0.6:39.398±20, 0.7:42.513±20, 0.8:45.25±20, 0.9:47.72±20, 1:50±20, 1:50±20 · transp 0.887 > 1 · color #6f6f6f · rot -360..360 · rotSpeed -500..-100 · Disc/Volume/Outward partial 0 · Locked
- **Main swirl body** @Linglang(Part 0.1,21,0.1) — tex `18584658493` · VelPerp · LE 1 Br 5 · life 0.1..0.3 · EmitCount 10 · speed 0 · spread 10,10 · size 30 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -1000..-250 · Z -0.01 · Locked
- **Main swirl body** @Linglang(Part 0.1,21,0.1) — tex `18584658493` · VelPerp · LE 1 Br 5 · life 0.1..0.3 · EmitCount 10 · speed 0 · spread 10,10 · size 30 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -1000..-250 · Z -0.1 · Locked
- **Main swirl body** @Linglang(Part 0.1,21,0.1) — tex `18584658493` · VelPerp · LE 1 Br 5 · life 0.1..0.3 · EmitCount 10 · speed 0 · spread 10,10 · size 30 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -1000..-250 · Z -0.02 · Locked
- **Main swirl effect (2)** ×2 @Linglang(Part 0.1,21,0.1) (2) — tex `8746501634` · VelPerp · LE 1 Br 5 · life 0.5..0.7 · EmitCount 10 · speed 0 · spread 15,15 · size 0:0±20, 0.1:10.554±20, 0.2:19.12±20, 0.3:25.935±20, 0.4:31.361±20, 0.5:35.752±20, 0.6:39.398±20, 0.7:42.513±20, 0.8:45.25±20, 0.9:47.72±20, 1:50±20, 1:50±20 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -1000..-250 · Z -1 · Locked
- **smoke2** @Attachment — tex `13401485455` · Facing · LE 1 LI 1 · life 0.3..1.8 · EmitCount 30 · speed 100 · spread 0,360 · drag 8 · size 0:0.238, 0.041:0.272, 0.082:0.381, 0.121:0.561, 0.158:0.806, 0.195:1.135, 0.229:1.527, 0.264:2.007, 0.297:2.545, 0.349:3.577, 0.404:4.888, 0.452:6.21, 0.562:9.418, 0.621:10.961, 0.681:12.283, 0.74:13.291, 0.799:14.034, 0.862:14.571, 0.929:14.893, 1:15 · transp 0:1, 0.5:0.981, 1:1 · color #b5b5b5 · rot -360..360 · Disc/Volume/Outward partial 5 · Locked
- **smoke3** @Attachment — tex `93245648535243` · Facing · LE 1 LI 1 · life 0.3..1.8 · EmitCount 30 · speed 100 · spread 0,360 · drag 8 · size 0:0, 0.041:0.011, 0.082:0.046, 0.121:0.104, 0.158:0.183, 0.195:0.289, 0.229:0.416, 0.264:0.571, 0.297:0.744, 0.349:1.077, 0.404:1.5, 0.452:1.926, 0.564:2.975, 0.621:3.459, 0.681:3.885, 0.74:4.211, 0.799:4.45, 0.862:4.623, 0.929:4.727, 1:4.762 · transp 0:1, 0.5:0.869, 1:1 · color #b5b5b5 · rot -360..360 · Disc/Volume/Outward partial 5 · Locked
- **smoke4** @Attachment — tex `11355872735` (8x8 Loop 5..10fps) · Facing · LE 1 Br 0.1 · life 0.3..1.8 · EmitCount 30 · speed 100 · spread 0,360 · drag 8 · size 7.5±3.185 > 7.5±3.161 · transp 0:1, 0.102:0.594, 0.499:0.525, 0.901:0.519, 1:1 · color #b5b5b5 · rot -360..360 · Z 1.1 · Disc/Volume/Outward partial 5 · Locked
- **smoke1** @Attachment — tex `98792625311685` · Facing · LE 0.5 LI 1 · life 0.3..1.8 · EmitCount 30 · speed 100 · spread 0,360 · drag 8 · size 0:3.333, 0.041:3.345, 0.082:3.382, 0.121:3.443, 0.158:3.526, 0.195:3.637, 0.229:3.77, 0.264:3.932, 0.297:4.115, 0.349:4.464, 0.404:4.908, 0.452:5.356, 0.562:6.443, 0.621:6.965, 0.681:7.413, 0.74:7.755, 0.799:8.006, 0.862:8.188, 0.929:8.297, 1:8.333 · transp 0:1, 0.5:0.931, 1:1 · color #b5b5b5 · rot -360..360 · Disc/Volume/Outward partial 5 · Locked
- **Windparawindow** @Attachmentsmuke — tex `133776739912245` (4x4 OneShot) · Facing · LE 1 Br 0.5 · life 0.1..1.8 · EmitCount 0, Rate 25 (off) · speed 1..355 · spread 0,300 · drag 55 · acc 0,550,0 · size 0:0±20, 0.1:67.824±20, 0.2:93.788±20, 0.3:108.279±20, 0.4:117.495±20, 0.5:124.005±20, 0.6:129.179±20, 0.7:133.861±20, 0.8:138.625±20, 0.9:143.895±20, 1:150±20, 1:150±20 · transp 0:0.9, 0.173:0.863, 1:1 · color #ffffff
- **Windparawindow** @Attachmentsmuke — tex `71104856688611` (4x4 OneShot) · Facing · LE 1 Br 0.5 · life 0.1..1.8 · EmitCount 0, Rate 25 (off) · speed 1..355 · spread 0,300 · drag 55 · acc 0,550,0 · size 0:0±20, 0.1:67.824±20, 0.2:93.788±20, 0.3:108.279±20, 0.4:117.495±20, 0.5:124.005±20, 0.6:129.179±20, 0.7:133.861±20, 0.8:138.625±20, 0.9:143.895±20, 1:150±20, 1:150±20 · transp 0:0.9, 0.173:0.863, 1:1 · color #ffffff
- **Windsfr** @Attachmentsmuke — tex `139882555533361` · VelPerp · LE 1 · life 0.3..1.6 · EmitCount 8 · speed 0.097 · spread 16,16 · size 0:0±20, 0.1:67.824±20, 0.2:93.788±20, 0.3:108.279±20, 0.4:117.495±20, 0.5:124.005±20, 0.6:129.179±20, 0.7:133.861±20, 0.8:138.625±20, 0.9:143.895±20, 1:150±20, 1:150±20 · transp 0:1, 0.102:0.944, 1:1 · color #ffffff · rot -360..360 · rotSpeed -350..350 · Disc/Volume/Outward partial 0 · Locked
- **Windsfr (2)** ×2 @Attachmentsmuke (2) — tex `17006200673` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.5..1.6 · EmitCount 5 · speed 0.001..10 · spread 9,9 · drag 7 · size 0:0±20, 0.1:67.824±20, 0.2:93.788±20, 0.3:108.279±20, 0.4:117.495±20, 0.5:124.005±20, 0.6:129.179±20, 0.7:133.861±20, 0.8:138.625±20, 0.9:143.895±20, 1:150±20, 1:150±20 · transp 0.944 > 1 · color #6c6c6c · rot -360..360 · rotSpeed -60..60 · Disc/Volume/Outward partial 0 · Locked

### Tornado/TornadoPart/Floor1
![[rvs_photo_0440.jpg|360]]
3 beams

- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 29 > 29 · length 16.474 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002 · off · attrs EmitDuration=1
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 40 > 40 · length 16.474 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.9 · color #ffffff · off · attrs EmitDuration=1
- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 25 > 25 · length 16.474 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001 · off · attrs EmitDuration=1

### Tornado/TornadoPart/Floor10
![[rvs_photo_0441.jpg|360]]
3 beams

- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 4 > 4 · length 11.7 · curve 4,3 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001 · off · attrs EmitDuration=1
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 4 > 4 · length 11.7 · curve 4,3 · seg 100 · LE 0 · transp 0.9 · color #ffffff · off · attrs EmitDuration=1
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 4 > 4 · length 11.7 · curve 4,3 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002 · off · attrs EmitDuration=1

### Tornado/TornadoPart/Floor11
![[rvs_photo_0442.jpg|360]]
3 beams

- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 4 > 4 · length 11.875 · curve 4,3 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001 · off · attrs EmitDuration=1
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 4 > 4 · length 11.875 · curve 4,3 · seg 100 · LE 0 · transp 0.9 · color #ffffff · off · attrs EmitDuration=1
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 4 > 4 · length 11.875 · curve 4,3 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002 · off · attrs EmitDuration=1

### Tornado/TornadoPart/Floor12
![[rvs_photo_0443.jpg|360]]
3 beams

- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 4 > 4 · length 11.877 · curve 4,3 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001 · off · attrs EmitDuration=1
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 4 > 4 · length 11.877 · curve 4,3 · seg 100 · LE 0 · transp 0.9 · color #ffffff · off · attrs EmitDuration=1
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 4 > 4 · length 11.877 · curve 4,3 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002 · off · attrs EmitDuration=1

### Tornado/TornadoPart/Floor13
![[rvs_photo_0444.jpg|360]]
3 beams

- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 11 > 11 · length 22.835 · curve 15,2 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001 · off · attrs EmitDuration=1
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 11 > 11 · length 22.835 · curve 15,2 · seg 100 · LE 0 · transp 0.9 · color #ffffff · off · attrs EmitDuration=1
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 11 > 11 · length 22.835 · curve 15,2 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002 · off · attrs EmitDuration=1

### Tornado/TornadoPart/Floor14
![[rvs_photo_0445.jpg|360]]
Same layers as **Tornado/TornadoPart/Floor13**.

### Tornado/TornadoPart/Floor15
![[rvs_photo_0446.jpg|360]]
3 beams

- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 11 > 11 · length 22.837 · curve 15,2 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001 · off · attrs EmitDuration=1
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 11 > 11 · length 22.837 · curve 15,2 · seg 100 · LE 0 · transp 0.9 · color #ffffff · off · attrs EmitDuration=1
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 11 > 11 · length 22.837 · curve 15,2 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002 · off · attrs EmitDuration=1

### Tornado/TornadoPart/Floor16
![[rvs_photo_0447.jpg|360]]
Same layers as **Tornado/TornadoPart/Floor15**.

### Tornado/TornadoPart/Floor2
![[rvs_photo_0448.jpg|360]]
3 beams

- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 29 > 29 · length 16.471 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002 · off · attrs EmitDuration=1
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 40 > 40 · length 16.471 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.9 · color #ffffff · off · attrs EmitDuration=1
- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 25 > 25 · length 16.471 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001 · off · attrs EmitDuration=1

### Tornado/TornadoPart/Floor3
![[rvs_photo_0449.jpg|360]]
Same layers as **Tornado/TornadoPart/Floor2**.

### Tornado/TornadoPart/Floor4
![[rvs_photo_0450.jpg|360]]
3 beams

- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 29 > 29 · length 16.473 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002 · off · attrs EmitDuration=1
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 40 > 40 · length 16.473 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.9 · color #ffffff · off · attrs EmitDuration=1
- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 25 > 25 · length 16.473 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001 · off · attrs EmitDuration=1

### Tornado/TornadoPart/Floor5
![[rvs_photo_0451.jpg|360]]
3 beams

- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 11 > 11 · length 16.474 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001 · off · attrs EmitDuration=1
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 11 > 11 · length 16.474 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.9 · color #ffffff · off · attrs EmitDuration=1
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 11 > 11 · length 16.474 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002 · off · attrs EmitDuration=1

### Tornado/TornadoPart/Floor6
![[rvs_photo_0452.jpg|360]]
3 beams

- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 11 > 11 · length 16.471 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001 · off · attrs EmitDuration=1
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 11 > 11 · length 16.471 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.9 · color #ffffff · off · attrs EmitDuration=1
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 11 > 11 · length 16.471 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002 · off · attrs EmitDuration=1

### Tornado/TornadoPart/Floor7
![[rvs_photo_0453.jpg|360]]
Same layers as **Tornado/TornadoPart/Floor6**.

### Tornado/TornadoPart/Floor8
![[rvs_photo_0454.jpg|360]]
3 beams

- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 11 > 11 · length 16.473 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001 · off · attrs EmitDuration=1
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 11 > 11 · length 16.473 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.9 · color #ffffff · off · attrs EmitDuration=1
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 11 > 11 · length 16.473 · curve 7.529,5.647 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002 · off · attrs EmitDuration=1

### Tornado/TornadoPart/Floor9
![[rvs_photo_0455.jpg|360]]
3 beams

- Beam **Beam5** — tex `138319609723740` · Stretch len 1 speed 5 · width 4 > 4 · length 11.702 · curve 4,3 · seg 100 · LE 0 · transp 0.8 · color #ffffff · Z 0.001 · off · attrs EmitDuration=1
- Beam **Beam3** — tex `92862385030924` · Stretch len 1 speed 5 · width 4 > 4 · length 11.702 · curve 4,3 · seg 100 · LE 0 · transp 0.9 · color #ffffff · off · attrs EmitDuration=1
- Beam **Beam2** — tex `130414031179645` · Stretch len 1 speed 4 · width 4 > 4 · length 11.702 · curve 4,3 · seg 100 · LE 0 · transp 0.7 · color #ffffff · Z 0.002 · off · attrs EmitDuration=1


## trail

### trail
![[rvs_photo_0456.jpg|360]]
2 trails

- Trail **Trail2** — tex `9169424761` · Stretch len 1 · life 0.2 · width 0.384 · widthScale 0:0, 0.099:1, 0.559:0.731, 1:0 · minLen 0.1 · LE 0 Br 8.5 · transp 0 · color 0:#ffa0f7, 0.25:#ff8419, 0.501:#ae4bff, 0.742:#6a6cff, 1:#55aaff · FaceCamera
- Trail **Trail2** — tex `10718317753` · Stretch len 1 · life 0.25 · width 0.384 · widthScale 0:0, 0.099:1, 0.6:0.512, 1:0 · minLen 0.1 · LE 0 Br 8.5 · transp 0 · color 0:#ffa0f7, 0.25:#ff8419, 0.501:#ae4bff, 0.742:#6a6cff, 1:#55aaff · FaceCamera


## TYY - chatitslilcam

### TYY - chatitslilcam
![[rvs_photo_0457.jpg|360]]
8 emitters, 25 beams · 7/8 one-shot (EmitCount) · ends about 5s

- **Slash1** @MiddleFX — tex `12817881196` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.15..0.45 · EmitCount 0, Rate 50 · speed 1..45 · spread 5,5 · drag 6 · size 13.29±5.308 > 28.425±5.997 · transp 0:1, 0.32:0.66, 1:1 · color #737373 · rot -360..360 · rotSpeed -150..150 · Z 1.2
- **Slash2** @MiddleFX — tex `12817881196` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 0.15..0.45 · EmitCount 0, Rate 50 · speed 1..45 · spread 5,5 · drag 6 · size 13.29±5.308 > 28.425±5.997 · transp 0:1, 0.32:0.66, 1:1 · color #737373 · rot -360..360 · rotSpeed -150..150 · Z 1.5
- **Smoke1** @MiddleFX — tex `13410359900` (8x8 OneShot) · Facing · LE 0 Br 2.145 · life 1..2 · EmitCount 50, Rate 50 · speed 1..70 · spread 15,360 · drag 5 · acc 0,18,0 · size 0:0, 0.04:8.049, 0.136:13.929, 0.272:18.575, 0.504:20.68, 1:21.778 · transp 0:1, 0.11:0.983, 0.588:0.976, 1:1 · color #dadada · rot -360..360
- **Slash1** @TopFX — tex `83552085961705` (4x4 OneShot) · VelPerp · LE 0 Br 6.43 · life 0.15..0.45 · EmitCount 0, Rate 50 · speed 1..45 · spread 5,5 · drag 6 · size 13.29±5.308 > 28.425±5.997 · transp 0:1, 0.32:0.66, 1:1 · color #949494 · rot -360..360 · rotSpeed -150..150 · Z 1.2
- **Slash2** @TopFX — tex `12817881196` (4x4 OneShot) · VelPerp · LE 0 Br 0 · life 0.15..0.45 · EmitCount 0, Rate 50 (off) · speed 1..45 · spread 5,5 · drag 6 · size 13.29±5.308 > 28.425±5.997 · transp 0:1, 0.32:0.66, 1:1 · color #000000 · rot -360..360 · rotSpeed -150..150 · Z 1.5
- **ParticleEmitter** @yin yang — tex `11183649951` · VelPerp · LE -1 Br 10 · life 3.25..5 · Rate 1 · speed 0.001 · size 0:13.555, 0.076:13.563, 0.186:13.59, 0.372:13.539, 0.578:13.539, 1:13.566 · transp 0 · color #ffffff · rot 180 · rotSpeed 1000 · Locked
- **lightning** @Tornado Yin Yang - chatitslilcam on discord(Part 20,12.903,20) — tex `15853224317` (4x4 OneShot) · Facing · LE 0 Br 50 · life 0.1..0.3 · EmitCount 1, Rate 3 · speed 0 · size 11.52 > 11.563 · transp 0:1, 0.147:0.275, 0.496:0, 0.818:0.212, 1:1 · color #ffffff · rot -360..360 · Z 1.1 · Locked
- **stars** @Tornado Yin Yang - chatitslilcam on discord(Part 20,12.903,20) — tex `94502212409804` · Facing · LE -0.5 Br 4 · life 0.347..0.81 · EmitCount 0, Rate 15 · speed 15..55 · drag 8.64 · size 0:1, 0.378:0, 0.431:5.465, 0.517:0.383, 1:0 · transp 0 · color #ffffff · Z 0.1
- Beam **Straight3** — tex `15414077697` · Stretch len 1 speed 10 · width 15 > 15 · length 16.971 · curve 12,0 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Straight1** — tex `15414077697` · Stretch len 1 speed 10 · width 15 > 15 · length 16.971 · curve 0,12 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Straight2** — tex `15414077697` · Stretch len 1 speed 10 · width 15 > 15 · length 16.971 · curve 0,-12 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Straight4** — tex `15414077697` · Stretch len 1 speed 10 · width 15 > 15 · length 16.971 · curve -12,0 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `134910403522457` · Stretch len 1 speed 5 · width 15 > 15 · length 16.971 · curve 0,12 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `134910403522457` · Stretch len 1 speed 5 · width 15 > 15 · length 16.971 · curve 0,-12 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `134910403522457` · Stretch len 1 speed 5 · width 15 > 15 · length 16.971 · curve 12,0 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `134910403522457` · Stretch len 1 speed 5 · width 15 > 15 · length 16.971 · curve -12,0 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `137467767091450` · Stretch len 1 speed 5 · width 15 > 15 · length 16.971 · curve 12,0 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `137467767091450` · Stretch len 1 speed 5 · width 15 > 15 · length 16.971 · curve 0,-12 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `137467767091450` · Stretch len 1 speed 5 · width 15 > 15 · length 16.971 · curve 0,12 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `137467767091450` · Stretch len 1 speed 5 · width 15 > 15 · length 16.971 · curve -12,0 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **A1toA3** — tex `15414077697` · Stretch len 1 speed 10 · width 10 > 10 · length 24.749 · curve 17.5,0 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **A4toA1** — tex `15414077697` · Stretch len 1 speed 10 · width 10 > 10 · length 24.749 · curve 0,17.5 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **A3toA2** — tex `15414077697` · Stretch len 1 speed 10 · width 10 > 10 · length 24.749 · curve 0,-17.5 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `134910403522457` · Stretch len 1 speed 5 · width 10 > 10 · length 24.749 · curve -17.5,0 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `134910403522457` · Stretch len 1 speed 5 · width 10 > 10 · length 24.749 · curve 0,17.5 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `134910403522457` · Stretch len 1 speed 5 · width 10 > 10 · length 24.749 · curve 0,-17.5 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **A2toA4** — tex `15414077697` · Stretch len 1 speed 10 · width 10 > 10 · length 24.749 · curve -17.5,0 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `134910403522457` · Stretch len 1 speed 5 · width 10 > 10 · length 24.749 · curve 17.5,0 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl (2)** ×2 — tex `137467767091450` · Stretch len 1 speed 5 · width 10 > 10 · length 24.749 · curve 0,17.5 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `137467767091450` · Stretch len 1 speed 5 · width 10 > 10 · length 24.749 · curve 0,-17.5 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `137467767091450` · Stretch len 1 speed 5 · width 10 > 10 · length 24.749 · curve -17.5,0 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0
- Beam **Twirl** — tex `137467767091450` · Stretch len 1 speed 5 · width 10 > 10 · length 24.749 · curve 17.5,0 · seg 10 · LE 0.02 Br 4 · transp 0.7 · color #6d6d6d · Z -1 · attrs Duration=0, EmitDelay=0, Width0=0, Width1=0


## UltExplode3

### UltExplode3
![[rvs_photo_0458.jpg|360]]
14 emitters · 14/14 one-shot (EmitCount) · ends about 2.2s

- **sidagains2** @UltExplode3(Part 1,1,1) — tex `128566185991541` · VelPerp · LE -0.3 Br 15 · life 0.2..0.6 · EmitCount 1, duration 0.4 · speed 0.001 · spread 360,360 · size 0:0, 0.1:22.1, 0.2:39.438, 0.3:52.671, 0.4:62.685, 0.5:70.434, 0.6:76.788, 0.7:82.461, 0.8:87.989, 0.9:93.751, 1:100, 1:100 · transp 0:1, 0.499:0.525, 1:1 · color #ffffff > #5d5d5d · rotSpeed 600..800 · Locked
- **bigslow** @UltExplode3(Part 1,1,1) — tex `15814288909` · VelPerp · LE 0 Br 6 · life 0.2..0.6 · EmitCount 0, duration 0.4, Rate 4 (off) · speed 0.005 · spread 360,360 · size 0:0, 0.1:22.1, 0.2:39.438, 0.3:52.671, 0.4:62.685, 0.5:70.434, 0.6:76.788, 0.7:82.461, 0.8:87.989, 0.9:93.751, 1:100, 1:100 · transp 0:1, 0.222:0.938, 1:1 · color #ffffff > #5d5d5d · rotSpeed 350 · Disc/Volume/Outward partial 0
- **bigfast** @UltExplode3(Part 1,1,1) — tex `15021706755` · VelPerp · LE 0 Br 6 · life 0.2..0.6 · EmitCount 0, duration 0.4, Rate 4 (off) · speed 0.005 · spread 360,360 · size 0:0, 0.1:22.1, 0.2:39.438, 0.3:52.671, 0.4:62.685, 0.5:70.434, 0.6:76.788, 0.7:82.461, 0.8:87.989, 0.9:93.751, 1:100, 1:100 · transp 0:1, 0.198:0.975, 1:1 · color #ffffff > #5d5d5d · rotSpeed 2000 · Disc/Volume/Outward partial 0
- **Black Cresents** @UltExplode3(Part 1,1,1) — tex `17085222506` (4x4 OneShot) · VelPerp · LE 0 Br 15 · life 0.2..0.6 · EmitCount 8, duration 0.4 · speed 0.005 · spread 360,360 · drag 2 · size 0:0, 0.1:22.1, 0.2:39.438, 0.3:52.671, 0.4:62.685, 0.5:70.434, 0.6:76.788, 0.7:82.461, 0.8:87.989, 0.9:93.751, 1:100, 1:100 · transp 0:1, 0.207:0.7, 1:1 · color #ffffff > #5d5d5d · rotSpeed 1000 · Locked
- **Main swirl body** @UltExplode3(Part 1,1,1) — tex `18584658493` · VelPerp · LE 1 Br 5 · life 0.3..1.8 · EmitCount 0, duration 0.4, Rate 2 (off) · speed 0 · spread 360,360 · size 0:0, 0.1:22.1, 0.2:39.438, 0.3:52.671, 0.4:62.685, 0.5:70.434, 0.6:76.788, 0.7:82.461, 0.8:87.989, 0.9:93.751, 1:100, 1:100 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -250 · Z -0.01 · Locked
- **Main swirl body** @UltExplode3(Part 1,1,1) — tex `18584658493` · VelPerp · LE 1 Br 5 · life 0.3..1.8 · EmitCount 0, duration 0.4, Rate 2 (off) · speed 0 · spread 360,360 · size 0:0, 0.1:22.1, 0.2:39.438, 0.3:52.671, 0.4:62.685, 0.5:70.434, 0.6:76.788, 0.7:82.461, 0.8:87.989, 0.9:93.751, 1:100, 1:100 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -250 · Z -0.1 · Locked
- **Main swirl body** @UltExplode3(Part 1,1,1) — tex `18584658493` · VelPerp · LE 1 Br 5 · life 0.3..1.8 · EmitCount 0, duration 0.4, Rate 2 (off) · speed 0 · spread 360,360 · size 0:0, 0.1:22.1, 0.2:39.438, 0.3:52.671, 0.4:62.685, 0.5:70.434, 0.6:76.788, 0.7:82.461, 0.8:87.989, 0.9:93.751, 1:100, 1:100 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -250 · Z -0.02 · Locked
- **Main swirl effect (2)** ×2 @UltExplode3(Part 1,1,1) (2) — tex `8746501634` · VelPerp · LE 1 Br 5 · life 0.3..1.8 · EmitCount 0, duration 0.4, Rate 2 (off) · speed 0 · spread 360,360 · size 0:0, 0.1:22.1, 0.2:39.438, 0.3:52.671, 0.4:62.685, 0.5:70.434, 0.6:76.788, 0.7:82.461, 0.8:87.989, 0.9:93.751, 1:100, 1:100 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -250 · Z -1 · Locked
- **Windsfr** @Attachmentsmuke — tex `17006200673` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.5..1.6 · EmitCount 5, duration 0.4 · speed 0.001 · spread 360,360 · size 0:0±20, 0.1:67.824±20, 0.2:93.788±20, 0.3:108.279±20, 0.4:117.495±20, 0.5:124.005±20, 0.6:129.179±20, 0.7:133.861±20, 0.8:138.625±20, 0.9:143.895±20, 1:150±20, 1:150±20 · transp 0.944 > 1 · color #6c6c6c · rot -360..360 · rotSpeed -60..60 · Disc/Volume/Outward partial 0 · Locked
- **impact** @Attachmentsmuke — tex `16892242416` · Facing · LE 0 Br 40 · life 0.1 · EmitCount 1 · speed 0.01 · size 0:100, 0.1:74.33, 0.2:54.549, 0.3:39.986, 0.4:29.613, 0.5:22.267, 0.6:16.863, 0.7:12.509, 0.8:8.534, 0.9:4.47, 1:0, 1:0 · transp 0 · color #ffffff · rot -360..360
- **impact** @Attachmentsmuke — tex `16892226410` · Facing · LE 0 Br 40 · life 0.1 · EmitCount 1 · speed 0.01 · size 0:100, 0.1:74.33, 0.2:54.549, 0.3:39.986, 0.4:29.613, 0.5:22.267, 0.6:16.863, 0.7:12.509, 0.8:8.534, 0.9:4.47, 1:0, 1:0 · transp 0 · color #ffffff · rot -360..360 · Z 1
- **impact** @Attachmentsmuke — tex `16431771159` (4x4 OneShot) · VelPerp · LE 0 Br 50 · life 0.25..0.35 · EmitCount 5 · speed 0.001 · spread 360,360 · size 0:0±20, 0.1:10.755±20, 0.2:17.878±20, 0.3:22.177±20, 0.4:24.798±20, 0.5:26.478±20, 0.6:27.618±20, 0.7:28.438±20, 0.8:29.063±20, 0.9:29.568±20, 1:30±20, 1:30±20 · transp 0 > 1 · color #ffffff · rot 0..360
- **mainimpact** @Attachmentsmuke — tex `14674577220` · VelPerp · LE 0 Br 50 · life 0.04 · EmitCount 130 · speed 0.001 · spread 360,360 · size 0:156±35, 0.1:155.406±35, 0.2:153.496±35, 0.3:150.034±35, 0.4:144.698±35, 0.5:137.034±35, 0.6:126.353±35, 0.7:111.514±35, 0.8:90.353±35, 0.9:57.528±35, 1:0±35 · transp 0.969 > 1 · color #ffffff


## WarpFlare

### WarpFlare
![[rvs_photo_0681.jpg|360]]
16 emitters · 16/16 one-shot (EmitCount) · ends about 6.67s

- **circle-flare-line** @Attachment — tex `14128174359` · Facing · LE 1 Br 4 · life 5 · EmitCount 1 · speed 0.001 · size 60 · transp 0:1, 0.127:0.637, 1:1 · color #ff8f0f · rot -25 · rotSpeed -5..5 · Z 2 · Locked · TimeScale 0.75
- **flarebright** @Attachment — tex `10598374841` · Facing · LE 1 Br 3 · life 0.1..0.2 · EmitCount 2 · speed 0 · spread 360,360 · drag 15 · size 30 · transp 0 · color 0:#8102ff, 0.47:#0048bc, 1:#b3a9ff · Z 0.2 · squash 0:1.95, 0.47:-1.125, 1:0.6 · Locked · TimeScale 0.75
- **RainbowFlareFX** @Attachment — tex `12105193694` · Facing · LE 0 Br 3 · life 1 · EmitCount 4 · speed 0.8 · size 300 · transp 0:1, 0.268:0.619±0.087, 0.344:1, 0.43:1, 0.433:0.613, 0.554:0.6, 0.562:1, 0.739:1, 0.746:0.506, 0.863:0.5, 0.868:1, 1:1 · color #ffffff · rotSpeed -150..150 · Z 16 · Locked · TimeScale 0.75
- **flare** @Attachment — tex `17062426399` (4x4 OneShot) · Facing · LE 1 · life 0.3 · EmitCount 1 · speed 0 · size 0:100, 0.1:84.719, 0.2:73.718, 0.3:65.586, 0.4:59.285, 0.5:54.067, 0.6:49.394, 0.7:44.884, 0.8:40.267, 0.9:35.35, 1:30, 1:30 · transp 0:0, 0.804:0, 1:1 · color #ffffff · Z 5 · squash 1 · TimeScale 0.75
- **linear-flare3** @Attachment — tex `13816054573` · Facing · LE 1 Br 4 · life 2 · EmitCount 1 · speed 0.001 · size 25 · transp 0:1, 0.5:0.713, 1:1 · color #257cff · rot 90 · Z 1 · squash 6 · Locked · TimeScale 0.75
- **Flare** @Attachment — tex `14791203530` · Facing · LE 1 Br 0.3 · life 1 · EmitCount 1 · speed 0.32 · size 130 · transp 0:1, 0.163:0, 0.305:0, 0.323:1, 0.391:1, 0.411:0, 0.497:0, 0.509:1, 0.57:1, 0.597:0, 0.72:0, 0.755:1, 1:1 · color #ffffff · rot 45 · Z 50 · TimeScale 0.75
- **hexagon-flare-line** @Attachment — tex `14128174572` · Facing · LE 1 Br 4 · life 5 · EmitCount 1 · speed 0.001 · size 160 · transp 0:1, 0.127:0.637, 1:1 · color #73deff · rot -25 · rotSpeed -5..5 · Z 2 · Locked · TimeScale 0.75
- **flare-offst** @Attachment — tex `14128174788` · Facing · LE 1 Br 4 · life 5 · EmitCount 1 · speed 0.001 · size 160 · transp 0:1, 0.127:0.637, 1:1 · color #ffffff · rot -25 · rotSpeed -5..5 · Z 1 · Locked · TimeScale 0.75
- **Flare** @Attachment — tex `13909361910` · Facing · LE 1 · life 0.1..0.3 · EmitCount 1 · speed 0.002 · size 0:30, 0.1:35.52, 0.2:40.776, 0.3:46.056, 0.4:51.532, 0.5:57.344, 0.6:63.643, 0.7:70.624, 0.8:78.578, 0.9:88.008, 1:100, 1:100 · transp 0:1, 0.126:0.25, 1:1 · color 0:#ff4010, 0.143:#ffff00, 0.565:#00ddff, 0.755:#d50cff, 1:#e100ff · Z 8 · TimeScale 0.75
- **SunFlare** @Attachment — tex `15688329284` · Facing · LE 1 Br 15 · life 1.5..2 · EmitCount 1 · speed 0.001 · size 150 · transp 0:1, 0.499:0.863±0.031, 1:1 · color #334eff · rot -180..180 · rotSpeed -25..25 · Z 0.1 · squash 0:0, 0.099:0.01, 0.202:-0.01, 0.301:0.01, 0.398:-0.01, 0.496:0.01, 0.598:-0.01, 0.701:0.01, 0.798:-0.01, 0.899:0.01, 1:0 · Locked · TimeScale 0.75
- **flare1** @Attachment — tex `17834362349` · Facing · LE 1 · life 0.1..1 · EmitCount 5 · speed 0.001 · spread 10,10 · size 0:40, 0.1:74.927, 0.2:100.073, 0.3:118.661, 0.4:133.062, 0.5:144.989, 0.6:155.671, 0.7:165.979, 0.8:176.534, 0.9:187.772, 1:200, 1:200 · transp 0:1, 0.264:0, 0.728:0.847, 1:1 · color #363636 · rot 0..360 · Z 1 · TimeScale 0.75
- **flare2** @Attachment — tex `12160798454` · Facing · LE 1 · life 0.2 · EmitCount 1 · speed 0.001 · spread 2,2 · size 0:100, 0.1:84.719, 0.2:73.718, 0.3:65.586, 0.4:59.285, 0.5:54.067, 0.6:49.394, 0.7:44.884, 0.8:40.267, 0.9:35.35, 1:30, 1:30 · transp 0:1, 0.034:0, 1:1 · color #fff0b4 · rot 160 · Z 1 · TimeScale 0.75
- **Flare 2** @Attachment — tex `6583154921` · VelPerp · LE 1 · life 1 · EmitCount 4 · speed 0.3 · spread 360,360 · size 0:30, 0.1:45.281, 0.2:56.282, 0.3:64.414, 0.4:70.715, 0.5:75.933, 0.6:80.606, 0.7:85.116, 0.8:89.733, 0.9:94.65, 1:100, 1:100 · transp 0:1, 0.255:0, 0.49:0, 0.726:0, 1:1 · color #ffffff · rot -180..180 · rotSpeed -10..10 · Z 1 · Locked · TimeScale 0.75
- **lensFlare** @Attachment — tex `14010452821` · Facing · LE 1 Br 10 · life 0.8 · EmitCount 1 · speed 0.001 · size 100 · transp 0.25 > 1 · color #7889ff · rot 90 · squash 0:-0.128, 0.412:2.033, 1:2.81 · TimeScale 0.75
- **RainbowFlareFX** @Attachment — tex `12105193694` · Facing · LE 0 Br 5 · life 1 · EmitCount 1 · speed 0.8 · size 0:40, 0.1:74.927, 0.2:100.073, 0.3:118.661, 0.4:133.062, 0.5:144.989, 0.6:155.671, 0.7:165.979, 0.8:176.534, 0.9:187.772, 1:200, 1:200 · transp 0:1, 0.482:0.775, 1:1 · color #ffffff · rotSpeed -150..150 · Z 16 · Locked · TimeScale 0.75
- **rb-flare** @Attachment — tex `13417142950` · Facing · LE 1 Br 4 · life 2 · EmitCount 1 · speed 0.001 · size 0:100, 0.1:84.719, 0.2:73.718, 0.3:65.586, 0.4:59.285, 0.5:54.067, 0.6:49.394, 0.7:44.884, 0.8:40.267, 0.9:35.35, 1:30, 1:30 · transp 0:1, 0.5:0.656, 1:1 · color #ffffff · rot 25 · Locked · TimeScale 0.75


## Water Orb

### Water Orb
![[rvs_photo_0682.jpg|360]]
18 emitters, 2 trails · 18/18 one-shot (EmitCount) · ends about 2s

- **ripples** @Orb — tex `122565690363399` (4x4 OneShot) · Facing · LE 1 Br 0.1 · life 1 · EmitCount 1000, Rate 3 · speed 0 · size 1.5 · transp 0:1, 0.5:0, 1:1 · color #a9c4ff · rot -30 · Z 0.5 · Locked
- **water** @Orb — tex `106756120617085` · Facing · LE 1 Br 0.1 · life 2 · EmitCount 1000, Rate 20 · speed 0 · size 0 > 5 · transp 0.5 > 1 · color #ffffff · rot -360..360 · Z -1 · Locked
- **charge** @Orb — tex `98278260966962` (4x4 OneShot) · Facing · LE -2 Br 5 · life 0.75 · EmitCount 1000, Rate 5 · speed 0 · size 3 · transp 0:1, 0.5:0, 1:1 · color #8aa9ff · rot -360..360 · Z -0.1 · Locked
- **bubble** @Orb — tex `122971515214929` (4x4 OneShot) · Facing · LE 1 Br 0.1 · life 1 · EmitCount 1000, Rate 3 · speed 0 · size 1.5 · transp 0:1, 0.5:0, 1:1 · color #a9c4ff · rot -30 · Z 0.25 · Locked
- **galaxy** @Orb — tex `135397984808314` (4x4 OneShot) · Facing · LE 0 · life 2 · EmitCount 1000, Rate 1 · speed 0 · size 2.75 · transp 0:1, 0.5:0, 1:1 · color #a9c4ff · rot -30 · Z 0.1 · Locked
- **glow** @Orb — tex `6288018083` · Facing · LE 1 Br 0.1 · life 2 · EmitCount 1000, Rate 1 · speed 0 · size 4 · transp 0:1, 0.5:0, 1:1 · color #4284ff · rot -30 · Z -2 · Locked
- **glow** @Orb — tex `6288018083` · Facing · LE 1 Br 3 · life 2 · EmitCount 1000, Rate 1 · speed 0 · size 1.5 · transp 0:1, 0.5:0, 1:1 · color #4284ff · rot -30 · Locked
- **water** @Orb — tex `106756120617085` · Facing · LE 1 Br 10 · life 1.5 · EmitCount 1000, Rate 3 · speed 0 · size 0 > 5 · transp 0.5 > 1 · color #a9c4ff · rot -360..360 · Z -1 · Locked
- **dots** @Orb — tex `16543943176` · Facing · LE 1 Br 0.1 · life 0.5..1 · EmitCount 1000, Rate 25 · speed 0 · size 3 > 0 · transp 0:1, 0.5:0, 1:1 · color #8aa9ff · rot -360..360 · rotSpeed 30 · Z 0.1 · Locked
- **dots** @Orb — tex `16543943176` · Facing · LE 1 Br 10 · life 0.5..1 · EmitCount 1000, Rate 5 · speed 0 · size 3 > 0 · transp 0:1, 0.5:0, 1:1 · color #8aa9ff · rot -360..360 · rotSpeed 30 · Z 0.1 · Locked
- **dots** @Explosion — tex `16543943176` · Facing · LE 1 Br 10 · life 0.5..1.25 · EmitCount 100 · speed 25..50 · spread 360,360 · drag 10 · size 2±2 > 0 · transp 0:1, 0.5:0, 1:1 · color #8aa9ff · rot -360..360 · rotSpeed -15..15 · Z 0.1
- **flash** @Explosion — tex `106149270930214` (2x2 OneShot) · Facing · LE 1 Br 100 · life 0.1 · EmitCount 1 · speed 0 · drag 10 · size 5 · transp 0:1, 0.5:0, 1:1 · color #8aa9ff · rot -360..360 · Z 1
- **water** @Explosion — tex `108754645749927` (4x4 OneShot) · Facing · LE 0.9 Br 0.25 · life 0.5..1.25 · EmitCount 10 · speed 15..40 · spread 360,360 · drag 10 · size 3 · transp 0 > 1 · color #8aa9ff · rot -360..360 · Z 1
- **smoke** @Explosion — tex `108754645749927` (4x4 OneShot) · Facing · LE 1 Br 0.01 · life 1..2 · EmitCount 25 · speed 15..40 · spread 360,360 · drag 10 · size 3 · transp 0 > 1 · color #ffffff · rot -360..360 · Z 1
- **dots** @Explosion — tex `71720333939459` (4x4 OneShot) · Facing · LE 1 Br 10 · life 0.5..1.25 · EmitCount 50 · speed 25..50 · spread 360,360 · drag 10 · size 0.5±0.5 > 0 · transp 0 · color #8aa9ff · rot -360..360 · rotSpeed -15..15 · Z 1.1
- **rings** @Explosion — tex `100138357409128` · Facing · LE 1 · life 0.5..1 · EmitCount 10 · speed 0 · drag 10 · size 0:0, 0.175:3.023, 0.247:4.419, 0.32:5.233, 1:8.139 · transp 0 > 1 · color #8aa9ff · rot -360..360 · Z 2
- **rings** @Explosion — tex `82935638975202` · Facing · LE 1 Br 0.1 · life 0.75..2 · EmitCount 10 · speed 0 · drag 10 · size 0:0, 0.175:3.023, 0.247:4.419, 0.32:5.233, 1:8.139 · transp 0 > 1 · color #ffffff · rot -360..360 · Z 1.9
- **shards** @Explosion — tex `108953983479866` (4x4 OneShot) · VelPar · LE 1 Br 25 · life 0.25..1 · EmitCount 25 · speed 15..60 · spread 360,360 · drag 10 · size 2±2 > 0 · transp 0 · color #3e58ff · rot -90 · Z -1 · squash 0.5±0.5 > -0.5
- Trail **Trail** — tex `127327609726837` · Stretch len 1 · life 1 · width 2 · widthScale 1 > 0 · minLen 0.1 · LE 1 Br 0.25 · transp 0 · color #6085ff · FaceCamera
- Trail **Trail** — tex `84752823708639` · Static len 25 · life 0.5 · width 2 · widthScale 0.75 > 0 · minLen 0.1 · LE 1 Br 7.5 · transp 0 · color #6085ff · FaceCamera


## WindBarrage

### WindBarrage
![[rvs_photo_0683.jpg|360]]
8 emitters, 16 beams, 8 trails · 3/8 one-shot (EmitCount) · ends about 0.9s

- **Crescent** @Fx(ori 0,0,-90) — tex `101944037578157` · VelPerp · LE 0 · life 0.7 · Rate 5 · speed 0.001 · spread 15,-15 · size 0:0.727±0.198, 0.167:0.856±0.198, 0.333:0.925±0.198, 0.5:0.958±0.198, 0.667:0.976±0.198, 0.833:0.986±0.198, 1:0.992±0.198, 1:0.992±0.198 · transp 0.5 > 1 · color #ffffff · rot -500..500 · rotSpeed 1400..2000 · Z 1 · Locked
- **fastoutline** @Fx(ori 0,0,-90) — tex `84653086896932` · VelPerp · LE 0 · life 0.7 · Rate 5 · speed 0.001 · spread 15,-15 · size 0:0.727±0.198, 0.167:0.856±0.198, 0.333:0.925±0.198, 0.5:0.958±0.198, 0.667:0.976±0.198, 0.833:0.986±0.198, 1:0.992±0.198, 1:0.992±0.198 · transp 0 > 1 · color #ffffff · rot -500..500 · rotSpeed 1400..2000 · Z 1 · Locked
- **Slash** @Fx(ori 0,0,-90) — tex `135795976174545` (4x4 OneShot) · VelPerp · LE 0 · life 0.4 · Rate 15 · speed 0.001 · spread 5,-5 · size 0.992 · transp 0:0.544, 0.455:0.575, 1:1 · color #ffffff · rot 0..360 · rotSpeed -300 · Z -1 · Locked
- **Wind** @Fx(ori 0,0,-90) — tex `17006200673` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.2..0.5 · EmitCount 5, Rate 15 · speed 0.01 · spread 20,20 · drag 7 · size 1.529 > 2.824±1.765 · transp 0.944 > 1 · color #6c6c6c · rot -360..360 · rotSpeed 1000 · Disc/Volume/Outward partial 0 · Locked
- **bigring** @Fx(ori 0,0,-90) — tex `114656597667803` · VelPerp · LE 1 Br 0.1 · life 0.25..0.35 · EmitCount 10, Rate 15 · speed 0.001 · spread 5,-5 · size 0:0±2.909, 0.2:5.332±2.909, 0.4:8.533±2.909, 0.6:10.19±2.909, 0.8:10.816±2.909, 1:10.909±2.909, 1:10.909±2.909 · transp 0.812 > 1 · color #ffffff · rot -360..360 · rotSpeed -250..-100
- **shackwave** @Fx(ori 0,0,-90) — tex `14674845469` · VelPerp · LE 1 Br 0.065 · life 0.25..0.35 · EmitCount 20, Rate 15 · speed 0.001 · spread 15,-15 · size 0 > 5.412 · transp 0.575 > 1 · color #ffffff · rot -360..360 · TimeScale 0.9
- **Stars** @WindBarrage(Part 0.15,3,3) — tex `120017021171270` · Facing · LE 0 · life 0.6..0.9 · Rate 100 · speed -1.5..1.5 · spread 500,-500 · drag 5 · size 0:0.3, 0.32:0, 1:0 · transp 0 · color #ffffff · rot -500..500 · rotSpeed -150..150 · Cylinder/Volume/InAndOut
- **dots** @WindBarrage(Part 0.15,3,3) — tex `115383622210422` · Facing · LE 0 Br 5 · life 0.6..0.9 · Rate 100 · speed -1.5..1.5 · spread 500,-500 · drag 5 · size 0:0.123, 0.32:0, 1:0 · transp 0 · color #ffffff · rot -500..500 · rotSpeed -150..150 · Cylinder/Volume/InAndOut
- Beam **Orange (8)** ×8 — tex `80760357671862` · Stretch len 1 speed 0 · width 0.5 > 0 · length 1.605 · seg 10 · LE 0 Br 5 · transp 0:1, 0.085:1, 0.443:0, 1:1 · color #5d5d5d > #ffffff
- Beam **Bright Thing (8)** ×8 — tex `138597835705107` · Stretch len 3 speed 10 · width 0.3 > 0 · length 1.605 · seg 10 · LE 0 Br 15 · transp 0:1, 0.285:1, 0.443:0, 1:1 · color #ffffff
- Trail **Bright Thing (3)** ×3 — tex `none` · Stretch len 1 · life 0.3 · width 0.188 · widthScale 0.325 > 0 · minLen 0.1 · LE 0 · transp 0.312 > 1 · color #ffffff · FaceCamera
- Trail **Bright Thing (4)** ×4 — tex `none` · Stretch len 1 · life 0.3 · width 0.188 · widthScale 0.325 > 0 · minLen 0.1 · LE 0 · transp 0.312 > 1 · color #ffffff · FaceCamera · off
- Trail **Bright Thing** — tex `none` · Stretch len 1 · life 0.3 · width 0.187 · widthScale 0.325 > 0 · minLen 0.1 · LE 0 · transp 0.312 > 1 · color #ffffff · FaceCamera


## WindGrabBeams

### WindGrabBeams
![[rvs_photo_0684.jpg|360]]
8 beams

- Beam **Beam** — tex `12991508490` · Stretch len 1 speed 0 · width 7.1 > 7.1 · length 27 · curve -16.2,16.2 · seg 200 · LE 0 Br 10 · transp 0:1, 0.474:0.95, 1:1 · color #ffffff · FaceCamera · Z -0.05
- Beam **Beam2** — tex `13291002805` · Stretch len 1 speed 0 · width 6.45 > 6.45 · length 27 · curve -16.2,16.2 · seg 200 · LE 1 Br 5 · transp 0:1, 0.474:0.95, 1:1 · color #ffffff · FaceCamera · Z -0.01
- Beam **Beam3** — tex `13291866458` · Stretch len 1 speed 0 · width 6.45 > 6.45 · length 27 · curve -16.2,16.2 · seg 200 · LE 0 Br 5 · transp 0:1, 0.474:0.95, 1:1 · color #ffffff · FaceCamera
- Beam **Beam** — tex `12991508490` · Stretch len 1 speed 0 · width 6.75 > 0 · length 30.213 · curve -20.25,13.6 · seg 200 · LE 0.5 Br 10 · transp 0:1, 0.474:0.95, 1:1 · color #ffffff · FaceCamera · Z -0.1
- Beam **Beam2** — tex `13291002805` · Stretch len 1 speed 0 · width 6.75 > 0 · length 30.213 · curve -20.35,13.5 · seg 200 · LE 0.5 Br 5 · transp 0:1, 0.474:0.95, 1:1 · color #ffffff · FaceCamera · Z 0.1
- Beam **Beam** — tex `12991508490` · Stretch len 1 speed 0 · width 6.45 > 6.45 · length 28.886 · curve -16.2,18.9 · seg 200 · LE 0 Br 0 · transp 0:1, 0.474:0.95, 1:1 · color #ffffff · FaceCamera · Z 1
- Beam **Beam2** — tex `13292295432` · Stretch len 1 speed 0 · width 5.4 > 5.4 · length 28.886 · curve -16.2,18.9 · seg 200 · LE 1 Br 25 · transp 0:1, 0.474:0.95, 1:1 · color #ffffff · FaceCamera · Z 1.1
- Beam **Beam** — tex `13292221548` · Stretch len 1 speed 0 · width 2.4 > 2.4 · length 28.886 · curve -16.2,18.9 · seg 200 · LE 0.5 Br 10 · transp 0:1, 0.474:0.95, 1:1 · color #ffffff · FaceCamera · Z 1.5


## WindUltDash

### WindUltDash
![[rvs_photo_0685.jpg|360]]
13 emitters · 13/13 one-shot (EmitCount) · ends about 1.8s

- **Main swirl effect (2)** ×2 @WindUltDash(Part 0.25,0.188,134.125) (2) — tex `8746501634` · VelPerp · LE 1 Br 5 · life 0.3..1.8 · EmitCount 7 · speed -100 · spread 30,30 · drag 5 · acc 0,0,300 · size 0:10±20, 0.1:65.516±20, 0.2:86.387±20, 0.3:98.975±20, 0.4:107.379±20, 0.5:113.269±20, 0.6:117.562±20, 0.7:120.873±20, 0.8:123.696±20, 0.9:126.528±20, 1:130±20, 1:130±20 · transp 0:1, 0.188:0.656, 0.666:1, 1:1 · color #4c4c4c · rot -360..360 · rotSpeed -250 · Z -1 · Locked · emitFace Front
- **Windsfr** @WindUltDash(Part 0.25,0.188,134.125) — tex `15602640682` · VelPerp · LE 1 · life 0.2..0.4 · EmitCount 10 · speed -10 · spread 15,15 · acc 0,0,10 · size 0:10±20, 0.1:65.516±20, 0.2:86.387±20, 0.3:98.975±20, 0.4:107.379±20, 0.5:113.269±20, 0.6:117.562±20, 0.7:120.873±20, 0.8:123.696±20, 0.9:126.528±20, 1:130±20, 1:130±20 · transp 0:0.831, 0.164:0.756, 1:1 · color #6f6f6f · rot -360..360 · rotSpeed -250 · Disc/Volume/Outward partial 0 · Locked · emitFace Front
- **Windsfr** @WindUltDash(Part 0.25,0.188,134.125) — tex `16877832428` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.2..0.4 · EmitCount 10 · speed -10 · spread 15,15 · drag 7 · acc 0,0,10 · size 0:10±20, 0.1:65.516±20, 0.2:86.387±20, 0.3:98.975±20, 0.4:107.379±20, 0.5:113.269±20, 0.6:117.562±20, 0.7:120.873±20, 0.8:123.696±20, 0.9:126.528±20, 1:130±20, 1:130±20 · transp 0:0.831, 0.164:0.756, 1:1 · color #6f6f6f · rot -360..360 · rotSpeed -250 · Disc/Volume/Outward partial 0 · Locked · emitFace Front
- **Windsfr** @WindUltDash(Part 0.25,0.188,134.125) — tex `108126894652583` · VelPerp · LE 1 · life 0.2..0.4 · EmitCount 10 · speed -10 · spread 15,15 · acc 0,0,10 · size 0:10±20, 0.1:65.516±20, 0.2:86.387±20, 0.3:98.975±20, 0.4:107.379±20, 0.5:113.269±20, 0.6:117.562±20, 0.7:120.873±20, 0.8:123.696±20, 0.9:126.528±20, 1:130±20, 1:130±20 · transp 0:0.831, 0.164:0.756, 1:1 · color #6f6f6f · rot -360..360 · rotSpeed -250 · Disc/Volume/Outward partial 0 · Locked · emitFace Front
- **Windsfr (2)** ×2 @WindUltDash(Part 0.25,0.188,134.125) (2) — tex `17006200673` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.2..0.4 · EmitCount 10 · speed -10 · spread 15,15 · drag 7 · acc 0,0,10 · size 0:10±20, 0.1:65.516±20, 0.2:86.387±20, 0.3:98.975±20, 0.4:107.379±20, 0.5:113.269±20, 0.6:117.562±20, 0.7:120.873±20, 0.8:123.696±20, 0.9:126.528±20, 1:130±20, 1:130±20 · transp 0.944 > 1 · color #6f6f6f · rot -360..360 · rotSpeed -250 · Disc/Volume/Outward partial 0 · Locked · emitFace Front
- **Windsfr** @WindUltDash(Part 0.25,0.188,134.125) — tex `124524993547748` (4x4 OneShot) · VelPerp · LE 1 Br 2 · life 0.2..0.4 · EmitCount 10 · speed -10 · spread 15,15 · drag 7 · acc 0,0,10 · size 0:10±20, 0.1:65.516±20, 0.2:86.387±20, 0.3:98.975±20, 0.4:107.379±20, 0.5:113.269±20, 0.6:117.562±20, 0.7:120.873±20, 0.8:123.696±20, 0.9:126.528±20, 1:130±20, 1:130±20 · transp 0.887 > 1 · color #6f6f6f · rot -360..360 · rotSpeed -250 · Disc/Volume/Outward partial 0 · Locked · emitFace Front
- **Windsfr** @WindUltDash(Part 0.25,0.188,134.125) — tex `139882555533361` · VelPerp · LE 1 · life 0.2..0.4 · EmitCount 10 · speed -10 · spread 15,15 · acc 0,0,10 · size 0:10±20, 0.1:65.516±20, 0.2:86.387±20, 0.3:98.975±20, 0.4:107.379±20, 0.5:113.269±20, 0.6:117.562±20, 0.7:120.873±20, 0.8:123.696±20, 0.9:126.528±20, 1:130±20, 1:130±20 · transp 0:0.831, 0.164:0.756, 1:1 · color #6f6f6f · rot -360..360 · rotSpeed -250 · Disc/Volume/Outward partial 0 · Locked · emitFace Front
- **smoke1** @WindUltDash(Part 0.25,0.188,134.125) — tex `98792625311685` · Facing · LE 0.5 LI 1 · life 0.3..1.8 · EmitCount 5 · speed 55 · spread 300,0 · drag 8 · acc 0,0,300 · size 0:10±20, 0.1:65.516±20, 0.2:86.387±20, 0.3:98.975±20, 0.4:107.379±20, 0.5:113.269±20, 0.6:117.562±20, 0.7:120.873±20, 0.8:123.696±20, 0.9:126.528±20, 1:130±20, 1:130±20 · transp 0:1, 0.5:0.931, 1:1 · color #b5b5b5 · rot -360..360 · Disc/Volume/Outward partial 5 · Locked · emitFace Front
- **smoke2** @WindUltDash(Part 0.25,0.188,134.125) — tex `13401485455` · Facing · LE 1 LI 1 · life 0.3..1.8 · EmitCount 5 · speed 55 · spread 300,0 · drag 8 · acc 0,0,300 · size 0:10±20, 0.1:65.516±20, 0.2:86.387±20, 0.3:98.975±20, 0.4:107.379±20, 0.5:113.269±20, 0.6:117.562±20, 0.7:120.873±20, 0.8:123.696±20, 0.9:126.528±20, 1:130±20, 1:130±20 · transp 0:1, 0.5:0.981, 1:1 · color #b5b5b5 · rot -360..360 · Disc/Volume/Outward partial 5 · Locked · emitFace Front
- **smoke3** @WindUltDash(Part 0.25,0.188,134.125) — tex `93245648535243` · Facing · LE 1 LI 1 · life 0.3..1.8 · EmitCount 5 · speed 55 · spread 300,0 · drag 8 · acc 0,0,300 · size 0:10±20, 0.1:65.516±20, 0.2:86.387±20, 0.3:98.975±20, 0.4:107.379±20, 0.5:113.269±20, 0.6:117.562±20, 0.7:120.873±20, 0.8:123.696±20, 0.9:126.528±20, 1:130±20, 1:130±20 · transp 0:1, 0.5:0.869, 1:1 · color #b5b5b5 · rot -360..360 · Disc/Volume/Outward partial 5 · Locked · emitFace Front
- **smoke4** @WindUltDash(Part 0.25,0.188,134.125) — tex `11355872735` (8x8 Loop 5..10fps) · Facing · LE 1 Br 0.1 · life 0.3..1.8 · EmitCount 5 · speed 55 · spread 300,0 · drag 8 · acc 0,0,300 · size 0:10±20, 0.1:65.516±20, 0.2:86.387±20, 0.3:98.975±20, 0.4:107.379±20, 0.5:113.269±20, 0.6:117.562±20, 0.7:120.873±20, 0.8:123.696±20, 0.9:126.528±20, 1:130±20, 1:130±20 · transp 0:1, 0.102:0.594, 0.499:0.525, 0.901:0.519, 1:1 · color #b5b5b5 · rot -360..360 · Z 1.1 · Disc/Volume/Outward partial 5 · Locked · emitFace Front

