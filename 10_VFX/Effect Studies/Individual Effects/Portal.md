---
aliases: [Portal]
tags: [roblox, vfx, vfx-research, portal, particle]
type: reference
last_updated: 2026-11-10
status: complete
---
# Portal

**Measured 2026-11-10.** `Workspace.portal`: Part 1x1x1, Transparency 1, at (39.3, 7.5, -0.3). 14 ParticleEmitters, 0 beams. Children: PEs `lightning`, `insaneswirl`, `swirl` x2, `outline`, `ovalFill`, and Attachments `debris` and `outlayer` (holding more PEs). All emitters use Box/Volume shape.

![[Portal_and_sourcing_full.jpg]]
*Real Studio screenshot: portal at left of the sourcing dummies.*

## Visual analysis (Seen)
Blue-white electric portal: black "oval fill" disc, bright outline ring, rotating swirls inside, lightning crackle and fast debris/wisp streaks shooting through. Dark outer layer (`darkout`) frames it against the background.

## Emitters
| Name | Texture id | Color / blend | Size | Life | Rate / extras |
|---|---|---|---|---|---|
| main.lightning | 14197126377 | 7caeff to 3ac4ff, LE 1, Brightness 3.5 | 18.85 | 0.394 | 7 |
| debris.shardwisp | 74170157633112 | Brightness 40 | Squash to -1.59 | unknown | Speed 135-171, Rate 150, VelocityParallel |
| debris.wispform | 18761488246 | unknown | unknown | unknown | RotSpeed +-774, Rate 58 |
| debris.wisplightning | 122139645625503 | LE -3, Brightness 40 | unknown | unknown | unknown |
| debris.rotatingwisps | 15419189376 | LE -4, Brightness 250 | unknown | unknown | Rate 300 |
| insaneswirl | 111209754502342 | Brightness 25 | 0 to 18 | 0.498 | unknown |
| swirl #1 | 110368389156464 | unknown | to 25.4 | 0.351 | RotSpeed 142.5 |
| swirl #2 | 124284659328694 | unknown | to 20.9 | 0.29 | Rate 91.7 |
| outline | 125978273879299 | unknown | 14.49 | 0.3 | Transparency 1, 0.075, 0.137, 1 |
| ovalFill | 109552896498932 | black | 15.33 | 0.25 | Transparency 1, 0, 1 |
| outlayer.lightning | 17005844682 | unknown | unknown | unknown | ZOffset 1.5 |
| outlayer.darkout | 16860307403 | 2259b1 | to 32.6 | unknown | ZOffset -1.1 |
| outlayer.out #1 | 119045082313887 | unknown | unknown | unknown | Spread 360, EmitCount 0 |
| outlayer.out #2 | 15386766846 | unknown | unknown | 1.004 | unknown |

## Notable techniques
- **Brightness 25-250** with negative LightEmission: very hot additive cores without washing out; reads as energy.
- Very fast Speed (135-171) with VelocityParallel and negative Squash = streaks sucked through the portal.
- ZOffset layering: `darkout` behind (-1.1), `lightning` in front (1.5).
- Short lives (0.25-0.5 s) and high rates keep the portal "alive" and flickering.

## Related
[[VFX Index]] · [[ParticleEmitter Analysis]] · [[Texture-to-VFX Index]] · [[Comparative Studies]]
