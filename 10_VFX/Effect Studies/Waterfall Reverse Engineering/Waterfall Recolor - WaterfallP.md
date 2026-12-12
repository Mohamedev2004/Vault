---
aliases: [WaterfallP, Waterfall Recolor]
tags: [roblox, vfx, vfx-research, waterfall, beam, particle, recolor]
type: study
last_updated: 2026-11-16
status: complete
---
# Waterfall recolor: WaterfallP (magenta / indigo)

**Measured 2026-11-10** in place "VFX trying" (placeId 104869107043431). `Workspace.WaterfallVariants.WaterfallP` is a clone of `WaterfallB` moved 26.03 studs along -X (x -136.69). Every value is the original one: sizes, transparencies, TextureSpeed, TextureLength, Brightness, LightEmission, ZOffset, rates, lifetimes, flipbook grids. **Only `Color` changed** (16 of 27 layers) plus one texture swap. Originals G, B, D untouched.

![[studio_G_B_P_edit.jpg]]
*Edit mode: G left, B centre, P right.*

![[studio_P_close_edit.jpg]]
*P close up.*

![[studio_G_B_P_play.jpg]]
*Play mode (client): 12 beams with both attachments, 15 emitters replicated.*

## How the effect is coloured (what the textures showed)

The 23 source textures are in two groups (sheets in `original textures/`):

- **White or grey masks (mode LA)**: Overlay, OverlayColor, OverlayWhite, overlayblack, WaterEFoam, GradientLinear, WavyGradient, Texturizing, Edges, Circle, Ring, Water1, Water2, ParticleParticle, Foam. The image is only shape and alpha: the hue comes entirely from the `Color` property. These recolor freely.
- **Colour baked in (RGBA)**: WaterElement (teal, mean 34,69,77), water 4x4 `15814918201` (teal), Translucent (blue, mean 14,35,47), Chroma (iridescent), WaterCircle (pale blue). `Color` multiplies the texture, so a teal image cannot turn orange: red is missing in the pixels.

Proof that the author works the same way: in the grey variant D he replaced Translucent with a grey copy (`TGrayScale` 117341891614516) and pushed the teal 4x4 splash to Brightness 150 with LightEmission 1 to burn it to white.

Depth comes from two dark gradient beams (GradientLinear, WavyGradient) at Brightness 14 with very dark colours, under bright thin layers (Overlay streaks, OverlayColor band). White layers (WaterFoam, WaterEFoam, OverlayWhite, Texturizing, Foam, Ring, Circle, Edges) are never tinted: they stay white in every variant.

## Recolor rule used

For every `ColorSequence` keypoint: keep saturation and value, mirror the hue, `newHue = (500 - hue) mod 360`. The blue ramp 180 to 240 degrees becomes magenta 320 down to indigo 260, so highlights are pink and shadows are deep indigo, with the same light and dark structure as B. Near-white and grey keypoints (saturation under 0.05, or warm whites) are left alone.

Two exceptions for baked textures:

- **WaterElement**: its `Color` is a grey ramp, so mirroring does nothing. Multiplied by a tint (1, 0.3, 0.75) to pull the baked teal toward violet.
- **Translucent**: texture swapped to the author's `TGrayScale` 117341891614516, then tinted like the others.

## Colours, B to P

| Layer | WaterfallB | WaterfallP |
|---|---|---|
| Beams/Chroma | #04738D | #8D0479 |
| Beams/Overlay (x2) | #5AC6FF > #3943B0 | #FD5AFF > #6A39B0 |
| Beams/OverlayColor | #31FFEE | #FF31A9 |
| Beams/WaterElement | #7E7E7E > #F0F0F0 > #FFFFFF | #7E265F > #F048B4 > #FF4DBF |
| Beams/GradientLinear | #0E3837 > #000251 > #120D9A | #380E29 > #1D0051 > #370D9A |
| Beams/WavyGradient | #002A31 > #002432 > #36809A | #310028 > #32002F > #9A3693 |
| Center/WaterCircle2 | #246765 > #C3EFF0 > #FFE4D8 | #67244E > #F0C3E1 > #FFE4D8 |
| Center/WaterCircle | #068484 > #47D1F6 > #5C82FF | #84065A > #F647E1 > #B85CFF |
| FoamPart/ParticleParticle | #2A6DFF > #5BBEFF > #141211 | #B42AFF > #F55BFF > #141211 |
| FoamPart/Water2 | #8F95FF > #55B3F1 > #25645F | #BA8FFF > #E755F1 > #64254A |
| FoamPart/Water1 | #82F5FF > #80F9FF > #171442 | #FF82DF > #FF80DB > #201442 |
| StartPart/water (4x4) | #70EAFF > #5BC0D0 > #2C5C63 | #FF70E4 > #D05BB9 > #632C57 |
| StartPart/water (8x8) | #4BFF90 > #4ADDC7 > #35A177 > #4E48FF | #FF4B54 > #DD4A96 > #A13553 > #7E48FF |
| StartPart/water (2x2) | #50E8FF > #151B43 | #FF50DC > #2B1543 |
| Around/Translucent | #86E5FF | #FF86F1 (texture 117341891614516) |

Unchanged (white or black in every variant): WaterFoam, WaterEFoam, Texturizing, OverlayWhite, overlayblack, Circle, Ring, Foam, second ParticleParticle (warm white), singlefoam, Edges.

## Warm variant: WaterfallL (lava), Measured 2026-11-10

`Workspace.WaterfallVariants.WaterfallL` (x -162.72), again a clone of B with only `Color` changed and the same Translucent texture swap.

![[studio_P_L_edit.jpg]]
*Edit mode: P left, L right.*

![[studio_G_B_P_L_play.jpg]]
*Play mode, 57 studs away: G, B, P, L. At this distance only the beams draw, the particles are culled for all four.*

- **Rule:** keep saturation and value, map the hue linearly: 180 degrees (cyan highlights) to 34 (orange-gold), 240 (deep blue shadows) to -8 (crimson), clamped to -10..38. `newHue = 34 - (hue - 180) * 0.7`.
- **First try was amber, not lava:** ramp 42 to 2 with WaterElement tint (1, 0.28, 0.02) gave a honey/brown body. Dark orange reads as brown, so shadows have to sit on red, not orange.
- **WaterElement (teal baked):** `Color` grey ramp multiplied by (1, 0.17, 0). The texture's red channel is weak (mean 34 of 255) but not zero, and Brightness 4 lifts it, so a warm hue does come through. This corrects my earlier guess that warm variants would need grey textures.
- **4x4 splash `15814918201` (teal baked):** mapped colour multiplied by (1, 0.4, 0.15), otherwise green and blue clip and it turns yellow-white.

| Layer | WaterfallL |
|---|---|
| Beams/Chroma | #8D4004 |
| Beams/Overlay (x2) | #FF8F5A > #B03942 |
| Beams/OverlayColor | #FFB231 |
| Beams/WaterElement | #7E1500 > #F02900 > #FF2B00 |
| Beams/GradientLinear | #38270E > #510009 > #9A0D24 |
| Beams/WavyGradient | #311700 > #321300 > #9A5D36 |
| Center/WaterCircle2 | #674C24 > #F0DCC3 > #FFE4D8 |
| Center/WaterCircle | #844D06 > #F69147 > #FF615C |
| FoamPart/ParticleParticle | #FF3D2A > #FF8A5B > #141211 |
| FoamPart/Water2 | #FF8F9A > #F18255 > #644C25 |
| FoamPart/Water1 | #FFC282 > #FFC480 > #42141C |
| StartPart/water (4x4) | #FF4711 > #D03A0E > #631C07 |
| StartPart/water (8x8) | #FFBD4B > #DDA74A > #A17935 > #FF4865 |
| StartPart/water (2x2) | #FFA350 > #431516 |
| Around/Translucent | #FFB886 (texture 117341891614516) |

## Measured 2026-11-16: L back to light blue, scaled x3 into a mountain gap (place "Chase Tag")

- **Recolour:** the 16 layers were set back to the B values in the table above. The old colour is saved in the attribute `ColorBeforeBlue` on each layer. Plain B looked too deep against a night sky, so two gradient beams were lightened for a "celeste" look: GradientLinear `#155A6E > #0E3C8C > #2E78C8`, WavyGradient `#00505E > #004A66 > #50A8D0`. Every other value is unchanged.
- **Scaling x3 (k = 3), proportions kept:**
  - Part Sizes x k, and child-part offsets from the root x k.
  - Every Attachment.Position x k.
  - Beam Width0/1 and CurveSize0/1 x k.
  - ParticleEmitter Size (value and envelope), Speed and Acceleration x k.
  - Unchanged: Lifetime, Rate, TextureLength, TextureSpeed, Brightness.
  - Result: root 24x54x3, the fall is about 52 studs tall.
- **Placement:**
  - The foot sits at Y -1.35 (the ground top), 236 studs from the map centre, at the azimuth of the lowest saddle between two mountain meshes. The saddle was found by raycasting a ring of directions at several heights.
  - The root uses `CFrame.lookAt(foot, foot + outward)` so that local +Z (the front) faces the map, then is tilted back 21 degrees so the top follows the rock face.
  - StartPart, FoamPart and Around stay upright.
  - Undo data is stored in the attributes `OriginalCFrame` and `ScaleApplied`.
- **Play (client):** 12 beams, all with both attachments; 15 emitters. Up close it reads well. From about 180 studs only the beams draw, but the fall still reads clearly against the dark rock.
- **Five more copies (WaterfallL2..L6):**
  - Each is a clone of the finished L, placed at azimuths 46, 112, 150, -152 and -100 degrees around the mountain ring. The attributes `CloneOf` and `PlacedAzimuth` are set on each.
  - The placement rule is generic, so it works on any rock wall:
    - Cast rays toward the wall at 5 side offsets (-12..12 studs, the width of the fall) and at heights 0..52, keeping the nearest hit `dmin(h)` for each height.
    - Tilt = atan((dmin(50) - foot + 4) / 52), clamped to 0..28 degrees.
    - Foot distance = min over h of (dmin(h) - 3 - h * tan(tilt)).
  - **Why the rule:** on the first try I used only the centre ray, and a bulge in the rock covered half of one waterfall. Checking the whole width removed every overlap.
  - Moving a clone: T = newRoot * root.CFrame:Inverse(). Child parts get `CFrame.new(T * p.Position) * base.Rotation`, then the root is set last. The parts are anchored and not welded.
  - In Play (client), all 6 waterfalls have 12/12 beams and 15/15 emitters enabled.
- **Capture gotcha:** in Edit, particles only simulate near the camera. A `screen_capture` taken right after moving the camera shows the beams only, with no foam. Move the camera first with `workspace.CurrentCamera.CFrame`, wait about 3 s, then capture from the same point: the full foam, circles and splash appear.

## Limits found

- In P a few dark blue flecks remain in the top splash: they come from colour baked in the splash flipbooks.
- Baked-colour layers need a hand tint per variant (the general hue rule is not enough for them). Grey copies of WaterElement, the 4x4 splash and Translucent would make every variant a pure `Color` change.
- The foam stays white in every variant, which suits water more than lava: tinting it is a design choice, not done here.
- Texture `13487538321` (8x8 splash) is used in Studio but was not in the zip.

## Values that stay fixed across G, B, D, P

| Beam | Width0/1 | Curve0/1 | Seg | TextureSpeed | TextureLength | Brightness | LE | ZOffset |
|---|---|---|---|---|---|---|---|---|
| GradientLinear | 6/10 | 3/0 | 20 | 2.0 | 1.0 | 14 | 0 | 0 |
| WaterEFoam | 16/22 | 3/0 | 28 | 1.0 | 0.6 | 0.9 | 0 | 0.05 |
| WavyGradient | 9/14 | 5/0 | 20 | 0.45 | 0.1 | 14 | 0 | 0.10 |
| WaterFoam | 6/12 | 5/-3 | 14 | 0.4 | 0.4 | 0.1 | 1 | 0.15 |
| Texturizing | 13/24 | 5/0 | 28 | 0.45 | 0.2 | 0.2 | 1 | 0.15 |
| WaterElement | 12/23 | 3/0 | 28 | 0.6 | 0.35 | 4 | 0 | 0.18 |
| Overlay (slow) | 9/14 | 3/0 | 28 | 2.0 | 0.5 | 3 | 0 | 0.30 |
| Overlay (fast) | 8/14 | 3/0 | 28 | 5.99 | 4.0 | 2 | 0 | 0.30 |
| OverlayColor | 12/19 | 3/0 | 28 | 0.9 | 0.6 | 0.4 | 1 | 0.31 |
| OverlayWhite | 12/19 | 3/0 | 28 | 0.99 | 0.5 | 0.4 | 1 | 0.31 |
| overlayblack | 12/19 | 3/0 | 28 | 0.4 | 0.3 | 0.4 | 0.5 | 0.32 |
| Chroma | 7/14 | 3/0 | 20 | 0.7 | 0.6 | 4 | 0 | 0.40 |

All beams: TextureMode Stretch, FaceCamera false, LightInfluence 0, one `Top` and one `Bottom` attachment on a Part 8x18x1. Twelve different TextureSpeeds from 0.4 to 5.99 are why the pattern never visibly loops.

## Related
[[Waterfall Variants]] · [[VFX Index]] · [[Beam Analysis]]
