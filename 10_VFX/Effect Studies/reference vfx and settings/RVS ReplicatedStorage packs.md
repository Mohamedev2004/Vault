---
aliases: []
tags: [roblox, vfx, particles, beams, reference, reverse-engineering, measured]
type: reference
last_updated: 2026-11-12
status: complete
---
# RVS ReplicatedStorage packs

Layer-by-layer settings read from `UNSORTED_OS_RESOURCES.rbxl` (Measured 2026-11-12). Part of [[reference vfx and settings]]: read that note first for the method and the shorthand.

Shorthand: `tex` = texture id (`rbxassetid://<id>`); `(4x4 OneShot)` = flipbook; Facing / VelPerp / VelPar = Orientation; LE = LightEmission, Br = Brightness, LI = LightInfluence; `a > b` = start > end, `t:v` lists = keypoints, `±e` = envelope; `EmitCount / delay / duration` = the EmitCount / EmitDelay / EmitDuration attributes; `Rate n (off)` = Enabled false; `Z` = ZOffset; `@Name` = the attachment or part that holds the layer; `×N` = N identical layers. Defaults are left out (spread 0, drag 0, acc 0, rotation 0, Z 0, Br 1, LI 0, Box emitter, not locked, TimeScale 1).


## Effects

### Effects
![[rvs_photo_0001.jpg|360]]
31 emitters, 6 meshes · 31/31 one-shot (EmitCount) · ends about 1.25s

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
- Mesh **Slash1** — SpecialMesh FileMesh mesh `11176699764` tex `none` scale 2.5,1,2.5 part #a3a2a5 Neon transp 1
- Mesh **Slash3** — SpecialMesh FileMesh mesh `11251510879` tex `none` scale 3.5,2,3.5 part #a3a2a5 Neon transp 1
- Mesh **Slash2** — SpecialMesh FileMesh mesh `11223218282` tex `none` scale 2.5,1.5,2.5 part #a3a2a5 Neon transp 1
- Mesh **Slash33** — SpecialMesh FileMesh mesh `6581340889` tex `none` scale 15,18.689,15 part #a3a2a5 Plastic transp 1
- Mesh **Slash22** — SpecialMesh FileMesh mesh `11326621393` tex `none` scale -2,1.25,-2 part #a3a2a5 Limestone transp 1
- Mesh **Slash11** — SpecialMesh FileMesh mesh `6581340889` tex `none` scale 12,18.689,12 part #a3a2a5 Plastic transp 1


## RANDOM AHH ASSETS

### RANDOM AHH ASSETS/Composite Sword
![[rvs_photo_0002.jpg|360]]
8 beams, 10 meshes

- Beam **Beam** — tex `none` · Stretch len 0.488 speed 1 · width 0.024 > 0.024 · length 0.071 · curve 0.488,0 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff · FaceCamera
- Beam **Beam** — tex `none` · Stretch len 0.488 speed 1 · width 0.024 > 0.024 · length 0.04 · curve 0.488,0 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff · FaceCamera
- Beam **Beam (2)** ×2 — tex `none` · Stretch len 0.488 speed 1 · width 0.024 > 0.024 · length 0.062 · curve 0.488,0 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff · FaceCamera
- Beam **Beam** — tex `none` · Stretch len 0.488 speed 1 · width 0.024 > 0.024 · length 0.325 · curve 0.488,0 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff · FaceCamera
- Beam **Beam** — tex `none` · Stretch len 0.488 speed 1 · width 0.024 > 0.024 · length 0.064 · curve 0.488,0 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff · FaceCamera
- Beam **Beam** — tex `none` · Stretch len 0.488 speed 1 · width 0.024 > 0.024 · length 0.104 · curve 0.488,0 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff · FaceCamera
- Beam **Beam** — tex `none` · Stretch len 0.488 speed 1 · width 0.024 > 0.024 · length 0.09 · curve 0.488,0 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff · FaceCamera
- Mesh **2** — mesh `11770637572` tex `none` size 0.787,0.552,0.085 Metal #e7e7ec transp 0
- Mesh **1** — mesh `11770636420` tex `none` size 0.681,0.498,0.085 Metal #e7e7ec transp 0
- Mesh **3** — mesh `11770638359` tex `none` size 0.964,0.609,0.085 Metal #e7e7ec transp 0
- Mesh **Handle** — mesh `11770625883` tex `none` size 2.73,0.686,0.303 Metal #635f62 transp 0
- Mesh **lol** — mesh `11770627713` tex `none` size 0.36,0.36,0.024 Metal #f5cd30 transp 0
- Mesh **4** — mesh `11770639270` tex `none` size 0.997,0.651,0.085 Metal #e7e7ec transp 0
- Mesh **5** — mesh `11770641383` tex `none` size 1.089,0.75,0.085 Metal #e7e7ec transp 0
- Mesh **6** — mesh `11770646755` tex `none` size 1.062,0.869,0.085 Metal #e7e7ec transp 0
- Mesh **8** — mesh `11770653776` tex `none` size 1.091,1.266,0.085 Metal #e7e7ec transp 0
- Mesh **7** — mesh `11770651430` tex `none` size 1.187,1.117,0.085 Metal #e7e7ec transp 0

### RANDOM AHH ASSETS/DMC5
![[rvs_photo_0003.jpg|360]]
27 emitters, 5 beams, 572 meshes, 1 highlights · 0/27 one-shot (EmitCount) · ends about 2s

- **Lightning (3)** ×3 @Cerberus Section(MeshPart 2.883,0.235,0.239) (3) — tex `8292983090` · VelPerp · LE 1 Br 100 · life 0.1 · Rate 50 · speed 0.1 · spread 370,370 · size 0.2 · transp 0:1, 0.4:0, 0.799:0, 1:1 · color #aa00ff · rot -360..360 · rotSpeed -10..10 · squash 2 · Locked
- **Lightning (3)** ×3 @Cerberus Section(MeshPart 2.883,0.235,0.239) (3) — tex `8292952047` · VelPerp · LE 1 Br 100 · life 0.1 · Rate 50 · speed 0.1 · spread 370,370 · size 0.6 · transp 0:1, 0.4:0, 0.799:0, 1:1 · color #aa00ff · rot -360..360 · rotSpeed -10..10 · squash 1 · Locked
- **LightningV2 (6)** ×6 @Cerberus Section(MeshPart 2.883,0.235,0.239) (6) — tex `243098098` · Facing · LE 1 · life 0.1 · Rate 50 · speed 0 · size 0:0, 0.503:1, 1:1 · transp 0 > 1 · color #55007f · rot 0..360 · Z 1 · Locked
- **Lightning (3)** ×3 @Cerberus Section(MeshPart 2.883,0.235,0.239) (3) — tex `8292950958` · VelPerp · LE 1 Br 100 · life 0.1 · Rate 50 · speed 0.1 · spread 370,370 · size 0.25 · transp 0:1, 0.4:0, 0.799:0, 1:1 · color #aa00ff · rot -360..360 · rotSpeed -10..10 · squash -1 · Locked
- **CircleP (2)** ×2 @Burn(MeshPart 2.758,0.317,0.367) (2) — tex `7474837624` · Facing · LE 1 LI 1 · life 1..2 · Rate 25 · speed 0.5 · spread 45,45 · acc 0,0.5,0 · size 0.05 > 0 · transp 0:1, 0.1:0, 1:0 · color #ffaa00 > #ff0000 · rot 0..360 · rotSpeed -360..360 · Z 1
- **FlamesP (2)** ×2 @Burn(MeshPart 2.758,0.317,0.367) (2) — tex `2360242557` · Facing · LE 1 LI 1 · life 0.25..0.5 · Rate 85 · speed 0.5 · spread 25,25 · acc 0,5,0 · size 0.5 > 0 · transp 0:1, 0.5:0.5, 1:1 · color #ffaa00 > #ff0000 · rot 0..360 · rotSpeed -180..180 · Z 1
- **SparksP (2)** ×2 @Burn(MeshPart 2.758,0.317,0.367) (2) — tex `7483357409` · Facing · LE 1 LI 1 · life 1..2 · Rate 15 · speed 0.15 · spread 45,45 · acc 0,0.5,0 · size 0.1 > 0 · transp 0:1, 0.1:0, 1:0 · color #ff5500 · rot 90 · Z 1
- **CircleP (3)** ×3 @InnerSword(MeshPart 4.542,0.08,0.64) (3) — tex `7474837624` · Facing · LE 1 LI 1 · life 1..2 · Rate 25 · speed 0.25 · spread 45,45 · acc 0,0.25,0 · size 0.025 > 0 · transp 0:1, 0.1:0, 1:0 · color #ffaa00 > #ff0000 · rot 0..360 · rotSpeed -360..360 · Z 0.5
- **SparksP (3)** ×3 @InnerSword(MeshPart 4.542,0.08,0.64) (3) — tex `7483357409` · Facing · LE 1 LI 1 · life 1..2 · Rate 15 · speed 0.075 · spread 45,45 · acc 0,0.25,0 · size 0.05 > 0 · transp 0:1, 0.1:0, 1:0 · color #ff5500 · rot 90 · Z 0.5
- Beam **Beam** — tex `none` · Stretch len 1 speed 1 · width 0.05 > 0.05 · length 0.525 · seg 10 · LE 0 LI 1 · transp 0.5 · color #55007f · FaceCamera
- Beam **Beam** — tex `none` · Stretch len 1 speed 1 · width 0.05 > 0.05 · length 0.405 · seg 10 · LE 0 LI 1 · transp 0.5 · color #55007f · FaceCamera
- Beam **Beam** — tex `none` · Stretch len 1 speed 1 · width 0.05 > 0.05 · length 0.528 · seg 10 · LE 0 LI 1 · transp 0.5 · color #ffffff · FaceCamera
- Beam **Beam** — tex `none` · Stretch len 1 speed 1 · width 0.05 > 0.05 · length 0.459 · seg 10 · LE 0 LI 1 · transp 0.5 · color #ffffff · FaceCamera
- Beam **Beam** — tex `none` · Stretch len 1 speed 1 · width 0.05 > 0.05 · length 0.543 · seg 10 · LE 0 LI 1 · transp 0.5 · color #ffffff · FaceCamera
- Mesh **Cerberus Section (3)** ×3 — mesh `9707673674` tex `9707682647` size 2.883,0.235,0.239 Metal #a3a2a5 transp 0
- Mesh **Cerberus Nunchuk (3)** ×3 — mesh `9707674809` tex `9707682647` size 2.325,0.465,0.443 Metal #a3a2a5 transp 0
- Mesh **Cerberus Ring** — mesh `9707675976` tex `9707682647` size 1.085,0.145,1.02 Metal #a3a2a5 transp 0
- Mesh **Cerberus Staff** — mesh `9707677575` tex `9707682647` size 8.062,0.252,0.264 Metal #a3a2a5 transp 0
- Mesh **Burn (2)** ×2 — mesh `9707673674` tex `none` size 2.758,0.317,0.367 Neon #d5733d transp 0.5
- Mesh **Ebony Gun** — mesh `10069785231` tex `9707687753` size 0.232,0.052,0.188 Metal #a3a2a5 transp 0
- Mesh **Ebony Gun** — mesh `10069783846` tex `9707687753` size 0.343,0.179,1.512 Metal #a3a2a5 transp 0
- Mesh **Ebony Gun** — mesh `10069782530` tex `9707687753` size 0.869,0.215,1.869 Metal #a3a2a5 transp 0
- Mesh **Ebony Clip (2)** ×2 — mesh `9712363108` tex `9707687753` size 0.779,0.108,0.379 Metal #a3a2a5 transp 0
- Mesh **Ivory Gun** — mesh `10069808449` tex `9707686601` size 0.234,0.05,0.122 Metal #a3a2a5 transp 0
- Mesh **Ivory Gun** — mesh `10069804186` tex `9707686601` size 0.884,0.216,1.87 Metal #a3a2a5 transp 0
- Mesh **Ivory Gun** — mesh `6732041257` tex `9707686601` size 0.176,0.321,1.483 Metal #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `9707655372` tex `9707713249` size 0.499,0.868,1.991 Metal #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `9707657370` tex `9707713249` size 0.483,0.51,1.947 Metal #a3a2a5 transp 0
- Mesh **MeshPart (2)** ×2 — mesh `9707658766` tex `9707713249` size 0.175,0.495,0.437 Metal #a3a2a5 transp 0
- Mesh **Chambers** — mesh `10069626820` tex `9714617290` size 0.339,0.335,0.394 Metal #a3a2a5 transp 0
- Mesh **Boollett** — mesh `10069628180` tex `9714617290` size 0.275,0.253,0.369 Metal #a3a2a5 transp 0
- Mesh **Hammer** — mesh `10069630612` tex `9714617290` size 0.248,0.074,0.215 Metal #a3a2a5 transp 0
- Mesh **Blueroes** — mesh `10069617486` tex `9714617290` size 0.955,0.293,2.275 Metal #a3a2a5 transp 0
- Mesh **Missile** — mesh `10069681106` tex `9712419302` size 0.38,1.067,1.173 Metal #a3a2a5 transp 0
- Mesh **DoorCLosed** — mesh `10069674942` tex `9712419302` size 0.315,1.29,1.358 Metal #a3a2a5 transp 1
- Mesh **DoorOPen** — mesh `10069672104` tex `9712419302` size 0.405,1.458,1.355 Metal #a3a2a5 transp 0
- Mesh **Strap** — mesh `10069684870` tex `9712419302` size 0.19,0.334,3.051 Fabric #a3a2a5 transp 0
- Mesh **Kalina1** — mesh `10069670711` tex `9712419302` size 2.284,1.726,9.623 Metal #a3a2a5 transp 0
- Mesh **Kalina Ann II** — mesh `10069711412` tex `9712419934` size 2.157,1.605,9.355 Metal #a3a2a5 transp 0
- (+74 more mesh variants: see effects.jsonl)
- Highlight — fill #48006c 0.5, outline #ffffff 1, Occluded

### RANDOM AHH ASSETS/DS Dante (neon)
![[rvs_photo_0004.jpg|360]]
12 emitters, 8 meshes · 0/12 one-shot (EmitCount) · ends about 2s

- **CircleP (6)** ×6 @InnerSword(MeshPart 4.542,0.08,0.64) (3),  @InnerSword(MeshPart 4.542,0.105,0.649) (3) — tex `7474837624` · Facing · LE 1 LI 1 · life 1..2 · Rate 25 · speed 0.25 · spread 45,45 · acc 0,0.25,0 · size 0.025 > 0 · transp 0:1, 0.1:0, 1:0 · color #ffaa00 > #ff0000 · rot 0..360 · rotSpeed -360..360 · Z 0.5
- **SparksP (6)** ×6 @InnerSword(MeshPart 4.542,0.08,0.64) (3),  @InnerSword(MeshPart 4.542,0.105,0.649) (3) — tex `7483357409` · Facing · LE 1 LI 1 · life 1..2 · Rate 15 · speed 0.075 · spread 45,45 · acc 0,0.25,0 · size 0.05 > 0 · transp 0:1, 0.1:0, 1:0 · color #ff5500 · rot 90 · Z 0.5
- Mesh **LeftBlade** — mesh `9987929077` tex `9707684766` size 5.302,0.083,0.409 Metal #a3a2a5 transp 0
- Mesh **LeftJaw** — mesh `9987930534` tex `9707684766` size 5.07,0.328,0.558 Slate #a3a2a5 transp 0
- Mesh **RightBlade** — mesh `9987929829` tex `9707684766` size 5.302,0.083,0.409 Metal #a3a2a5 transp 0
- Mesh **RightJaw** — mesh `9987931697` tex `9707684766` size 5.048,0.397,0.607 Slate #a3a2a5 transp 0
- Mesh **DanteHandle** — mesh `9987933921` tex `9707684766` size 2.407,0.61,1.45 Slate #a3a2a5 transp 0
- Mesh **Gem** — mesh `9987803331` tex `9707684766` size 0.435,0.15,0.233 Glass #ff0000 transp 0
- Mesh **InnerSword** — mesh `9986899522` tex `none` size 4.542,0.08,0.64 Neon #aa5500 transp 0
- Mesh **InnerSword** — mesh `9986899522` tex `9707683708` size 4.542,0.105,0.649 ForceField #ff0000 transp 0

### RANDOM AHH ASSETS/Hololive (Yes, really)
![[rvs_photo_0005.jpg|360]]
3 trails, 3 meshes

- Trail **red** — tex `1470871817` · Stretch len 1 · life 0.29 · width 1.779 · widthScale 1 · minLen 0.1 · LE 1 · transp 0:0.487, 0.857:0.981, 1:1 · color #ff0000
- Trail **tursioquosue** — tex `1470871817` · Stretch len 1 · life 0.29 · width 1.484 · widthScale 1 · minLen 0.1 · LE 1 · transp 0:0.487, 0.857:0.981, 1:1 · color #00dea3
- Trail **yellow** — tex `1470871817` · Stretch len 1 · life 0.29 · width 1.485 · widthScale 1 · minLen 0.1 · LE 1 · transp 0:0.487, 0.857:0.981, 1:1 · color #ffff00
- Mesh **MeshPart** — mesh `9155155418` tex `9158322582` size 4.217,7.093,0.176 Metal #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `9158334762` tex `9158320954` size 3.684,2.814,0.601 Marble #a3a2a5 transp 0
- Mesh **NewKiaraSword** — mesh `9158338876` tex `9158320954` size 1.72,5.365,0.307 Marble #a3a2a5 transp 0

### RANDOM AHH ASSETS/JJK
![[rvs_photo_0006.jpg|360]]
2 beams, 10 meshes

- Beam **Beam** — tex `3029306948` · Stretch len 1 speed 0 · width 1 > 1 · length 0.723 · seg 1 · LE 0 LI 1 · transp 0 · color #000000 · FaceCamera
- Beam **Beam** — tex `3029306948` · Stretch len 1 speed 0 · width 1 > 1 · length 0.732 · seg 1 · LE 0 LI 1 · transp 0 · color #000000 · FaceCamera
- Mesh **hiten** — mesh `14993267527` tex `14946829273` size 1.602,9.87,0.457 Marble #a3a2a5 transp 0
- Mesh **kamutoke** — mesh `14993445442` tex `14993320194` size 1.038,3.95,1.371 Marble #a3a2a5 transp 0
- Mesh **cleaver** — mesh `14708725617` tex `14708742370` size 0.261,3.66,0.783 Plastic #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `14436677222` tex `14436623513` size 0.316,2.658,0.695 Cobblestone #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `14689102399` tex `14689110016` size 2.215,7.425,0.197 Marble #a3a2a5 transp 0
- Mesh **Split Soul Katana** — mesh `14708878096` tex `14030660769` size 0.145,0.66,5.545 Cobblestone #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `14708868938` tex `14708869191` size 0.582,1.008,0.836 Plastic #a3a2a5 transp 0
- Mesh **Mid** — mesh `14707842147` tex `14653903515` size 4.174,0.263,0.27 Ice #a3a2a5 transp 0
- Mesh **End1** — mesh `14707844254` tex `14653903515` size 0.256,0.257,4.038 Ice #a3a2a5 transp 0
- Mesh **End2** — mesh `14707844254` tex `14653903515` size 0.256,0.257,4.038 Plastic #a3a2a5 transp 0

### RANDOM AHH ASSETS/John Sekiro
![[rvs_photo_0007.jpg|360]]
2 beams, 9 meshes

- Beam **Beam1** — tex `2653654344` · Stretch len 1.5 speed 1 · width 1 > 3 · length 2.135 · curve 0,-1 · seg 10 · LE 0 LI 1 · transp 0 · color #f8d96d
- Beam **Beam1** — tex `2653654344` · Stretch len 1.5 speed 1 · width 1 > 3 · length 2.224 · curve 0,-1 · seg 10 · LE 0 LI 1 · transp 0 · color #f8d96d
- Mesh **3** — mesh `9712321383` tex `none` size 0.75,0.489,0.228 Plastic #957977 transp 0
- Mesh **2** — mesh `9712320837` tex `none` size 0.816,2.318,0.269 Plastic #957977 transp 0
- Mesh **1** — mesh `9712320252` tex `none` size 0.731,2.729,0.286 Plastic #957977 transp 0
- Mesh **Base** — mesh `9712322394` tex `none` size 3.119,1.51,1.981 Plastic #957977 transp 0
- Mesh **Yamato (2)** ×2 — mesh `9566978520` tex `9566906900` size 0.416,0.529,5.636 Marble #a3a2a5 transp 0
- Mesh **Hair** — mesh `8919502886` tex `8919454539` size 1.867,2.078,2.318 Salt #a3a2a5 transp 0
- Mesh **Yamato Sheath** — mesh `9566961298` tex `9566906900` size 0.225,0.547,4.46 Pebble #a3a2a5 transp 0
- Mesh **Head** — SpecialMesh Head mesh `-` tex `none` scale 1.25,1.25,1.25 part #eab892 Plastic transp 0

### RANDOM AHH ASSETS/Model#2
![[rvs_photo_0008.jpg|360]]
6 emitters, 3 meshes · 0/6 one-shot (EmitCount) · ends about 0.1s

- **Lightning (2)** ×2 @MeshPart(MeshPart 0.857,0.182,2.756) (2) — tex `8292983090` · VelPerp · LE 1 Br 100 · life 0.1 · Rate 50 · speed 0.1 · spread 370,370 · size 0.4 · transp 0:1, 0.4:0, 0.799:0, 1:1 · color #aa00ff · rot -360..360 · rotSpeed -10..10 · squash 2 · Locked
- **Lightning (2)** ×2 @MeshPart(MeshPart 0.857,0.182,2.756) (2) — tex `8292952047` · VelPerp · LE 1 Br 100 · life 0.1 · Rate 50 · speed 0.1 · spread 370,370 · size 0.6 · transp 0:1, 0.4:0, 0.799:0, 1:1 · color #aa00ff · rot -360..360 · rotSpeed -10..10 · squash 1 · Locked
- **Lightning (2)** ×2 @MeshPart(MeshPart 0.857,0.182,2.756) (2) — tex `8292950958` · VelPerp · LE 1 Br 100 · life 0.1 · Rate 50 · speed 0.1 · spread 370,370 · size 0.5 · transp 0:1, 0.4:0, 0.799:0, 1:1 · color #aa00ff · rot -360..360 · rotSpeed -10..10 · squash -1 · Locked
- Mesh **MeshPart** — mesh `10387314036` tex `none` size 0.857,0.182,2.756 Neon #7c59b1 transp 0
- Mesh **MeshPart** — mesh `10387314036` tex `10379125984` size 0.857,0.182,2.756 ForceField #7b007b transp 0
- Mesh **MeshPart** — mesh `10379109413` tex `10379125984` size 1.155,0.484,8.903 Plastic #a3a2a5 transp 0

### RANDOM AHH ASSETS/Model#3
![[rvs_photo_0009.jpg|360]]
6 emitters, 3 meshes, 1 lights · 0/6 one-shot (EmitCount) · ends about 1s

- **Specs** @idk lol tesa;(Part 3.923,5.766,1.599) — tex `8030760338` · Facing · LE 0 Br 4 · life 0.85..1 · Rate 30 · speed 5..10 · spread -30,30 · size 0:0, 0.167:0.875±0.438, 1:0 · transp 0 · color #fd8636 > #fec22c
- **Stuff** @idk lol tesa;(Part 3.923,5.766,1.599) — tex `8271975883` · Facing · LE 0 Br 4 · life 0.85..1 · Rate 20 · speed 5..10 · size 0:0, 0.5:0.313±0.313, 1:0 · transp 0 · color #fda540 · squash 1
- **Shards** @idk lol tesa;(Part 3.923,5.766,1.599) — tex `8708744804` · VelPar · LE 0 Br 4 · life 0.35..0.45 · Rate 75 · speed 15.08..22.621 · spread -36.5,-36.5 · drag 2.25 · acc 0,11.31,0 · size 0 · transp 0 · color #fc812b > #fec66a · rot -90 · Z -1.508 · squash 1
- **Ground** @idk lol tesa;(Part 3.923,5.766,1.599) — tex `8708744804` · VelPar · LE 0 Br 4 · life 0.3..0.4 · Rate 75 · speed 15.08..22.621 · spread -68.5,68.5 · drag 2.5 · acc 0,15.08,0 · size 0:0, 0.16:1.555±0.471, 1:0 · transp 0 · color #fc812b > #fec66a · rot -90 · Z -1.508 · squash 1
- **Ground1** @idk lol tesa;(Part 3.923,5.766,1.599) — tex `8618373035` · VelPerp · LE 0 Br 4 · life 0.5..0.6 · Rate 50 · speed 0.01 · size 0 > 4±0.938 · transp 0:1, 0.221:0, 0.547:0, 1:1 · color #fc812b > #fec66a · rot -360..360 · rotSpeed 500..800
- **Gradient** @idk lol tesa;(Part 3.923,5.766,1.599) — tex `8030746658` · VelPerp · LE 0 Br 4 · life 0.6 · Rate 3 · speed 0.014 · size 0 > 7.963 · transp 0:1, 0.578:0.738, 1:1 · color #fda24d · rot -360..360 · rotSpeed 500..800
- Mesh **bruh capek xdxd** — mesh `4647710648` tex `none` size 60.956,4.353,25.183 Neon #da8541 transp 0
- Mesh **Top part** — mesh `7229390854` tex `none` size 16.863,0.141,37.204 Neon #da8541 transp 0
- Mesh **amjayhahah** — mesh `437347603` tex `none` size 5.29,10.989,29.028 Neon #ffb000 transp 0
- PointLight **PointLight** — #fd9944 brightness 2 range 10

### RANDOM AHH ASSETS/Model#5
![[rvs_photo_0010.jpg|360]]
2 trails, 2 meshes

- Trail **Trail (2)** ×2 — tex `1470871817` · Stretch len 1 · life 0.29 · widthScale 1 · minLen 0.1 · LE 1 · transp 0:0.487, 0.857:0.981, 1:1 · color #bcbcbc
- Mesh **Hour Sword** — mesh `9706333288` tex `9706315635` size 4.595,0.393,1.817 Metal #a3a2a5 transp 0
- Mesh **Minute Sword** — mesh `9706335231` tex `9706315635` size 5.955,0.465,1.156 Metal #a3a2a5 transp 0

### RANDOM AHH ASSETS/Murasama SHeathed
![[rvs_photo_0011.jpg|360]]
5 emitters, 10 meshes · 0/5 one-shot (EmitCount) · ends about 0.1s

- **Lightning** @LightningPart(Part 0.039,0.658,4.32) — tex `8292983090` · VelPerp · LE 1 Br 100 · life 0.1 · Rate 50 · speed 0.1 · spread 370,370 · size 0.2 · transp 0:1, 0.4:0, 0.799:0, 1:1 · color #aa0000 · rot -360..360 · rotSpeed -10..10 · squash 2 · Locked
- **Lightning** @LightningPart(Part 0.039,0.658,4.32) — tex `8292952047` · VelPerp · LE 1 Br 100 · life 0.1 · Rate 50 · speed 0.1 · spread 370,370 · size 0.6 · transp 0:1, 0.4:0, 0.799:0, 1:1 · color #aa0000 · rot -360..360 · rotSpeed -10..10 · squash 1 · Locked
- **Lightning** @LightningPart(Part 0.039,0.658,4.32) — tex `8292950958` · VelPerp · LE 1 Br 100 · life 0.1 · Rate 50 · speed 0.1 · spread 370,370 · size 0.25 · transp 0:1, 0.4:0, 0.799:0, 1:1 · color #aa0000 · rot -360..360 · rotSpeed -10..10 · squash -1 · Locked
- **LightningV2 (2)** ×2 @LightningPart(Part 0.039,0.658,4.32) (2) — tex `243098098` · Facing · LE 1 · life 0.1 · Rate 50 · speed 0 · size 0:0, 0.503:1, 1:1 · transp 0 > 1 · color #550000 · rot 0..360 · Z 1 · Locked
- Mesh **Murasama** — mesh `10112029383` tex `none` size 0.416,0.555,5.575 Plastic #a3a2a5 transp 0
- Mesh **Murasam Sheath** — mesh `10112030857` tex `none` size 0.315,1.006,4.334 Plastic #a3a2a5 transp 0
- Mesh **Sheathjoint** — mesh `10112020744` tex `none` size 0.203,0.103,0.098 Plastic #a3a2a5 transp 0
- Mesh **Arm3, Arm2** ×2 — mesh `10112018258` tex `none` size 0.091,0.267,0.782 Plastic #a3a2a5 transp 0
- Mesh **Arm4, Arm1** ×2 — mesh `10112017536` tex `none` size 0.091,0.267,0.782 Plastic #a3a2a5 transp 0
- Mesh **Ballconnector** — mesh `10112022233` tex `none` size 0.116,0.116,0.092 Plastic #a3a2a5 transp 0
- Mesh **BallJOint** — mesh `10112016119` tex `none` size 0.186,0.209,0.212 Plastic #a3a2a5 transp 0
- Mesh **Connector** — mesh `10112026887` tex `none` size 0.219,0.142,0.093 Plastic #a3a2a5 transp 0

### RANDOM AHH ASSETS/Musou No HItotachi
![[rvs_photo_0012.jpg|360]]
6 emitters, 20 meshes · 0/6 one-shot (EmitCount) · ends about 0.1s

- **Lightning (2)** ×2 @MeshPart(MeshPart 0.989,0.145,3.925) (2) — tex `8292950958` · VelPerp · LE 1 Br 100 · life 0.1 · Rate 50 · speed 0.1 · spread 370,370 · size 0.5 · transp 0:1, 0.4:0, 0.799:0, 1:1 · color #aa00ff · rot -360..360 · rotSpeed -10..10 · squash -1
- **Lightning (2)** ×2 @MeshPart(MeshPart 0.989,0.145,3.925) (2) — tex `8292983090` · VelPerp · LE 1 Br 100 · life 0.1 · Rate 50 · speed 0.1 · spread 370,370 · size 0.4 · transp 0:1, 0.4:0, 0.799:0, 1:1 · color #aa00ff · rot -360..360 · rotSpeed -10..10 · squash 2
- **Lightning (2)** ×2 @MeshPart(MeshPart 0.989,0.145,3.925) (2) — tex `8292952047` · VelPerp · LE 1 Br 100 · life 0.1 · Rate 50 · speed 0.1 · spread 370,370 · size 0.6 · transp 0:1, 0.4:0, 0.799:0, 1:1 · color #aa00ff · rot -360..360 · rotSpeed -10..10 · squash 1
- Mesh **MeshPart** — mesh `10379156861` tex `10379128989` size 1.183,0.5,5.787 Marble #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10379158135` tex `none` size 0.338,0.199,0.45 Neon #7c59b1 transp 0
- Mesh **MeshPart** — mesh `10379159642` tex `none` size 0.989,0.145,3.925 Neon #7c59b1 transp 0.5
- Mesh **MeshPart** — mesh `10379159642` tex `none` size 1.009,0.145,3.925 Neon #7c59b1 transp 0.5
- Mesh **MeshPart** — mesh `10379158135` tex `none` size 0.353,0.202,0.455 Neon #7c59b1 transp 0
- Mesh **MeshPart** — mesh `10379159642` tex `10379128989` size 0.989,0.145,3.925 ForceField #592259 transp 0.5
- Mesh **MeshPart** — mesh `10379158135` tex `10379128989` size 0.353,0.202,0.455 ForceField #592259 transp 0
- Mesh **MeshPart** — mesh `6651039721` tex `none` size 0.003,0.041,0.062 Neon #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `6651039721` tex `none` size 0.005,0.03,0.063 Neon #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `6651039721` tex `none` size 0.008,0.063,0.11 Neon #a3a2a5 transp 0
- Mesh **MeshPart (2)** ×2 — mesh `6651039721` tex `none` size 0.03,0.024,0.096 Neon #a3a2a5 transp 0
- Mesh **MeshPart (2)** ×2 — mesh `6651039721` tex `none` size 0.021,0.023,0.097 Neon #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `6651039721` tex `none` size 0.006,0.064,0.112 Neon #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `6651039721` tex `none` size 0.003,0.042,0.062 Neon #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `6651039721` tex `none` size 0.004,0.031,0.062 Neon #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `6651039721` tex `none` size 0.014,0.075,0.15 Neon #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `6651039721` tex `none` size 0.018,0.077,0.15 Neon #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `6651039721` tex `none` size 0.026,0.157,0.057 Neon #a3a2a5 transp 0

### RANDOM AHH ASSETS/Mythra Sword Open
![[rvs_photo_0013.jpg|360]]
6 emitters, 17 meshes · 0/6 one-shot (EmitCount) · ends about 0.7s

- **Glow (6)** ×6 @3 parents — tex `243660373` · Facing · LE 1 · life 0.7 · Rate 3 · speed 0 · size 2 > 5 · transp 0:1, 0.5:0.5, 1:1 · color #aaff7f · Locked
- Mesh **SwordOPen** — mesh `9949758455` tex `9949781312` size 1.853,6.04,0.401 Metal #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `753312090` tex `none` size 1.886,0.003,0.57 Neon #8aab85 transp 0
- Mesh **Blade** — mesh `753312090` tex `none` size 5.237,0.02,1.503 Neon #8aab85 transp 0
- Mesh **MeshPart** — mesh `753312090` tex `none` size 1.912,0.004,0.57 Neon #8aab85 transp 0
- Mesh **Blade** — mesh `753312090` tex `none` size 5.237,0.02,1.503 ForceField #00ff00 transp 0
- Mesh **MeshPart** — mesh `753312090` tex `none` size 1.912,0.004,0.57 ForceField #00ff00 transp 0
- Mesh **MeshPart** — mesh `753312090` tex `none` size 1.886,0.003,0.57 ForceField #00ff00 transp 0
- Mesh **MeshPart** — mesh `9950301344` tex `none` size 0.319,0.809,0.418 Neon #12eed4 transp 0
- Mesh **MeshPart (4)** ×4 — mesh `753312090` tex `none` size 0.064,0.004,0.907 Neon #12eed4 transp 0
- Mesh **MeshPart (2)** ×2 — mesh `9950301344` tex `none` size 0.234,0.778,0.088 Neon #12eed4 transp 0
- Mesh **MeshPart** — mesh `9950267579` tex `none` size 0.181,0.353,0.247 Neon #12eed4 transp 0
- Mesh **MeshPart** — mesh `9950301344` tex `none` size 0.234,0.778,0.07 Neon #12eed4 transp 0
- Mesh **MeshPart** — mesh `9951152009` tex `none` size 0.172,0.218,0.33 Neon #12eed4 transp 0

### RANDOM AHH ASSETS/OP
![[rvs_photo_0014.jpg|360]]
1 trails, 19 meshes

- Trail **Trail** — tex `1470871817` · Stretch len 1 · life 0.29 · width 4.559 · widthScale 1 · minLen 0.1 · LE 0.1 · transp 0:0.487, 0.857:0.981, 1:1 · color #000000
- Mesh **MeshPart** — mesh `10450335143` tex `none` size 0.146,0.293,4.483 Plastic #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10450325007` tex `none` size 0.396,0.498,5.817 Plastic #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10450564674` tex `none` size 0.374,0.497,5.559 Plastic #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10450562621` tex `none` size 0.126,0.254,4.24 Plastic #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10450559912` tex `none` size 0.421,0.524,5.713 Plastic #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10450557686` tex `none` size 0.209,0.292,4.374 Plastic #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10410040246` tex `7317846845` size 0.807,0.97,0.258 Plastic #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10410035240` tex `7317846845` size 0.904,1.052,5.897 Plastic #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10410030419` tex `7317846845` size 0.408,0.645,7.762 Plastic #a3a2a5 transp 0
- Mesh **Blade1** — mesh `10357217213` tex `10357217404` size 0.759,5.6,10.052 Metal #a3a2a5 transp 0
- Mesh **Blade2** — mesh `10357223877` tex `10357224237` size 4.845,4.279,3.393 Fabric #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10690230508` tex `none` size 0.166,0.234,0.167 Metal #efb838 transp 0
- Mesh **MeshPart** — mesh `10472317287` tex `none` size 0.894,0.549,6.095 Plastic #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10472360315` tex `none` size 0.162,0.382,4.838 Plastic #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10472304619` tex `none` size 0.125,0.45,4.797 Plastic #a3a2a5 transp 0
- Mesh **MeshPart** — mesh `10472303019` tex `none` size 1.052,0.566,6.638 Plastic #a3a2a5 transp 0
- Mesh **Bisento** — mesh `10544422246` tex `10544439478` size 1.926,0.668,17.097 Marble #a3a2a5 transp 0
- Mesh **Yoru** — mesh `10544239303` tex `10544254266` size 4.313,7.806,0.316 Metal #a3a2a5 transp 0
- Mesh **Mogura** — mesh `10668177467` tex `10668291152` size 1.576,0.355,10.065 Marble #a3a2a5 transp 0

### RANDOM AHH ASSETS/Pyra Sword Open
![[rvs_photo_0015.jpg|360]]
30 emitters, 13 meshes · 0/30 one-shot (EmitCount) · ends about 2s

- **SparksP (10)** ×10 @4 parents — tex `7483357409` · Facing · LE 1 LI 1 · life 1..2 · Rate 15 · speed 0.15 · spread 45,45 · acc 0,0.5,0 · size 0.1 > 0 · transp 0:1, 0.1:0, 1:0 · color #ff5500 · rot 90 · Z 1
- **FlamesP (10)** ×10 @4 parents — tex `2360242557` · Facing · LE 1 LI 1 · life 0.25..0.5 · Rate 85 · speed 0.5 · spread 25,25 · acc 0,5,0 · size 0.5 > 0 · transp 0:1, 0.5:0.5, 1:1 · color #ffaa00 > #ff0000 · rot 0..360 · rotSpeed -180..180 · Z 1
- **CircleP (10)** ×10 @4 parents — tex `7474837624` · Facing · LE 1 LI 1 · life 1..2 · Rate 25 · speed 0.5 · spread 45,45 · acc 0,0.5,0 · size 0.05 > 0 · transp 0:1, 0.1:0, 1:0 · color #ffaa00 > #ff0000 · rot 0..360 · rotSpeed -360..360 · Z 1
- Mesh **Sword OPen** — mesh `9950564621` tex `9949789148` size 1.98,6.112,0.36 Metal #a3a2a5 transp 0
- Mesh **Blade** — mesh `753312090` tex `none` size 5.839,0.009,1.019 Neon #b97e00 transp 0
- Mesh **MeshPart** — mesh `753312090` tex `none` size 2.483,0.016,1.59 Neon #b97e00 transp 0
- Mesh **MeshPart** — mesh `753312090` tex `none` size 1.339,0.009,0.45 Neon #b97e00 transp 0
- Mesh **MeshPart** — mesh `753312090` tex `none` size 1.782,0.011,0.608 Neon #b97e00 transp 0
- Mesh **MeshPart** — mesh `753312090` tex `none` size 1.358,0.009,0.464 Neon #b97e00 transp 0
- Mesh **Blade** — mesh `753312090` tex `none` size 5.839,0.009,1.019 ForceField #c4281c transp 0
- Mesh **MeshPart** — mesh `753312090` tex `none` size 2.483,0.016,1.59 ForceField #c4281c transp 0
- Mesh **MeshPart** — mesh `753312090` tex `none` size 1.358,0.009,0.464 ForceField #c4281c transp 0
- Mesh **MeshPart** — mesh `753312090` tex `none` size 1.339,0.009,0.45 ForceField #c4281c transp 0
- Mesh **MeshPart** — mesh `753312090` tex `none` size 1.782,0.011,0.608 ForceField #c4281c transp 0
- Mesh **MeshPart (2)** ×2 — mesh `9950267579` tex `none` size 0.183,0.358,0.251 Neon #12eed4 transp 0

### RANDOM AHH ASSETS/Shikai
![[rvs_photo_0016.jpg|360]]
6 beams, 8 meshes

- Beam **Beam** — tex `12112904561` · Static len 0.638 speed 0 · width 0.543 > 0.543 · length 0.024 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff
- Beam **Beam** — tex `12112904561` · Static len 0.638 speed 0 · width 0.606 > 0.638 · length 0.014 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff
- Beam **Beam** — tex `12112904561` · Static len 0.638 speed 0 · width 0.69 > 0.69 · length 0.006 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff
- Beam **Beam** — tex `12112904561` · Static len 0.638 speed 0 · width 0.734 > 0.766 · length 0.003 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff
- Beam **Beam** — tex `12112904561` · Static len 0.638 speed 0 · width 0.479 > 0.479 · length 0.011 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff
- Beam **Beam** — tex `12112904561` · Stretch len 0.638 speed 0 · width 0.447 > 0.447 · length 0.021 · seg 10 · LE 0 LI 1 · transp 0 · color #ffffff
- Mesh **Head** — SpecialMesh Head mesh `-` tex `none` scale 1.25,1.25,1.25 part #a3a2a5 Plastic transp 0
- Mesh **7** — mesh `12112773644` tex `12112773730` size 0.097,1.987,0.918 Marble #a3a2a5 transp 0
- Mesh **3** — mesh `12112754621` tex `12112754731` size 0.169,0.962,0.615 Marble #a3a2a5 transp 0
- Mesh **4** — mesh `12112768320` tex `12112768449` size 0.169,1.061,0.698 Marble #a3a2a5 transp 0
- Mesh **5** — mesh `12112770137` tex `12112770258` size 0.169,1.152,0.726 Marble #a3a2a5 transp 0
- Mesh **6** — mesh `12112771950` tex `12112772024` size 0.169,1.221,0.792 Marble #a3a2a5 transp 0
- Mesh **2** — mesh `12112752248` tex `12112752385` size 0.169,0.868,0.616 Marble #a3a2a5 transp 0
- Mesh **1** — mesh `12112751091` tex `12112751197` size 0.313,0.803,2.34 Marble #a3a2a5 transp 0


## saythrt's Mega Pack

### saythrt's Mega Pack
![[rvs_photo_0017.jpg|360]]
30 emitters, 4 beams, 1 trails, 226 meshes, 1 highlights, 3 sounds · 15/30 one-shot (EmitCount) · beats 0s×29, 0.05s×1 · ends about 4.3s

- **ParticleEmitter (5)** ×5 @Attachment (5) — tex `5234388158` · Facing · LE 1 Br 0.1 · life 1..1.5 · Rate 12 · speed 0.001 · size 1.5 · transp 0:1, 0.5:0.4, 1:1 · color #ff4043 · rot 45 · Locked
- **ParticleEmitter (4)** ×4 @Attachmen2 (2),  @Attachment1 (2) — tex `5234388158` · Facing · LE 1 Br 0.1 · life 1..1.5 · Rate 12 · speed 0.001 · size 0.75 · transp 0:1, 0.5:0.4, 1:1 · color #ff4043 · rot 45 · Locked
- **Triangle** @ChromaticScript(Part 6,0.75,6) — tex `5561954395` · Facing · LE 0 LI 1 · life 1.6 · EmitCount 0, Rate 7 · speed 7 · acc 0,3,0 · size 0.35 · transp 0:0, 0.291:0.125, 0.633:0.347, 0.86:0.679, 0.975:0.883, 1:1 · color #000080 · rot -360..360 · rotSpeed -60..60 · Box/Surface/Outward
- **Circle** @ChromaticScript(Part 6,0.75,6) — tex `6631155345` · Facing · LE 0 LI 1 · life 1.6 · EmitCount 0, Rate 7 · speed 7 · acc 0,3,0 · size 0.35 · transp 0:0, 0.291:0.125, 0.633:0.347, 0.86:0.679, 0.975:0.883, 1:1 · color #00ff00 · rot -360..360 · rotSpeed -60..60 · Box/Surface/Outward
- **Square** @ChromaticScript(Part 6,0.75,6) — tex `5234388158` · Facing · LE 0 LI 1 · life 1.6 · EmitCount 0, Rate 7 · speed 7 · acc 0,3,0 · size 0.35 · transp 0:0, 0.291:0.125, 0.633:0.347, 0.86:0.679, 0.975:0.883, 1:1 · color #ff7f7f · rot -360..360 · rotSpeed -60..60 · Box/Surface/Outward
- **Red** @EmitScript(Part 3,3,3) — tex `5234388158` · Facing · LE 0 LI 1 · life 1 · EmitCount 20, Rate 0 · speed 12..19 · spread 360,-360 · acc 0,-36,0 · size 0.25 · transp 0:0, 0.291:0.125, 0.633:0.347, 0.86:0.679, 0.975:0.883, 1:1 · color #ff0000 · rot -360..360 · rotSpeed -20..20 · Sphere/Surface/Outward
- **Green** @EmitScript(Part 3,3,3) — tex `6631155345` · Facing · LE 0 LI 1 · life 1 · EmitCount 20, Rate 0 · speed 12..19 · spread 360,-360 · acc 0,-36,0 · size 0.25 · transp 0:0, 0.291:0.125, 0.633:0.347, 0.86:0.679, 0.975:0.883, 1:1 · color #00ff00 · rot -360..360 · rotSpeed -20..20 · Sphere/Surface/Outward
- **Blue** @EmitScript(Part 3,3,3) — tex `5561954395` · Facing · LE 0 LI 1 · life 1 · EmitCount 20, Rate 0 · speed 12..19 · spread 360,-360 · acc 0,-36,0 · size 0.25 · transp 0:0, 0.291:0.125, 0.633:0.347, 0.86:0.679, 0.975:0.883, 1:1 · color #0000ff · rot -360..360 · rotSpeed -20..20 · Sphere/Surface/Outward
- **ParticleEmitter** @Attachment2.5 — tex `5234388158` · Facing · LE 1 Br 0.1 · life 1.5..2.25 · delay 0.05, duration 2, Rate 12 (off) · speed 0.001 · size 0.35 · transp 0:1, 0.5:0.4, 1:1 · color #ff4043 · rot 45 · Locked
- **Circle** @TimescaleVisualizer(Part 1,1,1) — tex `6631155345` · Facing · LE 0 Br 3 · life 0.4..0.6 · EmitCount 0, Rate 66 · speed 9 · size 0.1 · transp 0:1, 0.125:0, 1:1 · color #00ff00 · rot -360..360 · rotSpeed -60..60 · Sphere/Surface/Inward
- **Square** @TimescaleVisualizer(Part 1,1,1) — tex `5234388158` · Facing · LE 0 Br 3 · life 0.4..0.6 · EmitCount 0, Rate 66 · speed 9 · size 0.1 · transp 0:1, 0.125:0, 1:1 · color #ff0000 · rot -360..360 · rotSpeed -60..60 · Sphere/Surface/Inward
- **Triangle** @TimescaleVisualizer(Part 1,1,1) — tex `5561954395` · Facing · LE 0 Br 3 · life 0.4..0.6 · EmitCount 0, Rate 66 · speed 9 · size 0.1 · transp 0:1, 0.125:0, 1:1 · color #0000ff · rot -360..360 · rotSpeed -60..60 · Sphere/Surface/Inward
- **Circle** @Attachment — tex `6631155345` · Facing · LE 0 LI 1 · life 2 · EmitCount 0, Rate 12 · speed 7.5 · size 0.2 · transp 0:1, 0.05:0.35, 0.135:0.1, 1:0 · color #00ff00 · rot -360..360 · rotSpeed -60..60 · Box/Surface/Outward
- **Square** @Attachment — tex `5234388158` · Facing · LE 0 LI 1 · life 2 · EmitCount 0, Rate 12 · speed 7.5 · size 0.2 · transp 0:1, 0.05:0.35, 0.135:0.1, 1:0 · color #ff0000 · rot -360..360 · rotSpeed -60..60 · Box/Surface/Outward
- **Triangle** @Attachment — tex `5561954395` · Facing · LE 0 LI 1 · life 2 · EmitCount 0, Rate 12 · speed 7.5 · size 0.2 · transp 0:1, 0.05:0.35, 0.135:0.1, 1:0 · color #0000ff · rot -360..360 · rotSpeed -60..60 · Box/Surface/Outward
- **Circle** @Particle Travel Distance(Part 6,6,6) — tex `6631155345` · Facing · LE 0 LI 1 · life 1 · EmitCount 0, Rate 30 · speed 3 · size 0.05 · transp 0:1, 0.2:0.15, 1:0 · color #00ff00 · rot -360..360 · rotSpeed -60..60 · Sphere/Surface/Inward
- **Square** @Particle Travel Distance(Part 6,6,6) — tex `5234388158` · Facing · LE 0 LI 1 · life 1 · EmitCount 0, Rate 30 · speed 3 · size 0.05 · transp 0:1, 0.2:0.15, 1:0 · color #ff0000 · rot -360..360 · rotSpeed -60..60 · Sphere/Surface/Inward
- **Triangle** @Particle Travel Distance(Part 6,6,6) — tex `5561954395` · Facing · LE 0 LI 1 · life 1 · EmitCount 0, Rate 30 · speed 3 · size 0.05 · transp 0:1, 0.2:0.15, 1:0 · color #0000ff · rot -360..360 · rotSpeed -60..60 · Sphere/Surface/Inward
- **Emitter0.15** @SurfaceEffects(Part 7,7,7) — tex `94513258966357` (4x4 Loop 12..20fps startRandom) · VelPerp · LE 1 Br 3 · life 2..2.5 · Rate 35 · speed 0.001 · size 1±0.083 > 1.5±0.5 · transp 0:1, 0.5:0.15±0.1, 1:1 · color #ff3538 · rot -360..360 · rotSpeed -10..10 · Z 0.15 · Sphere/Surface/Outward
- **Emitter0.151** @SurfaceEffects(Part 7,7,7) — tex `100900157130245` (4x4 OneShot startRandom) · VelPerp · LE 1 Br 6 · life 2..2.5 · Rate 66 · speed 0.001 · size 1.5±0.083 > 1.75±0.25 · transp 0:1, 0.5:0.1±0.1, 1:1 · color #ff4346 · rot -360..360 · rotSpeed -10..10 · Z 0.151 · Sphere/Surface/Outward
- **Emitter0.149** @SurfaceEffects(Part 7,7,7) — tex `110549281481684` (4x4 OneShot startRandom) · VelPerp · LE 1 Br 3 · life 1.5..2 · Rate 66 · speed 0.001 · size 1.5±0.083 > 1.75±0.25 · transp 0:1, 0.5:0.5±0.1, 1:1 · color #be0003 · rot -360..360 · rotSpeed -10..10 · Z 0.149 · Sphere/Surface/Outward
- **Emitter0.152** @SurfaceEffects(Part 7,7,7) — tex `120154460257489` (4x4 OneShot startRandom) · VelPerp · LE 1 Br 3 · life 2..2.5 · Rate 66 · speed 0.001 · size 1.5±0.083 > 1.75±0.25 · transp 0:1, 0.5:0.75±0.1, 1:1 · color #8d132d · rot -360..360 · rotSpeed -10..10 · Z 0.152 · Sphere/Surface/Outward
- **Emitter0.153** @SurfaceEffects(Part 7,7,7) — tex `123675807271031` (4x4 Loop 12..20fps startRandom) · VelPerp · LE -1 Br 3 · life 2..2.5 · Rate 66 · speed 0.001 · size 1±0.083 > 1.5±0.25 · transp 0:1, 0.5:0.75±0.1, 1:1 · color #27000f · rot -360..360 · rotSpeed -10..10 · Z 0.153 · Sphere/Surface/Outward
- Beam **Beam** — tex `none` · Stretch len 2 speed 2 · width 6 > 6 · length 6 · seg 10 · LE 0.25 Br 2.25 · transp 0 · color #ff0000 · Z 0.005
- Beam **Beam** — tex `6031071050` · Stretch len 1 speed 0 · width 3 > 3 · length 3 · seg 20 · LE 0 Br 12 · transp 0 · color 0:#000000, 0.1:#120000, 0.4:#4d0004, 0.435:#6b0007, 0.465:#8d0005, 0.5:#ff0004, 0.535:#8d0005, 0.565:#6b0007, 0.6:#4d0004, 0.9:#120000, 1:#000000 · Z 0.005 · off · attrs EmitDelay=0, EmitDuration=0.75
- Beam **Beam2** — tex `none` · Stretch len 1 speed 1 · width 1 > 1 · length 9 · curve -6,-6 · seg 22 · LE 1 Br 3 LI 0.1 · transp 0.4 · color #ff0e12
- Beam **Beam1** — tex `none` · Stretch len 1 speed 1 · width 1 > 1 · length 9 · curve 6,6 · seg 22 · LE 1 Br 3 LI 0.1 · transp 0.4 · color #ff0e12
- Trail **Trail** — tex `none` · Stretch len 1 · life 0.65 · width 1 · widthScale 1 > 0 · minLen 0 · LE 1 Br 6 · transp 0 · color #ff6e70 · off
- Mesh **BeveledCube** — mesh `13643724208` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **BeveledCube** — mesh `13643723630` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **BeveledCube** — mesh `13643723849` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **BeveledCube** — mesh `13643723956` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **BeveledCube** — mesh `13643724089` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **BeveledCube** — mesh `13643724358` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **BeveledCube** — mesh `13643723750` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **BeveledCube** — mesh `13643724493` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **BeveledCube** — mesh `13643724660` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **BeveledCube** — mesh `13643723480` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **Capsule** — mesh `13643722425` tex `none` size 2.483,4.966,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **Capsule** — mesh `13643722080` tex `none` size 2.483,4.966,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **Cone** — mesh `13643725519` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **Sphere** — mesh `118694340815223` tex `none` size 2.362,2.161,2.362 Plastic #a3a2a5 transp 0
- Mesh **Cylinder** — mesh `13643721321` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **Cylinder** — mesh `13643721202` tex `none` size 2.421,2.483,2.36 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **Cylinder** — mesh `13643721469` tex `none` size 2.361,2.483,2.246 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **Egg** — mesh `13643730054` tex `none` size 2.483,3.118,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **Egg** — mesh `13643729897` tex `none` size 2.483,3.118,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **HalfCapsule** — mesh `13643723141` tex `none` size 2.483,3.724,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **HalfCapsule** — mesh `13643723050` tex `none` size 2.483,3.724,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **HalfSphere** — mesh `13643722658` tex `none` size 2.483,1.242,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **HalfSphere** — mesh `13643722934` tex `none` size 2.483,1.242,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **Head** — mesh `13643722286` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- Mesh **Head** — mesh `13643721788` tex `none` size 2.483,2.483,2.483 Plastic #a3a2a5 transp 0 · attrs CFrame=0, Duration=0, EmitDelay=0, Roation=0, Size=0, TimeBeforeReset=0, Transparency=0
- (+150 more mesh variants: see effects.jsonl)
- Highlight — fill #ffffff 0.8, outline #ffffff 0.5, Occluded
- Sounds: `12221967`, `1838457617`


## vfx archive (ones that i probably wont use anymore)

### vfx archive (ones that i probably wont use anymore)/--
![[rvs_photo_0018.jpg|360]]
9 emitters · 9/9 one-shot (EmitCount) · ends about 2.35s

- **Ashes** @Fx — tex `110227449286108` · VelPerp · LE 0 Br 0 · life 2.35 · EmitCount 1 · speed 0.002 · size 23.131 · transp 0:0.75, 0.893:0.769, 1:1 · color #000000
- **Ashes** @Fx — tex `71921265866731` · VelPerp · LE 0 Br 0 · life 2.35 · EmitCount 1 · speed 0.002 · size 34.696 · transp 0:0.75, 0.893:0.769, 1:1 · color #000000
- **Shockwaves** @Fx — tex `129005513991337` · VelPerp · LE 1 Br 5 · life 0.45..1.25 · EmitCount 5 · speed 0.015 · spread 3,-3 · size 0:4.277±6.127, 0.267:14.865±9.869, 1:27.773±6.137 · transp 0:1, 0.475:0.885±0.219, 1:1 · color #ffffff · rot -360..360 · rotSpeed -150..150
- **Shockwaves** @Fx — tex `107607576456888` · VelPerp · LE 1 Br 5 · life 0.45..1.25 · EmitCount 10 · speed 0.015 · spread 15,-15 · size 0:4.277±6.127, 0.267:14.865±9.869, 1:27.773±6.137 · transp 0:1, 0.475:0.885±0.219, 1:1 · color #ffffff · rot -360..360 · rotSpeed -150..150
- **Shockwaves** @Fx — tex `117661782928984` · VelPerp · LE 1 Br 5 · life 0.45..1.25 · EmitCount 2 · speed 0.015 · spread 3,-3 · size 0:4.277±6.127, 0.267:14.865±9.869, 1:27.773±6.137 · transp 0:1, 0.475:0.885±0.219, 1:1 · color #ffffff · rot -360..360 · rotSpeed -150..150
- **Shockwaves** @Fx — tex `128080309166936` · VelPerp · LE 1 Br 5 · life 0.45..1.25 · EmitCount 25 · speed 0.015 · spread 3,-3 · size 0:4.277±6.127, 0.267:14.865±9.869, 1:27.773±6.137 · transp 0:1, 0.475:0.885±0.219, 1:1 · color #ffffff · rot -360..360 · rotSpeed -150..150
- **Shockwaves** @Fx — tex `74065736503260` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.45..1.25 · EmitCount 35 · speed 0.015 · spread 15,-15 · size 0:4.277±6.127, 0.267:14.865±9.869, 1:27.773±6.137 · transp 0:1, 0.475:0.885±0.219, 1:1 · color #ffffff · rot -360..360
- **Shockwaves** @Fx — tex `104916513204576` · VelPerp · LE 1 Br 5 · life 0.45..1.25 · EmitCount 10 · speed 0.015 · spread 3,-3 · size 0:4.277±6.127, 0.267:14.865±9.869, 1:27.773±6.137 · transp 0:1, 0.475:0.885±0.219, 1:1 · color #ffffff · rot -360..360
- **ParticleEmitter** @Fx — tex `14834550802` · Facing · LE 1 Br 5 · life 0.075 · EmitCount 1 · speed 0.01 · size 0:80, 0.159:36.16, 1:0 · transp 0 · color #98b3ff

### vfx archive (ones that i probably wont use anymore)/Barrage
![[rvs_photo_0019.jpg|360]]
8 emitters · 0/8 one-shot (EmitCount) · ends about 0.55s

- **ParticleEmitter** @Fx — tex `74065736503260` (4x4 OneShot startRandom) · VelPerp · LE 0 Br 0 · life 0.15..0.55 · Rate 600 · speed 0.015 · spread 15,-15 · size 3.093±1.577 > 9.578±1.381 · transp 0 · color #0044ff · rot -500..500 · Z 0.005
- **ParticleEmitter** @Fx — tex `74065736503260` (4x4 OneShot startRandom) · VelPerp · LE 1 Br 15 · life 0.15..0.35 · Rate 600 · speed 0.015 · spread 15,-15 · size 3.093±1.577 > 5.858±1.381 · transp 0 · color #0044ff · rot -500..500
- **ParticleEmitter** @Barrage(Part 7,7,0.25) — tex `115431742845145` (4x4 OneShot startRandom) · VelPerp · LE 0 Br 0 · life 0.15..0.55 · Rate 200 · speed 0.015 · spread 15,-15 · size 3.093±1.577 > 9.578±1.381 · transp 0 · color #0044ff · rot -500..500 · Z 0.005 · emitFace Front
- **ParticleEmitter** @Barrage(Part 7,7,0.25) — tex `115431742845145` (4x4 OneShot startRandom) · VelPerp · LE 1 Br 15 · life 0.15..0.35 · Rate 200 · speed 0.015 · spread 15,-15 · size 3.093±1.577 > 5.858±1.381 · transp 0 · color #0044ff · rot -500..500 · emitFace Front
- **ParticleEmitter** @Barrage(Part 7,7,0.25) — tex `110974143309163` · VelPerp · LE 0 Br 0 · life 0.15..0.55 · Rate 60 · speed 0.015 · spread 15,-15 · size 0 > 2.75±0.807 · transp 0 > 1 · color #0044ff · rot -500..500 · Z 0.005 · emitFace Front
- **ParticleEmitter** @Barrage(Part 7,7,0.25) — tex `110974143309163` · VelPerp · LE 1 Br 15 · life 0.15..0.35 · Rate 60 · speed 0.015 · spread 15,-15 · size 0 > 2.75±0.807 · transp 0 > 1 · color #0044ff · rot -500..500 · emitFace Front
- **ParticleEmitter** @Barrage(Part 7,7,0.25) — tex `110974143309163` · Facing · LE 0 Br 0 · life 0.15..0.55 · Rate 60 · speed 0.015 · spread 15,-15 · size 0 > 2.75±0.807 · transp 0 > 1 · color #0044ff · rot -500..500 · Z 0.005 · emitFace Front
- **ParticleEmitter** @Barrage(Part 7,7,0.25) — tex `110974143309163` · Facing · LE 1 Br 15 · life 0.15..0.35 · Rate 60 · speed 0.015 · spread 15,-15 · size 0 > 2.75±0.807 · transp 0 > 1 · color #0044ff · rot -500..500 · emitFace Front

### vfx archive (ones that i probably wont use anymore)/Bleed
![[rvs_photo_0020.jpg|360]]
4 emitters · 4/4 one-shot (EmitCount) · ends about 0.85s

- **BloodCubes** @Bleed(Part 4,1,2) — tex `8494034818` · Facing · LE 0 · life 0.55..0.85 · EmitCount 8, Rate 0 · speed 5..15 · spread -120,120 · drag 10 · size 0:0, 0.35:0.375±0.312, 1:0 · transp 0 · color 0:#340c0e, 0.458:#320c0e, 1:#000000 · rot -360..360 · rotSpeed 500..800
- **W** @Bleed(Part 4,1,2) — tex `10202458428` · VelPar · LE 0 Br 5.625 · life 0.3..0.5 · EmitCount 5 · speed 0.01 · spread 180,180 · size 0:0, 0.378:1.188, 1:2.125 · transp 0.8 > 1 · color #7c0a0a · rot -360..360 · rotSpeed -400..400 · Z 1 · Locked
- **Slash** @Bleed(Part 4,1,2) — tex `8030734851` · VelPar · LE 0 · life 0.35..0.55 · EmitCount 10, Rate 0 · speed 0..10 · drag 10 · size 0:0, 0.233:0.375±0.375, 1:0 · transp 0 · color 0:#420f0f, 0.44:#410f0e, 1:#000000 · rot -90 · Z 2 · Box/Volume/InAndOut · emitFace Left
- **BloodDrops** @Bleed(Part 4,1,2) — tex `8296960342` · VelPar · LE 0 · life 0.2..0.35 · EmitCount 10, Rate 0 · speed 5..15 · spread -120,120 · drag 3.5 · size 0:0, 0.339:0.25±0.125, 1:0 · transp 0 · color 0:#340c0e, 0.458:#320c0e, 1:#000000 · rot 90

### vfx archive (ones that i probably wont use anymore)/Blood
![[rvs_photo_0021.jpg|360]]
1 trails

- Trail **Trail** — tex `none` · Stretch len 1 · life 0.24 · width 0.088 · widthScale 1 > 0 · minLen 0.1 · LE 0 · transp 0 · color #610000

### vfx archive (ones that i probably wont use anymore)/Blood2
![[rvs_photo_0022.jpg|360]]
4 emitters, 1 trails · 4/4 one-shot (EmitCount) · ends about 0.8s

- **Blood** @Blood2(Part 0.35,0.35,0.35) — tex `14431663347` (4x4 OneShot) · Facing · LE 0 · life 0.5..0.8 · EmitCount 5 · speed 0.01 · spread 60,60 · size 0 > 1.304 · transp 0:0, 0.599:0, 1:1 · color #480000 · rot -360..360 · emitFace Right
- **splash** @Attachment — tex `10637699514` (4x4 OneShot) · VelPerp · LE 0 · life 0.435 · EmitCount 4 · speed 0.01 · spread 360,360 · size 1.8 · transp 0 · color #590000 · rot -360..360
- **Blood** @HitGround — tex `16510832655` (4x4 OneShot) · VelPerp · LE 0 · life 0.5..0.8 · EmitCount 1 · speed 0.01 · size 0:0, 0.087:1.467, 0.285:2.065, 1:2.609 · transp 0:0, 0.599:0, 1:1 · color #480000 · rot -360..360
- **Blood** @HitGround — tex `16510842532` (4x4 OneShot) · VelPerp · LE 0 · life 0.5..0.8 · EmitCount 1 · speed 0.01 · size 2.5 · transp 0:0, 0.599:0, 1:1 · color #480000 · rot -360..360
- Trail **Trail** — tex `none` · Stretch len 1 · life 0.25 · width 0.482 · widthScale 0:0, 0.168:0.28, 0.431:0.068, 1:0 · minLen 0 · LE 0 · transp 0 · color #480000 · FaceCamera

### vfx archive (ones that i probably wont use anymore)/Charge
![[rvs_photo_0023.jpg|360]]
8 emitters · 8/8 one-shot (EmitCount) · ends about 0.85s

- **Wave** @Fx — tex `74065736503260` (4x4 OneShot) · VelPerp · LE 1 Br 15 · life 0.65..0.85 · EmitCount 5, Rate 50 · speed 0.01 · spread 2,-2 · size 19.992±9.5 > 25±8.916 · transp 0:1, 0.183:0.045, 0.785:0.029, 1:1 · color #ffffff
- **Wave** @Fx — tex `74065736503260` (4x4 OneShot) · VelPerp · LE 0 Br 0 · life 0.65..0.85 · EmitCount 5, Rate 50 · speed 0.01 · spread 2,-2 · size 19.992±9.5 > 25±8.916 · transp 0:1, 0.183:0.045, 0.785:0.029, 1:1 · color #ffffff · Z 0.015
- **Slashes** @Fx — tex `80752307928140` · VelPerp · LE 1 Br 15 · life 0.65..0.85 · EmitCount 5, Rate 15 · speed 0.01 · spread 500,-500 · size 0:1.434±2.857, 0.245:17.734±2.749, 1:25±8.916 · transp 0:1, 0.239:0.819, 1:1 · color #ffffff · rot -360..360 · rotSpeed 500
- **Slashes** @Fx — tex `80752307928140` · VelPerp · LE 0 Br 0 · life 0.65..0.85 · EmitCount 5, Rate 15 · speed 0.01 · spread 500,-500 · size 0:1.434±2.857, 0.245:17.734±2.749, 1:25±8.916 · transp 0:1, 0.239:0.819, 1:1 · color #ffffff · rot -360..360 · rotSpeed 500 · Z 0.015
- **Slashes** @Fx — tex `80752307928140` · VelPerp · LE 0 Br 0 · life 0.65..0.85 · EmitCount 5, Rate 15 · speed 0.01 · spread 15,-15 · size 0:1.434±2.857, 0.311:29.206±12.271, 1:48.134±8.916 · transp 0:1, 0.241:0.492, 1:1 · color #ffffff · rot -360..360 · rotSpeed 500 · Z 0.015
- **Slashes** @Fx — tex `80752307928140` · VelPerp · LE 1 Br 15 · life 0.65..0.85 · EmitCount 5, Rate 15 · speed 0.01 · spread 15,-15 · size 0:1.434±2.857, 0.311:29.206±12.271, 1:48.134±8.916 · transp 0:1, 0.241:0.492, 1:1 · color #ffffff · rot -360..360 · rotSpeed 500
- **Slashes** @Fx — tex `125259987605745` · VelPerp · LE 0 Br 0 · life 0.65..0.85 · EmitCount 5, Rate 10 · speed 0.01 · spread 15,-15 · size 0:1.434±2.857, 0.311:29.206±12.271, 1:48.134±8.916 · transp 0:0, 0.353:0.742, 1:1 · color #ffffff · rot -360..360 · rotSpeed 500 · Z 0.015
- **Slashes** @Fx — tex `125259987605745` · VelPerp · LE 1 Br 15 · life 0.65..0.85 · EmitCount 5, Rate 10 · speed 0.01 · spread 15,-15 · size 0:1.434±2.857, 0.311:29.206±12.271, 1:48.134±8.916 · transp 0:0, 0.353:0.742, 1:1 · color #ffffff · rot -360..360 · rotSpeed 500

### vfx archive (ones that i probably wont use anymore)/Cleave
![[rvs_photo_0024.jpg|360]]
3 emitters · 0/3 one-shot (EmitCount) · ends about 0.45s

- **Lines** @Cleave(Part 30,15,30) — tex `15292043166` · VelPerp · LE 1 Br 2.15 · life 0..0.15 · Rate 500 · speed 0.01 · spread 500,-500 · size 4.5 > 5 · transp 0 · color 0:#f5ff83, 0.874:#ffcaa6, 1:#f5ff83 · rot -360..360 · squash 0 > 3.854±1.562
- **Stars** @Cleave(Part 30,15,30) — tex `15294279094` · Facing · LE 1 Br 2.15 · life 0..0.15 · Rate 150 · speed 0.01 · size 15 > 0 · transp 0 · color 0:#f5ff83, 0.874:#ffcaa6, 1:#f5ff83 · squash 0.45 > -0.97
- **ParticleEmitter** @FX — tex `14840353375` · VelPerp · LE 1 Br 2.15 · life 0.15..0.45 · Rate 50 · speed 0.01 · spread 25,-25 · size 0:0±10, 0.1:2.019±10, 0.2:3.923±10, 0.3:5.828±10, 0.4:7.797±10, 0.5:9.881±10, 0.6:12.135±10, 0.7:14.627±10, 0.8:17.456±10, 0.9:20.795±10, 1:25±10, 1:25±10 · transp 0:0±0.35, 0.1:0.081±0.35, 0.2:0.157±0.35, 0.3:0.233±0.35, 0.4:0.312±0.35, 0.5:0.395±0.35, 0.6:0.485±0.35, 0.7:0.585±0.35, 0.8:0.698±0.35, 0.9:0.832±0.35, 1:1±0.35 · color 0:#f5ff83, 0.874:#ffcaa6, 1:#f5ff83 · rot -400..400 · rotSpeed 250..750

### vfx archive (ones that i probably wont use anymore)/Dust
![[rvs_photo_0025.jpg|360]]
2 emitters · 1/2 one-shot (EmitCount) · ends about 0.8s

- **Smoke** @Dust — tex `4463193157` · Facing · LE 0.5 Br 0.5 · life 0.4 · Rate 40 · speed 4 · spread 360,360 · drag -4 · acc 0,3,0 · size 0:0.5, 0.582:3.375, 0.758:2.438, 1:1.375 · transp 0:1, 0.063:0.184, 0.3:0, 0.601:0, 1:1 · color #8d8d8d · rot -360..360 · rotSpeed -100..100 · Z 0.5
- **Specs** @Dust — tex `8084996370` · Facing · LE 0 Br 0.1 · life 0.3..0.8 · EmitCount 40, Rate 37.5 · speed 4 · acc 0,3,0 · size 0:0, 0.178:1±1, 1:0 · transp 0 · color #ffffff · rot -360..360 · rotSpeed -700..700 · Z 2

### vfx archive (ones that i probably wont use anymore)/Explosion
![[rvs_photo_0026.jpg|360]]
10 emitters · 10/10 one-shot (EmitCount) · ends about 3s

- **Ground** @Fx — tex `130344359336812` · VelPerp · LE 1 Br 15 · life 2.45 · EmitCount 1 · speed 0.015 · size 10 · transp 0 > 1 · color #ff3e1c · rot -360..360
- **Burnt** @Fx — tex `16728366909` · VelPerp · LE 0 Br 0 · life 3 · EmitCount 1 · speed 0.015 · size 15 · transp 0 > 1 · color #ff8359 · rot -360..360
- **Burnt** @Fx — tex `16673259523` · VelPerp · LE 0 Br 0 · life 3 · EmitCount 1 · speed 0.015 · size 15 · transp 0.472 > 1 · color #ff8359 · rot -360..360
- **Burnt** @Fx — tex `14926541120` · VelPerp · LE 0 Br 0 · life 3 · EmitCount 1 · speed 0.015 · size 15 · transp 0 > 1 · color #ff8359 · rot -360..360
- **Stars** @Fx — tex `107982202716468` (4x4 OneShot startRandom) · Facing · LE 0 Br 15 · life 0.35..0.95 · EmitCount 95 · speed 40..90 · spread 100,-100 · drag 10 · size 1.28±0.626 > 0.285±0.559 · transp 0 · color 0:#ff9059, 0.421:#ff4d2e, 1:#ff9059 · rot -360..360 · rotSpeed -100..100 · Locked
- **Specs** @Fx — tex `15472703101` (4x4 OneShot startRandom) · Facing · LE 0 Br 15 · life 0.35..1.95 · EmitCount 95 · speed 40..90 · spread 100,-100 · drag 10 · size 0:1.28±0.626, 0.667:0.672±0.308, 1:0.035±0.06 · transp 0 · color 0:#ff9059, 0.421:#ff4d2e, 1:#ff9059 · rot -360..360 · rotSpeed -250..250 · Locked
- **Flash** @Fx — tex `15294279094` · FacingWorldUp · LE 1 Br 15 · life 0.095 · EmitCount 1 · speed 0.01 · size 20.538 > 0 · transp 0 · color #ff5e1e · squash 0 > 10.569
- **Flash** @Fx — tex `14834550802` · FacingWorldUp · LE 1 Br 15 · life 0.095 · EmitCount 1 · speed 0.01 · size 70 > 0 · transp 0 · color #ff5e1e
- **Smoke** @Fx — tex `15105860974` (4x4 OneShot startRandom) · Facing · LE 0 Br 0 · life 0.45..1.15 · EmitCount 15 · speed 40..90 · spread 360,-360 · drag 10 · size 15 · transp 0.805±0.253 > 1 · color #ffffff · rot -360..360 · rotSpeed -50..50
- **Smoke** @Fx — tex `14875600193` (4x4 OneShot startRandom) · Facing · LE 0 Br 0 · life 0.95..2.15 · EmitCount 10 · speed 40..90 · spread 360,-360 · drag 10 · size 15 · transp 0.805±0.253 > 1 · color #ffffff · rot -360..360 · rotSpeed -50..50

### vfx archive (ones that i probably wont use anymore)/GoUp
![[rvs_photo_0027.jpg|360]]
24 emitters · 24/24 one-shot (EmitCount) · ends about 1.33s

- **ParticleEmitter** @Attachment — tex `115692375305535` · VelPerp · LE 0 · life 0.154..0.199 · EmitCount 0.5 · speed 0.001 · spread 15,15 · size 0:0±1.003, 0.1:2.279±1.003, 0.2:4.085±1.003, 0.3:5.485±1.003, 0.4:6.537±1.003, 0.5:7.295±1.003, 0.6:7.807±1.003, 0.7:8.122±1.003, 0.8:8.287±1.003, 0.9:8.349±1.003, 1:8.358±1.003, 1:8.358±1.003 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · attrs BaseEmitCount=0.675, BaseRate=18.648
- **ParticleEmitter** @Attachment — tex `115692375305535` · VelPerp · LE 0 Br 0.5 · life 0.471..0.606 · EmitCount 0.5 · speed 0 · spread 15,15 · size 0:0±1.621, 0.1:3.682±1.621, 0.2:6.602±1.621, 0.3:8.865±1.621, 0.4:10.565±1.621, 0.5:11.789±1.621, 0.6:12.617±1.621, 0.7:13.127±1.621, 0.8:13.393±1.621, 0.9:13.494±1.621, 1:13.508±1.621, 1:13.508±1.621 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · attrs BaseEmitCount=0.675, BaseRate=6.11
- **ParticleEmitter** @Attachment — tex `93908841822778` · VelPerp · LE 1 · life 0.3..0.5 · EmitCount 0.5 · speed 0 · spread 5,5 · size 0:0±1.618, 0.1:3.676±1.618, 0.2:6.591±1.618, 0.3:8.849±1.618, 0.4:10.547±1.618, 0.5:11.768±1.618, 0.6:12.595±1.618, 0.7:13.104±1.618, 0.8:13.37±1.618, 0.9:13.47±1.618, 1:13.485±1.618, 1:13.485±1.618 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · attrs BaseEmitCount=1.35, BaseRate=5.4
- **ParticleEmitter** @Attachment — tex `17309629279` · VelPerp · LE 0.5 · life 0.647..0.832 · EmitCount 0.5 · speed 0 · spread 10,10 · size 0:0±1.621, 0.1:3.682±1.621, 0.2:6.602±1.621, 0.3:8.865±1.621, 0.4:10.565±1.621, 0.5:11.789±1.621, 0.6:12.617±1.621, 0.7:13.127±1.621, 0.8:13.393±1.621, 0.9:13.494±1.621, 1:13.508±1.621, 1:13.508±1.621 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #000000 · rot -360..360 · attrs BaseEmitCount=0.675, BaseRate=6.11
- **Sw1** @Attachment — tex `81574759803255` · VelPerp · LE -3 Br 15 · life 0.291..0.541 · EmitCount 0.5 · speed 0.001 · spread 10,10 · size 0:0±2.374, 0.2:4.352±2.374, 0.4:6.964±2.374, 0.6:8.317±2.374, 0.8:8.829±2.374, 1:8.904±2.374, 1:8.904±2.374 · transp 0:0.35, 0.2:0.668, 0.4:0.858, 0.6:0.957, 0.8:0.995, 1:1 · color #ffffff · rot -360..360 · rotSpeed -360.406..360.406 · attrs BaseEmitCount=2.7, BaseRate=0.989
- **Sw1** @Attachment — tex `114656597667803` · VelPerp · LE 1 · life 0.404..0.97 · EmitCount 0.5 · speed 0.001 · spread 10,10 · size 0:0±2.493, 0.2:4.569±2.493, 0.4:7.311±2.493, 0.6:8.731±2.493, 0.8:9.268±2.493, 1:9.348±2.493, 1:9.348±2.493 · transp 0:0, 0.2:0.489, 0.4:0.782, 0.6:0.934, 0.8:0.992, 1:1 · color #ffffff · rot -360..360 · rotSpeed -123.736 · attrs BaseEmitCount=2.7, BaseRate=1.018
- **Sw1** @Attachment — tex `116387802988546` · VelPerp · LE 1 · life 0.455..0.845 · EmitCount 0.5 · speed 0.001 · spread 10,10 · size 0:0±2.702, 0.2:4.952±2.702, 0.4:7.924±2.702, 0.6:9.463±2.702, 0.8:10.045±2.702, 1:10.131±2.702, 1:10.131±2.702 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · rotSpeed -16.402..16.402 · attrs BaseEmitCount=0.675, BaseRate=0.633
- **Sw1** @Attachment — tex `126294351777027` · VelPerp · LE 1 · life 0.455..0.845 · EmitCount 0.5 · speed 0.001 · spread 10,10 · size 0:0±2.702, 0.2:4.952±2.702, 0.4:7.924±2.702, 0.6:9.463±2.702, 0.8:10.045±2.702, 1:10.131±2.702, 1:10.131±2.702 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · rotSpeed -16.402..16.402 · attrs BaseEmitCount=1.35, BaseRate=0.633
- **Sw1** @Attachment — tex `130735466535625` · VelPerp · LE 1 · life 0.455..0.845 · EmitCount 0.5 · speed 0.001 · spread 3,3 · size 0:0±2.855, 0.2:5.232±2.855, 0.4:8.373±2.855, 0.6:9.999±2.855, 0.8:10.614±2.855, 1:10.705±2.855, 1:10.705±2.855 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · rotSpeed -16.402..16.402 · attrs BaseEmitCount=1.35, BaseRate=0.633
- **s** @Attachment — tex `98684647031074` (4x4 Loop 1.03fps) · Facing · LE 0 · life 0.2..0.3 · EmitCount 6 · speed 7.012..34.162 · spread 4,360 · drag 2.677 · size 0:0, 0.1:2.255, 0.2:3.477, 0.3:4.284, 0.4:4.864, 0.5:5.305, 0.6:5.659, 0.7:5.962, 0.8:6.24, 0.9:6.516, 1:6.811, 1:6.811 · transp 0:1, 0.036:0.669, 1:1 · color #ffffff · rot 0..360
- **s** @Attachment — tex `110251224697940` · Facing · LE 0 LI 1 · life 0.2..0.3 · EmitCount 9 · speed 16.402..45.927 · spread 15,360 · drag 15 · size 0:0, 0.1:1.562, 0.2:2.059, 0.3:2.347, 0.4:2.538, 0.5:2.677, 0.6:2.789, 0.7:2.891, 0.8:2.998, 0.9:3.122, 1:3.28, 1:3.28 · transp 0:1, 0.099:0.338, 1:1 · color #959595 · rot 0..360
- **ParticleEmitter** @finaldash — tex `115692375305535` · VelPerp · LE 0 · life 0.212..0.273 · EmitCount 0.5 · speed 0.001 · spread 15,15 · size 0:0±1.955, 0.1:4.44±1.955, 0.2:7.961±1.955, 0.3:10.689±1.955, 0.4:12.739±1.955, 0.5:14.215±1.955, 0.6:15.213±1.955, 0.7:15.828±1.955, 0.8:16.149±1.955, 0.9:16.27±1.955, 1:16.288±1.955, 1:16.288±1.955 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · attrs BaseEmitCount=0.675, BaseRate=18.648
- **ParticleEmitter** @finaldash — tex `115692375305535` · VelPerp · LE 0 Br 0.5 · life 0.647..0.832 · EmitCount 0.5 · speed 0.001 · spread 15,15 · size 0:0±3.159, 0.1:7.176±3.159, 0.2:12.866±3.159, 0.3:17.275±3.159, 0.4:20.589±3.159, 0.5:22.974±3.159, 0.6:24.587±3.159, 0.7:25.58±3.159, 0.8:26.099±3.159, 0.9:26.295±3.159, 1:26.324±3.159, 1:26.324±3.159 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · attrs BaseEmitCount=0.675, BaseRate=6.11
- **ParticleEmitter** @finaldash — tex `93908841822778` · VelPerp · LE 1 · life 0.411..0.686 · EmitCount 0.5 · speed 0 · spread 5,5 · size 0:0±3.153, 0.1:7.163±3.153, 0.2:12.843±3.153, 0.3:17.245±3.153, 0.4:20.553±3.153, 0.5:22.933±3.153, 0.6:24.544±3.153, 0.7:25.535±3.153, 0.8:26.054±3.153, 0.9:26.249±3.153, 1:26.278±3.153, 1:26.278±3.153 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · attrs BaseEmitCount=1.35, BaseRate=5.4
- **ParticleEmitter** @finaldash — tex `17309629279` · VelPerp · LE 0.5 · life 0.887..1.141 · EmitCount 0.5 · speed 0 · spread 10,10 · size 0:0±3.159, 0.1:7.176±3.159, 0.2:12.866±3.159, 0.3:17.275±3.159, 0.4:20.589±3.159, 0.5:22.974±3.159, 0.6:24.587±3.159, 0.7:25.58±3.159, 0.8:26.099±3.159, 0.9:26.295±3.159, 1:26.324±3.159, 1:26.324±3.159 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #000000 · rot -360..360 · attrs BaseEmitCount=0.675, BaseRate=6.11
- **Sw1** @finaldash — tex `81574759803255` · VelPerp · LE -3 Br 15 · life 0.4..0.742 · EmitCount 0.5 · speed 0.001 · spread 10,10 · size 0:0±4.627, 0.2:8.481±4.627, 0.4:13.572±4.627, 0.6:16.207±4.627, 0.8:17.204±4.627, 1:17.352±4.627, 1:17.352±4.627 · transp 0:0.35, 0.2:0.668, 0.4:0.858, 0.6:0.957, 0.8:0.995, 1:1 · color #ffffff · rot -360..360 · rotSpeed -262.736..262.736 · attrs BaseEmitCount=2.7, BaseRate=0.989
- **Sw1** @finaldash — tex `114656597667803` · VelPerp · LE 1 · life 0.554..1.33 · EmitCount 0.5 · speed 0.001 · spread 10,10 · size 0:0±4.857, 0.2:8.903±4.857, 0.4:14.247±4.857, 0.6:17.014±4.857, 0.8:18.06±4.857, 1:18.216±4.857, 1:18.216±4.857 · transp 0:0, 0.2:0.489, 0.4:0.782, 0.6:0.934, 0.8:0.992, 1:1 · color #ffffff · rot -360..360 · rotSpeed -90.203 · attrs BaseEmitCount=2.7, BaseRate=1.018
- **Sw1** @finaldash — tex `116387802988546` · VelPerp · LE 1 · life 0.624..1.16 · EmitCount 0.5 · speed 0.001 · spread 10,10 · size 0:0±5.265, 0.2:9.649±5.265, 0.4:15.441±5.265, 0.6:18.441±5.265, 0.8:19.575±5.265, 1:19.743±5.265, 1:19.743±5.265 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · rotSpeed -11.957..11.957 · attrs BaseEmitCount=0.675, BaseRate=0.633
- **Sw1** @finaldash — tex `126294351777027` · VelPerp · LE 1 · life 0.624..1.16 · EmitCount 0.5 · speed 0.001 · spread 10,10 · size 0:0±5.265, 0.2:9.649±5.265, 0.4:15.441±5.265, 0.6:18.441±5.265, 0.8:19.575±5.265, 1:19.743±5.265, 1:19.743±5.265 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · rotSpeed -11.957..11.957 · attrs BaseEmitCount=1.35, BaseRate=0.633
- **Sw1** @finaldash — tex `130735466535625` · VelPerp · LE 1 · life 0.624..1.16 · EmitCount 0.5 · speed 0.001 · spread 3,3 · size 0:0±5.563, 0.2:10.196±5.563, 0.4:16.316±5.563, 0.6:19.485±5.563, 0.8:20.684±5.563, 1:20.862±5.563, 1:20.862±5.563 · transp 0:0.8, 0.1:0.832, 0.2:0.862, 0.3:0.89, 0.4:0.916, 0.5:0.94, 0.6:0.961, 0.7:0.978, 0.8:0.99, 0.9:0.998, 1:1 · color #ffffff · rot -360..360 · rotSpeed -11.957..11.957 · attrs BaseEmitCount=1.35, BaseRate=0.633
- **s** @Attachment — tex `98684647031074` (4x4 Loop 0.608fps) · Facing · LE 0 · life 0.339..0.508 · EmitCount 6 · speed 6.062..29.534 · spread 4,360 · drag 1.581 · size 0:0, 0.1:3.301, 0.2:5.09, 0.3:6.272, 0.4:7.121, 0.5:7.767, 0.6:8.285, 0.7:8.729, 0.8:9.136, 0.9:9.54, 1:9.973, 1:9.973 · transp 0:1, 0.036:0.669, 1:1 · color #ffffff · rot 0..360
- **s** @Attachment — tex `110251224697940` · Facing · LE 0 LI 1 · life 0.339..0.508 · EmitCount 9 · speed 14.181..89.706 · spread 15,360 · drag 8.857 · size 0:0, 0.1:2.286, 0.2:3.014, 0.3:3.437, 0.4:3.716, 0.5:3.92, 0.6:4.083, 0.7:4.233, 0.8:4.389, 0.9:4.571, 1:4.803, 1:4.803 · transp 0:1, 0.099:0.338, 1:1 · color #959595 · rot 0..360
- **Thing** @Attachment — tex `133366514440748` (4x4 OneShot) · VelPar · LE 0 Br 8 · life 0.192 · EmitCount 1 · speed 3.959 · spread 5,5 · drag 26.697 · acc 0,0,0 · size 0:0, 0.168:9.62, 0.63:7.462, 1:0 · transp 0 > 1 · color #ffffff · rot 180 · squash 0:2.663, 0.107:0.15, 0.303:-0.037, 1:-3 · Box/Surface/Outward · Locked · attrs BaseEmitCount=0.675, BaseRate=0.791
- **Thing** @Attachment — tex `83121028619202` · VelPar · LE -2 Br 8 · life 0.192 · EmitCount 1 · speed 3.207 · spread 5,5 · drag 26.697 · acc 0,0,0 · size 0:0, 0.168:7.792, 0.63:6.044, 1:0 · transp 0.675 > 1 · color #6b6b6b · rot 180 · squash 0:2.663, 0.107:0.15, 0.303:-0.037, 1:-3 · Box/Surface/Outward · Locked · attrs BaseEmitCount=0.675, BaseRate=0.791

### vfx archive (ones that i probably wont use anymore)/Ground
![[rvs_photo_0028.jpg|360]]
34 emitters · 13/34 one-shot (EmitCount) · ends about 15.75s

- **Slashes** @FX — tex `14970165676` · VelPerp · LE 1 Br 150 · life 0.15..0.45 · EmitCount 0, duration 15, Rate 15 · speed 0.013 · spread 15,-15 · size 0:0±2.494, 0.1:1.999±2.494, 0.2:3.886±2.494, 0.3:5.776±2.494, 0.4:7.73±2.494, 0.5:9.8±2.494, 0.6:12.042±2.494, 0.7:14.523±2.494, 0.8:17.348±2.494, 0.9:20.694±2.494, 1:24.945±2.494, 1:24.945±2.494 · transp 0:0, 0.1:0.038, 0.2:0.138, 0.3:0.277, 0.4:0.431, 0.5:0.582, 0.6:0.717, 0.7:0.829, 0.8:0.914, 0.9:0.971, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360 · rotSpeed 150..450
- **Slashes [Variant] (3)** ×3 @FX (3) — tex `15350755535` · VelPerp · LE 0 Br 0 · life 0.15..0.45 · EmitCount 0, duration 15, Rate 15 · speed 0.013 · spread 15,-15 · size 0:0±2.494, 0.1:1.999±2.494, 0.2:3.886±2.494, 0.3:5.776±2.494, 0.4:7.73±2.494, 0.5:9.8±2.494, 0.6:12.042±2.494, 0.7:14.523±2.494, 0.8:17.348±2.494, 0.9:20.694±2.494, 1:24.945±2.494, 1:24.945±2.494 · transp 0:0, 0.098:0.095, 0.2:0.303, 0.3:0.535, 0.4:0.699, 0.5:0.81, 0.6:0.887, 0.7:0.939, 0.8:0.973, 0.9:0.992, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360 · rotSpeed 150..450
- **Slashes [Variant]** @FX — tex `15350755535` · VelPerp · LE 0 Br 150 · life 0.15..0.45 · EmitCount 0, duration 15, Rate 15 · speed 0.013 · spread 15,-15 · size 0:0±2.494, 0.1:1.999±2.494, 0.2:3.886±2.494, 0.3:5.776±2.494, 0.4:7.73±2.494, 0.5:9.8±2.494, 0.6:12.042±2.494, 0.7:14.523±2.494, 0.8:17.348±2.494, 0.9:20.694±2.494, 1:24.945±2.494, 1:24.945±2.494 · transp 0:0, 0.098:0.095, 0.2:0.303, 0.3:0.535, 0.4:0.699, 0.5:0.81, 0.6:0.887, 0.7:0.939, 0.8:0.973, 0.9:0.992, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360 · rotSpeed 150..450
- **Slashes [Variant]** @FX — tex `14840076903` · VelPerp · LE 1 Br 150 · life 0.15..0.45 · EmitCount 0, duration 15, Rate 15 · speed 0.013 · spread 15,-15 · size 0:0±2.494, 0.1:1.999±2.494, 0.2:3.886±2.494, 0.3:5.776±2.494, 0.4:7.73±2.494, 0.5:9.8±2.494, 0.6:12.042±2.494, 0.7:14.523±2.494, 0.8:17.348±2.494, 0.9:20.694±2.494, 1:24.945±2.494, 1:24.945±2.494 · transp 0:0, 0.1:0.073, 0.2:0.303, 0.3:0.535, 0.4:0.699, 0.5:0.81, 0.6:0.887, 0.7:0.939, 0.8:0.973, 0.9:0.992, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360 · rotSpeed 150..450
- **Glow FX** @FX — tex `14834550802` · VelPerp · LE 1 Br 150 · life 0.15..0.45 · duration 15, Rate 5 · speed 0.013 · size 62.364 · transp 0:1, 0.294:0.985, 0.612:0.988, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot 100..360 · rotSpeed 150 · Z 0.015
- **Aura [Variant] (2)** ×2 @FX (2) — tex `15105860974` (4x4 OneShot) · Facing · LE 0 Br 0 · life 0.15..0.45 · duration 15, Rate 50 · speed 18.709..49.891 · spread 15,200 · drag 1.25 · size 5.949±1.098 > 6.495±1.316 · transp 0:1, 0.436:0.908±0.173, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -400..360 · rotSpeed -15..15 · Z -0.095
- **Aura** @FX — tex `14875600193` (4x4 OneShot) · Facing · LE 1 Br 150 · life 0.15..0.45 · duration 15, Rate 50 · speed 18.709..49.891 · spread 15,200 · drag 1.25 · size 5.949±1.098 > 6.495±1.316 · transp 0:1, 0.436:0.908±0.173, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -400..360 · rotSpeed -15..15 · Z -0.095
- **Slashes [Variant] (2)** ×2 @FX (2) — tex `15350755535` · VelPerp · LE 0 Br 150 · life 0.15..0.45 · EmitCount 0, duration 15, Rate 15 · speed 0.013 · spread 360,-360 · size 0:0, 0.1:2.498, 0.2:4.858, 0.3:7.22, 0.4:9.662, 0.5:12.251, 0.6:15.052, 0.7:18.154, 0.8:21.685, 0.9:25.868, 1:31.182, 1:31.182 · transp 0:0, 0.098:0.095, 0.2:0.303, 0.3:0.535, 0.4:0.699, 0.5:0.81, 0.6:0.887, 0.7:0.939, 0.8:0.973, 0.9:0.992, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360 · rotSpeed 150..450
- **Slashes [Variant]** @FX — tex `14840076903` · VelPerp · LE 0 Br 0 · life 0.15..0.45 · EmitCount 0, duration 15, Rate 15 · speed 0.013 · spread 360,-360 · size 0:0, 0.1:2.498, 0.2:4.858, 0.3:7.22, 0.4:9.662, 0.5:12.251, 0.6:15.052, 0.7:18.154, 0.8:21.685, 0.9:25.868, 1:31.182, 1:31.182 · transp 0:0, 0.1:0.073, 0.2:0.303, 0.3:0.535, 0.4:0.699, 0.5:0.81, 0.6:0.887, 0.7:0.939, 0.8:0.973, 0.9:0.992, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360 · rotSpeed 150..450
- **Slashes** @FX — tex `14970165676` · VelPerp · LE 1 Br 150 · life 0.15..0.45 · EmitCount 0, duration 15, Rate 15 · speed 0.013 · spread 360,-360 · size 0:0, 0.1:2.498, 0.2:4.858, 0.3:7.22, 0.4:9.662, 0.5:12.251, 0.6:15.052, 0.7:18.154, 0.8:21.685, 0.9:25.868, 1:31.182, 1:31.182 · transp 0:0, 0.1:0.038, 0.2:0.138, 0.3:0.277, 0.4:0.431, 0.5:0.582, 0.6:0.717, 0.7:0.829, 0.8:0.914, 0.9:0.971, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360 · rotSpeed 150..450
- **Aura** @FX — tex `14875600193` (4x4 OneShot) · Facing · LE 0 Br 0 · life 0.15..0.45 · duration 15, Rate 50 · speed 18.709..49.891 · spread 15,200 · drag 1.25 · size 5.949±1.098 > 6.495±1.316 · transp 0:1, 0.436:0.908±0.173, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -400..360 · rotSpeed -15..15 · Z -0.095
- **Slashes** @FX — tex `14970165676` · VelPerp · LE 0 Br 0 · life 0.15..0.45 · EmitCount 0, duration 15, Rate 15 · speed 0.013 · spread 360,-360 · size 0:0, 0.1:2.498, 0.2:4.858, 0.3:7.22, 0.4:9.662, 0.5:12.251, 0.6:15.052, 0.7:18.154, 0.8:21.685, 0.9:25.868, 1:31.182, 1:31.182 · transp 0:0, 0.1:0.038, 0.2:0.138, 0.3:0.277, 0.4:0.431, 0.5:0.582, 0.6:0.717, 0.7:0.829, 0.8:0.914, 0.9:0.971, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360 · rotSpeed 150..450
- **Slashes** @FX — tex `14970165676` · VelPerp · LE 0 Br 0 · life 0.15..0.45 · EmitCount 0, duration 15, Rate 15 · speed 0.013 · spread 15,-15 · size 0:0±2.494, 0.1:1.999±2.494, 0.2:3.886±2.494, 0.3:5.776±2.494, 0.4:7.73±2.494, 0.5:9.8±2.494, 0.6:12.042±2.494, 0.7:14.523±2.494, 0.8:17.348±2.494, 0.9:20.694±2.494, 1:24.945±2.494, 1:24.945±2.494 · transp 0:0, 0.1:0.038, 0.2:0.138, 0.3:0.277, 0.4:0.431, 0.5:0.582, 0.6:0.717, 0.7:0.829, 0.8:0.914, 0.9:0.971, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360 · rotSpeed 150..450
- **Slashes [Variant]** @FX — tex `15350755535` · VelPerp · LE 0 Br 0 · life 0.15..0.45 · EmitCount 0, duration 15, Rate 15 · speed 0.013 · spread 360,-360 · size 0:0, 0.1:2.498, 0.2:4.858, 0.3:7.22, 0.4:9.662, 0.5:12.251, 0.6:15.052, 0.7:18.154, 0.8:21.685, 0.9:25.868, 1:31.182, 1:31.182 · transp 0:0, 0.098:0.095, 0.2:0.303, 0.3:0.535, 0.4:0.699, 0.5:0.81, 0.6:0.887, 0.7:0.939, 0.8:0.973, 0.9:0.992, 1:1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360 · rotSpeed 150..450
- **Specs (2)** ×2 @Ground(Part 20,1,20) (2) — tex `14834666396` · Facing · LE 0 Br 0 · life 0.15..0.45 · duration 15, Rate 250 · speed 6.236..18.709 · drag 2.15 · size 0:0, 0.22:0.53±0.399, 1:0 · transp 0 > 1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -600..500 · Z 0.015
- **Specs [Larger]** @Ground(Part 20,1,20) — tex `14834666396` · Facing · LE 1 Br 150 · life 0.15..0.45 · duration 15, Rate 250 · speed 6.236..18.709 · drag 2.15 · size 0:0, 0.334:1.973±0.399, 1:0 · transp 0 > 1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -600..500 · Z 0.015
- **Lighting (2)** ×2 @Ground(Part 20,1,20) (2) — tex `15134927040` (4x4 OneShot) · VelPar · LE 0 Br 0 · life 0.15..0.75 · duration 15, Rate 10 · speed 0.013 · spread 360,-360 · drag 0.45 · size 9.794±2.494 > 12.777±2.494 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot 90 · Z 0.015
- **Lighting** @Ground(Part 20,1,20) — tex `15134927040` (4x4 OneShot) · VelPar · LE 0 Br 2.15 · life 0.15..0.75 · duration 15, Rate 45 · speed 31.182 · spread 15,-15 · drag 0.45 · size 0:0±2.494, 0.1:0.154±2.494, 0.2:0.358±2.494, 0.3:0.572±2.494, 0.4:0.766±2.494, 0.5:0.927±2.494, 0.6:1.052±2.494, 0.7:1.142±2.494, 0.8:1.203±2.494, 0.9:1.237±2.494, 1:1.247±2.494 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot 90 · Z 0.015 · squash 0:0±1, 0.1:0.124±1, 0.2:0.287±1, 0.3:0.458±1, 0.4:0.614±1, 0.5:0.743±1, 0.6:0.843±1, 0.7:0.916±1, 0.8:0.964±1, 0.9:0.992±1, 1:1±1
- **Lighting** @Ground(Part 20,1,20) — tex `15134927040` (4x4 OneShot) · VelPar · LE 1 Br 15 · life 0.15..0.75 · duration 15, Rate 10 · speed 0.013 · spread 360,-360 · drag 0.45 · size 9.794±2.494 > 12.777±2.494 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot 90 · Z 0.015
- **Lighting** @Ground(Part 20,1,20) — tex `15134927040` (4x4 OneShot) · VelPar · LE 1 Br 15 · life 0.15..0.75 · duration 15, Rate 45 · speed 31.182 · spread 15,-15 · drag 0.45 · size 0:0±2.494, 0.1:0.154±2.494, 0.2:0.358±2.494, 0.3:0.572±2.494, 0.4:0.766±2.494, 0.5:0.927±2.494, 0.6:1.052±2.494, 0.7:1.142±2.494, 0.8:1.203±2.494, 0.9:1.237±2.494, 1:1.247±2.494 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot 90 · Z 0.015 · squash 0:0±1, 0.1:0.124±1, 0.2:0.287±1, 0.3:0.458±1, 0.4:0.614±1, 0.5:0.743±1, 0.6:0.843±1, 0.7:0.916±1, 0.8:0.964±1, 0.9:0.992±1, 1:1±1
- **Specs (2)** ×2 @Ground(Part 20,1,20) (2) — tex `14834666396` · Facing · LE 0 Br 0 · life 0.15..0.75 · duration 15, Rate 250 · speed 18.709..99.782 · spread 360,-360 · drag 2.15 · size 0:0, 0.342:6.944, 1:0 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360
- **Specs** @Ground(Part 20,1,20) — tex `14851056482` · VelPar · LE 1 Br 15 · life 0.15..0.75 · duration 15, Rate 250 · speed 18.709..99.782 · spread 360,-360 · drag 2.15 · size 1.247 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867
- **Specs2** @Ground(Part 20,1,20) — tex `14851056482` · VelPar · LE 1 Br 15 · life 0.15..0.75 · duration 15, Rate 250 · speed 18.709..99.782 · spread 360,-360 · drag 2.15 · size 2.494 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867
- **Lighting (2)** ×2 @Ground(Part 20,1,20) (2) — tex `15134927040` (4x4 OneShot) · VelPar · LE 0 Br 0 · life 0.15..0.75 · duration 15, Rate 45 · speed 31.182 · spread 15,-15 · drag 0.45 · size 0:0±2.494, 0.1:0.154±2.494, 0.2:0.358±2.494, 0.3:0.572±2.494, 0.4:0.766±2.494, 0.5:0.927±2.494, 0.6:1.052±2.494, 0.7:1.142±2.494, 0.8:1.203±2.494, 0.9:1.237±2.494, 1:1.247±2.494 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot 90 · Z 0.015 · squash 0:0±1, 0.1:0.124±1, 0.2:0.287±1, 0.3:0.458±1, 0.4:0.614±1, 0.5:0.743±1, 0.6:0.843±1, 0.7:0.916±1, 0.8:0.964±1, 0.9:0.992±1, 1:1±1
- **Specs** @Ground(Part 20,1,20) — tex `14851056482` · VelPar · LE 0 Br 0 · life 0.15..0.75 · duration 15, Rate 250 · speed 18.709..99.782 · spread 360,-360 · drag 2.15 · size 1.247 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867
- **Specs [Larger]** @Ground(Part 20,1,20) — tex `14834666396` · Facing · LE 0 Br 0 · life 0.15..0.45 · duration 15, Rate 250 · speed 6.236..18.709 · drag 2.15 · size 0:0, 0.334:1.973±0.399, 1:0 · transp 0 > 1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -600..500 · Z 0.015

### vfx archive (ones that i probably wont use anymore)/Hand_Fx
![[rvs_photo_0029.jpg|360]]
8 emitters · 7/8 one-shot (EmitCount) · ends about 1.95s

- **--** @Hand_Fx(Part 1,2,1) — tex `106658519491173` · Facing · LE 5 Br 15 · life 0.15..1.95 · EmitCount 250, Rate 120 · speed 0..1 · spread 500,-500 · size 0.362±0.247 > 0 · transp 0 · color #8961ff · rot -500..500 · rotSpeed -150..150
- **--** @Hand_Fx(Part 1,2,1) — tex `97934859217020` · Facing · LE 5 Br 15 · life 0.15..0.35 · EmitCount 250, Rate 500 · speed 1..5 · spread 500,-500 · size 0.772±0.247 > 0 · transp 0 · color #8961ff · rot -500..500 · rotSpeed -150..150
- **--** @Hand_Fx(Part 1,2,1) — tex `97934859217020` · VelPar · LE 5 Br 15 · life 0.15..0.35 · EmitCount 250, Rate 200 · speed 10..25 · drag 25 · size 0.772±0.247 > 0 · transp 0 · color #8961ff · Z 0.75 · squash 0:0, 0.816:-0.084, 1:-2
- **--** @Hand_Fx(Part 1,2,1) — tex `97934859217020` · VelPar · LE 0 Br 0 · life 0.15..0.35 · EmitCount 250, Rate 200 · speed 10..25 · drag 25 · size 0.772±0.247 > 0 · transp 0 · color #8961ff · Z 0.76 · squash 0:0, 0.816:-0.084, 1:-2
- **--** @Hand_Fx(Part 1,2,1) — tex `97934859217020` · Facing · LE 0 Br 0 · life 0.15..0.35 · EmitCount 250, Rate 500 · speed 1..5 · spread 500,-500 · size 0.772±0.247 > 0 · transp 0 · color #8961ff · rot -500..500 · rotSpeed -150..150
- **--** @Hand_Fx(Part 1,2,1) — tex `106658519491173` · Facing · LE 0 Br 0 · life 0.15..1.95 · EmitCount 250, Rate 120 · speed 0..1 · spread 500,-500 · size 0.362±0.247 > 0 · transp 0 · color #8961ff · rot -500..500 · rotSpeed -150..150
- **Swirls** @Fx — tex `14471362207` (8x8 OneShot) · Facing · LE 5 Br 15 · life 0.65..0.85 · EmitCount 250, Rate 15 · speed 0..1 · spread 500,-500 · size 0:1, 0.539:0.822, 1:0 · transp 0 · color #8961ff · rot -500..500
- **Dark Star** @Fx — tex `93670983968306` · Facing · LE -5 Br 5 · life 0.35 · Rate 5 · speed 0.01 · size 0:0, 0.523:1.75±1.038, 1:0 · transp 0:0, 0.728:0, 1:1 · color #a26cff

### vfx archive (ones that i probably wont use anymore)/Impact
![[rvs_photo_0030.jpg|360]]
22 emitters · 22/22 one-shot (EmitCount) · ends about 4s

- **Sparks** @Attachment — tex `7681399417` · VelPar · LE 1 Br 50 · life 0.25..1 · EmitCount 25 · speed 0..400 · spread -360,360 · drag 5 · size 0:4.045±2.023, 0.6:4.045±2.023, 1:0 · transp 0 · color #1115ff · rot 90 · Z 2.427 · Locked
- **Specs** @Attachment — tex `7481145065` · VelPar · LE -10 · life 0.25..1.25 · EmitCount 90 · speed 0..625.432 · spread -360,360 · drag 5 · acc 27.363,13.681,-27.363 · size 0:0.933±0.933, 0.55:0.933±0.933, 1:0 · transp 0 > 1 · color #000000 · rot -90 · Z 3.731 · squash 0:0, 0.411:0, 0.497:3, 0.576:0.037, 1:0 · Locked
- **WindWave** @Attachment — tex `9710639706` · Facing · LE 1 Br 4.5 · life 0.05..0.5 · EmitCount 3 · speed 0.023 · size 0:45.751, 0.4:91.502, 1:114.378 · transp 0:1, 0.2:0.5, 0.4:0.95, 1:1 · color #ffffff > #000000 · rot -360..360 · Locked
- **Flare** @Attachment — tex `10556525755` · Facing · LE 1 Br 15 · life 0.125..0.25 · EmitCount 15 · speed 0.033 · spread -360,360 · size 0:0, 0.2:35.536, 0.398:25.764±9.772, 0.6:35.536, 1:0 · transp 0 · color #2c7dff · rot -360..360 · squash 0:-1.5±0.25, 0.045:1.688±0.125, 0.064:-3, 0.123:2.475, 0.156:-3, 1:1.5±0.25 · Locked
- **Black1** @Attachment — tex `6763809313` · VelPar · LE 0 · life 0.45..0.85 · EmitCount 15 · speed 355.359..675.182 · spread 70,70 · drag 8 · acc 0,-124.376,0 · size 0:0, 0.119:4.55±4.55, 1:0 · transp 0 · color #000000 · rot 90 · rotSpeed -5..5 · Z 5.33 · velInherit 0.2
- **Shockwave** @Attachment — tex `10696685605` · VelPerp · LE 1 Br 100 LI 0.5 · life 0.2..0.5 · EmitCount 8 · speed 4.623 · spread 50,50 · size 0 > 69.349 · transp 0:1, 0.2:1, 0.362:0, 0.687:0.969, 1:1 · color #555555 · rot -360..360 · rotSpeed 700 · Z 3.467 · Locked
- **Main 2** @Attachment — tex `7384570849` · Facing · LE 1 Br 30 · life 0.1..0.3 · EmitCount 10 · speed 0..469.611 · spread -360,360 · drag 5 · size 0:35.536, 0.625:14.659, 1:0 · transp 0 · color 0:#0019ff, 0.301:#0022ff, 0.547:#0800ff, 1:#0011ff · rot -360..360 · Z 5.239 · Box/Surface/InAndOut · Locked
- **Main** @Attachment — tex `7384570849` · Facing · LE 1 Br 20 · life 0.1..0.5 · EmitCount 15 · speed 240.717 · spread -360,360 · drag 8 · size 38.705 > 0 · transp 0 · color 0:#0011ff, 0.481:#0741ff, 1:#0011ff · rot -360..360 · Z 3.852 · Box/Surface/Outward · Locked
- **Main 3** @Attachment — tex `7384570849` · Facing · LE 1 Br 3 · life 0.1..0.5 · EmitCount 20 · speed 106.608..269.053 · spread -360,360 · drag 2 · size 43.261 > 0 · transp 0 · color #0f27ff · rot -360..360 · Z 4.305 · Box/Surface/Outward · Locked
- **Debris** @Attachment — tex `8261931399` · VelPar · LE 1 Br 100 · life 0.6..1 · EmitCount 50 · speed 96.686..268.557 · spread -360,360 · drag 1.75 · size 0:0, 0.035:0, 0.248:1.37, 0.396:0.282, 0.429:1.088, 0.449:0.282, 1:0 · transp 0:1, 0.138:0, 0.399:0.212, 0.72:0.631, 1:1 · color 0:#0324ff, 0.444:#0c10ff, 1:#1500ff · rot -80..80 · Z 5.635 · squash 0:0, 0.5:-0.075±0.9, 1:0 · Locked
- **Star 1** @Attachment — tex `10556591596` · Facing · LE 1 · life 0.3 · EmitCount 1 · speed 0.007 · size 0:0, 0.2:62.871, 0.4:96.768, 0.6:100.347, 0.8:71.046, 1:4.364 · transp 0 · color #4671ff · Z 1.167 · Locked
- **Smoke2** @Attachment — tex `10446047726` · Facing · LE -0.35 LI 0.5 · life 1..4 · EmitCount 3 · speed 40..150 · spread 0,123123120 · drag 3 · size 17.608 · transp 0 > 1 · color #ffffff · rot -360..360 · rotSpeed 5..10 · Z 0.978
- **Smoke** @Attachment — tex `10446047726` · Facing · LE -0.35 LI 0.5 · life 1..4 · EmitCount 5 · speed 213.215..355.359 · spread 0,123123120 · drag 5.5 · size 24.875 · transp 0 > 1 · color #ffffff · rot -360..360 · rotSpeed 5..10 · Z 3.554
- **Circles** @Attachment — tex `7704340267` · Facing · LE 1 Br 10 · life 0.5..1.5 · EmitCount 6 · speed 177.68..266.519 · spread 190,190 · drag 2.5 · size 0:0, 0.229:9.978±3.326, 0.689:16.629±2.494, 1:0 · transp 0 · color #0f27ff · rotSpeed -800 · Z 9.312
- **Shock** @Attachment — tex `6863041721` · VelPerp · LE 0 LI 0.35 · life 0.45..2 · EmitCount 50 · speed 0.194 · drag 2 · size 0:0, 0.026:14.825±5.247, 0.071:28.302±6.289, 0.144:39.982±8.367, 0.307:51.662±12.251, 1:62.444±9.434 · transp 0:0, 0.225:0.244±0.156, 0.508:0.531±0.3, 0.684:0.762±0.194, 0.883:0.95±0.039, 1:1 · color #000000 · rot -360..360 · rotSpeed 20..60 · Z 1.161 · Locked
- **Shockwave** @Attachment — tex `10696685605` · VelPerp · LE 1 Br 100 LI 0.5 · life 0.5..1 · EmitCount 8 · speed 4.623 · spread 50,50 · size 0 > 69.349 · transp 0:1, 0.2:1, 0.362:0, 0.687:0.969, 1:1 · color #555555 · rot -360..360 · rotSpeed 700 · Z 3.467 · Locked
- **Circles** @Impact(Part 60.294,2.461,60.067) — tex `7704340267` · Facing · LE 1 Br 10 · life 0.3..0.6 · EmitCount 6, Rate 25 · speed 47.782..71.673 · spread 65,65 · drag 2.5 · size 0:0, 0.229:2.683±0.894, 0.689:4.472±0.671, 1:0 · transp 0 · color #0f27ff · rotSpeed -800 · Z 2.504
- **Debris** @Impact(Part 60.294,2.461,60.067) — tex `9860671127` · Facing · LE 0 Br 11 · life 0.2..2.5 · EmitCount 45 · speed 76.608..340.479 · spread 45,45 · drag 7.5 · acc 0,-86.223,0 · size 0:0, 0.05:0.766±0.766, 1:0 · transp 0 · color #1d130e · rot -360..360 · rotSpeed -360..360
- **Main 2, Main 1** ×2 @Impact(Part 60.294,2.461,60.067) (2) — tex `7384570849` · Facing · LE 1 Br 25 · life 0.4..0.8 · EmitCount 15, Rate 250 · speed 0..10 · acc 0,5,0 · size 0:4.88±0.5, 0.222:2.47±1, 1:0 · transp 0:1, 0.035:0, 0.729:0, 1:1 · color 0:#0019ff, 0.301:#0022ff, 0.547:#0800ff, 1:#0011ff · rot -360..360 · Z 0.841 · Disc/Volume/Inward · Locked · emitFace Bottom
- **Wind** @Attachment1 — tex `10696685605` · VelPerp · LE 0 · life 0.4..1 · EmitCount 15 · speed 0.095 · drag 11 · size 0:17.816, 0.3:30.287, 1:35.631 · transp 0:0, 0.5:0, 0.79:0.237±0.237, 1:1 · color #ffffff > #000000 · rot 0..360 · rotSpeed 360..720
- **WindBig** @Attachment1 — tex `10696685605` · VelPerp · LE 0 · life 0.4..1 · EmitCount 15 · speed 0.135 · drag 11 · size 0:25.123, 0.3:42.709, 1:50.246 · transp 0:0, 0.5:0, 0.79:0.237±0.237, 1:1 · color #ffffff > #000000 · rot 0..360 · rotSpeed 360..720

### vfx archive (ones that i probably wont use anymore)/Overdrive Black
![[rvs_photo_0031.jpg|360]]
9 emitters · 0/9 one-shot (EmitCount) · ends about 0.56s

- **Shockwaves** @Fx — tex `107305506451158` · VelPerp · LE 0 Br 0 · life 0.15..0.35 · Rate 10 · speed 0.015 · spread 45,-45 · size 0:3.287±2.582, 0.419:8.12±2.015, 1:10±1.93 · transp 0.709 > 1 · color #9869ff · rot 36
- **Shockwaves** @Fx — tex `107305506451158` · VelPerp · LE 0 Br 0 · life 0.15..0.35 · Rate 10 · speed 0.015 · spread 45,-45 · size 0:3.287±2.582, 0.419:8.12±2.015, 1:10±1.93 · transp 0.709 > 1 · color #ff4649 · rot 36
- **Shockwaves** @Fx — tex `109679345934818` · VelPerp · LE 0 Br 0 · life 0.15..0.35 · Rate 10 · speed 0.015 · spread 45,-45 · size 0:3.287±2.582, 0.419:8.12±2.015, 1:10±1.93 · transp 0.709 > 1 · color #ff4649 · rot 36
- **Shockwaves** @Fx — tex `109679345934818` · VelPerp · LE 0 Br 0 · life 0.15..0.35 · Rate 10 · speed 0.015 · spread 45,-45 · size 0:3.287±2.582, 0.419:8.12±2.015, 1:10±1.93 · transp 0.709 > 1 · color #9869ff · rot 36
- **Shockwaves** @Fx — tex `127913473810299` · VelPerp · LE 0 Br 0 · life 0.15..0.35 · Rate 10 · speed 0.015 · spread 45,-45 · size 0:3.287±2.582, 0.419:8.12±2.015, 1:10±1.93 · transp 0.709 > 1 · color #ff4649 · rot 36
- **Shockwaves** @Fx — tex `127913473810299` · VelPerp · LE 0 Br 0 · life 0.15..0.35 · Rate 10 · speed 0.015 · spread 45,-45 · size 0:3.287±2.582, 0.419:8.12±2.015, 1:10±1.93 · transp 0.709 > 1 · color #9869ff · rot 36
- **Slashes** @Overdrive Black(Part 5,5,5) — tex `140180394283596` · VelPerp · LE 0 Br 0 · life 0..0.095 · Rate 500 · speed 0.015 · spread 360,-360 · size 2±0.695 > 2±0.532 · transp 0 · color 0:#ff696b, 0.494:#4b3eff, 1:#ff696b · rot -360..360 · squash 1.708±0.322 > 4.053±1.962
- **Stars** @Overdrive Black(Part 5,5,5) — tex `89520195831183` (4x4 OneShot) · Facing · LE 0 Br 0 · life 0.25..0.56 · Rate 500 · speed 90..150 · spread 360,-360 · drag 25 · size 0.619±0.695 > 0 · transp 0 · color 0:#ff696b, 0.494:#4b3eff, 1:#ff696b · rot -360..360 · rotSpeed -1500..1500
- **Stars** @Overdrive Black(Part 5,5,5) — tex `15472703101` (4x4 OneShot) · Facing · LE 0 Br 0 · life 0.25..0.56 · Rate 500 · speed 90..150 · spread 360,-360 · drag 25 · size 0.619±0.695 > 0 · transp 0 · color 0:#ff696b, 0.494:#4b3eff, 1:#ff696b · rot -360..360 · rotSpeed -1500..1500

### vfx archive (ones that i probably wont use anymore)/Slashes
![[rvs_photo_0032.jpg|360]]
7 emitters · 2/7 one-shot (EmitCount) · ends about 0.25s

- **Slash** @FX — tex `14006234837` (4x4 OneShot) · VelPerp · LE 1 Br 15 · life 0.15..0.25 · Rate 45 · speed 0.01 · spread 360,-360 · size 0:5±3, 0.333:7.817±3, 0.667:10.801±3, 1:15±3, 1:15±3 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -500..500 · rotSpeed -1500..1500
- **Slash [Variant]** @FX — tex `13712001094` (4x4 OneShot) · VelPerp · LE 1 Br 15 · life 0.15..0.25 · Rate 45 · speed 0.01 · spread 360,-360 · size 0:5±3, 0.333:7.817±3, 0.667:10.801±3, 1:15±3, 1:15±3 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -500..500 · rotSpeed -1500..1500
- **Slash [Variant]** @FX — tex `13780268621` (4x4 OneShot) · VelPerp · LE 1 Br 5.88 · life 0..0.25 · EmitCount 1, Rate 15 · speed 0.1 · spread 360,-360 · size 0:5±3, 0.333:7.817±3, 0.667:10.801±3, 1:15±3, 1:15±3 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -500..500 · rotSpeed -700..600 · Z 1
- **Slash [Variant]** @FX — tex `13780268621` (4x4 OneShot) · VelPerp · LE 0 Br 0 · life 0..0.25 · EmitCount 1, Rate 45 · speed 0.1 · spread 360,-360 · size 0:5±3, 0.333:7.817±3, 0.667:10.801±3, 1:15±3, 1:15±3 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -500..500 · rotSpeed -700..600 · Z 1
- **Slash [Variant]** @FX — tex `10031303479` (4x4 OneShot) · VelPerp · LE 0 Br 0 · life 0.15..0.25 · Rate 45 · speed 0.01 · spread 360,-360 · size 0:5±3, 0.333:7.817±3, 0.667:10.801±3, 1:15±3, 1:15±3 · transp 0 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -500..500 · rotSpeed -1500..1500
- **Flares** @Slashes(Part 15,15,15) — tex `1084970835` · Facing · LE 1 Br 5 · life 0..0.15 · Rate 65 · speed 0.01 · size 3.866±1 > 0.322 · transp 0 > 1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360 · squash -1
- **Lines** @Slashes(Part 15,15,15) — tex `15292043166` · Facing · LE 1 Br 5 · life 0..0.15 · Rate 65 · speed 0.01 · size 0:13.146±1, 0.07:8.329, 0.292:3.416, 1:0 · transp 0 > 1 · color 0:#ffdf60, 0.619:#ffd779, 1:#ffb867 · rot -360..360 · squash 1

### vfx archive (ones that i probably wont use anymore)/Smoke_Debris
![[rvs_photo_0033.jpg|360]]
2 emitters · 2/2 one-shot (EmitCount) · ends about 1.7s

- **SmokeMain** @Smoke/Debris(Part 4,1,2) — tex `10446047726` · Facing · LE 0 Br 11 · life 0.75..1.7 · EmitCount 25 · speed 14.01..68.493 · spread 90,180 · drag 11 · acc 0,-25.686,0 · size 0:0, 0.2:4.256±0.426, 1:8.513±0.426 · transp 0:1, 0.2:0.25±0.25, 1:1 · color #322b26 · rot -360..360 · rotSpeed -22..22 · Box/Surface/Inward
- **Debris** @Smoke/Debris(Part 4,1,2) — tex `9860671127` · Facing · LE 0 Br 11 · life 0.5..1 · EmitCount 15 · speed 73.868..110.802 · spread 90,90 · drag 7.5 · acc 0,-75.04,0 · size 0:0, 0.05:0.308±0.308, 1:0 · transp 0 · color #1d130e · rot -360..360 · rotSpeed -360..360 · emitFace Bottom

### vfx archive (ones that i probably wont use anymore)/Some Slash
![[rvs_photo_0034.jpg|360]]
26 emitters · 26/26 one-shot (EmitCount) · beats 0s×13, 0.09s×5, 0.1s×8 · ends about 6.67s

- **Rocks** @Some Slash(Part 10,10,42) — tex `15382232245` (2x2 Loop 1.44fps) · Facing · LE 0 · life 0.3..1 · EmitCount 35, Rate 125 · speed 1.5..150 · spread 15,15 · drag 7.2 · acc 0,-5,0 · size 0:0, 0.501:0.438±0.438, 1:0 · transp 0 · color #a6a6a6 · rot -360..360 · rotSpeed -50..50 · Box/Volume/Inward · Locked · emitFace Front
- **Fire** @Some Slash(Part 10,10,42) — tex `13480252724` (4x4 OneShot) · Facing · LE 0 Br 10 · life 0.4..0.7 · EmitCount 15, Rate 125 · speed 1.44..144 · spread 15,15 · drag 7 · size 0:0, 0.299:1.312±1.312, 1:0 · transp 0 · color #ff6262 · rot -360..360 · rotSpeed -120..120 · squash 0.2 · Box/Volume/Inward · Locked · emitFace Front
- **Lines** @Some Slash(Part 10,10,42) — tex `15382218803` · VelPar · LE 0.5 Br 10 · life 0.5..1 · EmitCount 50, Rate 125 · speed 1.44..250 · spread 3,3 · drag 7 · size 0:0, 0.354:1.728±1.08, 0.539:0.804±0.847, 1:0 · transp 0 · color #ff6262 · rot 90 · squash 0 > 0.554±0.989 · Box/Surface/Inward · Locked · emitFace Front
- **Smoke** @Some Slash(Part 10,10,42) — tex `13548310607` (2x2 OneShot) · Facing · LE 1 Br 6 · life 0.299..1.122 · EmitCount 25, Rate 125 · speed 1.44..200 · spread 5,5 · drag 5.76 · size 2.7 > 16.991±7.432 · transp 0:1, 0.496:0.981, 1:1 · color #ffffff · rot 0..360 · squash 0.2 · Box/Surface/Inward · Locked · emitFace Front
- **Stars** @Some Slash(Part 10,10,42) — tex `15382243987` · Facing · LE 0.5 Br 10 · life 0.3..0.9 · EmitCount 45, Rate 125 · speed 1..200 · spread 12,12 · drag 5.5 · size 0:0, 0.352:1.08±1.08, 1:0 · transp 0 · color #ff6262 · rot -360..360 · rotSpeed -120..120 · Box/Surface/Inward · Locked · emitFace Front
- **Specs** @Some Slash(Part 10,10,42) — tex `14111878332` · Facing · LE 0.5 Br 4.59 · life 0.3..1.7 · EmitCount 45, Rate 125 · speed 1.44..144 · spread 15,15 · drag 7.25 · size 0:0, 0.5:1.382±1.382, 1:0 · transp 0 · color #ff6262 · rot -360..360 · rotSpeed -150..150 · squash 0 > -0.637±0.6 · Box/Volume/Inward · Locked · emitFace Front
- **Wind** @Dash — tex `15382182983` · VelPerp · LE 1 Br 7.58 · life 0.8..1.2 · EmitCount 25, Rate 125 · speed 5.16..288 · spread 5,5 · drag 9 · size 4.927 > 15.393±5.253 · transp 0:1, 0.503:0.988, 1:1 · color #aa3535 · rot -360..360 · rotSpeed -360..360 · Box/Volume/Inward · Locked
- **Wind** @Dash — tex `15382193057` (4x4 OneShot) · VelPerp · LE 1 Br 7.58 · life 0.8..1.2 · EmitCount 20, Rate 125 · speed 5.16..288 · spread 5,5 · drag 9 · size 4.927 > 15.393±5.253 · transp 0:1, 0.499:0.969, 1:1 · color #ffffff · rot -360..360 · Box/Volume/Inward · Locked
- **Wind** @Dash — tex `15382193057` (4x4 OneShot) · VelPerp · LE 1 Br 7.58 · life 0.8..1.2 · EmitCount 20, Rate 125 · speed 5.16..288 · spread 5,5 · drag 9 · size 4.927 > 15.393±5.253 · transp 0:1, 0.499:0.969, 1:1 · color #aa3535 · rot -360..360 · Box/Volume/Inward · Locked
- **Wind** @Dash — tex `15382182983` · VelPerp · LE 1 Br 7.58 · life 0.8..1.2 · EmitCount 25, Rate 125 · speed 5.16..288 · spread 5,5 · drag 9 · size 4.927 > 15.393±5.253 · transp 0:1, 0.503:0.988, 1:1 · color #ffffff · rot -360..360 · rotSpeed -360..360 · Box/Volume/Inward · Locked
- **Lines** @Dash — tex `15369336203` · VelPar · LE 1 Br 3 · life 0.6..1 · EmitCount 100, Rate 125 · speed 1..250 · drag 8 · size 0:0, 0.115:0.875±0.875, 0.2:2.062±2.062, 1:0 · transp 0 · color #ff4646 · rot 90 · squash 0.1 · Locked
- **Wind** @Slash(ori 0,180,-43.682) — tex `10316078099` · VelPerp · LE 0 Br 10 · life 0.25..2 · EmitCount 0, duration 4, Rate 15 (off) · speed 0.1 · spread 10,10 · drag 5 · size 0:0, 0.174:5.375±1.853, 1:10±2.814 · transp 0:0.931, 0.597:1, 0.883:0.994±0.006, 1:1 · color #ffffff · rot -90..90 · rotSpeed -150..150 · Z 2.426 · Locked · TimeScale 0.75
- **Wind** @Slash(ori 0,180,-43.682) — tex `10316078099` · VelPerp · LE 0 Br 10 · life 0.25..2 · EmitCount 12, delay 0.09, Rate 15 · speed 0.1 · spread 10,10 · drag 5 · size 0:0, 0.174:10.38±3.367, 1:15±5.019 · transp 0:0.969, 0.597:1, 0.883:0.994±0.006, 1:1 · color #ffffff · rot -90..90 · rotSpeed -150..150 · Z 2.426 · Locked · TimeScale 0.75
- **WindShockwave** @Slash(ori 0,180,-43.682) — tex `9610856825` · VelPerp · LE 0 Br 10 · life 0.25..1 · EmitCount 5, delay 0.09, Rate 15 · speed 0.1 · spread 10,10 · drag 5 · size 0:0, 0.3:10.5, 1:8.62 · transp 0:0.969, 0.597:1, 0.883:0.994±0.006, 1:1 · color #ffffff · rot -90..90 · Z 2.426 · Locked · TimeScale 0.75
- **Slash** @Slash(ori 0,180,-43.682) — tex `13805841956` (4x4 OneShot) · VelPerp · LE 1 Br 4 · life 0.3 · EmitCount 3, delay 0.09, Rate 10 · speed 0.001 · spread 4,4 · size 10 · transp 0:1, 0.502:0, 1:1 · color #aa3535 · rot -70 · rotSpeed -200 · Z 1
- **Slash** @Slash(ori 0,180,-43.682) — tex `13806175054` (4x4 OneShot) · VelPerp · LE 1 Br 4 · life 0.3 · EmitCount 3, delay 0.09, Rate 10 · speed 0.001 · spread 4,4 · size 13 · transp 0:1, 0.502:0, 1:1 · color #aa3535 · rot -70 · rotSpeed -200 · Z 1
- **SlashCircle** @Slash(ori 0,180,-43.682) — tex `15403933115` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.3 · EmitCount 5, delay 0.09, Rate 12 · speed 0.001 · spread 4,4 · size 15 · transp 0:1, 0.502:0, 1:1 · color #aa3535 · rot -360..360 · rotSpeed -400 · Z 1
- **Specs** @SlashPart(ori 0,180,-43.682) — tex `8242018934` · Facing · LE 1 Br 7.58 · life 0.9..2 · EmitCount 35, delay 0.1, Rate 24 · speed 45..125 · spread 360,360 · drag 9 · size 0:0, 0.132:1.25±0.524, 1:0 · transp 0 · color #ff4646 · rot -360..360 · rotSpeed -45..45 · squash 0.1 · Locked
- **Lines (2)** ×2 @SlashPart(ori 0,180,-43.682) (2) — tex `15369336203` · VelPar · LE 1 Br 3 · life 0.6..1 · EmitCount 30, delay 0.1, Rate 20 · speed 1..100 · drag 10 · size 0:0, 0.101:1.643±0.52, 1:0 · transp 0 · color #ff4646 · rot 90 · squash 0.1 · Locked
- **Fire** @SlashPart(ori 0,180,-43.682) — tex `13480197458` (4x4 OneShot) · Facing · LE 1 Br 7.58 · life 0.9..2 · EmitCount 15, delay 0.1, Rate 24 · speed 45..125 · spread 360,360 · drag 9 · size 0:0, 0.132:1.25±0.524, 1:0 · transp 0 · color #ff6262 · rot -360..360 · rotSpeed -45..45 · squash 0.2 · Locked
- **Stars** @SlashPart(ori 0,180,-43.682) — tex `15382494444` · VelPar · LE 1 Br 3 · life 1..2.6 · EmitCount 4, delay 0.1, Rate 3 · speed 25..100 · spread 5,5 · drag 7 · size 0:0, 0.101:3.125±1.645, 1:0 · transp 0 · color #ff4646 · rot 90 · squash 1 · Locked
- **Stars** @SlashPart(ori 0,180,-43.682) — tex `15382494444` · VelPar · LE 1 Br 3 · life 1..2.6 · EmitCount 4, delay 0.1, Rate 20 · speed 25..100 · spread 5,5 · drag 7 · size 0:0, 0.1:3.188±1.645, 1:0 · transp 0 · color #ff4646 · rot 90 · squash 1 · Locked
- **Lines** @SlashPart(ori 0,180,-43.682) — tex `15382102438` · VelPar · LE 1 Br 7.58 · life 0.3..0.6 · EmitCount 25, delay 0.1, Rate 24 · speed 45..125 · spread 360,360 · drag 9.5 · size 0:0, 0.132:1.25±0.524, 1:0 · transp 0 · color #ff6262 · rot 90 · squash 0.75 · Locked
- **Impact** @SlashPart(ori 0,180,-43.682) — tex `15382659188` · Facing · LE 1 Br 6 · life 0.14 · EmitCount 1, delay 0.1, Rate 5 · speed 0 · size 18 · transp 0:1, 0.5:0, 1:1 · color #ff4646 · rot -360..360 · squash 0.2 · Locked
- **Line** @GroundLine — tex `15382618019` · VelPerp · LE 0.2 Br 20 · life 4 · EmitCount 3, Rate 3 · speed 0.001 · size 8.5 > 9 · transp 0:1, 0.5:0, 1:1 · color #aa4c4c > #000000 · squash 2.5 · Locked

