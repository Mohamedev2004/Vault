---
aliases: [AuraVFX]
tags: [roblox, vfx, vfx-research, aura, particle]
type: reference
last_updated: 2026-11-10
status: complete
---
# AuraVFX (magenta/violet aura)

**Measured 2026-11-10** (Studio MCP, Edit, place "VFX trying"). `Workspace.AuraVFX`: R6 dummy at (-28.2, 3.8, 0), **46 ParticleEmitters + 2 Beams**, anchored invisible HumanoidRootPart, `VFXPart` 16x6.05x16 (T=1). No scripts, sounds or lights inside.

![[AuraVFX_full.jpg]]
*Real Studio screenshot (Edit mode, camera -28,5,-18).*

## Visual analysis (Seen)
- Silhouette: ground swirl disc (wide, flat, magenta to violet) plus pink lightning arcs rising around the torso, blue-violet electric haze behind, thin vertical pink flare to the left.
- Color: hot pink `ff0059-ff0099`, magenta `ff00ea`, violet `6d41ff-c107ff-aa00ff`, blue `0059ff`. Black smoke under it for contrast.
- Layers: dark smoke (negative LightEmission) / violet additive smoke / pink electric / sparks / ground wind swirls / beams.
- Light: all `LightInfluence 0` except Wind/Wind2 (1). No real lights.

## Emitters by role (all Locked=true)
| Role | Where | Texture id | Color | LightEmission / Brightness | Size | Life | Rate / count |
|---|---|---|---|---|---|---|---|
| MainSmoke (dark body) | Head, Torso, limbs | 88423727639749 | black | -0.3 | 0.044 to 0.875 to 1.837 | 1.3-1.85 | 20 |
| Smoke2 (glow body) | Head, limbs | 88423727639749 | 6d41ff to c107ff | 0.5 | 0.057 to 1.138 to 2.389 | unknown | unknown |
| Things (bright dabs) | Head | 117995717731007 | 3c35ff, ca0ea5, ff0084 | -2.5 / 5 | 1.891 to 0 | 0.456-0.758 | Drag 5 |
| Things (torso/limbs) | Torso, limbs | 117995717731007 | same | -2 / 6 | scaled | unknown | Rate 26, Drag 6.5 |
| Spec (sparks) | 6 limbs | 15887200134 | ff0059, ff00ea, aa00ff | -1 / 8 | 0.52 to 0 | 1.245-1.465 | Rate 28, EmitCount 15 |
| Eye Star x2 | Head | 125946651520806 | ff0099 to 0059ff | -1 / 5 | 1.312 to 0, Squash 0 to 1.425 | 0.5 | Rate 4, ZOffset 1 |
| Eye Fire x2 | Head L/R | 98418827236715 | ff0bb2 to 0059ff | -5 / 15 | 0.36 | 0.56-0.75 | Speed 1.8, Accel (0,3,7) |
| Smoke3 | 6 limbs | 77783895190640 | ff088c | -2 / 6 | unknown | 0.845-1.145 | unknown |
| GroundSmoke | HRP.Attachment | 77259336268578 | ff088c, f01293, 00a6ff | unknown | 1.2 to 3.6 | unknown | Speed 6-36, Accel (0,9,0) |
| Wind / Wind2 | HRP | 14850591400 | ff088c to 3c00ff | unknown | 1.8 +-2.4 to 7.8 | unknown | VelocityPerpendicular, LightInfluence 1 |
| WindUpper3 | HRP | 131734519886520 | 8000ff to ff0019 | unknown | 2.4 to 12.6 | unknown | EmitCount 15, EmitDelay 7 |
| SomethingElseWind | HRP | 116833116829257 | unknown | unknown | unknown | 0.81 | Rate 23.48, EmitDuration 7 |
| GroundSmokeStationary | HRP | 116090338023062 | 8742ff | unknown | unknown | unknown | unknown |
| ThingGround | HRP | 16694074017 | ff17ec | unknown | 0 to 18.44 | unknown | EmitCount 3 |
| 1 and 2 (flash/streak) | VFXPart | 80742874551997 | ff1a94 / a200ff | -5 | Squash -0.038 +-2.96 | 0.05-0.08 | unknown |
| LittleShards | VFXPart | 99825272850376 | ff023d, 7b2fff, 000000 | -3 | unknown | unknown | Rate 50, Accel (0,-2.69,0) |
| ElectricityHint / 2 | VFXPart | 87943983450818 | ff0291 / 8001ff | unknown | unknown | 0.3-0.45 | Rate 5 |

"unknown" = not read in the dump (properties were deduplicated by signature); re-read in Studio if exact values are needed.

Transparency example (MainSmoke): `0:0.637+-0.119, 1:1`.

## Beams (2): HumanoidRootPart.1 and .2
Texture 113126525946677, color `ff0022 to 8800ff`, Width 1 to 8, CurveSize0/1 +-2.01 / 4.186, Segments 10, Transparency `0:0, 0.802:0.575, 1:1`, TextureSpeed 0.6, TextureLength 0.7, TextureMode Stretch, FaceCamera true, LightEmission 0. See [[Beam Analysis]].

## Notable techniques
- **Negative LightEmission** (-0.3 to -5) on most layers: darkens the additive blend so colors stay saturated instead of washing to white. See [[Color Palettes]] and [[Comparative Studies]].
- **Same texture twice** (88423727639749): once black (shadow body), once violet additive (glow body) = depth from one asset.
- Squash on "streak" layers (VFXPart 1 and 2) with Life 0.05-0.08 = single-frame flashes.
- Particles per limb (6 sources) spread the aura across the body shape.

## Timing
Continuous emitters via Rate; burst/timed ones via attributes `EmitCount`, `EmitDelay` (WindUpper3 delay 7), `EmitDuration` (SomethingElseWind 7). Driven by the [[Scripts and Implementation|Forge EmitModule]] pattern; no script inside the model.

## Related
[[VFX Index]] · [[ParticleEmitter Analysis]] · [[Texture-to-VFX Index]] · [[Sourcing Auras]] · [[Animation and Timing]]
