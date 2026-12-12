---
aliases: [Tornado#2 breakdown, tornado vfx, Tornado reverse engineering]
tags: [roblox, roblox/vfx, vfx, beams, particles, tornado, wind, measured]
type: effect-study
last_updated: 2026-11-13
status: complete
---
# Tornado breakdown

Reverse-engineering of the `Workspace.Tornado` model at pivot (-619.5, 1.24, 0.5) in `UNSORTED_OS_RESOURCES.rbxl` (called `Tornado#2` in [[RVS Workspace effects 3]] and [[RVS Effect index]]; the other `Tornado`, at -591.25, is a sibling variant). Every number is **Measured 2026-11-13** in Studio Edit, read-only: the original was not changed and the place was not saved.

![[tornado2_side.jpg]]
![[tornado2_top.jpg]]

## In one paragraph
There is **no script and no rotating part**. The whole funnel is built from two things that animate on their own:
1. **48 Beams** forming 4 closed horizontal rings (4 curved quarter-arcs each, 3 texture layers per arc). Their textures scroll (`TextureSpeed` 4–5), so the wall of the funnel looks like it is spinning. The rings get wider as they go up, and every arc's attachments are tilted 30°, so the wide beams lean outward like a cone.
2. **25 ParticleEmitters**: big flat grey discs that spin in place (`RotSpeed` -250, horizontal orientation) stacked up the axis, a dust skirt flung out along the ground, a smoke puff in the middle, and wind streaks that shoot out and float upward.

## Hierarchy
```
Tornado (Model, 92 descendants, bbox 31 × 21.74 × 31)
├─ Linglang     Part 0.1 × 21 × 0.1 at (0, 10, 0)    16 emitters (the vertical axis)
└─ TornadoPart  Part 31 × 2.48 × 31 at (0, 0, 0)       4 emitters
   ├─ Floor1..16      Attachments, 3 Beams each (48)
   └─ Attachmentsmuke Attachment at (0, 0, 0)         5 emitters
```
Both parts: Transparency 1, Anchored, CanCollide false. Positions are relative to the pivot.

## Beam rings (the funnel wall)
Each ring = 4 attachments 90° apart around centre (0.86, y, -0.14). Each attachment is rotated about (30, yaw, 180) with yaw -90 / 180 / 90 / 0, so it faces along the ring and is tipped 30°. Each one holds `Beam2`, `Beam3`, `Beam5` with `Attachment0` = itself and `Attachment1` = the next point (1→2→3→4→1), so the 4 arcs close the loop.

| Ring | Attachments | Height | Radius | Width Beam2 / Beam3 / Beam5 | CurveSize0 / 1 |
|---|---|---|---|---|---|
| A (bottom) | Floor9–12 | 1.8 | 8.4 | 4 / 4 / 4 | 4 / 3 |
| B | Floor5–8 | 7.5 | 11.65 | 11 / 11 / 11 | 7.53 / 5.65 |
| C (main wall) | Floor1–4 | 9.3 | 11.65 | 29 / 40 / 25 | 7.53 / 5.65 |
| D (top rim) | Floor13–16 | 15.3 | 16.15 | 11 / 11 / 11 | 15 / 2 |

Ring C is the body: its 25–40 stud wide ribbons, tilted 30°, cover most of the height between the rings. CurveSize0/1 bend each straight chord into a quarter circle (a true circle arc needs about 0.55 × chord; 7.53 on a 16.5 chord is close, D's 15 / 2 makes the top rim lopsided and wobbly).

| Layer | Texture | TextureSpeed | Transparency |
|---|---|---|---|
| Beam2 | `130414031179645` | 4 | 0.7 |
| Beam3 | `92862385030924` | 5 | 0.9 |
| Beam5 | `138319609723740` | 5 | 0.8 |

All 48 beams: TextureMode Stretch, TextureLength 1, Segments 100, Color white, LightEmission 0, LightInfluence 0, Brightness 1, ZOffset 0, FaceCamera false. Three layers with different speeds and high transparency give a soft, parallax-like streaky wall instead of one obvious repeating texture.

## Emitters
Common to all: LightInfluence 0 unless noted, Rotation -360..360, Acceleration 0 unless noted.

### On `Linglang` (the axis rod)
| Name (×count) | Texture(s) | Rate | Life | Motion | Size | Transparency | Look |
|---|---|---|---|---|---|---|---|
| Windsfr ×3 | `139882555533361`, `15602640682`, `108126894652583` | 4 | 0.3–1.6 | speed 0.1, spread 15 | 0 → 22.35 (0.18) → 29.56 | 0.83 → 0.76 → 1 | #6f6f6f, LE 1, Br 1, VelocityPerpendicular, RotSpeed -250, Disc, Top, Locked |
| Windsfr ×4 | `16877832428`, `17006200673` ×2, `124524993547748` | 4 | 0.5–1.6 | speed 0–10, drag 7 | same | 0.83 → 1 or 0.94/0.89 → 1 | same, Br 2, Grid4x4 OneShot |
| Main swirl body ×3 | `18584658493` | 2 | 0.3–1.8 | speed 0, spread 10 | 30 constant | 1 → 0.66 (0.19) → 1 (0.67) | #4c4c4c, LE 1, Br 5, ZOffset -0.01/-0.1/-0.02, Box Volume, RotSpeed -250 |
| Main swirl effect ×2 | `8746501634` | 2 | 0.3–1.8 | speed 0, spread 15 | 0 → 35 | same as body | #4c4c4c, Br 5, ZOffset -1, Box Volume, RotSpeed -250 |
| smoke1–4 | `98792625311685`, `13401485455`, `93245648535243`, `11355872735` | 25 | 0.3–1.8 | speed 55, spread (300, 0), drag 8 | grow to 8.33 / 15 / 4.76 / 7.5±3.2 | mostly 0.87–0.98 | #b5b5b5, FacingCamera, Disc, Top, ShapePartial 5, LI 1 (smoke4 LI 0, Br 0.1, ZOffset 1.1, Grid8x8 Loop 5–10 fps) |

### On `TornadoPart/Attachmentsmuke` (ground centre)
| Name (×count) | Texture(s) | Rate | Life | Motion | Size | Transparency | Look |
|---|---|---|---|---|---|---|---|
| Windparawindow ×2 | `133776739912245`, `71104856688611` | 25 | 0.1–1.8 | speed 1–355, spread (0, 300), **accel (0, 550, 0), drag 55** | 8 | 0.9 → 0.86 → 1 | white, LE 1, Br 0.5, FacingCamera, Grid4x4 OneShot, not locked |
| Windsfr | `139882555533361` | 25 | 0.3–1.6 | speed 0.1, spread 16 | 0 → 33.38 (0.2) → 53.93 | 1 → 0.94 → 1 | white, VelocityPerpendicular, RotSpeed -350..350 |
| Windsfr ×2 | `17006200673` | 15 / 25 | 0.5–1.6 | speed 0–10, spread 9, drag 7 | same | 0.94 → 1 | #6c6c6c, Br 2, Grid4x4, RotSpeed -60..60 |

### On `TornadoPart` (ground skirt)
smoke1–4 again with the same textures and curves as on Linglang, but Rate **55**, ShapePartial 2, EmissionDirection **Left**, SpreadAngle **(0, 300)**.

Rate total ≈ 473 particles/s (Linglang 138, Attachmentsmuke 115, TornadoPart 220).

## How each piece makes the look
- **Spinning wall:** the scrolling ring beams. Nothing rotates; the texture slides along a closed loop, which reads as rotation. Higher rings are wider, so the silhouette is a cone.
- **Spinning discs inside the funnel:** `Windsfr` and `Main swirl body/effect` use `VelocityPerpendicular`. With the velocity pointing up (EmissionDirection Top, speed ~0), the sprite lies flat, facing up, so you see horizontal swirl discs from the side and full circles from above (top capture). `RotSpeed -250` (one fixed sign) spins them all the same way. Body discs are emitted through the rod's whole 21-stud height (Box Volume), so they stack into a column. ZOffset -1 keeps the bigger `Main swirl effect` behind the body discs.
- **Fade-in/out:** the body's transparency curve (invisible → 0.66 at 19 % → invisible at 67 %) means discs appear and vanish softly instead of popping, and short random lifetimes keep the stack flickering.
- **Ground dust skirt:** TornadoPart smoke goes out at 55 studs/s with drag 8. Drag decays velocity exponentially, so each puff stops after about speed / drag ≈ 7 studs and hangs there while growing. Spread 300 on the Y axis fans the puffs through almost the whole circle.
- **Wind streaks rising:** `Windparawindow` bursts up to 355 studs/s, drag 55 stops that after ≈ 6.5 studs, then the 550 upward acceleration over drag 55 leaves a steady ≈ 10 studs/s climb. Not locked, so they stay in world space.
- **Grey, not glowing:** dark colours (#4c4c4c, #6f6f6f, #b5b5b5) with LE 1 on a mostly dark scene make a pale smoky grey; beams use LE 0 so they don't bloom.

## Rebuild or adapt it
1. Two invisible anchored parts: a thin vertical rod (axis) and a flat 31-wide base.
2. On the base, 4 rings of 4 attachments 90° apart, tilted 30°, facing along the ring; heights/radii from the ring table. Scale everything with the radii to resize.
3. Per attachment, 3 beams to the next one with the three textures, Stretch, length 1, speeds 4/5/5, transparency 0.7/0.9/0.8, CurveSize ≈ 0.45 × chord, widths from the table.
4. Rod emitters: VelocityPerpendicular discs (speed ~0.1, RotSpeed -250, size ~30) for the inner swirl, plus a smoke puff.
5. Base: the 4-texture smoke skirt (speed 55, drag 8, wide spread) and the rising wind streaks on a centre attachment.
6. Recolour: change the particle Colors and the beams' Color together (beams are white, so the texture alone sets their tone). For spin direction, flip the sign of every `TextureSpeed` and `RotSpeed` together.
7. To move it, move the Model: `LockedToPart` keeps the rod/base emitters with it; the wind streaks trail behind because they are not locked.

A mesh-based burst version built from what this note found: [[Tornado burst recreation]].

Notes used: [[reference vfx and settings]] (section 13), [[RVS Workspace effects 3]], [[RVS Effect index]].
