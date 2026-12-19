# Gameplay Reference: Animal Sizes and Unique Patterns

Two gameplay screen recordings the user shared on 2026-12-15 (other Roblox animal games). Frames are in `refs/gameplay_refs/`: `r1_p*.jpg`, `r2_p*.jpg` sheets every 2.5 s, plus `rec*_Ns.jpg` stills. The user's verdict: "their animals are not that good", but **sizes differ per animal and each one follows its unique pattern**. That replaces the same-size chibi rule in [[Animal Clips Style Study]] / [[Voxel Pets v2]].

## Recording 1: plot / pet-collection game
- Bow "draw" minigame, then a luck roll through zone corridors (Haunted Harbor, Crystal Peaks, Blossom Woods, Aurora Taiga), then a rarity reveal (Legendary/Mythic silhouette, "1 in 30", "INSANE CATCH! 1 in 152").
- Mutation and size words on names: **DIAMOND / GOLD / RAINBOW** (colour mutation) and **BIG / HUGE / COLOSSAL** (size mutation), e.g. "Big Diamond Moose". This matches our plan: colours and sizes are mutations.
- Plot: "Your best 20 animals are on your plot", fenced pens, Pick up / Sell, Place Best.
- **Sizes on the plot:** the moose stands about 2× player height with wide antlers. The giant panda, takin and badger are about player height or less. Dragons and titans are huge.

## Recording 2: "Shoot an animal" hunting game
- Corridor biomes (Farm, Forest, savanna) with voxel animals roaming. Rarity tags above them (UNCOMMON / RARE / EPIC). Catch result "[1 in 68] BIG", "[1 in 170] LARGE".
- **Sizes follow the real animal:** rhino and elephant are bigger than the player; zebra, deer and cow about player height; meerkats, chicks and hamsters are knee-high.
- **Unique patterns:** each species keeps real anatomy (deer long thin legs, zebra stripes, cow black patches plus pink muzzle, armoured rhino, lion mane). Nothing shares one template.
- The voxel look includes Roblox stud tiles on the animals' surfaces.

## Rules for our animals (v3)
1. Real proportions per species: true head/neck/leg/tail ratios and posture, plus the species' own markings.
2. Relative size in studs against a 5.5-stud player (game-scaled, bugs enlarged so they read):

| Meadow | Height (studs) | Forest | Height (studs) |
|---|---|---|---|
| Donkey | ~9 to the ears | Moose | ~14 with antlers |
| Turkey | ~6 | Owlbear | ~12 |
| Pheasant | ~4.5 (long tail) | Wolverine | ~4.5 |
| Butterfly | ~4 (wide wings) | Beaver | ~4 |
| Bumblebee | ~3.5 | Woodpecker | ~4 |
| Grasshopper | ~3 (long) | Skunk / Opossum / Porcupine | ~3.5 |
| Robin / Quail | ~2.5–3 | Pine Marten | ~3 (long) |
| Ladybug / Guinea Pig | ~2.5 | Chipmunk | ~2 |

3. Keep our quality edge: tone noise, clean panels, readable shiny eyes (sized to the species), smooth animation.
4. Mutations later can multiply the size (Big / Huge / Colossal) and swap the colours.

## Applied: v3 build (2026-12-15)
All 20 zone 1–2 animals were rebuilt with real anatomy and these sizes. Same files (`creatures2/`, `out2/`), so the injector picks them up. Sizes measured in Studio:

| Animal | Size W×H×L (studs) | Animal | Size W×H×L (studs) |
|---|---|---|---|
| Moose | 10.7×14.0×15.0 | Owlbear | 6.0×12.9×15.5 |
| Donkey | 2.3×9.7×8.6 | Turkey | 4.9×6.5×5.1 |
| Pheasant | 2.0×5.2×9.0 | Wolverine | 3.0×4.6×8.6 |
| Butterfly | 5.5×4.6×5.0 | Woodpecker | 2.0×4.4×3.9 |
| Porcupine | 4.7×4.4×5.2 | Beaver | 3.2×4.1×9.4 |
| Skunk | 1.6×4.0×4.9 | Bumblebee | 5.5×3.9×7.8 |
| Opossum | 2.6×3.8×10.5 | Grasshopper | 3.0×3.7×7.3 |
| Robin | 1.9×3.5×3.7 | PineMarten | 1.5×3.1×8.8 |
| Ladybug | 4.2×3.0×6.3 | Quail | 1.5×2.9×2.5 |
| GuineaPig | 2.0×2.6×4.6 | Chipmunk | 1.0×2.5×2.3 |

- Showcase re-laid per zone: the 5 tallest in the back row and the 5 smallest in the front, gaps by footprint, everyone turned 32° to a 3/4 view, name tags on top.
- Refs: `refs/voxel_pets_v3/` (sheets, `all_20_v3.jpg`, Studio screenshots).
- Known nits:
  - The chipmunk is the lowest-resolution animal.
  - The owlbear's Roar tips its face toward the sky.
  - The quail and pheasant feet are blocky.
  - The porcupine's quills are chunky up close.

- 2026-12-15: zones 1-2 are being rebuilt with the skill's brick pipeline: [[Brick Pipeline Animals]].
