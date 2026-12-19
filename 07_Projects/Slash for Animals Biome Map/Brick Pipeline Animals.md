---
tags: [slash-for-animals, animals, voxel, lihfolk]
date: 2026-12-15
status: in Studio (saved)
---
# Brick Pipeline Animals (zones 1-2)

The user asked to rebuild all 20 zone 1-2 animals with the installed skill [[lihfolk-stud-voxel]]'s **brick pipeline** after comparing it with our v3 box-rig animals (the skill's Frost Mammoth next to our v3 Hippo: much finer bricks, a stud on every brick, sculpted fur and anatomy).

## Rules
- Shared brief: `~/Documents/Animals/brick/BRIEF_animals.md`. Template: the skill's `war_rhino_brick.py`, plus the closest example (mammoth for fur, griffin for feathers, scorpion/widow for insects).
- Keep each species' real anatomy, markings and v3 relative size (see [[Gameplay Reference - Animal Sizes]]). Natural colours, palette <= 16, **no glow**, no boss styling.
- Height in bricks = clamp(5 x target studs, 28, 70); the final size is set in Studio by scaling.
- RIG bone names match the v3 `creatures2/<file>.py` BONES so the existing clips can drive the bones.
- Per animal: `~/Documents/Animals/brick/<Name>/` with `<file>_brick.py`, `out_<file>_brick/` (sheet.png, `<Name>_rig.glb`, `<Name>_rig.json`) and `side_by_side.png` (v3 left, brick right).
- Runner: `~/Documents/Animals/brick/run_brick.sh` (Mac port of `run_brick.ps1`).

## Groups
| Group | Animals |
|---|---|
| Big mammals | Moose, Owlbear, Donkey, Wolverine |
| Birds | Turkey, Pheasant, Quail, Robin, Woodpecker |
| Insects | Bumblebee, Ladybug, Butterfly, Grasshopper |
| Small mammals A | GuineaPig, Chipmunk, Opossum, Skunk |
| Small mammals B | Porcupine, PineMarten, Beaver |

## Getting them into Studio (open)
The `.glb` files must go through Studio's 3D Importer, which uploads mesh assets to the user's account. Ask the user before any upload. The animator then has to drive Bones from the v3 clips instead of Motor6Ds.

## Results (2026-12-15)
All 20 built (VOX_OK, RIG_OK, sheet, posed render clean, no glow, palette <= 16, bone names = v3). Resumed after the pause; the user was home again. Contact sheet `refs/brick_animals/all_20_brick.jpg`, one `<Name>_side_by_side.png` per animal (v3 left, brick right).

| Animal | Bricks | Tris | Builder score vs v3 | Open nits |
|---|---|---|---|---|
| Moose | 23,598 | 18,048 | 8 | blocky hooves, body a bit tube-like |
| Owlbear | 52,985 | 30,170 | 8 | cat-like ear tufts, column legs |
| Donkey | 6,185 | 6,778 | 8 | narrow from the front, plain hooves |
| Wolverine | 11,175 | 11,356 | 8 | chunky claws, flat dark face |
| Turkey | 4,979 | 6,490 | 7 | busy dark side, stubby toes |
| Pheasant | 2,048 | 4,264 | 7 | wattle frames face, flat tail |
| Quail | 2,904 | 4,454 | 6.5 | redone (no blue "sweater", no "top hat"); small boxy head |
| Robin | 2,306 | 3,832 | 7.5 | body too level |
| Woodpecker | 1,304 | 2,808 | 6.5 | still a bit penguin-like straight from the front |
| Butterfly | 2,850 | 5,004 | 7 | stair-step banding on the wing sheets from the side |
| Grasshopper | 5,820 | 7,452 | 7 | hind femur reads as a fin from some angles |
| Opossum | 10,186 | 12,538 | 7.5 | "panda" eye patches from the front |
| Skunk | 4,106 | 6,328 | 7 | eyes hard to see on the black head |
| GuineaPig, Chipmunk, Bumblebee, Ladybug, Porcupine, PineMarten, Beaver | | | reviewed OK | Chipmunk: pink-brown block under the nose |

Builders share code per group: each animal folder's `assemble.py` builds `<file>_brick.py` from a template animal (Moose, Turkey, GuineaPig...) plus that animal's parts; the output `.py` runs on its own. Edit the parts, re-run assemble.

**Scale:** small animals use the 28-brick minimum for detail only; the final size in game is set in Studio by scaling each model to its v3 height, so relative sizes stay as in [[Gameplay Reference - Animal Sizes]].

## In Studio (2026-12-15)
The user approved the uploads. Done in the **cloud place "Animals" (placeId 111291586162554, universe 10788306091)**, which is the user's published copy of the Animals project (Studio opened it instead of the local .rbxlx; it has both showcases and the Savanna scenery). Saved as version 4.
- **Upload:** Open Cloud Assets API (`POST /assets/v1/assets`, assetType Model, the `.glb` as fileContent). The folder `~/Documents/Animals/brick` had to be added by the user to Studio's Assistant Settings -> MCP Permissions upload directories first. All 20 passed moderation within a minute. IDs: `~/Documents/Animals/brick/asset_ids.txt`.
- **What Roblox makes of the .glb:** a Model with an anchored invisible `RootPart` (holds Bone `root`), one MeshPart per bone (studs texture baked in), and axis-aligned `Motor6D`s named `<bone>Motor6D` under each part (Part0 = parent bone part or RootPart), plus an `InitialPoses` folder and an AnimationController. Size comes in at 2.5 studs per brick.
- **Placement:** `InsertService:LoadAsset(id)`, PackageLink removed, RootPart anchored, other parts unanchored + CanCollide off, `Model:ScaleTo` to the old v3 height, pivot = old model's pivot, bottom on the ground, attributes (Species, Order) + Highlight + NameTag copied (tag adornee = RootPart). New models have attribute `Style = brick`.
- **Old v3 models:** kept in `ServerStorage > OldAnimals_v3 > MeadowShowcase / DarkForestShowcase` (unchanged).
- **Animator:** `ReplicatedStorage.Animals.ModelAnimator` now also drives brick rigs: with no `Joints` folder it maps clip bones to `<bone>Motor6D`, and folds the root's motion into the motors hanging off RootPart (`T' = C0^-1 * rootT * C0 * T`). Old Part-based models still work. Copy: `~/Documents/Animals/brick/ModelAnimator_brick.luau`.
- **Playtest:** all 20 animate, no script errors. Per-clip test on copies: nothing goes below ground; one-frame leg dip can show at the instant a clip switches. Screens: `refs/brick_animals/studio_meadow_brick.jpg`, `studio_forest_brick.jpg`.

## Next
1. Cleanup pass on the nits above (optional).
2. ~~Import into Studio~~ done (see above). Zone 3 (Savanna) next, same practice.

## Zone 3: Savanna (2026-12-15)
User: "yes now go ahead please" (same brick practice, uploads included). All 10 built, uploaded, placed, playtested, saved (cloud place version 5).

| Animal | Height (studs) | Bricks | Builder score | Open nits |
|---|---|---|---|---|
| Ostrich | 13 | 8,896 | 7.5 | neck straight from the front, lash reads as a block |
| CapeBuffalo | 8.5 | 21,049 | 8 | uniform dark coat, pillar legs |
| Wildebeest | 8 | 5,764 | 7.5 | thin mane from the side, slim horns |
| Hippo | 7 | 30,661 | 8 | slightly boxy sides |
| SecretaryBird | 7 | 1,426 | 7 | crest clumped, blocky beak hook |
| Hyena | 5 | 3,960 | 7 | blocky spots |
| Aardvark | 4.5 | 4,698 | 7 | legs a bit long and straight |
| Hornbill | 4 | 1,720 | 7.5 | faint crown streaks |
| Pangolin | 2.5 | 9,182 | 7.5 | scale rows read as stripes up close |
| Bushbaby | 1.8 | 2,536 | 8 | flat "sled" hind feet from the side |

- v3 files (bones + clips) are new for Wildebeest, Hyena, Aardvark, Bushbaby and Pangolin (`creatures2/`); Hippo, CapeBuffalo, Ostrich, SecretaryBird, Hornbill had v3 from the earlier stopped run.
- **Clip modules without pasting:** the 10 `<Name>Clips.luau` (~170k chars) plus tiny `<Name>Data` modules (`{ Fps = 30, Brick = true }`, all ModelAnimator needs for brick rigs) were packed into `brick/SavannaAnimLib.rbxmx`, uploaded as a Model asset (87724628574077) and loaded with `InsertService:LoadAsset` into `ReplicatedStorage.Animals.Clips/Data`. Reuse this for later zones.
- **Layout:** `SavannaShowcase`, centre z = -200, back row (Ostrich, CapeBuffalo, Wildebeest, Hippo, SecretaryBird) at z -209, front row (Hyena, Aardvark, Hornbill, Pangolin, Bushbaby) at z -191, tallest in the middle, yaw pi - 32 deg, gap = max(X,Z) x 0.8 + 3; SecretaryBird nudged 3 studs left (tail touched the Wildebeest). Order 21-30, NameTag + Highlight cloned from the Moose.
- Meshes stream in a moment after `LoadAsset`; a screenshot right away shows missing pieces. Wait, then look.
- Playtest: all 30 animals in the 3 zones animate, no errors. Screens: `refs/brick_animals/savanna_10_brick.jpg`, `studio_savanna_brick.jpg`.

### Savanna fix pass (same day)
User: "yeah do it fast" (the 4 nits). Rebuilt in 1-2 rounds each, uploaded as v2, swapped in place (same spot, height, yaw, tags); the v1 bricks are kept in `ServerStorage.OldAnimals_brick1`.
- Hyena v2 120347085503676: irregular oval spots, denser on legs and flanks.
- Aardvark v2 116472772336697: legs ~30% shorter and thicker, ears longer to keep the height.
- Pangolin v2 126622825630615: separate shingle scales with dark seams.
- SecretaryBird v2 108345441713100: crest is 7 separate black-tipped quills in a fan.
- Playtest 30/30 animating, console clean; saved. Screen: `refs/brick_animals/studio_savanna_fixes.jpg`.
- Left over: the base of the Secretary Bird's crest is still a little crowded, the Aardvark's legs are now body-coloured, and the Pangolin's scales are subtle from far away.
