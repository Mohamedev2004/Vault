# Moon Rabbit (secret, Zone 18 Celestial Heaven)
Built 2026-12-15 from the user's reference sheet (`refs/moon_rabbit/moon_rabbit_sheet.png`). Separate from the farm roster: glow, gold and pastels allowed.

- **Pipeline:** LihFolk brick (`~/Documents/Animals/brick/MoonRabbit/moon_rabbit_brick.py`), 72 bricks tall, 14,810 bricks, 21 mesh pieces (largest 2,780 tris), 22 colours. 5 build rounds, builder's score 7/10 vs the sheet.
- **Bones:** root, moon, ring, body, head, ear.L/R, arm.L, arm.R (mallet), ribbon1/2, halo. Glow pieces are `<bone>_glowN` and set to Neon in Studio.
- **Clips** (`MoonRabbitClips.luau`, from `make_clips.py`): Idle 8 s (float bob 0.35 studs, ears and ribbons sway, the moon-phase ring turns once in its own plane), Walk (floats leaning forward), Pound (mochi-pound with the mallet).
- **Assets:** model 139747894360493, clip pack 125850290482550.
- **In Studio** (Animals place, version 8): `workspace.MoonRabbitShowcase.MoonRabbit`, 24 studs tall at (150, 1.6, 0), facing the spawn path; scenery `MoonRabbitScenery` = night-blue disc with pale rim, 8 white pillars with gold caps and glowing star crystals, path from spawn, "Moon Rabbit" sign. `AnimateShowcase` now reads an `IdleSeconds` attribute (Moon Rabbit = 8) so the ring finishes a full turn.
- **Gotchas:** the imported model faced away at first (turned 180 degrees); its halo dipped under the floor during the bob, so the model sits 0.5 studs higher.
- **Gaps vs sheet:** eyes rounder than the sheet's calm ones; ribbons more symmetric; no third trailing ribbon; fewer sleeve layers; coarser moon grooves.

## v2: rabbit sitting on the crescent (same day)
User sent a new sheet (`refs/moon_rabbit/moon_rabbit_v2_sheet.png`) and asked for a pixel-for-pixel match: the rabbit smaller than the half moon and sitting on it, plus small galaxies and sparkles floating around.
- Built over the same files (v1 backed up in `MoonRabbit/v1/`). 86 bricks tall, 23,279 bricks, 25 pieces (largest 9,718 tris). 6 rounds. Builder's scores vs sheet: front 7.5, back 7, side 6.5, 3/4 6.5, head 6.5.
- Bones: root, moon, body (child of moon), head, ear.L/R, arm.R (staff), arm.L, crystal, charms, fx, galaxies (5 two-arm spirals), halo. Clips: Idle 8 s, Walk, Cast (staff raised, crystal spins).
- Assets: model 127988261895485, clips 87164724190833. In Studio (version 9) it replaces v1 on the same plinth, 26 studs tall; v1 model in `ServerStorage.OldAnimals_brick1.MoonRabbit_v1`, v1 clips as `ServerStorage.MoonRabbitClips_v1`.
- Gaps: head is boxier with no cheek fluff; the cape drapes less widely; the staff head is less ornate; the moon looks stripy (every step has a light top) and more golden in Studio light than the sheet's cream; halo bobs with the model; galaxies orbit as one group; the Cast burst is a whirl (no scaling for brick rigs).
- Screens: `compare_v2.png`, `studio_moon_rabbit_v2.jpg`.

## v3: smaller, front-facing head (same day)
User: "make his face smaller by 15% and please he should be looking front not side". Head scaled to 85% around the neck pivot (ears kept their size), rebuilt as a front face (two dark purple eyes with shines, centred pink nose and smile, lighter muzzle). Same bones; clips unchanged. Model 108234126031247, live in Studio (version 10); v2 kept as `ServerStorage.OldAnimals_brick1.MoonRabbit_v2`. Screen: `refs/moon_rabbit/studio_moon_rabbit_v3.jpg`.

## v4: closed mouth (same day)
User: "fix its mouth like in reference". The open pink mouth block (read as a tongue) is replaced by a small 2-brick pink nose with a closed "w" mouth of one darker pink-grey brick each side; no centre stem, since the face's centre line falls between two brick columns. Model 108211349783622, live in Studio (version 11); v3 kept as `ServerStorage.OldAnimals_brick1.MoonRabbit_v3`. Screen: `refs/moon_rabbit/studio_moon_rabbit_v4_face.jpg`.

## v5: cream moon and queen crown (same day)
User: "make the moon more cream like the reference and same color, also give her a crown without hiding her ears, queen crown".
- **Moon:** cream sampled from the sheet (lit #FEF0CF, main #F9EAC9, shade #E6CFAF). The vertex colours are set lighter and less saturated (lit #FFF6E3, main #FCF0D7, shade #F3E4C6, underside #E6D3B3) because Roblox light and the stud texture darken them. One main tone, so it no longer looks stripy. Reads cream in Studio.
- **Crown:** on the head bone. Darker rim, thin gold band, 5 slim points (middle tallest), glowing blue centre gem, purple side gems. The first try covered the bottom of the ears, so the ears were moved out to the head's top corners (pivots RX±7); now no ear brick is hidden from front, side or 3/4.
- Model 74181033371870, live in Studio (version 12); v4 kept as `ServerStorage.OldAnimals_brick1.MoonRabbit_v4`. Screens: `studio_moon_rabbit_v5.jpg`, `crown_v5.png`.

## v6: crown removed, ears reverted (same day)
User: "keep moon, only thing to revert is the ears, and remove the crown". Cream moon kept; crown removed; ears back to v4 (pivots RX±2.6). Model 93377771634698, live (version 13); v5 in `ServerStorage.OldAnimals_brick1.MoonRabbit_v5`. Screen `studio_moon_rabbit_v6.jpg`.

## Map cleared for the new animals
User: "we are changing animals, clear the studio map, keep only the moon rabbit for now, others keep them in hidden storage". Meadow, Dark Forest and Savanna showcases, their scenery and the 3 signs moved to `ServerStorage.HiddenAnimals` (nothing deleted). The workspace now holds only MoonRabbitShowcase, MoonRabbitScenery, Baseplate, ShowcaseSpawn. Work folder renamed to `~/Documents/Animals`.
