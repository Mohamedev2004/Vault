---
aliases: [Mode4 FlameBody, Stylized Fire Mode4]
tags: [roblox, vfx, fire, particles, flipbook, effect-study]
type: reference
last_updated: 2026-11-11
status: complete
---

# Mode4 FlameBody - Textures and Properties

Snapshot of the stylized fire `Workspace.StylizedFireModes.Mode4_FlameBody` in the place "VFX", read from Studio on 2026-11-11 (Edit mode). It is the variant chosen from the five "Stylized Fire Modes" built after the Thorp Cooks stylized fire reference, then tuned by hand by the owner. Every value below is the live value at the time of the read, including the owner's hand edits.

Machine-readable copy of the same data: `mode4_flamebody_properties.json` (same folder).

## Structure

```
Mode4_FlameBody (Model)
└─ Fire (Part)  1x1x1, Position (-41, 2.6, 50), Transparency 1, Anchored, CanCollide off
   ├─ PointLight                  Range 12, Brightness 1.2, Color (255,140,70), Shadows off
   ├─ StylizedFire (Attachment)   Position (0, 0, 0)
   │  ├─ StylizedFlame       flame body
   │  ├─ StylizedFlameInner  warm core
   │  ├─ FlameBits           small detached flames
   │  └─ SmokeTrail          dark smoke that wraps the flame
   └─ StylizedFire_WispsAndRings (Attachment)   Position (0, -2, 0)
      ├─ StylizedFlame       wisps at the base
      └─ StylizedFlameInner  bright inner burst
```

6 emitters, 5 textures, total Rate 17 particles/s. All emitters sit under Attachments, so they emit along the attachment's +Y axis and `Shape` / `EmissionDirection` have no visible effect.

## Textures

All files are already in the [[Texture Library]]; nothing was copied or modified. Path root: `02 - VFX/VFX Textures/Texture Library/`.

| Asset id | Used by | Sheet | File | Library path |
| --- | --- | --- | --- | --- |
| `13469952619` | StylizedFire / StylizedFlame | 4x4, 512 px (128 px frames) | RGBA | `Fire and Flames/Plugin Textures/originals/13469952619.png` |
| `11764000644` | StylizedFire / StylizedFlameInner | 2x2, 1024 px (512 px frames) | RGBA | `Fire and Flames/Plugin Textures/originals/11764000644.png` |
| `15398107645` | StylizedFire / FlameBits and WispsAndRings / StylizedFlame | 4x4, 1024 px (256 px frames) | RGBA | `Fire and Flames/Plugin Textures/originals/15398107645.png` |
| `126533699507957` | StylizedFire / SmokeTrail | 4x4, 1024 px (256 px frames) | grey + alpha | `Smoke and Clouds/Plugin Textures/originals/126533699507957.png` |
| `14162686582` | WispsAndRings / StylizedFlameInner | 4x4, 256 px (64 px frames) | RGBA | `Fire and Flames/Plugin Textures/originals/14162686582.png` |

In Roblox the texture string is `rbxassetid://<asset id>`. The smoke sheet is "Images/smokeFlipbook" from the VFX Studio "Smoke" manifest (the owner asked for a smoke from that category).

| 13469952619 | 11764000644 | 15398107645 | 126533699507957 | 14162686582 |
| --- | --- | --- | --- | --- |
| ![[13469952619.png\|130]] | ![[11764000644.png\|130]] | ![[15398107645.png\|130]] | ![[126533699507957.png\|130]] | ![[14162686582.png\|130]] |

## Properties shared by all six emitters

| Property | Value |
| --- | --- |
| Enabled | true |
| Orientation | FacingCamera |
| FlipbookMode | OneShot (the sheet plays once over the particle's Lifetime; FlipbookFramerate 1 is ignored) |
| FlipbookStartRandom | false |
| LightInfluence | 0 |
| Squash | 0 |
| TimeScale | 1 |
| VelocityInheritance | 0 |
| LockedToPart | false |
| WindAffectsDrag | false |
| Shape / ShapeStyle / ShapeInOut / ShapePartial | Box / Volume / Outward / 1 (defaults) |
| EmissionDirection | Top (default) |

## Emitters under `StylizedFire` (0, 0, 0)

Number sequences are written `time: value`. Colours are RGB 0-255.

| Property | StylizedFlame | StylizedFlameInner | FlameBits | SmokeTrail |
| --- | --- | --- | --- | --- |
| Role | flame body | warm core | small detached flames | wrapping smoke |
| Texture | 13469952619 | 11764000644 | 15398107645 | 126533699507957 |
| FlipbookLayout | Grid4x4 | Grid2x2 | Grid4x4 | Grid4x4 |
| Attribute `Group` | LongFlame | Core | Secondary | Secondary |
| Color | 0: (255,149,149) → 1: (255,96,82) | (185,118,60) | 0: (255,138,138) → 1: (255,96,82) | (84,51,51) |
| Size | 0: 4 → 1: 4.6 | 0: 2.4 → 1: 3 | 0: 1 → 1: 1.3 | curve, 2.858 → peak 3.403 → 3.195 (below) |
| Transparency | 0: 1, 0.12: 0, 0.85: 0, 1: 1 | 0.2 constant | 0: 0.3, 0.1: 0, 0.85: 0, 1: 1 | 0.7 constant |
| Lifetime | 0.9 - 1 | 0.5 - 0.6 | 0.7 - 0.95 | 1.5 - 1.9 |
| Rate | 2.4 | 3 | 1.6 | 2 |
| Speed | 0.5 - 0.9 | 0.2 - 0.5 | 2.6 - 4.2 | 1.8 - 2.6 |
| SpreadAngle | 10, 10 | 20, 20 | 60, 60 | 180, 180 |
| Acceleration | 0, 0, 0 | 0, 0, 0 | 0, 1, 0 | 0, 0.9, 0 |
| Drag | 0 | 0 | 1.2 | 1.5 |
| Rotation | -14 to 14 | 0 to 360 | 0 to 360 | 0 to 360 |
| RotSpeed | 0 | 0 | 0 | -10 to 10 |
| LightEmission | 0.5 | 0.95 | 0.6 | 0 |
| Brightness | 1.2 | 0.4 | 1.25 | 1 |
| ZOffset | 0 | 0.6 | 0.3 | -0.6 |

### SmokeTrail size curve

Drawn by the owner in the VFX editor as a two-point bezier (2.8577 at birth, 3.1954 at death); Roblox stores it baked into 20 keypoints:

```
0: 2.858   0.025: 2.972   0.051: 3.071   0.078: 3.154   0.091: 3.191
0.112: 3.239   0.141: 3.292   0.156: 3.315   0.178: 3.343   0.21: 3.371
0.251: 3.393   0.277: 3.4   0.312: 3.403   0.379: 3.392   0.461: 3.362
0.666: 3.27   0.763: 3.234   0.822: 3.217   0.884: 3.205   1: 3.195
```

The editor keeps the handles in the attribute `Size_BezierHandles` on the emitter, so the curve stays editable:

```json
[{"hoy":0.9820000000000001,"hox":0.2,"hiy":0,"e":0,"t":0,"hix":0,"v":2.8577},{"hoy":0,"hox":0,"hiy":0,"e":0,"t":1,"hix":-0.55,"v":3.1954}]
```

## Emitters under `StylizedFire_WispsAndRings` (0, -2, 0)

| Property | StylizedFlame | StylizedFlameInner |
| --- | --- | --- |
| Role | wisps at the base | bright inner burst |
| Texture | 15398107645 | 14162686582 |
| FlipbookLayout | Grid4x4 | Grid4x4 |
| Attribute `Group` | LongFlame | Core |
| Color | (255,120,120) | (255,129,129) |
| Size | 0: 3.2 → 1: 4.2 | 0: 2 → 1: 2.5 |
| Transparency | 0: 0.35, 0.08: 0, 0.88: 0, 1: 1 | 0: 0.35, 0.08: 0, 0.88: 0, 1: 1 |
| Lifetime | 0.85 - 1 | 0.8 - 0.95 |
| Rate | 5 | 3 |
| Speed | 0.4 - 0.9 | 0.2 - 0.5 |
| SpreadAngle | 22, 22 | 25, 25 |
| Acceleration | 0, 0, 0 | 0, 0, 0 |
| Drag | 0 | 0 |
| Rotation | 0 to 360 | 0 to 360 |
| RotSpeed | 0 | 0 |
| LightEmission | 1 | 1 |
| Brightness | 3 | 3 |
| ZOffset | 0 | 0.6 |

## Why it reads the way it does

- **One body, few layers.** A single large flipbook (Size 4 → 4.6, Rate 2.4, Lifetime about 1 s) gives two or three body particles on screen at once, so the silhouette stays clean instead of stacking cut-outs.
- **Layering with ZOffset, not position.** Smoke -0.6 (behind), body 0, bits 0.3, core 0.6 (front). Nothing is moved in 3D to sort the layers.
- **Similar colours.** Every fire layer stays in the same salmon / red family, (255,149,149) → (255,96,82); the core is a darker warm orange (185,118,60) at Brightness 0.4 with LightEmission 0.95, so it glows without burning to white.
- **Smoke wraps instead of rising.** SpreadAngle (180,180) with low Speed and Drag 1.5 sends the puffs out in every direction; at about 3 studs wide, behind the flame, they show as a dark halo around it. LightEmission 0 keeps it a real dark colour.
- **Second attachment 2 studs lower.** It adds a brighter, additive base (LightEmission 1, Brightness 3) under the main body.

## Measured (2026-11-11)

- The six emitters above were read twice in the same session; a numeric checksum of the saved JSON matches the live emitters for all six.
- Between the two reads the owner deleted one emitter from `StylizedFire`: a flare named `Images/320753f4892a9992d620282c6760c0c9` (texture `103566805811063`, `Flares and Glows/Plugin Textures/originals/`, no flipbook, Size 3, colour (255,150,89), Brightness 3, Rate 3, Lifetime 2, transparency eased from 0.328 to 1). It is not part of the effect; its full values are kept under `removed_emitters` in the JSON in case it is wanted back.
- SmokeTrail at Transparency 0.7 and colour (84,51,51) reads as a faint shadow against the sky and barely at all on a dark floor. A grey such as (172,170,178) reads clearly on dark backgrounds.
- The smoke grows only about 12% in its first third and then shrinks slightly. To make it grow as it climbs, raise the last keypoint of `Size` (time 1 is the particle's death, which is the top of its path).
- The place uses Bloom and Atmosphere in Lighting; they were not changed for this effect.

## Files in this folder

| File | What it is |
| --- | --- |
| `mode4_flamebody_properties.json` | this snapshot as data |
| `apply_mode4_v2.luau`, `apply_mode4_v3_smoke.luau`, `apply_mode4_v4_smoke.luau` | earlier tuning passes, older than this snapshot; they overwrite live values, so do not run them on the current effect |
| `comparison_v2.jpg`, `comparison_v3_smoke.jpg`, `comparison_v4_smoke.jpg` | screenshots of those passes |

## Related

- [[VFX_Demo4_FireSpecial]]
- [[Texture Library]]
- [[Texture-to-VFX Index]]
- [[VFX_Master_Project]]
- [[VFX Index]]
