# Zone Builder Pack (by Richa)
Source: `Downloads\THE ULTIMATE ZONE BUILDER PACK BY Richa.zip` (added 2026-12-08)

## What it is
A **Claude skill** (`roblox-biome-zones`) plus scripts. It builds **studded, voxel (Minecraft-like) biome zones** for one specific Roblox "throw game": a straight 120-stud-wide canyon along +Z, with stepped walls, terraced plateaus, prop groves and landmarks.

![[cherry_props.jpg]]

## Fit with our project
| | Verdict |
|---|---|
| Visual style (studded voxel) | ❌ Doesn't match the anime look in [[Anime World Building Guide]] |
| Course layout scripts (canyon, zones, throw balance) | ❌ Hard-wired to the throw game's coordinates |
| Scatter & world rules | ✅ Useful: see below |
| Blender voxel prop kit (`scripts/blender/voxel_kit.py`) | 🟡 Good example of headless Blender prop generation |
| Texture generator (`scripts/textures/biome_textures.py`) | 🟡 Non-repeating, blended textures from a palette; could be adapted to an anime palette |
| `LayeredFloor.lua` (non-repeating floors) | 🟡 Technique worth reusing for big floors |

## Lessons we keep
- Scatter with **minimum spacing**, a **long tail of sizes** (many small, few big), ground-only raycast.
- **Cluster with noise**: dense groves plus open clearings, never an even sprinkle.
- One `Random.new(seed)` per purpose, so re-running one step doesn't reshuffle the others.
- Keep the **gameplay area flat and clear**.
- Cut unique meshes/materials before cutting instance counts; reuse props; no shadows on tiny props; foliage non-colliding.
- Give each zone **one readable landmark silhouette**.
- Cliffs/dirt/rock as **blended mottled color**, never stripes or checker; floors must not visibly repeat.
- Light big meshes from outside, or use Neon (lights inside a mesh are blocked).

## Files here
- `roblox-biome-zones/`: the unpacked skill (SKILL.md, references, scripts, previews)
- `Original files/`: the untouched originals (FEED TO CLAUDE, PROMPTS, the .skill)

## Installed (2026-12-08)
Installed at `~/.claude/skills/roblox-biome-zones`. Goal: a course map with **20 biomes**. Needs Roblox Studio connected through the Studio MCP.
