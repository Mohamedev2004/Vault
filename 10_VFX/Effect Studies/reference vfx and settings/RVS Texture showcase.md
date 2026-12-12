---
aliases: []
tags: [roblox, vfx, particles, beams, reference, reverse-engineering, measured]
type: reference
last_updated: 2026-11-12
status: complete
---
# RVS Texture showcase

Layer-by-layer settings read from `UNSORTED_OS_RESOURCES.rbxl` (Measured 2026-11-12). Part of [[reference vfx and settings]]: read that note first for the method and the shorthand.

Shorthand: `tex` = texture id (`rbxassetid://<id>`); `(4x4 OneShot)` = flipbook; Facing / VelPerp / VelPar = Orientation; LE = LightEmission, Br = Brightness, LI = LightInfluence; `a > b` = start > end, `t:v` lists = keypoints, `±e` = envelope; `EmitCount / delay / duration` = the EmitCount / EmitDelay / EmitDuration attributes; `Rate n (off)` = Enabled false; `Z` = ZOffset; `@Name` = the attachment or part that holds the layer; `×N` = N identical layers. Defaults are left out (spread 0, drag 0, acc 0, rotation 0, Z 0, Br 1, LI 0, Box emitter, not locked, TimeScale 1).


## Textures/Flipbooks

### Textures/Flipbooks/2x2Butterfly
![[rvs_photo_0255.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `11362067232` (2x2 OneShot) · Facing · LE 1 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 2 · transp 0:1, 0.502:0, 1:1 · color #d873ff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/2x2Phoenix
![[rvs_photo_0256.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `14475651883` (2x2 OneShot) · Facing · LE 1 · life 2 · Rate 0.7 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ffffff

### Textures/Flipbooks/4x4???
![[rvs_photo_0257.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14200879082` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #8c8bff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4BloodSplash
![[rvs_photo_0258.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14601007537` (4x4 OneShot) · Facing · LE 0 Br 0.4 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #a40000 · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4BubblePop
_No photo: its texture no longer loads from Roblox (asset fetch fails) (see [[reference vfx and settings]], Photos)._
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `9295449811` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0:1, 0.502:0, 1:1 · color #7b91ff · rot -360..360

### Textures/Flipbooks/4x4CartoonShockwave
![[rvs_photo_0260.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `13705118182` (4x4 OneShot) · Facing · LE 1 · life 2 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0:1, 0.502:0, 1:1 · color #6bb1ff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Confetti
![[rvs_photo_0261.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `11137599166` (4x4 OneShot) · Facing · LE 1 Br 5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0:1, 0.502:0, 1:1 · color #ff5b80 · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Crack
![[rvs_photo_0262.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **Crack** @Attachment — tex `13783882492` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 2 · speed 0.001 · drag 1 · size 3 · transp 0:1, 0.499:0, 1:1 · color #000000

### Textures/Flipbooks/4x4ElectroBall
![[rvs_photo_0263.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12360035207` (4x4 OneShot) · Facing · LE 1 Br 15 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #587aff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Glitch
![[rvs_photo_0264.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **Glitch** @Attachment — tex `12237413962` (4x4 OneShot) · Facing · LE 1 Br 5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 2 · transp 0:1, 0.498:0, 1:1 · color #ff3232 · rot -360..360

### Textures/Flipbooks/4x4HeartDissolve
![[rvs_photo_0265.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `12758468376` (4x4 OneShot) · Facing · LE 0 Br 4 · life 1 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0:1, 0.502:0, 1:1 · color #ff5fbe > #000000 · rot -10..10 · rotSpeed -10..10

### Textures/Flipbooks/4x4HeartLightning
![[rvs_photo_0266.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14431633138` (4x4 OneShot) · Facing · LE 1 Br 10 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #c6578e · rot -1000..1000

### Textures/Flipbooks/4x4KanjiFlipbook
![[rvs_photo_0267.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14990829312` (4x4 OneShot) · Facing · LE 1 Br 5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #f95d5c

### Textures/Flipbooks/4x4Lightning
![[rvs_photo_0268.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14366190868` (4x4 OneShot) · Facing · LE 1 Br 2 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #8692ff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Lightning#2
![[rvs_photo_0269.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `9732664178` (4x4 OneShot) · Facing · LE 1 Br 10 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #6b8cff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Lightning#3
![[rvs_photo_0270.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11862032588` (4x4 OneShot) · Facing · LE 1 Br 15 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #6676ff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4LightningStrike
![[rvs_photo_0271.jpg|360]]
1 emitters · 1/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `15923930072` (4x4 OneShot) · Facing · LE 1 Br 5 · life 1 · EmitCount 1, Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #4d92ff · rot -90

### Textures/Flipbooks/4x4LineDisolve
![[rvs_photo_0272.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `16433757077` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 1.5 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #603bc6 · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4MagicBurst
![[rvs_photo_0273.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11895782540` (4x4 OneShot) · Facing · LE 1 Br 5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0:1, 0.502:0, 1:1 · color #ff6660 · rot -1000..1000

### Textures/Flipbooks/4x4MagicBurst#2
![[rvs_photo_0274.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13582043821` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #a0dcde > #80d7de · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Runes
![[rvs_photo_0275.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11910560348` (4x4 OneShot) · Facing · LE 1 Br 15 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #5350cd

### Textures/Flipbooks/4x4SandAuraThing
![[rvs_photo_0276.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `12386017408` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Shock
_No photo: its texture no longer loads from Roblox (asset fetch fails) (see [[reference vfx and settings]], Photos)._
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `16651298188` (4x4 OneShot) · Facing · LE 1 Br 15 · life 1 · Rate 2 · speed 0.001 · spread -360,360 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ff70d2

### Textures/Flipbooks/4x4Slash
_No photo: its texture no longer loads from Roblox (asset fetch fails) (see [[reference vfx and settings]], Photos)._
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `15657359362` (4x4 OneShot) · Facing · LE -1 · life 1 · Rate 1.5 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ad7eff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Slash#2
![[rvs_photo_0279.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `10843348496` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ffab8d · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Smoke
![[rvs_photo_0280.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `14442131728` (4x4 OneShot) · Facing · LE 1 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Smoke#2
![[rvs_photo_0281.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14709263628` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #b2b2b2 · rot -360..360 · rotSpeed -10..10

### Textures/Flipbooks/4x4SmokeRing
![[rvs_photo_0282.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14709268503` (4x4 OneShot) · Facing · LE 1 Br 5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.5:0, 1:1 · color #b2b2b2 · rot -1000..1000

### Textures/Flipbooks/4x4Soul
![[rvs_photo_0283.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `15657357309` (4x4 OneShot) · Facing · LE 1 Br 5 · life 1 · Rate 1.3 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0:1, 0.502:0, 1:1 · color #8555ff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Sphere
![[rvs_photo_0284.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `14451121834` (4x4 OneShot) · Facing · LE 1 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 2.5 · transp 0:1, 0.502:0, 1:1 · color #5c87ff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Sphere#2
![[rvs_photo_0285.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14267547915` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ff3232 · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4Water
![[rvs_photo_0286.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14526168571` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #9ab2ff · rot -360..360 · rotSpeed -10..10

### Textures/Flipbooks/4x4WaterBubble
![[rvs_photo_0287.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14850580310` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #80a4ff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/4x4WaterRipple
![[rvs_photo_0288.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14709236536` (4x4 OneShot) · VelPerp · LE 1 · life 1 · Rate 2 · speed 0.001 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/8x8???
![[rvs_photo_0289.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `12414215754` (8x8 OneShot) · Facing · LE 1 Br 3 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #985fff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/8x8Confetti?
![[rvs_photo_0290.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2.73s

- **ParticleEmitter** @Attachment — tex `15841621175` (8x8 OneShot) · Facing · LE 1 Br 5 · life 1.5 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0:1, 0.502:0, 1:1 · color #ff3a6f · TimeScale 0.55

### Textures/Flipbooks/8x8Energy
![[rvs_photo_0291.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11446801985` (8x8 OneShot) · Facing · LE 1 Br 5 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #66b4ff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/8x8FlameWings
![[rvs_photo_0292.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `14776390707` (8x8 OneShot) · Facing · LE 1 Br 15 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0:1, 0.502:0, 1:1 · color #ff853d

### Textures/Flipbooks/8x8Lightning
![[rvs_photo_0293.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14197086122` (8x8 OneShot) · Facing · LE 1 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #7299ff · rot -1000..1000

### Textures/Flipbooks/8x8MagicAura
![[rvs_photo_0294.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14590103902` (8x8 OneShot) · Facing · LE 1 Br 10 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ff1919

### Textures/Flipbooks/8x8PurpleLightning
![[rvs_photo_0295.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **** @Attachment — tex `14079007947` (8x8 OneShot) · Facing · LE 1 Br 5 · life 1 · Rate 1.5 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ff8cff · rot -1000..1000

### Textures/Flipbooks/8x8RealisticFire
![[rvs_photo_0296.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11458438415` (8x8 OneShot) · Facing · LE 1 Br 15 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ff6b2f · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/8x8Shockwave
![[rvs_photo_0297.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13736910148` (8x8 OneShot) · Facing · LE 1 Br 10 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 0 > 4 · transp 0:1, 0.502:0, 1:1 · color #bd66ff · rot -1000..1000

### Textures/Flipbooks/8x8Slash
![[rvs_photo_0298.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12390183964` (8x8 OneShot) · VelPerp · LE 1 Br 15 · life 2 · Rate 5 · speed 0.001 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ff6aa6 · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/8x8Smoke
![[rvs_photo_0299.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14727016281` (8x8 OneShot) · Facing · LE 1 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/8x8Smoke#2
![[rvs_photo_0300.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `11828552375` (8x8 OneShot) · Facing · LE 0 Br 15 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0:1, 0.502:0, 1:1 · color #b2b2b2 · rot -1000..1000 · rotSpeed -10..10 · TimeScale 0.5

### Textures/Flipbooks/8x8Spherefx
![[rvs_photo_0301.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **SphereFX** @Attachment — tex `14709239500` (8x8 OneShot) · Facing · LE 1 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ff4c48

### Textures/Flipbooks/8x8SpookyFace
![[rvs_photo_0302.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `14947864431` (8x8 OneShot) · Facing · LE 1 Br 5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0:1, 0.502:0, 1:1 · color #904bd4

### Textures/Flipbooks/8x8Swirl
![[rvs_photo_0303.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `14793182993` (8x8 OneShot) · Facing · LE 1 Br 10 · life 2 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0:1, 0.502:0, 1:1 · color #499eff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Burst
![[rvs_photo_0304.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `15246593122` · VelPar · LE 1 Br 5 · life 2 · Rate 1 · speed 0.001 · spread -1000,1000 · drag 1 · size 5 · transp 0:1, 0.502:0, 1:1 · color #ffa956 · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/FancyCircle
![[rvs_photo_0305.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12873482835` · VelPerp · LE 1 Br 2 · life 2 · Rate 1 · speed 0.001 · drag 1 · size 5 · transp 0:1, 0.502:0, 1:1 · color #95b3ff

### Textures/Flipbooks/Fate
![[rvs_photo_0306.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12179045702` · Facing · LE 1 Br 5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0:1, 0.502:0, 1:1 · color #ffab4c

### Textures/Flipbooks/Lines
_No photo: its texture no longer loads from Roblox (asset fetch fails) (see [[reference vfx and settings]], Photos)._
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `16640652838` (2x2 OneShot) · Facing · LE 1 Br 5 · life 1 · Rate 1.5 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ffffff · rot -1000..1000

### Textures/Flipbooks/MagicCircle
![[rvs_photo_0308.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11902285919` · VelPerp · LE 0 Br 0 · life 1 · Rate 2 · speed 0.001 · drag 1 · size 4 · transp 0:1, 0.502:0, 1:1 · color #ffffff

### Textures/Flipbooks/MagicLines
![[rvs_photo_0309.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14475273913` · Facing · LE 1 Br 5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0:1, 0.502:0, 1:1 · color #ffffff

### Textures/Flipbooks/Part
![[rvs_photo_0310.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `14066311352` (8x8 OneShot) · Facing · LE -5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#10
![[rvs_photo_0311.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12779603482` (8x8 OneShot) · Facing · LE -5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#11
![[rvs_photo_0312.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14842257638` (4x4 OneShot) · Facing · LE -2 · life 1 · Rate 1.5 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#12
![[rvs_photo_0313.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `15011456461` (4x4 OneShot) · Facing · LE -5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#13
![[rvs_photo_0314.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12780365055` (8x8 OneShot) · Facing · LE -5 Br 15 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#14
![[rvs_photo_0315.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `11917388916` (4x4 OneShot) · Facing · LE -5 Br 15 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#15
![[rvs_photo_0316.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12683695494` (8x8 OneShot) · Facing · LE -5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#16
![[rvs_photo_0317.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `15011454473` (4x4 OneShot) · Facing · LE -3 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#17
![[rvs_photo_0318.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `15011447462` (4x4 OneShot) · Facing · LE -5 Br 5 · life 1 · Rate 1.5 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000

### Textures/Flipbooks/Part#18
![[rvs_photo_0319.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `15011441052` (4x4 OneShot) · Facing · LE -5 · life 1 · Rate 1.3 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#19
![[rvs_photo_0320.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11844017484` (4x4 OneShot) · Facing · LE -1 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#2
![[rvs_photo_0321.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `11941047152` (8x8 OneShot) · Facing · LE -5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#20
![[rvs_photo_0322.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11846336638` (4x4 OneShot) · Facing · LE -5 Br 15 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#21
![[rvs_photo_0323.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11749129449` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#22
![[rvs_photo_0324.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `12123878312` (4x4 OneShot) · Facing · LE -5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#23
![[rvs_photo_0325.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `15011478368` (4x4 OneShot) · Facing · LE -5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0 > 1 · color #ffffff · rot -1000..1000

### Textures/Flipbooks/Part#24
![[rvs_photo_0326.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `15011464541` (8x8 OneShot) · Facing · LE -5 Br 15 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#25
![[rvs_photo_0327.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14354336687` (4x4 OneShot) · Facing · LE -2 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#26
![[rvs_photo_0328.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `15011474319` (4x4 OneShot) · Facing · LE 0 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#27
![[rvs_photo_0329.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `15011471927` (4x4 OneShot) · Facing · LE -10 Br 5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000

### Textures/Flipbooks/Part#28
![[rvs_photo_0330.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `15011468690` (4x4 OneShot) · Facing · LE -5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#29
![[rvs_photo_0331.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13233046382` (4x4 OneShot) · Facing · LE -1 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#3
![[rvs_photo_0332.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `11447021694` (8x8 OneShot) · Facing · LE -5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 1.53 > 5.519 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10 · squash -0.213 > 1.459

### Textures/Flipbooks/Part#30
![[rvs_photo_0333.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13365068138` (8x8 OneShot) · Facing · LE -5 Br 15 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#31
![[rvs_photo_0334.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14550142746` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#32
![[rvs_photo_0335.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11794599322` (4x4 OneShot) · Facing · LE -5 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#33
![[rvs_photo_0336.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13336761812` (4x4 OneShot) · Facing · LE -5 Br 15 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#34
![[rvs_photo_0337.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14496415643` (4x4 OneShot) · Facing · LE -5 Br 15 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#35
![[rvs_photo_0338.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11515478646` (4x4 OneShot) · Facing · LE -5 Br 15 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#36
![[rvs_photo_0339.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `12930785601` (2x2 OneShot) · Facing · LE -10 Br 5 · life 1 · Rate 1.5 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000

### Textures/Flipbooks/Part#37
![[rvs_photo_0340.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11517935503` (4x4 OneShot) · Facing · LE -5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#38
![[rvs_photo_0341.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `12906276200` (4x4 OneShot) · Facing · LE -5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0 > 1 · color #ffffff · rot -1000..1000

### Textures/Flipbooks/Part#39
![[rvs_photo_0342.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14200879082` (4x4 OneShot) · Facing · LE -2 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#4
![[rvs_photo_0343.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `14442131728` (4x4 OneShot) · Facing · LE -5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#40
![[rvs_photo_0344.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `12602224662` (8x8 OneShot) · Facing · LE 0 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#41
![[rvs_photo_0345.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13414392494` (4x4 OneShot) · Facing · LE -5 Br 15 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#42
![[rvs_photo_0346.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14471362207` (8x8 OneShot) · Facing · LE -5 Br 15 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#43
![[rvs_photo_0347.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13803462600` (8x8 OneShot) · Facing · LE -5 Br 15 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#44
![[rvs_photo_0348.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14480839965` (4x4 OneShot) · Facing · LE -5 · life 1 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#45
![[rvs_photo_0349.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14483718869` (8x8 OneShot) · Facing · LE -2 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#46
![[rvs_photo_0350.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14394427356` (4x4 OneShot) · Facing · LE -10 Br 5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 2 · transp 0 > 1 · color #ffffff · rot -1000..1000

### Textures/Flipbooks/Part#47
_No photo: its texture no longer loads from Roblox (asset fetch fails) (see [[reference vfx and settings]], Photos)._
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13980004222` (4x4 OneShot) · Facing · LE 0 · life 1 · Rate 3 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#48
![[rvs_photo_0352.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11895782540` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0 > 1 · color #ffffff · rot -1000..1000

### Textures/Flipbooks/Part#49
![[rvs_photo_0353.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14476165199` (4x4 OneShot) · Facing · LE -5 Br 15 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#5
![[rvs_photo_0354.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14393243408` (4x4 OneShot) · Facing · LE -3 · life 1 · Rate 1.5 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#50
![[rvs_photo_0355.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11862032588` (4x4 OneShot) · Facing · LE -5 Br 15 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#51
![[rvs_photo_0356.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11861733639` (4x4 OneShot) · Facing · LE -5 Br 15 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#52
![[rvs_photo_0357.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12878027420` (8x8 OneShot) · Facing · LE -5 · life 2 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#53
![[rvs_photo_0358.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12169768457` (8x8 OneShot) · Facing · LE -5 · life 2 · Rate 30 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#54
![[rvs_photo_0359.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11389369395` (4x4 OneShot) · Facing · LE 0 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#55
![[rvs_photo_0360.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13669808632` (4x4 OneShot) · Facing · LE -10 Br 5 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000

### Textures/Flipbooks/Part#56
![[rvs_photo_0361.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14431663347` (4x4 OneShot) · Facing · LE 1 · life 1 · Rate 2 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000

### Textures/Flipbooks/Part#6
![[rvs_photo_0362.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12865691168` (8x8 OneShot) · Facing · LE -5 Br 5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#7
![[rvs_photo_0363.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12830011666` (8x8 OneShot) · Facing · LE -5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#8
![[rvs_photo_0364.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12865656309` (8x8 OneShot) · Facing · LE -5 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 4 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/Part#9
![[rvs_photo_0365.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `13455668887` (4x4 OneShot) · Facing · LE -2 · life 2 · Rate 0.7 · speed 0 · spread -1000,1000 · drag 1 · size 3 · transp 0 > 1 · color #ffffff · rot -1000..1000 · rotSpeed -10..10

### Textures/Flipbooks/ScreenFlare
![[rvs_photo_0366.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `12105193694` · Facing · LE 1 · life 2 · Rate 1 · speed 0 · spread -1000,1000 · drag 1 · size 5 · transp 0:1, 0.502:0, 1:1 · color #ffffff


## Textures/Lightning

### Textures/Lightning
![[rvs_photo_0367.jpg|360]]
11 emitters, 1 highlights · 0/11 one-shot (EmitCount) · ends about 10s

- **Glow** @Attachment — tex `16879962690` (4x4 OneShot) · Facing · LE 0.55 Br 9.645 · life 0.5..1 · Rate 20 · speed 0.01 · spread 360,360 · drag 5 · size 0:0±4, 0.1:0.011±4, 0.2:0.052±4, 0.3:0.145±4, 0.4:0.351±4, 0.5:1.033±4, 0.6:1.663±4, 0.7:1.859±4, 0.8:1.949±4, 0.9:1.989±4, 1:2±4, 1:2±4 · transp 0 · color #f8da2e · rot -1000..1000 · Z 1 · Locked
- **Lightning3** @Attachment — tex `17005881987` (4x4 OneShot) · Facing · LE 0.55 Br 4.47 · life 1..1.5 · Rate 5 · speed 1..5 · spread 360,360 · drag 4 · size 0:0±3, 0.1:0.011±3, 0.2:0.052±3, 0.3:0.145±3, 0.4:0.351±3, 0.5:1.033±3, 0.6:1.663±3, 0.7:1.859±3, 0.8:1.949±3, 0.9:1.989±3, 1:2±3, 1:2±3 · transp 0 · color #f8d032 · rot -1000..1000 · Z 1 · Locked
- **Glow** @Attachment — tex `16997086012` (4x4 OneShot) · Facing · LE 0.55 Br 9.645 · life 0.5..1 · Rate 20 · speed 0.01 · spread 360,360 · drag 5 · size 0:0±2, 0.1:0.006±2, 0.2:0.026±2, 0.3:0.072±2, 0.4:0.175±2, 0.5:0.517±2, 0.6:0.831±2, 0.7:0.93±2, 0.8:0.975±2, 0.9:0.995±2, 1:1±2 · transp 0 · color #f8da2e · rot -1000..1000 · Z 1 · Locked
- **Glow** @Attachment — tex `17006200673` (4x4 OneShot) · Facing · LE 0.55 Br 9.645 · life 0.5..1 · Rate 1 · speed 0.01 · spread 360,360 · drag 5 · size 0:0, 0.1:2.022, 0.2:3.035, 0.3:3.521, 0.4:3.764, 0.5:3.889, 0.6:3.953, 0.7:3.983, 0.8:3.996, 0.9:3.999, 1:4, 1:4 · transp 0 · color #f8da2e · rot -1000..1000 · Z 1 · Locked
- **Spec** @Attachment — tex `17062426399` (4x4 OneShot) · Facing · LE 1 Br 10 · life 1..1.5 · Rate 20 · speed 5..20 · spread 360,360 · drag 6 · size 0:1±0.375, 0.2:0.188, 0.358:0.812±0.25, 0.487:0.188, 0.746:0.688±0.312, 0.895:0.375, 1:1±0.438 · transp 0 · color #f8d032 · rot 45 · rotSpeed -10..10 · Z 1 · Locked
- **Spec** @Attachment — tex `16878181512` · Facing · LE 1 Br 10 · life 1..1.5 · Rate 45 · speed 5..20 · spread 360,360 · drag 6 · size 0.2 · transp 0 · color #f8d032 · rot 45 · Z 1 · Locked
- **Glow** @Attachment — tex `16867342570` (4x4 OneShot) · Facing · LE 0.55 Br 9.645 · life 0.2..0.5 · Rate 1 · speed 0.01 · spread 360,360 · drag 5 · size 0:0, 0.1:2.022, 0.2:3.035, 0.3:3.521, 0.4:3.764, 0.5:3.889, 0.6:3.953, 0.7:3.983, 0.8:3.996, 0.9:3.999, 1:4, 1:4 · transp 0 · color #f8da2e · rot -1000..1000 · Z 1 · Locked
- **Glow** @Attachment — tex `16867347280` (4x4 OneShot) · Facing · LE 0.55 Br 9.645 · life 0.2..0.5 · Rate 1 · speed 0.01 · spread 360,360 · drag 5 · size 0:0, 0.1:2.022, 0.2:3.035, 0.3:3.521, 0.4:3.764, 0.5:3.889, 0.6:3.953, 0.7:3.983, 0.8:3.996, 0.9:3.999, 1:4, 1:4 · transp 0 · color #f8da2e · rot -1000..1000 · Z 1 · Locked
- **ConstGlow** @Attachment — tex `16892359595` · VelPar · LE 1 Br 9.645 · life 10 · Rate 2 · speed 0.01 · spread 360,360 · drag 5 · size 4 · transp 0 · color #f8da2e · rot -1000..1000 · Z 1 · Locked
- **Circ** @Attachment — tex `16878076248` (4x4 OneShot) · Facing · LE 0.35 Br 9.645 · life 1 · Rate 3 (off) · speed 0.01 · spread 360,360 · drag 5 · size 4 · transp 0:1, 0.208:0.5, 0.798:0.5, 1:1 · color #f8da2e · rot -1000..1000 · rotSpeed 100 · Z -2 · Locked
- **Circ** @Attachment — tex `16878096297` · Facing · LE 0.35 Br 9.645 · life 1 · Rate 3 (off) · speed 0.01 · spread 360,360 · drag 5 · size 4 · transp 0:1, 0.208:0, 0.798:0, 1:1 · color #f8da2e · rot -1000..1000 · rotSpeed 100 · Z -2 · Locked
- Highlight — fill #ff0000 1, outline #ffed26 0, Occluded


## Textures/Misc

### Textures/Misc/Basic Weapon Slashes By DogmathPan
![[rvs_photo_0368.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 0.5s

- **ParticleEmitter** @Attachment(ori 0,180,0) — tex `9181472421` (4x4 OneShot) · VelPerp · LE -10 Br 10 · life 0.5 · Rate 1 · speed 0.01 · size 10 · transp 0 · color #f258ff · rotSpeed -100 · Locked

### Textures/Misc/Fire Particles by DogmathPan
![[rvs_photo_0369.jpg|360]]
3 emitters · 0/3 one-shot (EmitCount) · ends about 1.4s

- **fire** @Fire Particles by DogmathPan(Part 10.308,1,9) — tex `9687958728` (4x4 OneShot) · Facing · LE 0.65 Br 2.425 · life 0.6 · Rate 100 · speed 3 · size 0:4.697, 0.328:3.812, 1:5.341 · transp 0:1, 0.127:0.35, 0.296:0, 0.745:0.412±0.412, 1:1 · color #ff9345 · rot -30..30 · Z 2
- **spikes** @Fire Particles by DogmathPan(Part 10.308,1,9) — tex `8599882518` · VelPar · LE 1 Br 10 · life 0.5..1 · Rate 50 · speed 30 · spread 45,-45 · drag 10 · acc 0,5,0 · size 0:0, 0.169:0.227±0.227, 1:0 · transp 0 · color #ff3908 · rot 90 · Z 2
- **dots** @Fire Particles by DogmathPan(Part 10.308,1,9) — tex `8511527728` · VelPar · LE 1 Br 10 · life 0.7..1.4 · Rate 50 · speed 30 · spread 45,-45 · drag 10 · acc 0,10,0 · size 0:0, 0.179:0.53±0.53, 1:0 · transp 0 · color #ff3908 · rot -180..180 · rotSpeed -500..500 · Z 2

### Textures/Misc/Model#3/IceMagichit
![[rvs_photo_0370.jpg|360]]
5 emitters · 0/5 one-shot (EmitCount) · ends about 2s

- **Burst** @0 — tex `13887130388` (4x4 Loop 1fps) · Facing · LE 0 · life 0.5..0.75 · Rate 20 · speed 0 · size 0:0±0.5, 0.1:0.437±0.5, 0.2:0.892±0.5, 0.3:1.347±0.5, 0.4:1.781±0.5, 0.5:2.189±0.5, 0.6:2.576±0.5, 0.7:2.947±0.5, 0.8:3.306±0.5, 0.9:3.656±0.5, 1:4±0.5 · transp 0.713 > 1 · color #72a3ff · rot -360..360 · Z -0.5
- **Flare2** @0 — tex `13887157156` · Facing · LE 1 Br 5 · life 0.2..0.25 · Rate 20 · speed 0 · size 0:5.5±0.5, 0.1:5.555±0.5, 0.2:5.612±0.5, 0.3:5.668±0.5, 0.4:5.723±0.5, 0.5:5.774±0.5, 0.6:5.822±0.5, 0.7:5.868±0.5, 0.8:5.913±0.5, 0.9:5.957±0.5, 1:6±0.5 · transp 0:1, 0.142:0.912, 1:1 · color #6e8dff
- **Wind** @0 — tex `12506449597` · Facing · LE 1 · life 0.25..0.75 · Rate 8 · speed 0 · spread 360,360 · size 0:0±0.8, 0.1:0.786±0.8, 0.2:1.258±0.8, 0.3:1.516±0.8, 0.4:1.675±0.8, 0.5:1.782±0.8, 0.6:1.857±0.8, 0.7:1.911±0.8, 0.8:1.95±0.8, 0.9:1.979±0.8, 1:2±0.8 · transp 0:1, 0.096:0.487, 1:1 · color #70b0ff · rot -360..360 · Z -0.8 · Locked
- **Dots** @0 — tex `13887114225` · Facing · LE 0 Br 5 · life 1..2 · Rate 20 · speed 0..15 · spread 360,360 · drag 5 · acc 0,5,0 · size 0:0, 0.207:0.177±0.22, 1:0 · transp 0 · color #5070ff · rot -360..360 · rotSpeed -400..400
- **AnimatedCircle** @0 — tex `13712004355` (4x4 OneShot) · Facing · LE 1 Br 5 · life 0.2 · Rate 20 · speed 0 · size 0:0±0.2, 0.1:0.785±0.2, 0.2:1.242±0.2, 0.3:1.507±0.2, 0.4:1.671±0.2, 0.5:1.78±0.2, 0.6:1.854±0.2, 0.7:1.908±0.2, 0.8:1.947±0.2, 0.9:1.977±0.2, 1:2±0.2 · transp 0 · color #659bff

### Textures/Misc/Model#3/Part
![[rvs_photo_0371.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14163162698` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.1 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#10
![[rvs_photo_0372.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14006773822` (4x4 OneShot) · VelPerp · LE 0 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#11
![[rvs_photo_0373.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14162037963` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 0:0, 0.1:1.183, 0.2:1.955, 0.3:2.303, 0.4:2.489, 0.5:2.613, 0.6:2.708, 0.7:2.789, 0.8:2.862, 0.9:2.932, 1:3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#12
![[rvs_photo_0374.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14162686582` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#13
![[rvs_photo_0375.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11627083142` (8x8 Loop 10fps) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.1 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#14
![[rvs_photo_0376.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14162683221` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#15
![[rvs_photo_0377.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `12414215754` (8x8 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#16
![[rvs_photo_0378.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14006234837` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#17
![[rvs_photo_0379.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14004722845` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#18
![[rvs_photo_0380.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14004145197` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#19
![[rvs_photo_0381.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14119169004` (4x4 OneShot) · VelPerp · LE 0 Br 3 · life 1 · Rate 1.1 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#2
![[rvs_photo_0382.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14162711722` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#20
![[rvs_photo_0383.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14039691837` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.1 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#21
![[rvs_photo_0384.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14150560623` (4x4 OneShot) · VelPerp · LE 0 Br 3 · life 1 · Rate 1.1 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#22
![[rvs_photo_0385.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13973467824` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#23
![[rvs_photo_0386.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13992224965` (4x4 OneShot) · VelPerp · LE 0 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#24
![[rvs_photo_0387.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14004151283` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#25
![[rvs_photo_0388.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14117827133` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#26
![[rvs_photo_0389.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14141676861` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#27
![[rvs_photo_0390.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13992220545` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#28
![[rvs_photo_0391.jpg|360]]
1 emitters · 1/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `12757089364` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · EmitCount 1, Rate 1.1 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#29
![[rvs_photo_0392.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14004739953` (4x4 OneShot) · VelPerp · LE 1 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#3
![[rvs_photo_0393.jpg|360]]
Same layers as **Textures/Misc/Model#3/Part**.

### Textures/Misc/Model#3/Part#30
![[rvs_photo_0394.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14006737380` (2x2 OneShot) · VelPerp · LE 1 · life 1 · Rate 1 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#31
![[rvs_photo_0395.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13712007292` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.1 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#32
![[rvs_photo_0396.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14004161351` (4x4 OneShot) · VelPerp · LE 0 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#33
![[rvs_photo_0397.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14004727601` (8x8 OneShot) · VelPerp · LE 1 · life 1 · Rate 1 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#34
![[rvs_photo_0398.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14162698198` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#35
![[rvs_photo_0399.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14162694001` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#36
![[rvs_photo_0400.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14028720860` (4x4 OneShot) · VelPerp · LE -15 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#37
![[rvs_photo_0401.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14083067299` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#38
![[rvs_photo_0402.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14152768329` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#39
![[rvs_photo_0403.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13992214801` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#4
![[rvs_photo_0404.jpg|360]]
Same layers as **Textures/Misc/Model#3/Part#2**.

### Textures/Misc/Model#3/Part#40
![[rvs_photo_0405.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14106669939` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#41
![[rvs_photo_0406.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14106674607` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#42
![[rvs_photo_0407.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13992202083` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#43
![[rvs_photo_0408.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14117822736` (4x4 OneShot) · VelPerp · LE -1 Br 3 · life 1 · Rate 1.1 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#44
![[rvs_photo_0409.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14106379216` (4x4 OneShot) · VelPerp · LE -1 Br 3 · life 1 · Rate 1.1 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#45
![[rvs_photo_0410.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13992197350` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#46
![[rvs_photo_0411.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13992190852` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#47
![[rvs_photo_0412.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `12350056117` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#48
![[rvs_photo_0413.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13712002536` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 5 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#49
![[rvs_photo_0414.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13712001094` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#5
![[rvs_photo_0415.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13180760354` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.1 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#50
![[rvs_photo_0416.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13052525496` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#51
![[rvs_photo_0417.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13992057187` (8x8 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 5 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#52
![[rvs_photo_0418.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13992066650` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#53
![[rvs_photo_0419.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13992083690` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#54
![[rvs_photo_0420.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13712000835` (8x8 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 5 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#55
![[rvs_photo_0421.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13712003438` (8x8 OneShot) · VelPerp · LE 1 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 5 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#56
![[rvs_photo_0422.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13712003050` (8x8 OneShot) · VelPerp · LE 1 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 5 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#57
![[rvs_photo_0423.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13973332586` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#58
![[rvs_photo_0424.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `13972837092` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#6
![[rvs_photo_0425.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14162701953` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#7
![[rvs_photo_0426.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14162708907` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#8
![[rvs_photo_0427.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `11372606236` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 1.2 · speed 0.001 · size 3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Part#9
![[rvs_photo_0428.jpg|360]]
1 emitters · 0/1 one-shot (EmitCount) · ends about 1s

- **ParticleEmitter** @Attachment — tex `14162656592` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 1 · Rate 0.8 · speed 0.001 · size 0:0, 0.1:1.183, 0.2:1.955, 0.3:2.303, 0.4:2.489, 0.5:2.613, 0.6:2.708, 0.7:2.789, 0.8:2.862, 0.9:2.932, 1:3 · transp 0 · color #ffffff

### Textures/Misc/Model#3/Waterfalls Ripple
![[rvs_photo_0429.jpg|360]]
6 emitters · 0/6 one-shot (EmitCount) · ends about 2s

- **Ripple1** @Waterfalls Ripple(Part 4,0.001,0.5) — tex `13953700240` (4x4 OneShot) · VelPerp · LE 0 Br 5 · life 0.25..0.5 · Rate 2.01 (off) · speed 0.001 · size 0:0±0.5, 0.1:0.728±0.5, 0.2:1.206±0.5, 0.3:1.463±0.5, 0.4:1.61±0.5, 0.5:1.707±0.5, 0.6:1.78±0.5, 0.7:1.841±0.5, 0.8:1.896±0.5, 0.9:1.949±0.5, 1:2±0.5 · transp 0 > 1 · color #ffffff · Z 1
- **Ripple2** @Waterfalls Ripple(Part 4,0.001,0.5) — tex `13953717713` (4x4 OneShot) · VelPerp · LE 1 Br 5 · life 0.25..0.5 · Rate 20 (off) · speed 0.001 · size 0:0±0.5, 0.1:1.091±0.5, 0.2:1.809±0.5, 0.3:2.195±0.5, 0.4:2.415±0.5, 0.5:2.561±0.5, 0.6:2.67±0.5, 0.7:2.762±0.5, 0.8:2.845±0.5, 0.9:2.923±0.5, 1:3±0.5 · transp 0 > 1 · color #ffffff · rot -360..360 · Z 1
- **Splash1** @Waterfalls Ripple(Part 4,0.001,0.5) — tex `12356442287` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.1..0.2 · Rate 20 (off) · speed 0 · size 0:0±0.5, 0.1:1.091±0.5, 0.2:1.809±0.5, 0.3:2.195±0.5, 0.4:2.415±0.5, 0.5:2.561±0.5, 0.6:2.67±0.5, 0.7:2.762±0.5, 0.8:2.845±0.5, 0.9:2.923±0.5, 1:3±0.5 · transp 0 · color #ffffff · rot -360..360 · Z 1
- **Splash2** @Waterfalls Ripple(Part 4,0.001,0.5) — tex `12350056117` (4x4 OneShot) · Facing · LE 0 Br 5 · life 0.1..0.2 · Rate 20 (off) · speed 0 · size 0:0±0.5, 0.1:1.091±0.5, 0.2:1.809±0.5, 0.3:2.195±0.5, 0.4:2.415±0.5, 0.5:2.561±0.5, 0.6:2.67±0.5, 0.7:2.762±0.5, 0.8:2.845±0.5, 0.9:2.923±0.5, 1:3±0.5 · transp 0 · color #ffffff · rot -360..360 · Z 1
- **Dots** @Waterfalls Ripple(Part 4,0.001,0.5) — tex `12942158384` · Facing · LE 0 Br 5 · life 1..2 · Rate 20 (off) · speed 0..15 · spread 90,90 · drag 5 · acc 0,2,0 · size 0:0, 0.198:0.194±0.227, 0.472:0.15±0.26, 1:0 · transp 0 · color #ffffff · rot -30..360 · rotSpeed -500..500 · Z 1
- **Sparkle** @Waterfalls Ripple(Part 4,0.001,0.5) — tex `13711999895` · Facing · LE 0 Br 5 · life 0.2..0.5 · Rate 20 (off) · speed 5..25 · spread 90,90 · drag 5 · acc 0,2,0 · size 0:0, 0.194:0.627±0.227, 0.584:0.504±0.26, 1:0 · transp 0 · color #ffffff · Z 1

### Textures/Misc/Slash
![[rvs_photo_0430.jpg|360]]
32 emitters, 1 lights · 31/32 one-shot (EmitCount) · beats 0s×2, 0.1s×1, 0.3s×2, 0.32s×2, 0.34s×2, 0.5s×2, 0.52s×2, 0.55s×1, 0.7s×2, 0.72s×2, 0.75s×3, 0.9s×3, 0.92s×2, 0.94s×1, 0.95s×2, 0.96s×2, 0.97s×1 · ends about 1.76s

- **bubble** @Attachment — tex `13675373197` (4x4 OneShot) · Facing · LE 0.5 LI 1 · life 0.45 · EmitCount 2 · speed 0.001 · size 0:0, 0.204:3.5, 0.62:3.625±0.75, 1:10 · transp 0:0.35, 0.499:0, 0.772:1, 1:1 · color #5555ff · Z 3
- **star** @Attachment — tex `13675402560` · Facing · LE 1 Br 10 · life 0.4 · EmitCount 1 · speed 0.001 · size 0:1, 0.196:4.25, 0.798:4.188, 1:0 · transp 0:0.2, 0.176:0, 0.717:0, 0.782:0.569, 1:1 · color #5555ff · rot -360..360 · rotSpeed 100 · Z 4
- **Slash1Main** @Attachment — tex `13674360091` (4x4 OneShot) · VelPerp · LE 0 Br 10 · life 0.15 · EmitCount 10, delay 0.3 · speed 0.001 · size 11 · transp 0:1, 0.123:0, 0.524:0, 1:1 · color #5555ff · rot -100 · rotSpeed 300 · squash 0.1
- **specs** @Attachment — tex `13676340630` (4x4 OneShot) · Facing · LE 0 Br 10 · life 0.2..0.4 · EmitCount 30, delay 0.1 · speed 51..61 · spread -360,360 · drag 13 · size 0.875±0.188 > 0 · transp 0 · color #6262ff
- **Slash2Wind** @Attachment — tex `13674360091` (4x4 OneShot) · VelPerp · LE 0 Br 1.695 LI 1 · life 0.23 · EmitCount 10, delay 0.3 · speed 0.001 · size 12.5 · transp 0:1, 0.152:0.975, 0.525:0.981, 1:1 · color #aaaaff · rot -130 · rotSpeed 300 · Z -1 · squash 0.1
- **specs2** @Attachment — tex `13676340630` (4x4 OneShot) · Facing · LE 0 Br 10 · life 0.6..0.7 · EmitCount 30, delay 0.9 · speed 200..210 · spread -360,360 · drag 24 · size 0.688±0.188 > 0 · transp 0:0, 0.203:0.275, 0.379:0, 0.585:0.263, 0.707:0, 0.868:0.263, 1:0 · color #6262ff · rot -300..300 · rotSpeed 60 · Box/Volume/InAndOut
- **Slash2Main** @Attachment(ori 0,0,-45) — tex `13674360091` (4x4 OneShot) · VelPerp · LE 0 Br 10 · life 0.15 · EmitCount 10, delay 0.5 · speed 0.001 · size 11 · transp 0:1, 0.123:0, 0.524:0, 1:1 · color #5555ff · rot -350 · rotSpeed 100 · squash 0.1
- **Slash2Wind** @Attachment(ori 0,0,-45) — tex `13674360091` (4x4 OneShot) · VelPerp · LE 0 Br 1.695 LI 1 · life 0.23 · EmitCount 10, delay 0.5 · speed 0.001 · size 12.5 · transp 0:1, 0.152:0.975, 0.525:0.981, 1:1 · color #aaaaff · rotSpeed 300 · Z -1 · squash 0.1
- **final** @Attachment(ori 0,180,90) — tex `13674360091` (4x4 OneShot) · VelPerp · LE 0 Br 10 · life 0.4 · EmitCount 20, delay 0.9 · speed 0.001 · size 10 · transp 0:1, 0.123:0, 0.572:0, 1:1 · color #5555ff · rot -360..360 · rotSpeed 100 · squash 0.1
- **Slash1Main** @Attachment(ori 0,180,90) — tex `13674360091` (4x4 OneShot) · VelPerp · LE 0 Br 1.695 LI 1 · life 0.41 · EmitCount 20, delay 0.9 · speed 0.001 · size 11.5 · transp 0:1, 0.152:0.975, 0.525:0.981, 1:1 · color #aaaaff · rot -360..360 · rotSpeed 100 · Z -1 · squash 0.1
- **Slice1** @Attachment(ori 0,0,-90) — tex `7845168136` · VelPar · LE 1 Br 0.34 · life 0.32..0.5 · EmitCount 10, delay 0.32 · speed 0..35 · drag 2 · size 5.25±0.438 > 0 · transp 0:1, 0.102:0, 0.896:0, 1:1 · color #4d47ff · squash -1 · Box/Volume/InAndOut · Locked
- **specs** @Attachment(ori 0,0,-90) — tex `13676697224` (2x2 OneShot) · VelPar · LE 0 Br 10 · life 0.46..0.5 · EmitCount 20, delay 0.34 · speed 0..55 · spread 20,20 · drag 4 · size 0.812±0.312 > 0 · transp 0 · color 0:#5555ff, 0.934:#7238ff, 1:#aa00ff · Box/Volume/InAndOut
- **specs2** @Attachment(ori 0,0,-90) — tex `13683892970` (2x2 OneShot) · VelPar · LE 0 Br 10 · life 0.6..0.7 · EmitCount 20, delay 0.34 · speed 0..55 · spread 20,20 · drag 14 · size 0.562 > 0 · transp 0 · color 0:#5555ff, 0.934:#7238ff, 1:#aa00ff · rot -360..360 · rotSpeed 200 · Box/Volume/InAndOut
- **slash hit** @Attachment(ori 0,0,-90) — tex `13684001601` · Facing · LE 1 LI 1 · life 0.2 · EmitCount 10, delay 0.32 · speed 0.001 · size 2 · transp 0 > 1 · color #5555ff
- **Slice2** @Attachment(ori 0,0,45) — tex `7845168136` · VelPar · LE 1 Br 0.34 · life 0.32..0.5 · EmitCount 10, delay 0.52 · speed 0..35 · drag 2 · size 5.25±0.438 > 0 · transp 0:1, 0.102:0, 0.896:0, 1:1 · color #4d47ff · squash -1 · Box/Volume/InAndOut · Locked
- **specs** @Attachment(ori 0,0,45) — tex `13676697224` (2x2 OneShot) · VelPar · LE 0 Br 10 · life 0.46..0.5 · EmitCount 20, delay 0.55 · speed 0..55 · spread 20,20 · drag 4 · size 0.812±0.312 > 0 · transp 0 · color 0:#5555ff, 0.934:#7238ff, 1:#aa00ff · Box/Volume/InAndOut
- **slash hit** @Attachment(ori 0,0,45) — tex `13684001601` · VelPar · LE 1 LI 1 · life 0.2 · EmitCount 10, delay 0.52 · speed 0.001 · size 2 · transp 0 > 1 · color #5555ff
- **specs2 (2)** ×2 @Attachment(ori 0,0,45),  @Attachment(ori 0,0,-45) — tex `13683892970` (2x2 OneShot) · VelPar · LE 0 Br 10 · life 0.6..0.7 · EmitCount 20, delay 0.75 · speed 0..55 · spread 20,20 · drag 14 · size 0.562 > 0 · transp 0 · color 0:#5555ff, 0.934:#7238ff, 1:#aa00ff · rot -360..360 · rotSpeed 200 · Box/Volume/InAndOut
- **Slash3Main** @Attachment(ori 45,-90,180) — tex `13674360091` (4x4 OneShot) · VelPerp · LE 0 Br 10 · life 0.15 · EmitCount 10, delay 0.7 · speed 0.001 · size 11 · transp 0:1, 0.123:0, 0.524:0, 1:1 · color #5555ff · rotSpeed 300 · squash 0.1
- **Slash1Main** @Attachment(ori 45,-90,180) — tex `13674360091` (4x4 OneShot) · VelPerp · LE 0 Br 1.695 LI 1 · life 0.23 · EmitCount 10, delay 0.7 · speed 0.001 · size 12.5 · transp 0:1, 0.152:0.975, 0.525:0.981, 1:1 · color #aaaaff · rotSpeed 300 · Z -1 · squash 0.1
- **Slice3** @Attachment(ori 0,0,-45) — tex `7845168136` · VelPar · LE 1 Br 0.34 · life 0.32..0.5 · EmitCount 10, delay 0.72 · speed 0..35 · drag 2 · size 5.25±0.438 > 0 · transp 0:1, 0.102:0, 0.896:0, 1:1 · color #4d47ff · squash -1 · Box/Volume/InAndOut · Locked
- **specs** @Attachment(ori 0,0,-45) — tex `13676697224` (2x2 OneShot) · VelPar · LE 0 Br 10 · life 0.46..0.5 · EmitCount 20, delay 0.75 · speed 0..55 · spread 20,20 · drag 4 · size 0.812±0.312 > 0 · transp 0 · color 0:#5555ff, 0.934:#7238ff, 1:#aa00ff · Box/Volume/InAndOut
- **slash hit** @Attachment(ori 0,0,-45) — tex `13684001601` · VelPar · LE 1 LI 1 · life 0.2 · delay 0.72, Rate 1 (off) · speed 0.001 · size 2 · transp 0 > 1 · color #5555ff
- **Slice4** @Attachment — tex `7845168136` · VelPar · LE 1 Br 0.34 · life 0.54..0.6 · EmitCount 30, delay 0.92 · speed 0..25 · drag 2 · size 5.25±0.438 > 0 · transp 0:1, 0.102:0, 0.896:0, 1:1 · color #4d47ff · squash -1 · Box/Volume/InAndOut · Locked
- **specs** @Attachment — tex `13676697224` (2x2 OneShot) · VelPar · LE 0 Br 10 · life 0.5..0.8 · EmitCount 40, delay 0.94 · speed 0..55 · spread 20,20 · drag 4 · size 0.812±0.312 > 0 · transp 0 · color 0:#5555ff, 0.934:#7238ff, 1:#aa00ff · Box/Volume/InAndOut
- **specs** @Attachment — tex `13676697224` (2x2 OneShot) · VelPar · LE 0 Br 10 · life 0.5..0.8 · EmitCount 40, delay 0.95 · speed 0..55 · spread 20,20 · drag 4 · size 0.812±0.312 > 0 · transp 0 · color 0:#5555ff, 0.934:#7238ff, 1:#aa00ff · Box/Volume/InAndOut
- **specs** @Attachment — tex `13676697224` (2x2 OneShot) · VelPar · LE 0 Br 10 · life 0.5..0.8 · EmitCount 40, delay 0.96 · speed 0..55 · spread 20,20 · drag 4 · size 0.812±0.312 > 0 · transp 0 · color 0:#5555ff, 0.934:#7238ff, 1:#aa00ff · Box/Volume/InAndOut
- **specs2** @Attachment — tex `13683892970` (2x2 OneShot) · VelPar · LE 0 Br 7.795 · life 0.6..0.7 · EmitCount 40, delay 0.95 · speed 0..100 · spread 20,40 · drag 14 · size 0.562 > 0 · transp 0 · color #aa55ff · rot -360..360 · rotSpeed 200 · Box/Volume/InAndOut
- **specs2** @Attachment — tex `13683892970` (2x2 OneShot) · VelPar · LE 0 Br 10 · life 0.3..0.42 · EmitCount 40, delay 0.96 · speed 0..100 · spread 20,40 · drag 14 · size 0.562 > 0 · transp 0 · color #aa55ff · rot -360..360 · rotSpeed 200 · Box/Volume/InAndOut
- **specs2** @Attachment — tex `13683892970` (2x2 OneShot) · VelPar · LE 0 Br 10 · life 0.6..0.7 · EmitCount 40, delay 0.97 · speed 0..100 · spread 20,40 · drag 14 · size 0.562 > 0 · transp 0 · color #aa55ff · rot -360..360 · rotSpeed 200 · Box/Volume/InAndOut
- **slash hit** @Attachment — tex `13684001601` · Facing · LE 1 LI 1 · life 0.4 · EmitCount 5, delay 0.92 · speed 0.001 · size 2 · transp 0 > 1 · color #5555ff · squash 1
- PointLight **PointLight** — #5555ff brightness 1.82 range 21

### Textures/Misc/waterparticles
![[rvs_photo_0431.jpg|360]]
1 emitters · 1/1 one-shot (EmitCount) · ends about 10s

- **splash** @Attachment — tex `9833123440` · VelPerp · LE 0 Br 2 · life 5..10 · EmitCount 1, Rate 0.4 · speed 0.01 · size 1 > 5 · transp 0:1, 0.5:0, 1:1 · color #ffffff · rot -90..0 · Locked


## Textures/Part

### Textures/Part
![[rvs_photo_0432.jpg|360]]
1 emitters, 1 highlights · 0/1 one-shot (EmitCount) · ends about 5s

- **ParticleEmitter** @Attachment(ori 0,-5,0) — tex `15440984216` · VelPerp · LE 1 Br 0.01 · life 5 · Rate 60 · speed 1 · size 6 · transp 0:1, 0.5:0.8, 1:1 · color 0:#7cffc2, 0.254:#9aff6f, 0.599:#74b3ff, 0.853:#ce84dd, 1:#a6ff62 · Locked
- Highlight — fill #ff0000 1, outline #000000 0, Occluded


## Textures/Part#2

### Textures/Part#2
![[rvs_photo_0433.jpg|360]]
1 emitters, 1 highlights · 0/1 one-shot (EmitCount) · ends about 5s

- **ParticleEmitter** @Attachment — tex `17426661930` · VelPerp · LE 1 Br 0.015 · life 5 · Rate 50 · speed 0.6 · size 0:0, 0.5:4.633, 1:0 · transp 0:1, 0.5:0.8, 1:1 · color #fff47d · rotSpeed 10
- Highlight — fill #ff0000 1, outline #000000 0, Occluded


## Textures/TESTING AREA

### Textures/TESTING AREA
![[rvs_photo_0434.jpg|360]]
17 emitters, 18 meshes, 1 lights · 15/17 one-shot (EmitCount) · ends about 2s

- **ParticleEmitter** @Attachment — tex `15124806555` (2x2 OneShot) · VelPerp · LE 1 Br 40 · life 0.22..0.47 · EmitCount 20 · speed 0.001 · spread 20,20 · size 0:-30±10, 0.053:0.223±10, 0.105:4.117±10, 0.158:6.119±10, 0.21:7.341±10, 0.263:8.146±10, 0.316:8.701±10, 0.368:9.092±10, 0.421:9.371±10, 0.474:9.571±10, 0.526:9.714±10, 0.579:9.815±10, 0.632:9.885±10, 0.684:9.933±10, 0.737:9.964±10, 0.789:9.983±10, 0.842:9.993±10, 0.895:9.998±10, 0.947:10±10, 1:10±10 · transp 0:1, 0:0, 0.077:0, 1:1 · color #4aff65 · rot -360..360 · rotSpeed -1000..1000 · Z 5
- **ParticleEmitter** @Attachment — tex `15098067965` · VelPerp · LE 1 Br 8 · life 0.3..0.46 · EmitCount 10 · speed 0.001 · spread 20,20 · size 0:-30±10, 0.053:7.779±10, 0.105:12.647±10, 0.158:15.149±10, 0.21:16.676±10, 0.263:17.683±10, 0.316:18.377±10, 0.368:18.865±10, 0.421:19.214±10, 0.474:19.464±10, 0.526:19.643±10, 0.579:19.769±10, 0.632:19.857±10, 0.684:19.916±10, 0.737:19.955±10, 0.789:19.978±10, 0.842:19.991±10, 0.895:19.998±10, 0.947:20±10, 1:20±10 · transp 0.508 > 1 · color #4aff65 · rot -360..360 · rotSpeed -700..700 · Z 5
- **ParticleEmitter** @Attachment — tex `14762356114` · Facing · LE 1 Br 8 · life 0.3..0.45 · EmitCount 5 · speed -101..200 · spread 0,360 · drag 20 · size 3.552 > 0 · transp 0 · color #4aff65 · squash 0:-0.082, 0.302:-0.016, 0.496:-1.885±1.115, 0.703:0.016, 1:0
- **ParticleEmitter** @Attachment — tex `14762356114` · Facing · LE 1 Br 8 · life 0.3..0.45 · EmitCount 5 · speed -101..200 · spread 0,360 · drag 20 · acc 0,20,0 · size 3.552 > 0 · transp 0 · color #4aff65
- **ParticleEmitter** @Attachment — tex `12159555294` · VelPerp · LE 1 Br 8 · life 0.22..0.47 · EmitCount 5 · speed 0.001 · size 0:-20, 0.053:10.223, 0.105:14.117, 0.158:16.119, 0.21:17.341, 0.263:18.146, 0.316:18.701, 0.368:19.092, 0.421:19.371, 0.474:19.571, 0.526:19.714, 0.579:19.815, 0.632:19.885, 0.684:19.933, 0.737:19.964, 0.789:19.983, 0.842:19.993, 0.895:19.998, 0.947:20, 1:20 · transp 0.907 > 1 · color #4aff65 · rot -360..360 · rotSpeed -200..500 · Z 5
- **ParticleEmitter** @Attachment — tex `15124806555` (2x2 OneShot) · VelPerp · LE 1 Br 8 · life 0.22..0.47 · EmitCount 20 · speed 0.001 · spread 20,20 · size 0:-30±10, 0.053:0.223±10, 0.105:4.117±10, 0.158:6.119±10, 0.21:7.341±10, 0.263:8.146±10, 0.316:8.701±10, 0.368:9.092±10, 0.421:9.371±10, 0.474:9.571±10, 0.526:9.714±10, 0.579:9.815±10, 0.632:9.885±10, 0.684:9.933±10, 0.737:9.964±10, 0.789:9.983±10, 0.842:9.993±10, 0.895:9.998±10, 0.947:10±10, 1:10±10 · transp 0.945 > 1 · color #ffffff · rot -360..360 · rotSpeed -700..700 · Z 5
- **ParticleEmitter** @Attachment — tex `14986440374` (4x4 OneShot) · VelPerp · LE 0.5 Br 10 · life 0.22..0.55 · EmitCount 7 · speed 0.001 · spread 20,20 · size 0:-30±10, 0.053:0.223±10, 0.105:4.117±10, 0.158:6.119±10, 0.21:7.341±10, 0.263:8.146±10, 0.316:8.701±10, 0.368:9.092±10, 0.421:9.371±10, 0.474:9.571±10, 0.526:9.714±10, 0.579:9.815±10, 0.632:9.885±10, 0.684:9.933±10, 0.737:9.964±10, 0.789:9.983±10, 0.842:9.993±10, 0.895:9.998±10, 0.947:10±10, 1:10±10 · transp 0 · color #4aff65 · rot -360..360 · rotSpeed -1000..1000 · Z 5
- **ParticleEmitter** @Attachment — tex `14986440374` (4x4 OneShot) · VelPerp · LE 1 Br 10 · life 0.22..0.55 · EmitCount 5 · speed 0.001 · spread 20,20 · size 0:-30±10, 0.053:0.223±10, 0.105:4.117±10, 0.158:6.119±10, 0.21:7.341±10, 0.263:8.146±10, 0.316:8.701±10, 0.368:9.092±10, 0.421:9.371±10, 0.474:9.571±10, 0.526:9.714±10, 0.579:9.815±10, 0.632:9.885±10, 0.684:9.933±10, 0.737:9.964±10, 0.789:9.983±10, 0.842:9.993±10, 0.895:9.998±10, 0.947:10±10, 1:10±10 · transp 1 > 0.945 · color #ffffff · rot -360..360 · rotSpeed -500..500 · Z 5
- **ParticleEmitter** @Attachment — tex `12159555294` · Facing · LE 1 Br 8 · life 0.22..0.47 · EmitCount 5 · speed 0.001 · size 0:-20, 0.053:10.223, 0.105:14.117, 0.158:16.119, 0.21:17.341, 0.263:18.146, 0.316:18.701, 0.368:19.092, 0.421:19.371, 0.474:19.571, 0.526:19.714, 0.579:19.815, 0.632:19.885, 0.684:19.933, 0.737:19.964, 0.789:19.983, 0.842:19.993, 0.895:19.998, 0.947:20, 1:20 · transp 0.907 > 1 · color #4aff65 · rot -360..360 · rotSpeed -200..500
- **ParticleEmitter** @Attachment — tex `14762356114` · Facing · LE 1 Br 8 · life 0.3..1.45 · EmitCount 5 · speed -101..220 · spread 0,360 · drag 20 · size 0:2.404±2.404, 0.216:0, 0.417:0.71±0.71, 1:0 · transp 0 · color #4aff65
- **ParticleEmitter** @Attachment — tex `15020647902` · VelPerp · LE 1 Br 40 · life 0.22..0.47 · EmitCount 20 · speed 0.001 · spread 20,20 · size 0:-30±10, 0.053:0.223±10, 0.105:4.117±10, 0.158:6.119±10, 0.21:7.341±10, 0.263:8.146±10, 0.316:8.701±10, 0.368:9.092±10, 0.421:9.371±10, 0.474:9.571±10, 0.526:9.714±10, 0.579:9.815±10, 0.632:9.885±10, 0.684:9.933±10, 0.737:9.964±10, 0.789:9.983±10, 0.842:9.993±10, 0.895:9.998±10, 0.947:10±10, 1:10±10 · transp 0.984 > 1 · color #85ff8f · rot -360..360 · rotSpeed -500..500 · Z 5
- **ParticleEmitter** @Attachment — tex `12425798505` · VelPerp · LE 1 Br 8 · life 0.22..0.99 · EmitCount 3 · speed 0.001 · spread 20,20 · size 0:-30±10, 0.053:0.223±10, 0.105:4.117±10, 0.158:6.119±10, 0.21:7.341±10, 0.263:8.146±10, 0.316:8.701±10, 0.368:9.092±10, 0.421:9.371±10, 0.474:9.571±10, 0.526:9.714±10, 0.579:9.815±10, 0.632:9.885±10, 0.684:9.933±10, 0.737:9.964±10, 0.789:9.983±10, 0.842:9.993±10, 0.895:9.998±10, 0.947:10±10, 1:10±10 · transp 0.962 > 1 · color #ffffff · rot -360..360 · rotSpeed -1000..1000 · Z 5
- **ParticleEmitter** @Attachment — tex `14010433967` (4x4 OneShot) · Facing · LE 1 Br 8 · life 0.22..0.45 · EmitCount 20 · speed 20..200 · spread 0,200 · drag 20 · size 0.765 > 0 · transp 0 · color #32ab42 · rot -360..360 · rotSpeed 100
- **ParticleEmitter** @Attachment — tex `12425798505` · VelPerp · LE 1 Br 8 · life 0.22..1.55 · EmitCount 3 · speed 0.001 · spread 20,20 · size 0:-30±10, 0.053:0.223±10, 0.105:4.117±10, 0.158:6.119±10, 0.21:7.341±10, 0.263:8.146±10, 0.316:8.701±10, 0.368:9.092±10, 0.421:9.371±10, 0.474:9.571±10, 0.526:9.714±10, 0.579:9.815±10, 0.632:9.885±10, 0.684:9.933±10, 0.737:9.964±10, 0.789:9.983±10, 0.842:9.993±10, 0.895:9.998±10, 0.947:10±10, 1:10±10 · transp 0.962 > 1 · color #ffffff · rot -360..360 · rotSpeed -1000..1000 · Z 5
- **ParticleEmitter** @Attachment — tex `15269685466` · VelPerp · LE 1 Br 8 · life 0.22..0.47 · EmitCount 5 · speed 0.001 · spread 20,20 · size 0:-30±10, 0.053:0.223±10, 0.105:4.117±10, 0.158:6.119±10, 0.21:7.341±10, 0.263:8.146±10, 0.316:8.701±10, 0.368:9.092±10, 0.421:9.371±10, 0.474:9.571±10, 0.526:9.714±10, 0.579:9.815±10, 0.632:9.885±10, 0.684:9.933±10, 0.737:9.964±10, 0.789:9.983±10, 0.842:9.993±10, 0.895:9.998±10, 0.947:10±10, 1:10±10 · transp 0.929 > 1 · color #4aff65 · rot -360..360 · rotSpeed -1000..1000 · Z 5
- **Particles** @AirParticles(Part 20,20,20) — tex `7447358016` · VelPar · LE 1 LI 1 · life 2 · Rate 500 · speed 30 · drag 5 · acc 0,25,0 · size 0:0, 0.101:0.492±0.109, 1:0 · transp 0:1, 0.099:0.013, 0.598:0.256, 0.816:1, 1:1 · color #00fff7 > #ffffff · rot 90 · squash -0.075 > 1.65±0.825 · Sphere/Surface/Inward · velInherit 1
- **Particles** @RoofParticles(Part 1,0.001,1) — tex `7447358016` · VelPar · LE 1 LI 1 · life 1.75..2 · Rate 500 · speed 30 · drag 5 · acc 0,-60,0 · size 0:0, 0.1:0.546±0.125, 1:0 · transp 0:1, 0.099:0.025, 1:1 · color #00fff7 > #ffffff · rot 90 · Z -3 · squash 1.238±0.412 > 0 · Sphere/Volume/Outward · velInherit 1
- Mesh **Floor** — mesh `14707826276` tex `none` size 41.082,0.004,39.356 Rock #212121 transp 0
- Mesh **Impact** — mesh `14707826323` tex `none` size 35.018,0.085,33.845 Rock #000000 transp 0
- Mesh **Rock** — mesh `14707826296` tex `none` size 40.393,0.004,36.063 Neon #d14c24 transp 0
- Mesh **LeftHand** — mesh `1699715537` tex `none` size 1,0.3,1 Plastic #a3a2a5 transp 0
- Mesh **LeftLowerArm** — mesh `1699715541` tex `none` size 1,1.052,1 Plastic #a3a2a5 transp 0
- Mesh **LeftUpperArm** — mesh `1699715550` tex `none` size 1,1.169,1 Plastic #a3a2a5 transp 0
- Mesh **RightHand** — mesh `1699715557` tex `none` size 1,0.3,1 Plastic #a3a2a5 transp 0
- Mesh **RightLowerArm** — mesh `1699715562` tex `none` size 1,1.052,1 Plastic #a3a2a5 transp 0
- Mesh **RightUpperArm** — mesh `1699715576` tex `none` size 1,1.169,1 Plastic #a3a2a5 transp 0
- Mesh **UpperTorso** — mesh `1699715593` tex `none` size 2,1.6,1 Plastic #a3a2a5 transp 0
- Mesh **LeftFoot** — mesh `1699715602` tex `none` size 1,0.3,1 Plastic #a3a2a5 transp 0
- Mesh **LeftLowerLeg** — mesh `1699715610` tex `none` size 1,1.193,1 Plastic #a3a2a5 transp 0
- Mesh **LeftUpperLeg** — mesh `1699715616` tex `none` size 1,1.217,1 Plastic #a3a2a5 transp 0
- Mesh **RightFoot** — mesh `1699715627` tex `none` size 1,0.3,1 Plastic #a3a2a5 transp 0
- Mesh **RightLowerLeg** — mesh `1699715632` tex `none` size 1,1.193,1 Plastic #a3a2a5 transp 0
- Mesh **RightUpperLeg** — mesh `1699715641` tex `none` size 1,1.217,1 Plastic #a3a2a5 transp 0
- Mesh **LowerTorso** — mesh `1699715652` tex `none` size 2,0.4,1 Plastic #a3a2a5 transp 0
- Mesh **Head** — SpecialMesh Head mesh `-` tex `none` scale 1.25,1.25,1.25 part #a3a2a5 Plastic transp 0
- PointLight **PointLight** — #5dfdff brightness 0.5 range 25


## Textures/Textures i recommend!

### Textures/Textures i recommend!
![[rvs_photo_0435.jpg|360]]
16 emitters, 13 beams, 343 meshes · 4/16 one-shot (EmitCount) · ends about 10s

- **ParticleEmitter** @Attachment — tex `14590086212` · Facing · LE -1 Br 3 · life 1.01 · Rate 1 · speed 0 · size 1.3 · transp 0 · color #ff0004 · Z 0.1 · squash 0:0, 0.1:0.263±0.263, 0.2:0.15±0.138, 0.343:0.3±0.3, 0.455:0.15±0.115, 0.589:0.45±0.385, 0.675:0.263±0.163, 0.754:0.412±0.385, 1:0 · Locked
- **ParticleEmitter** @Attachment — tex `3052949762` · Facing · LE -1 Br 2 · life 2.01 · Rate 0.5 · speed 0 · size 1.5 · transp 0 · color #ff0004 · squash 0:-1, 0.138:-1±0.751, 0.203:-1±0.313, 0.325:-1±0.705, 0.444:-1±0.341, 0.535:-1±0.822, 0.666:-1±0.524, 0.761:-1±0.413, 0.803:-1±0.715, 0.863:-1±0.33, 0.938:-1±0.59, 1:-1 · Locked
- **ParticleEmitter** @Attachment — tex `7648565918` · Facing · LE 0 · life 0.8..1.2 · Rate 20 · speed 15 · size 0:0, 0.468:2.938, 1:5.125±1.375 · transp 0:1, 0.299:0.9, 0.6:0.9, 1:1 · color #ff0004 · rot 0..360 · rotSpeed -90..90 · Z -1
- **Slashes** @BeamEnd — tex `12403112662` · VelPerp · LE 0 Br 0 · life 0.5 · Rate 45 · speed 0.001 · spread 360,360 · size 0:0, 0.598:2.438, 1:6.312±1.25 · transp 0:1, 0.1:0.7, 0.502:0.7, 1:1 · color #ffffff · rot 0..460 · rotSpeed -50..50 · Locked
- **Sparkles** @BeamEnd — tex `14590086212` · Facing · LE -3 Br 3 · life 0.15..0.25 · Rate 20 · speed 50 · spread 360,360 · drag 25 · size 0:0, 0.3:0.5±0.2, 0.7:0.5±0.2, 1:0 · transp 0 · color #ffffff · rot 0..369 · rotSpeed -50..50 · squash 0:0, 0.6:0, 1:3
- **Sparkles(BLACK)** @BeamEnd — tex `14590086212` · Facing · LE 0 Br 0 · life 0.15..0.25 · Rate 20 · speed 50 · spread 360,360 · drag 25 · size 0:0, 0.3:0.5±0.2, 0.7:0.5±0.2, 1:0 · transp 0 · color #ff0004 · rot 0..369 · rotSpeed -50..50 · squash 0:0, 0.6:0, 1:3
- **LightDebris** @BeamEnd — tex `9499725747` (4x4 OneShot startRandom) · Facing · LE 3 Br 30 · life 0.5 · Rate 80 · speed 20..40 · spread 360,360 · drag 10 · acc 0,-40,0 · size 0:0.15±0.02, 0.188:0.05±0.02, 1:0.05±0.02 · transp 0:1, 0.06:0.938±0.062, 0.25:0, 0.801:0, 1:1 · color #d0d0d0 · rot 0..360
- **BiggerDebris** @BeamEnd — tex `9499725747` (4x4 OneShot startRandom) · Facing · LE 3 Br 30 · life 0.5 · Rate 20 · speed 20..40 · spread 360,360 · drag 10 · acc 0,-40,0 · size 0:0.4±0.02, 0.188:0.2±0.1, 1:0.2±0.1 · transp 0:1, 0.06:0.938±0.062, 0.25:0, 0.801:0, 1:1 · color #d0d0d0 · rot 0..360
- **Impacts** @BeamEnd — tex `10365553480` · Facing · LE 1 · life 0.5 · Rate 15 · speed 0 · size 0:0, 0.598:2.438, 1:7.438 · transp 0:1, 0.1:0.744, 0.502:0.744, 1:1 · color #ffffff · rot 0..460 · rotSpeed -50..50 · Locked
- **MainSmoke** @Attachment(ori -90,0,0) — tex `16924566159` · VelPerp · LE 1 Br 0.5 · life 0.5..0.6 · EmitCount 10, Rate 25 · speed 0.3 · spread 10,10 · size 0:2.625±1, 0.716:4.438±1, 1:6.688 · transp 0:1, 0.062:0.975, 0.209:0.85, 0.776:0.85, 0.925:0.969, 1:1 · color #ffffff · rot 0..360 · rotSpeed -300..300 · Locked
- **SMokeSlash** @Attachment(ori -90,0,0) — tex `16924640817` · VelPerp · LE 1 Br 0.5 · life 0.5..0.6 · EmitCount 10, Rate 10 · speed 0.3 · spread 10,10 · size 0:3.562±1, 0.716:5.562±1, 1:7.625 · transp 0:1, 0.115:0.975, 0.208:0.95, 0.776:0.95, 0.881:0.981, 1:1 · color #ffffff · rot 0..360 · rotSpeed -900..900 · Locked
- **BigSigil** @Attachment(ori -90,0,0) — tex `16511734784` · VelPerp · LE 1 Br 0.5 · life 10 · EmitCount 10, Rate 0.1 · speed 0.001 · size 6 · transp 0 · color #ffffff · rotSpeed 36 · Locked
- **Slashes** @Attachment(ori -90,0,0) — tex `12403112662` · VelPerp · LE 0 Br 0 · life 0.5 · Rate 45 · speed 0.001 · spread 360,360 · size 0:0, 0.598:1.188, 1:3.875±1.25 · transp 0:1, 0.1:0.7, 0.502:0.7, 1:1 · color #ffffff · rot 0..460 · rotSpeed -50..50 · Locked
- **Shine** @Attachment(ori -90,0,0) — tex `3052949762` · Facing · LE 1 Br 0.5 · life 1.01 · EmitCount 10, Rate 1 · speed 0.001 · size 6 · transp 0 · color #ffffff · Z 2 · squash -0.5 · Locked
- **ParticleEmitter** @Attachment — tex `18648347460` · VelPar · LE 0.25 Br 2 · life 2 · Rate 1.2 · speed 0.001 · size 0:1.5, 0.801:1.553, 1:1.6 · transp 0:1, 0.201:0.497, 0.799:0.509, 1:1 · color #ffffff · rot -90 · Locked
- **ParticleEmitter** @Attachment — tex `14590086212` · VelPerp · LE -1 Br 3 · life 1.01 · Rate 4 · speed 0.001 · size 1.3 · transp 0:1, 0.199:0.752, 0.801:0.758, 1:1 · color #ffffff · rot -5..5 · Z 0.1 · Locked
- Beam **Beam** — tex `11829306338` · Stretch len 1 speed 1.4 · width 4 > 12 · length 10.7 · seg 10 · LE 0 · transp 0:1, 0.22:0, 0.426:0, 0.702:0.744, 1:1 · color #c80000 · FaceCamera · Z 0.2
- Beam **Beam** — tex `14050906710` · Stretch len 1 speed 2 · width 0.1 > 3 · length 10.7 · seg 10 · LE 0 Br 0 · transp 0:1, 0.22:0, 0.426:0, 0.702:0.744, 1:1 · color #ff0004 · FaceCamera
- Beam **Beam** — tex `12191903502` · Stretch len 1 speed -1 · width 4 > 0.1 · length 8.5 · seg 10 · LE 0 Br 0 · transp 0:1, 0.217:0.812, 0.398:0.5, 0.601:0.5, 0.783:0.812, 1:1 · color #ff0004 · FaceCamera
- Beam **Beam** — tex `12191903502` · Stretch len 1 speed 1 · width 0.1 > 4 · length 8.5 · seg 10 · LE 1 Br 3 · transp 0:1, 0.217:0.812, 0.398:0.5, 0.601:0.5, 0.783:0.812, 1:1 · color #ff0004 · FaceCamera
- Beam **Beam** — tex `6091474388` · Stretch len 0.6 speed 0.5 · width 0.6 > 6 · length 10.7 · seg 10 · LE 0 Br 0 · transp 0:1, 0.108:0, 0.213:0, 0.463:0.781, 0.695:1, 1:1 · color #ff0004 · FaceCamera
- Beam **Beam** — tex `10528782340` · Stretch len 0.7 speed 1.4 · width 0.6 > 6 · length 8.5 · seg 10 · LE 1 Br 3 · transp 0:1, 0.107:0, 0.259:0, 0.423:0.562, 0.655:0.887, 0.807:0.975, 1:1 · color #ff0004 · FaceCamera
- Beam **Beam** — tex `10528782340` · Stretch len 4 speed 3 · width 4 > 4 · length 18.3 · seg 10 · LE 1 · transp 0:1, 0.1:0.5, 0.9:0.5, 1:1 · color #ffffff · FaceCamera
- Beam **Beam** — tex `13703813488` · Stretch len 3 speed 3.6 · width 4 > 4 · length 18.3 · seg 10 · LE 0 Br 0 · transp 0:1, 0.101:0, 0.9:0, 1:1 · color #ffffff · FaceCamera · Z 0.001
- Beam **Beam** — tex `14952999944` · Stretch len 3 speed 3.6 · width 5 > 5 · length 18.3 · seg 10 · LE 0 Br 0 · transp 0:1, 0.101:0, 0.9:0, 1:1 · color #ffffff · FaceCamera · Z 0.001
- Beam **Beam** — tex `6091474388` · Stretch len 1 speed 3.6 · width 2 > 2 · length 18.3 · seg 10 · LE 1 · transp 0:1, 0.102:0.744, 0.902:0.744, 1:1 · color #ffffff · FaceCamera · Z 0.011
- Beam **Beam** — tex `14050828219` · Stretch len 1 speed 0.3 · width 1 > 4 · length 2.802 · seg 10 · LE 1 Br 3 · transp 0:1, 0.217:0.812, 0.398:0.5, 0.499:0.503, 0.699:0.907, 1:1 · color #ffffff · FaceCamera
- Beam **Beam** — tex `13315699616` · Stretch len 0.1 speed 0.5 · width 1 > 4 · length 2.802 · seg 10 · LE 1 Br 3 · transp 0:1, 0.217:0.812, 0.398:0.5, 0.499:0.503, 0.699:0.907, 1:1 · color #ffffff · FaceCamera
- Beam **Beam** — tex `12191903502` · Stretch len 0.1 speed -0.5 · width 4 > 1 · length 2.802 · seg 10 · LE 1 Br 3 · transp 0:1, 0.217:0.812, 0.398:0.5, 0.499:0.503, 0.699:0.907, 1:1 · color #ffffff · FaceCamera
- Mesh **uni0044** — mesh `3255274190` tex `none` size 0.368,0.426,0.1 Neon #7f7f7f transp 0
- Mesh **uni0065 (37)** ×37 — mesh `3255272664` tex `none` size 0.314,0.33,0.1 Neon #7f7f7f transp 0
- Mesh **uni0062 (11)** ×11 — mesh `3255272874` tex `none` size 0.322,0.431,0.1 Neon #7f7f7f transp 0
- Mesh **uni0072 (11)** ×11 — mesh `3255272168` tex `none` size 0.205,0.324,0.1 Neon #7f7f7f transp 0
- Mesh **uni0069 (19)** ×19 — mesh `3255272374` tex `none` size 0.104,0.454,0.1 Neon #7f7f7f transp 0
- Mesh **uni0073 (14)** ×14 — mesh `3255272100` tex `none` size 0.301,0.33,0.1 Neon #7f7f7f transp 0
- Mesh **uni0053 (3)** ×3 — mesh `3255273537` tex `none` size 0.347,0.438,0.1 Neon #7f7f7f transp 0
- Mesh **uni006D (12)** ×12 — mesh `3255266697` tex `none` size 0.48,0.324,0.1 Neon #7f7f7f transp 0
- Mesh **uni006F (19)** ×19 — mesh `3255266550` tex `none` size 0.323,0.33,0.1 Neon #7f7f7f transp 0
- Mesh **uni006B (6)** ×6 — mesh `3255266841` tex `none` size 0.316,0.426,0.1 Neon #7f7f7f transp 0
- Mesh **uni0077 (3)** ×3 — mesh `3255271820` tex `none` size 0.488,0.32,0.1 Neon #7f7f7f transp 0
- Mesh **uni0061 (25)** ×25 — mesh `3255272951` tex `none` size 0.296,0.329,0.1 Neon #7f7f7f transp 0
- Mesh **uni0079 (4)** ×4 — mesh `3255271675` tex `none` size 0.336,0.439,0.1 Neon #7f7f7f transp 0
- Mesh **uni0042** — mesh `3255274326` tex `none` size 0.34,0.426,0.1 Neon #7f7f7f transp 0
- Mesh **uni0064 (11)** ×11 — mesh `3255272733` tex `none` size 0.322,0.431,0.1 Neon #7f7f7f transp 0
- Mesh **uni0045** — mesh `3255274105` tex `none` size 0.297,0.426,0.1 Neon #7f7f7f transp 0
- Mesh **uni006C (10)** ×10 — mesh `3255266778` tex `none` size 0.102,0.426,0.1 Neon #7f7f7f transp 0
- Mesh **uni0063 (8)** ×8 — mesh `3255272808` tex `none` size 0.31,0.33,0.1 Neon #7f7f7f transp 0
- Mesh **uni0074 (23)** ×23 — mesh `3255272028` tex `none` size 0.208,0.401,0.1 Neon #7f7f7f transp 0
- Mesh **uni004D (2)** ×2 — mesh `3255268515` tex `none` size 0.477,0.426,0.1 Neon #7f7f7f transp 0
- Mesh **uni0045 (2)** ×2 — mesh `3255274105` tex `none` size 0.743,1.066,0.1 Neon #7f7f7f transp 0
- Mesh **uni0058** — mesh `3255273169` tex `none` size 0.997,1.066,0.1 Neon #7f7f7f transp 0
- Mesh **uni0041** — mesh `3255274385` tex `none` size 1.062,1.066,0.1 Neon #7f7f7f transp 0
- Mesh **uni004D** — mesh `3255268515` tex `none` size 1.192,1.066,0.1 Neon #7f7f7f transp 0
- Mesh **uni0050** — mesh `3255273740` tex `none` size 0.829,1.066,0.1 Neon #7f7f7f transp 0
- (+41 more mesh variants: see effects.jsonl)

