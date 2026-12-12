---
tags: [vfx, cutscene, sword, effect-study]
date: 2026-12-10
---

# Silent Edge sword cutscene (study and recreation)

Studied from a 9.9 s Roblox sword cutscene clip on YouTube ("Roblox Sword Cutscene animation + Vfx", 3PCGkITKuoM), watched at 8 fps. Rebuilt as an original effect, **Silent Edge**: `ReplicatedStorage.Cutscenes.SilentEdge` in `Desktop/vfx.rbxl`. Press **B** (D-pad left on a controller) in Play.

## The idea that makes it work
**Delayed cuts.** The swordsman passes through the enemy in a burst of crescents. He then rests the blade behind his head and sheathes it. Only when the guard clicks home do the cuts land. A white-out frame splits "calm" from "everything happens".

The palette is black, white and grey only, on the checkerboard. The drama comes from contrast and editing, not colour.

## Shot list (what the clip does)
| Time | Shot | Purpose |
|---|---|---|
| 0–1.0 | High wide | Sets the arena |
| 1.0–1.8 | Medium side, letterbox in | Introduces the swordsman |
| 1.8–2.3 | Low over-the-shoulder, enemy small and far | Tension |
| 2.05 | 4-point star glint on the blade | The "click" before the move |
| 2.3 | 2-frame flash, dash streaks | The dash: the character teleports through the enemy |
| 2.45–3.4 | Wide on the enemy in a sphere of white crescents | The visible attack |
| 3.4–5.0 | Behind the head, blade across the shoulders, glint runs along the blade twice | The calm |
| 4.85–5.0 | Sheathe, a flash at the scabbard mouth | Trigger |
| 5.0–5.12 | **Impact frame**: white-out, black silhouettes | The cut in time |
| 5.12–8.6 | Wide: dozens of long thin needle cuts criss-crossing the enemy, white bursts, the enemy jerks on each cut | The payoff |
| 9.05–9.6 | Low on the enemy, who is stunned | The beat |
| 9.45 | Falls backward, swirl dust ring and smoke | The end |
| 10.2 | Letterbox out | |

## Layers and real settings
- **Crescent storm:**
  - crescent flipbook `17085222506`, 4x4 OneShot, VelocityPerpendicular, speed 0.001, on the *surface* of a 7-stud sphere;
  - rate 110, life 0.2–0.3, size 5→8, LightEmission 0, Brightness 10;
  - plus a soft crescent `10176632695` inside the sphere (rate 30), plus spark dots `16878181512`.
- **Needle cuts:**
  - `Beam` pool (26) between two attachments, 35–70 studs long, through the enemy at random angles;
  - FaceCamera, white, LightEmission 1, Brightness 4;
  - transparency 1→0→0→1 tapers both ends;
  - width 0.3–0.8 grows over 20 % of life, then shrinks; life 0.14–0.3 s; a new cut every 0.025–0.055 s;
  - every third cut adds a flash `10598374841`, streak sparks `15431912045` (VelocityParallel) and chips.
  - **Gotcha:** `Beam.Segments = 1` only samples transparency at the two ends, so a 1→0→1 taper renders *invisible*. Use 10 or more segments.
- **Enemy reaction:** each cut adds a random joint offset (waist, neck, shoulders) and a 0.35-stud shove that decays over 0.1 s. During the storm, use noise flinches.
- **Glint:** flash `10598374841`, a 4-point star, size 0→4.5→0 over 0.35 s. It travels from guard to tip in 0.3 s.
- **Impact frame:**
  - ColorCorrection: Brightness 1, Saturation −1;
  - plus a `Highlight` on each actor (black fill, FillTransparency 0, AlwaysOnTop);
  - the result is pure white with black silhouettes, held 0.12 s.
- **Collapse:** vortex ring `266366832` (VelocityPerpendicular, flat on the ground, RotSpeed −150 to −200, size 3→14) plus 16 smoke puffs `13180760354`.

## Technique notes
- **Actors** are anchored clones of an R15 rig, posed every frame by forward kinematics: `part1 = part0 * joint.a0 * rotation * joint.a1^-1`, in joint order from the root. It works in Edit too, so you can freeze any frame and screenshot it. No animation upload is needed.
- **Props follow the hand.** Held: `RightHand * grip`. Across the shoulders: the hand's position with the torso's rotation, turned 90°, so the blade really sits in both hands.
- **The camera** is a list of cuts relative to the origin (start and end position, look target, FOV), sampled from the effect's own clock. Shake is rotation only, and only during the cuts and the fall.
- **One scaled clock** (`h:at`, `h:during`, `holdAt`) gives frozen screenshots and slow motion for free.

## Not copied
The creator's name tag, the avatars and the exact animation. The poses are hand-keyed approximations. For a 1:1 pose match, use the `janim` skill on the clip.

## Ideas not built yet
- Black ink-smear streaks over the white-out (the clip has them).
- A sheathe *click* sound and a cut sound per needle.

## v2 (2026-12-10): player avatar, real katana, better slashes, more drama
- **The player's avatar is the actor:**
  - `SE.Play(origin, { actor = character })` clones the live character, with `Archivable` set true for the clone, and strips its scripts.
  - Accessories follow their body part every frame: `handle = other.WorldCFrame * mine.CFrame:Inverse()` from the RigidConstraint (or the weld C0/C1).
  - Edit-mode screenshots use `Cutscenes.PreviewAvatar`, from `Players:CreateHumanoidModelFromUserId(StudioService:GetUserId())`.
  - The camera heights for shots framed on the swordsman scale with his hip height.
- **The katana is built from parts:**
  - the blade is 8 segments, each turned 1.3° toward the spine, so it curves; each has a steel spine with a bright edge strip and a slight taper, and a wedge forms the tip;
  - the handle is white skin under black wrap bands at ±32°, which makes diamonds on the sides;
  - the guard is a cylinder with a gold rim cylinder behind it;
  - gold collar, end cap and blade collar; a black scabbard with a red cord and a gold end cap.
- **Slashes:**
  - each cut *draws* from one end to the other over its first 25 %;
  - two beams per cut: a white core (×0.45 width) and a pale-blue glow (×1.5 width, transparency 0.72). A ×2.4 glow looked like lightsabers.
  - 20 % are black "ink" cuts;
  - a crescent flipbook pops at every sixth cut;
  - the blade Trail during the dash leaves a 34-stud line through the enemy.
- **Finisher:**
  - a 140-stud X of two slashes, 0.12 s apart;
  - black/white/black/white impact frames and a 0.2 s hitstop;
  - a ground ray burst, a shockwave, a crater-crack card (`13452217224`, flat, dark tint, 4 s) and a dust burst;
  - the enemy jolts backward.
- **Drama:**
  - 0.3× slow motion for 0.45 s as the storm hits;
  - the calm is desaturated (Saturation −0.75, Contrast +0.25) with thicker bars (0.15); the white-out snaps the colour back;
  - camera shakes (rotation, quadratic decay) and FOV punches at the dash, impact and finisher;
  - a PointLight flashes on each cut (keep it at 2.5 or lower, or the floor bleaches);
  - dust puffs at the dash start and end.

## v3 (2026-12-10): anime impact frames, a real sheathe
- **GUI impact frames (the anime kind):**
  - a full-screen ScreenGui (DisplayOrder just under the letterbox) holds a solid background Frame, a ViewportFrame and a line layer;
  - each time a frame shows, every visible part of the actors, katana and scabbard is cloned into the ViewportFrame with its children stripped (faces, textures, wraps), recoloured flat, and given `Ambient = LightColor =` that colour; the viewport camera copies the real camera;
  - **inv** is a black frame with white silhouettes; **pos** is white with black;
  - the slash lines are the live beams' endpoints projected with `WorldToViewportPoint` (clipped to the near plane), with pixel width = world width × viewport height / (2 · dist · tan(FOV/2));
  - 72 radial speed lines converge on the enemy.
  - Sequences are counted in real frames (Heartbeat), so they hold through slow motion:
    - impact: pos 4, inv 3, pos 2, inv 2;
    - finisher: inv 3, pos 3, inv 2, pos 2, inv 2;
    - single 2-frame inv hits during the cuts, plus dash, storm and fall frames.
  - The cost is about 70 part clones per frame shown; the worst frame was 21 ms.
- **Sheathe:**
  - the blade arcs from the shoulders down to the scabbard mouth, then slides in on `mouth * CFrame.new(0,0,-1.9·(1-u³)) * IN_SAYA`, where `IN_SAYA = SCABBARD⁻¹ * SHEATHED`; the slide starts slowly and snaps home;
  - two-bone arm IK (set the part CFrames from the shoulder, elbow and wrist attachments, with a pole vector) keeps the right hand on the handle and the left hand at the mouth;
  - **lesson:** a Roblox katana (about 4.7 studs) is much longer than an arm (about 2.3), so the hand can't follow a full slide. The left hand draws the scabbard *back* while the blade goes in (the real technique), and the slide starts with the tip already inside; pulling the scabbard forward made it worse;
  - the blade curve is down to 0.75° per segment and the scabbard is thicker, so the curved tip doesn't poke through the straight scabbard;
  - a hip close-up shot tracks the scabbard mouth; the click gives a flash, sparks, a light and a short shake.
