# Meadow Farm Animals: Build (v2 roster, natural colours)

> **Superseded by v2 voxel pets:** see [[Voxel Pets v2]].

Status: **10/10 built in Blender and shown in Studio** (2026-12-15). Zone 1 of [[Animal Roster Proposal]].

## Where things are
- Brand-new Studio place (local file, nothing to do with the Biome Map or Meditation place): `~/Documents/Animals/studio/Animals.rbxlx` (renamed from MeadowAnimals.rbxlx when zone 2 was added)
  - `ReplicatedStorage.Animals`: `ModelBuild`, `ModelAnimator` (from the LihFolk pack), `Data/<Name>Data`, `Clips/<Name>Clips`
  - `Workspace.MeadowShowcase`: 10 models in 2 rows, black outline `Highlight`, name tags, studded grass baseplate, spawn in front
  - `StarterPlayerScripts.AnimateShowcase`: client loop over every `*Showcase` folder, each animal cycles Idle (4s) → Walk in place (3s) → signature action
- Blender sources: `~/Documents/Animals/creatures/<animal>.py` (+ `meadow_common.py` eye helper)
- Build one: `./build.sh <animal>.py` → `out/<Name>/` (sheet.png, loop.gif, `.blend`, Data/Clips luau)
- Push to the place: close the place in Studio first, then `python3 studio/make_place.py`, then reopen and rebuild the showcase.
- Sheets: [[refs/meadow_farm/]] · showcase screenshot: `refs/meadow_farm/studio_showcase.jpg`

## The 10
| Animal | Template | Signature | Clips |
|---|---|---|---|
| Turkey | duck | cupped banded fan tail, red wattle | Idle, Walk (waddle), Gobble, Flap |
| Donkey | arctic_fox | long dark-tipped ears, pale muzzle, mane, cross stripe | Idle, Walk (trot), Kick, Bray |
| Bumblebee | new flyer | yellow/black bands, yellow face mask, glass wings | Idle (hover), Walk (fly), Loop |
| Ladybug | new crawler | red spotted dome, opening shell halves | Idle, Walk (tripod gait), Fly |
| Guinea Pig | bunny/fox loaf | tan/white patches, petal ears | Idle, Walk (scurry), Popcorn |
| Pheasant | duck | long barred tail, green head, red wattle, white ring | Idle, Walk (strut), Crow |
| Butterfly | new flyer | orange wings, black veins/edges, white dots | Idle (fan), Walk (flutter), Land |
| Quail | duck | speckled egg body, curled plume, black throat | Idle, Walk (scuttle), Dust |
| Grasshopper | new hopper | huge hind legs, wing cases | Idle, Walk (hop-steps), Jump |
| Robin | duck | orange breast, white eye-ring | Idle, Walk (two-foot hop), Sing |

## Lessons
- The pack renderer darkens mid-tones a lot: main tones must be as light as the pack's (brown ≈ `c48c52`, orange ≈ `f27a2a`); `7d6a4d`-style browns render near black.
- Black eyes on a black face disappear: give dark heads a light face mask or eye frame.
- Rotations pivot at the bone head: for a full spin (bee Loop) compensate `root_loc` around the body centre or the model goes through the floor.
- `post.py` globs every pose png in `render/`: wipe `render/` before re-rendering or old poses stay on the sheet (build.sh does this).
- Studio overwrites the `.rbxlx` when a place is closed: edit the file only while the place is closed.
- The Motor6D box rig is still valid: the AnimationConstraint joint upgrade only touches R15 avatars.
