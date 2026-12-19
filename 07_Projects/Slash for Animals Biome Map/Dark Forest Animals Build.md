# Dark Forest Animals: Build (zone 2)

> **Superseded by v2 voxel pets:** see [[Voxel Pets v2]].

Status: **10/10 built in Blender and shown in Studio** (2026-12-15). Zone 2 of [[Animal Roster Proposal]]. Same pipeline as [[Meadow Farm Animals Build]].

## Where
- Same place as zone 1: `~/Documents/Animals/studio/Animals.rbxlx`
  - `Workspace.DarkForestShowcase` (10 models) + `DarkForestScenery` (dark studded floor pad, voxel pines, mushrooms), centred at z = -95, about 80 studs behind the Meadow rows
  - Signs: `Sign_Meadow Farm`, `Sign_Dark Forest`
  - Modules: `ReplicatedStorage.Animals` (all 20 Data/Clips); `AnimateShowcase` animates every `*Showcase` folder
- Blender sources: `~/Documents/Animals/creatures/` (quadruped helpers `loaf`, `paw_legs`, `leg_bones`, `q_idle`, `q_walk`, `env` in `meadow_common.py`)
- Sheets: `refs/dark_forest/` · screenshots: `refs/dark_forest/studio_showcase.jpg`, `refs/animals_place_overview.jpg`

## The 10
| Animal | Signature | Action clip |
|---|---|---|
| Opossum | white face, black ears, bare pink curled tail | PlayDead (rolls onto its side) |
| Skunk | white blaze + back stripes, huge plume tail | Handstand |
| Porcupine | 3 quill bands on own bones, cream tips | Puff (quills fan out) |
| Chipmunk | back stripes, white cheek pouches | Nibble (sits up, chews) |
| Woodpecker | black/white, red back cap, spotted wings | Peck (drum roll) |
| Pine Marten | cream-orange bib, round ears, bushy tail | Stand (rears up, scans); walk = bound |
| Beaver | scaly paddle tail, orange buck teeth, webbed feet | TailSlap |
| Wolverine | tan side band, grey brow band, claws | Growl (jaw open) |
| Moose | palmate antlers, hump, bell, pale legs | Bellow + antler shake |
| Owlbear (fantasy) | owl face disc, amber eyes, beak, ear tufts | Roar (rears up, beak open) |

## Lessons
- Clip rotations are world-space per bone, around the bone head. When the body pitches (rear-up, handstand), work out where the planted feet go and offset `root_loc` (y and z) to keep them on the ground. Tails must curl up or they sink.
- Dark-fur animals need pale eye-rings or a lighter face plate (skunk, wolverine) or the eyes vanish.
- Roblox renders only ~31 Highlights at once: 20 now. From zone 3 on, enable outlines by distance or per zone.
- Re-injecting modules: `make_place.py` deletes earlier Studio-saved copies (`Animals`, `MeadowAnimals`, `AnimateShowcase`) before inserting, so nothing duplicates.
