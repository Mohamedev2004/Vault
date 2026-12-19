# LihFolk Stud Voxel Pack (by LihFolk Studios)
Sources: `~/Downloads/lihfolk-stud-voxel` and `~/Downloads/lihfolk-stud-voxel 2` (added 2026-12-15). Folder 2 is the same pack plus `INSTALL.md` and the `out_*` build outputs (about 130 MB). This vault copy is folder 2 without the `out_*` folders.

## What it is
A **Claude skill** (`lihfolk-stud-voxel`) that builds **stud/LEGO-style voxel models for Roblox in headless Blender**, plus scripts, 25 examples that rebuild exactly, concept sheets and preview sheets.

![[lihfolk_fox.png]]
![[lihfolk_rhino.png]]

It has two methods:

**1. Box rig** (critters, pets, small animated mobs)
- Examples: duck, arctic_fox, red_panda, penguin, owl, axolotl, bunny.
- A few big stepped boxes with bones, plus animation clips (Idle, Walk, an action, an emote) exported to Luau.
- Output in Roblox: studded Parts and Motor6Ds, built by `references/roblox/ModelBuild.luau` and played by `ModelAnimator.luau`.

**2. Brick pipeline** (bosses, big mobs, vehicles, buildings, props, terrain)
- Examples: war_rhino, frost_mammoth, swamp_croc, scorpion_king, venom_widow, tyrant_rex, ember_dragon, storm_griffin, bone_hydra, kraken, abyssal_angler, volcano_tortoise, arcane_train, war_mech, living_armor, lich_king, scarecrow_king, mimic_chest, plus shop, tower, gate, props and terrain.
- How it works: a numpy occupancy grid, then exposed faces, then the stud texture, then an EEVEE render.
- Every model is rigged with `brick_rig.py`. It exports a skinned `.glb`, with each mesh piece kept under 20k triangles.

## Fit with our project (Slash for Animals)
| | Verdict |
|---|---|
| Visual style (studded voxel, square Roblox stud texture) | ✅ Same look as our Biome Map ([[Biome Map Art Recipe]]) |
| Box rig critters | ✅ The right method for commons to epics in [[Animal Roster Proposal]] |
| Brick pipeline bosses | ✅ For legendaries and mythics (rhino, mammoth, croc, dragon, griffin, kraken, angler, tortoise, hydra, rex and scorpion are all on the roster) |
| Buildings, props, terrain | 🟡 Our zones are already built; useful for new pads and props |
| Run scripts (`run.ps1`, `run_brick.ps1`) | ⚠️ Windows PowerShell. On this Mac run `blender -b --factory-startup --python <file.py> -- render` directly. |

## Rules we keep (from SKILL.md)
- **Always copy the closest example and edit it.** Never start from nothing.
- **Studs are the default Roblox square stud as a texture**, never round or modelled studs.
  - Box rig: colour × (2 × texture), on one model-wide grid.
  - Brick pipeline: overlay, one stud per 2×2 bricks.
- **Cute critter look:**
  - The head is scaled 1.3–1.35 around the neck.
  - One hue in 4 tones with fixed jobs: light top, main colour on about 70 %, side, dark underside.
  - Small saturated accents.
  - Eyes are a dark block, an iris and 2 white shines.
  - Blush on the cheeks.
  - One oversized signature trait (duck tuft, fox tail).
  - Pale creatures need dark markings.
- **Bosses:** HUGE, menacing, real proportions. Not chibi, no hunched-golem look.
  - Anatomy is built from blended ellipsoids.
  - The hide is big plates split by deep folds.
  - Eyes are recessed and flush.
  - Glowing eyes are one flat colour (no hot centre, no glint, no pupil).
- **Glow budget:**
  - Glow only on eyes, cores, lures and craters.
  - Cracks, seams and lava are solid bright bricks.
  - Use `GLOW: strong` only if it doesn't tint the surface.
- **Palette** of 16 colours or fewer. Seams only on the surface. One black silhouette outline (a `Highlight` in Roblox).
- **Nothing floats:** drop any brick that isn't 26-connected to the body.
- **Animation:**
  - Waddle: root roll ±9, yaw ±5, legs ±26.
  - Trot: diagonal pairs ±28, with the tail lagging.
  - Actions: anticipation, a fast peak, then a decaying settle.
  - Walk cycles stay in place.
- **New boss workflow:**
  1. Make a concept turnaround sheet in ChatGPT with the prompt in SKILL.md.
  2. Build.
  3. Compare side by side with the concept and fix. Up to about 10 rounds; gains stop after that.
- **Many models at once:** one background agent per model, using `BRIEF.md`.
- **Rejected looks** (don't repeat):
  - round studs;
  - overlay on white models;
  - stacked-box or smooth-mesh bosses;
  - chibi enemies;
  - small bosses;
  - covered or protruding eyes;
  - per-part strokes;
  - heavy bloom;
  - blocky lone glowing cubes.
- **Roblox import:**
  - Use the 3D Importer on the `.glb` with "keep bones" and units in studs.
  - Add an `AnimationController` and an `Animator`.
  - The importer turns GLBs 180° about Y (same as our [[Meditation Areas]] lesson).

## Files here
- `lihfolk-stud-voxel/` is the skill: `SKILL.md`, `BRIEF.md`, `INSTALL.md`, `scripts/`, `examples/` (with `concepts/` and `previews/`), `references/roblox/` and `assets/roblox_square_studs.png`.

## Installed?
Not installed yet. To install, copy `lihfolk-stud-voxel/` to `~/.claude/skills/lihfolk-stud-voxel/`. It needs Blender 4.2+ and Python with numpy and Pillow. Skill note: [[lihfolk-stud-voxel]].

Back to [[Resource Packs MOC]]
