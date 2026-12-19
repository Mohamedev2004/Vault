# Slash Animations Place

A new Studio place named "Animations", separate from the Biome Map. Saved to Roblox as placeId 99832982974688. Animation source files: `~/Documents/Animations`.

There are 5 areas in a row along x = −64…64. Walk into a pad's coloured entry circle to start that pad's cutscene.

**v2 (ref 8 style, no opponent):** every cutscene runs: eyes ignite → iai draw from the saya across the face → the technique, with slashes flying 50–70 studs and hanging in the air → slow sheathe → click (impact frames, every hanging cut detonates) → end pose. Each runs 10.5–11.5 s.

| Area | Katana | Clip length | Technique (middle) |
|---|---|---|---|
| Crimson Serpent | CrimsonSun | 9.25 s | leap → two airborne diagonals that fly off → slam whose wave travels along the ground |
| Azure Crescent | IceDragonFang | 9.42 s | 360° spin ring → rising crescent → dash-through, with a huge crescent launched forward |
| Flame Dash | FlameEmperor | 8.95 s | iai charge → 14-stud fire dash → fire crescent launched forward |
| Void Iaido | KokushiboKatana | 9.35 s | leap spin with a purple swirl → landing cut → overhead cut that flies off |
| Inferno Wheel | BlazingHeart | 8.92 s | two spin cuts thrown off to the sides → slam with a fire wheel rolling forward |

## How it's wired
- Avatars are forced to R6 with `StarterPlayer.StarterCharacter`. The server applies each player's HumanoidDescription.
- `ServerScriptService.SlashAreas` gives every player a saya on the left hip, with the katana in it ("SheathedKatana" welded to the Torso). It polls the triggers, swaps in the area's katana and saya colour, and fires `ReplicatedStorage.SlashCutscene`.
- Clips: `ReplicatedStorage.KatanaClips2` (pack format 3, built by `ServerStorage.ClipBuilder3`; all 5 checksums verified). `KatanaClips` (v1) is kept only for its `KatanaRest` attribute.
- `StarterPlayerScripts.SlashCutsceneClient` runs the cutscene:
  - camera shots and letterbox
  - hit-stop, flashes, shake and FOV punch
  - VFX: crescents, rings, spheres, pillars and afterimages
  - eye glow, the neon bar backdrop in close-ups, the title card
  - flying slashes that leave scars, and the click detonation with impact frames
  - it draws a local katana on a Right Arm Motor6D and hides the sheathed one while the cutscene plays
- A local copy of the client is at `~/Documents/Animations/studio/src`.

Related: [[Slash Cutscene References]], [[Katana Animation Pipeline (Xyzin R6 + wrist joint)]]
