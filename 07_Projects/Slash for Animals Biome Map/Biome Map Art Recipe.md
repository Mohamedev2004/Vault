# Biome Map Art Recipe
The look the user loves ("the map is beautiful", "your map art is incredible"), confirmed on zone 1 Meadow Farm, 2026-12-08.
**Every next biome follows this recipe.** Change the palette, props and mood per biome; never change the method or the style rules.

Related: [[Lessons Learned]] · [[Zone Tracker]] · [[Zone Builder Pack]] · [[World Building MOC]] · [[Decisions]]

---

## 1. The style in one breath
Bright, saturated **studded voxel world**: every surface is bricks with studs on top. Chunky voxel props (1 voxel = 1 stud), soft blended dirt cliffs with a ragged grass lip, gently **terraced hills** on both sides of a straight canyon, **dense groves with clearings**, and one or two **readable landmarks** per zone (barn, windmill...). Sunny, clean and toy-like, never gritty.

## 2. Style rules (never break)
| Rule | Why |
|---|---|
| Everything studded: props via `stud_atlas.png`, surfaces via the stud textures | It's the signature look |
| Cliffs/dirt/rock = **blended mottled noise**, light, a little dark. Never checker, stripes or bands | Looked natural on zone 1 |
| Floors keep a faint checker, broken up by **noise patches** (path, lush, biome-specific) + coloured **specks** | Floors must never visibly repeat |
| Terraced hills + groves on the sides. Mountains only if the biome *is* mountains (zone 10) | Landscaped, not walled in |
| Groves **clump** (noise) with clearings; floor props sparse; ledges dotted, not carpeted | Natural, readable |
| Landmarks sit on **flat raised pads** (a "farm pad"), never on the stepped terraces | Stops buildings sitting crooked/floating |
| Nothing crosses the canyon (x -60..60). **Landmark pads hug the canyon rim: abs(x) 68..168**, bottom at y 48, and the **big buildings stand on the canyon side of the pad** (user, 2026-12-08: "props should be seen on top of the wall, not very far") | Clear view from the lobby |
| Original designs only; take mood/palette/shapes from refs, never copy a game's assets | User rule |
| No Toolbox/downloaded models | User rule |
| Bright palettes: 4 tones per material [under, main, lit, top], darker undersides, +-5% voxel jitter | Gives the soft toy shading |
| **Animal caves in every zone**: 3 per wall, staggered (right at z0+35/118/200, left at z0+70/150/222), pale-blue studded arch + dark opening, flush on the T1 wall at floor level | Animals come out of them (user's zone 2 concept) |
| **White line between biomes**: neon white 120 x 0.3 x 1.6 on the canyon floor at each zone's z0 (`Areas.BiomeLines.Line_<z>`) | Marks where each biome starts |
| No grove behind the lobby plots | User: "not needed" |
| **Each zone's walls must look clearly different from the neighbour zones** (own hue family, never another brown-dirt cliff) | User (2026-12-08): zone 2 "didn't change much... shouldn't blend with the previous biome" |

## 3. Map layout (Slash for Animals)
- Straight canyon along **+Z**. Floor top **y -24**, floor x -60..60. **Walls raised +40 (user, 2026-12-08, tried +55 then "slightly lower"): T1 to y 56, T2/plateau tops y 68 = 40 studs above the yellow line**, out to **abs(x) 200** (narrowed 2026-12-08, user: "map smaller from sides"). Floor, caves, floor props and biome lines stay at y -24. For a new zone: build with the normal kit values, then run the +40 raise (stretch `T1_`/`End1_` non-rim parts and `PlateauFill` upward; move rims, T2, Shelves, Terraces, Farms, Landmarks, Groves, Ledge props up 40; stretch Bounds).
- **Each zone = 250 studs.** Zone n covers z `62 + 250*(n-1)` to `62 + 250*n`. See [[Zone Tracker]].
- **Lobby** (built once, `workspace.Lobby`): grass platform z -71..62, x +-189 (tight around the plots), top **y 28 = level with the top of the canyon walls** (user's final choice, 2026-12-08, after trying y 0 and y -16). The lobby front is one solid dirt cliff down to the canyon floor (52-stud drop); the canyon walls rise 40 above it.
  - `Plots/Plot1..Plot6`: 45x45 fenced pens in a row at the **back**, **evenly 62 apart, no middle gap** (x -155, -93, -31, 31, 93, 155; plots incl. gates/paths span z -50..13), gate + dirt path facing the canyon, sign with SurfaceGui `OwnerLabel` (PixelsPerStud 40, GothamBlack, LightInfluence 0), invisible `AnimalArea` and `PlayerSpot`, `PlotId` attribute.
  - `SlashLine` model: a **10-stud-wide orange/yellow studded checker strip** (4-stud tiles, hay texture tinted) **only between the canyon walls (x -60..60)**, plus a neon white `GlowLip` (+ translucent `GlowHalo`) on the **lobby side** of the strip (z 51.5). Strip ends = canyon wall faces (x +-60), symmetrical; nothing may stick out past the line. Zone 1's front wall slice is cloned back to z 50 (`MeadowFarm.WallExtension`) so the raised walls end **flush with the glow line's lobby edge** on both sides. Never run the strip past the walls. Invisible `SlashBarrier`: **players never enter the canyon**, they slash from the line.
  - **Spawn just in front of the plots** (0, top, 21.5); walkway only from the spawn to the line. **Free front area z 28..50** (full lobby width) is kept empty for the other dev's **shop and upgrade wheels**.
  - **Plot upgrades 8 -> 20 animals**: each plot has an invisible `UpgradeArea` (**60 wide x 64 deep**, user chose "medium room" so the wall can sit close; gate side fixed, grows back + sideways) and attributes `BaseAnimals = 8`, `MaxAnimals = 20`. Keep that space clear.
  - **Back wall**: back cliff face at z -71 (2 studs behind the max upgrade area); `Lobby.BackCliff` = two-tier studded cliff (24 and 44 studs above the lobby, random 16/24/32 segments with 0-8 stud offsets, grass rim + trees on top). Nothing behind it.
  - **Closed sides**: `Lobby.SideCliffs` = two-tier cliffs at x +-189..249 (4 studs outside the outer plots' max upgrade area) with trees, joining the back cliff. Trees only at the lobby edges, central walkway.
- **Course side cliffs (every zone)**: `<Zone>.SideCliffs` at x **+-200..260**, solid from y -24 up to 92 (tier 1) and 112 (tier 2) after the +40 raise, random 16/24/32 segments, in the zone's own rim/low/base textures, trees from the zone's pack on top. Add them for every new zone so no void shows from the lobby.
- Map only: another developer does all game logic.

## 3b. Subtle weather per zone (user, 2026-12-08: "very subtle")
Lighting/fog is global, so weather = **local particle volumes** in `<Zone>.Weather` (invisible, non-collide Box-volume ParticleEmitters, every 60-80 studs along the zone). Textures: `rbxasset://textures/particles/smoke_main.dds` (fog/dust), `rbxasset://textures/particles/sparkles_main.dds` (motes).
- **Readability trap:** fog at transparency 0.82 + dark colour was invisible. Use mid tones and peak transparency ~0.58-0.72, sizes 18-30.
- Zone 1 Meadow: floating seed fluff + **drifting leaves** (`Weather.Leaves`, studded voxel leaf rbxassetid://116437060719881, green to gold ColorSequence, size ~1, RotSpeed +-90, wind Acceleration (1.4, -0.35, 0.5), Drag .25; volumes over the canyon and both plateaus every 70 studs). User: "subtle but beautiful".
- Zone 2 Dark Forest: low purple fog (96,80,122) on the canyon floor + plateau, tr 0.58-0.7.
- Zone 3 Savanna: warm dust (228,186,128) drifting sideways (+x wind) + golden motes.
- Planned: Tundra light snowfall; Ocean sea mist; Volcano ash + embers; Desert blowing sand; Jungle humid mist + drizzle; Swamp green fog + fireflies; Mountains wind-blown snow + low cloud.

## 4. Per-zone pipeline (what worked)
Work folder: `Desktop\Biome Map\zoneNN_<name>\`. Place: **"Biome Map"**, placeId 132296658820318 (saved to Roblox).

1. **Textures** (Python): copy `zone01_meadow_farm\meadowfarm.json`, change palette (cliff 5 tones dark->light, lip = 2 floor colours, floor base, 2-3 patches, specks), run
   `python -I ~/.claude/skills/roblox-biome-zones/scripts/textures/biome_textures.py <spec>.json textures`
   Look at a contact sheet. Upload with `upload_image` (serve the folder on 127.0.0.1 with `python -m http.server`, stop it after). Save ids in `texture_ids.json`.
2. **Props** (headless Blender 5.3, `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`): copy `zone01_meadow_farm\meadowfarm_props.py` (voxel_kit). Keep the base names the scripts use: `Tree, Tree_Big, Tree_Small, Tree_B, Bush, Bush_Big, Rock, Rock_Big, Grass, Flowers` + biome props + 2-4 landmarks. Run
   `blender -b --factory-startup --python <props>.py -- <out_dir> <skill>/assets/stud_atlas.png <Pack>_Assets`
   **Look at the preview PNG** and fix before import. Budgets: props 100-2,000 tris, landmarks 2,000-8,000.
3. **Import**: the user clicks **Import** in Studio and picks the `.glb` (the MCP upload route needs folder approval). It lands as `workspace.Scene`. Move each `<Prop>_Node` into `ServerStorage.<Zone>Assets`; MeshParts: **Color white** (vertex colours show), Anchored, CanCollide only for buildings/rocks/hay/fences (CollisionFidelity Box), CastShadow off for tiny props.
4. **Shape** (`build_zone` logic, sent **inline** via execute_luau): theme via `K.addTheme`, `K.openEnd(prev, z0)` then `K.segment(..., {endWall=true})`, plateau `Top` parts (x +-130..200, y 20-28), `LayeredFloor` cells + 3 noise patches, `TerraceKit` (xa 94, **xb 198**, maxL 6, scale 115, step 3, cell 4). 250-stud zone = about 1,900 parts.
5. **Dress** (inline): floor scatter 20 (abs(x) 8-54, sparse, biome ground cover), ledge 22 (abs(x) 62-86), groves 270 tries (noise 55, trees where noise > 0, undergrowth > -0.25), sparkle/ambient particle volumes every 80 studs, then **landmark pads**: a flat raised part 100 x 100 at the max terrace height in its footprint (base+specks on top, rim tile on sides), clear grove props on it, place the landmark set on it. One pad per side, alternating.
5b. **Caves + line**: clone `ServerStorage.CommonAssets.AnimalCave_Node` (14 x 17 x 3, front = +Z): raycast from x 0 at y -18 to the `T1_` wall parts, need the same wall x at z-7.5/z/z+7.5 (else shift 8), centre at wall x -1 toward the canyon, yaw -90 right / +90 left. Model `CaveN` in `<Zone>.AnimalCaves` with `CaveMesh` + invisible `AnimalSpawn` (6 x 1 x 6, 6 studs in front), attributes Zone/Side. Add the white line at z0.
6. **Look**: `screen_capture` from the lobby line (0, 30, z0-20) and a 3/4 view of each pad. Keep cameras low and close: wide high shots time out. Always set the camera back to `Fixed` afterwards.
7. **Save**: `save_place` until it says Saved. Log in [[Session Log]], tick [[Zone Tracker]].

## 5. Zone 1 reference values (Meadow Farm)
- Palette: floor `118,206,48`; lush `92,178,36`; path `196,160,104`; hay `226,196,92`; cliffs `104,66,36` to `172,116,66`; specks red/yellow/white/lilac.
- Patches: path (scale 44, thr .40), lush (26, .30), hay (30, .45).
- Props: oak x3 sizes, birch, apple tree, bushes, rocks, grass, flowers, hay bale, haystack, fence, pumpkin + wheat fields, scarecrow, **barn, silo, windmill, well**.
- Pads: right = barn + 2 silos + fenced pumpkin fields + scarecrow + haystacks; left = windmill + wheat fields + hay.
- Lighting: ClockTime 13, Brightness 2.6, Atmosphere density .28 haze 1, ColorCorrection sat .15; pollen sparkles.

## 5b. Zone 2 reference values (Dark Forest)
- Palette: floor `46,128,62`; moss `32,98,52`; leaves `96,84,46`; dirt `92,66,44`; cliffs `70,44,28` to `134,92,58`; wisp specks pale blue/mint.
- Props: tiered pines (3 sizes + blue variant), dead tree, ferns, red mushrooms, glow flowers, mossy log, stump; **cabin + campfire** pad (right), **spirit shrine** pad (left) with Neon glow parts + PointLights (orb, lanterns, fire).
- **Walls (v2)**: `darkforest_walls.json` -> mottled purple + dark green cliff `low` rbxassetid://104336939629740 and rim rbxassetid://122538435557708, both Textures tinted `Color3(0.8, 0.95, 0.62)` (darker, greener, purple showing through). Dark palettes read navy under the blue sky: keep cliff tones saturated, darken with the tint.
- **Witchy add-on pack** `DarkForest_Witchy.glb` (witchy_props.py): WitchHut, Cauldron, Candles, Crystals, JackLantern, RuneStone, StoneCircle, TwistedTree(+_Big), PurpleShrooms, PotionTable.
- Denser groves (330 tries), cyan wisp particles. Lighting stays global (players only see from the lobby).

## 5c. Zone 3 reference values (Savanna)
- Palette: floor golden `212,182,82`; patches dry / green / red earth; cliffs red-orange ochre; rim golden grass lip. Reads clearly apart from zone 2's purple-green walls.
- Props (`Savanna_Assets.glb`): acacia x3 sizes, thorn tree, bushes, red rocks, tall golden grass, flowers, dead bush, termite mounds x2, **Baobab, Outcrop, WateringHole, Hut**.
- Pads at the rim (abs(x) 68..168, top y 83): **right `BaobabPad` z 590..690** = baobab x1.7 at the rim + watering hole x1.4 facing the canyon + acacias/grass/rocks; **left `OutcropPad` z 705..805** = outcrop x1.7 at the rim + 2 huts (doors face canyon) + termite mounds.
- Groves 290 tries (noise 50, trees > 0, undergrowth > -0.25, only on y >= 60), floor 20, ledge 24, side-cliff acacias. Weather: warm sideways dust + golden motes.

## 5d. Zone 4 reference values (Frozen Tundra)
- Palette: icy blue-grey stone cliffs `74,98,132`..`170,196,222` with white frost extras, snow lip; floor snow `232,240,248`; patches frost / ice / slush. Ids in `zone04_frozen_tundra/texture_ids.json`.
- Props (`Tundra_Assets.glb`): stepped snow-laden pines x3 (snow on each tier's outer edge, prob .5 - more hides the green), frozen dead tree, snow bushes, icy rocks, frost grass, blue snowdrops, ice spike, ice crystals, snow pile; **IceCave, FrozenLake, Igloo, Snowman, IceSpires**.
- Pads (top y 83): **right `SpiresPad` z 838..938** = ice spires x1.6 at the rim + frozen lake; **left `CavePad` z 950..1050** = ice cave x1.5 + igloo + snowman, all facing the canyon (LookVector rule held).
- Weather: snowfall (white sparkles, fall accel -2.2, drift +x) over canyon + plateaus, faint frost haze on the floor.
- **New-zone build order that worked**: build (terrace xb 198, plateau Tops x 130..200) -> raise +40 -> clip to 200 -> side cliffs 200..260 (y -24..92, 92..112) -> white line -> weather -> caves (copy Savanna's cave values) -> after import: pads at rim -> groves/floor/ledge/side-cliff trees.

## 5e. Zone 5 reference values (Ocean Reef)
- Palette: coral-pink sandstone cliffs `168,84,92`..`250,198,174` with turquoise flecks, sandy lip; floor sand `242,228,192`; patches wet sand / tidepool (turquoise) / seagrass. Ids in `zone05_ocean_reef/texture_ids.json`.
- Props (`Reef_Assets.glb`): palms x3, Tree_B = big purple branching coral, Coral (pink), TubeCoral, coral bush, seaweed, barnacle rocks, shells, Starfish; **Lighthouse, Shipwreck, CoralArch, TikiHut, TreasureChest**. Branching coral needs 2-wide arms fanned out at fixed angles + blob tips, or it reads as a stick.
- Pads: **right `LighthousePad` z 1080..1180** (top 80) = lighthouse x1.4 + shipwreck x1.2 broadside to the canyon; **left `TikiPad` z 1195..1295** (top 86) = coral arch x1.5, tiki hut x1.5, treasure chest. Warm PointLights in the lighthouse lamp and hut.
- Weather: low sea mist (pale aqua smoke) + drifting sea-spray sparkles.

## 5f. Dark Forest witch's clearing (added after zone 5)
- `DarkForest.Landmarks.WitchClearing`, left rim z 328..438 (pad cloned from ShrinePad, top 86). Rim: WitchHut x1.6, Cauldron x1.5 (green light + green smoke), PotionTable, 2 JackLanterns (orange lights). Inland: StoneCircle + Candles (purple/warm light), 2 RuneStones, twisted purple trees, crystals, purple shrooms. Props live in `ServerStorage.WitchyAssets`.

## 5g. Zone 6 reference values (Volcano Island)
- Palette: scorched dark rock cliffs `52,40,44`..`136,98,82` with lots of lava flecks (extras count 16/7), ash-grey lip; floor ash `118,104,102`; patches cinder / obsidian / lavacrack. Ids in `zone06_volcano_island/texture_ids.json`.
- Props (`Volcano_Assets.glb`): charred trees with ember tips x3, Tree_B = red fire palm, obsidian shards, magma rock, basalt rocks, ash grass, fire flowers, BasaltColumns, SteamVent, MagmaRock; **Volcano, FireTemple, LavaPool, ObsidianSpire**.
- **Hero volcano**: model kept under 20k tris (R 21, Hh 30, hollow shell; a voxel cone at R 25 was 23k). In Studio scaled **non-uniformly 2.9 x 4.2 x 2.9** -> 139 wide, **122 tall** (top y 189) at x 145, z 1440, base y 67. Terraces inside its footprint removed. Neon crater lake + core at 25.6/29 of its height, PointLight r60, smoke column (14->50 size, 14-20 s life) and ember fountain (speed 25-40, gravity -22). Uniform x2.6 (75 tall) did NOT read as impressive from the lobby.
- **Lavafalls**: Neon slabs (13 wide + 5-wide bright core) on the T1 wall faces from y 56 to -24, Neon disc pool + PointLight + spark emitter at the foot; placed in facing pairs at z 1395 and 1478 (between the cave pairs).
- Left `TemplePad` z 1392..1492 (top 86): FireTemple x1.6 at the rim facing the canyon (lights on the flame + 4 braziers), lava pool, obsidian spire, basalt columns.
- Weather: grey ash fall, embers rising from the floor, smoky heat haze.

## 5h. Animal caves are PAIRED (all zones, 2026-12-08)
The user: animals go from a cave to the one in front of it. Every zone has 3 pairs at the same z, both on flat wall of equal face distance (60): `Cave1<->Cave4`, `Cave2<->Cave5`, `Cave3<->Cave6` (attribute `Pair` = 1..3). Targets z0+42 / +125 / +208, searched +-34 for flat wall on both sides. Savanna's jagged walls: z 626, 720, 798 (right face 64 at 798). Keep lavafalls/other wall features >= 20 studs from cave z.

## 5j. PHONE PERFORMANCE RULE (2026-12-08)
The game targets phones. Removed all tiny-speck emitters map-wide (SandGrains, Snowfall, Ash, SeaSpray, Embers, Motes, Fluff: 41 emitters). New zones: weather from big soft smoke particles only (fog/mist/dust, rate 2-4 per 70-stud slice), no small-speck layers. Check the total with the particle audit (sum Rate x avg Lifetime) - keep the whole map under ~2,000.

## 5i. Zone 7 reference values (Desert Dunes)
- Palette: golden sandstone cliffs `176,112,62`..`248,218,160` with rust/cream extras, pale sand lip; floor sand `240,210,150`; patches dune / red sand / cracked clay. Ids in `zone07_desert_dunes/texture_ids.json`.
- Props (`Desert_Assets.glb`): saguaro x3 (flower tips), Tree_B = date palm, tumbleweed, barrel cactus, sandstone rocks, dry grass, desert flowers, Skull, Tumbleweed; **Pyramid (18k tris), Obelisk, Oasis, TempleRuins, SandArch**.
- **Hero pyramid** on the LEFT (hero sides alternate: volcano right, pyramid left): scale **3.2 x 4.0 x 3.2** -> 131 wide, **92 tall**, centre x -140 z 1690, base y 67, entrance faces the canyon, warm light in the entrance, sparkle on the gold cap.
- Right rim: `PalmPad` z 1590..1690 (dry palm grove round a sandstone outcrop + obelisk x1.6; the Oasis prop was removed - **no water in the desert**), `RuinsPad` z 1702..1802 (colonnade x1.6 + arch x1.6). Groves kept sparse (~50).
- **SAND BLIZZARD (user asked for a strong visual, not subtle)**: per 62-stud slice a `WindSource` volume 400 x 130 spanning the whole width (y -25..105): ~~SandGrains~~ (removed for phones) + DustClouds (smoke, size 30->60, transparency ~.5, speed 26-34, rate 4); `GroundDrift` 120 x 8 on the canyon floor (smoke, rate 16). Emitting only from the map edge was too faint - spawn across the full width.

## 5k. Zone 8 reference values (Jungle Canopy)
- Palette: emerald moss cliffs `38,84,56`..`120,172,92` with brown rock, lime vine and red flower extras, moss lip; floor `96,150,70`; patches ferns / leaf litter / mud. Ids in `zone08_jungle_canopy/texture_ids.json`.
- Props (`Jungle_Assets.glb`): jungle trees x3 (buttress roots, flat canopy, vines), Tree_B = banana plant, fern, big-leaf plant, mossy rocks, tall grass, tropical flowers; **JungleTemple (19k tris), GiantTree, TreeHouse, StoneIdol**. Loose vines placed off the faces float - don't.
- **Hero temple on the RIGHT** (alternation: volcano R, pyramid L, temple R): scale **4.0 x 3.6 x 4.0** -> 124 wide, **101 tall**, centre x 140 z 1940, base 67, stair + shrine door face the canyon, warm light at the shrine.
- Left `IdolPad` z 1872..1992 (top 86): StoneIdol x2 at the rim (gold-eye lights), TreeHouse x1.8 at the rim, GiantTree x2.2 inland. Dense groves (~120).
- **Waterfalls (phone-safe, no particles)**: SmoothPlastic slab 12 wide (pale blue, transparency .15) + brighter core + specks texture, foam/pool discs at the foot; facing pairs halfway between cave pairs.
- Weather: big soft mist only (canyon floor + over the canopy, rate 1-1.5).

## 5l. Zone 9 reference values (Misty Swamp)
- Palette: khaki-olive peat cliffs `58,62,44`..`158,160,118` with teal-grey stone, pale lichen and a few violet flecks, moss lip; floor `112,128,76`; patches bog / peat / duckweed; glow specks cyan/violet. Ids in `zone09_misty_swamp/texture_ids.json`.
- Props (`Swamp_Assets.glb`, `swamp_props.py`): twisted swamp trees x3 with hanging moss (moss hangs only from real canopy voxels - none float), Tree_B + Willow_Big = willow, cattails, glow-berry shrub, bog rocks, swamp grass, glow mushrooms, MossyLog, Stump, LanternPost; **StiltHut (11k tris), GiantShrooms, BogPond, DeadTree**. Big props built solid (hollow shells double the tris); default 20k guard kept.
- **Hero StiltHut on the LEFT** (alternation: volcano R, pyramid L, temple R, hut L): scale **3.3** -> 119 deep, **96 tall**, canyon face at x -69, centre z 2185, base 67, terraces under it cleared; door/stair face the canyon. Warm lights at door + porch lanterns.
- Right rim: one pad z 2075..2195 (`ShroomPad`, top 86) = GiantShrooms x2.4 at the rim (cyan + violet cap lights); `BogPad` z 2195..2295 = DeadTree x2.4 at the rim + BogPond x1.7 inland, willow, log, lantern posts. Keep pads touching: a gap between them reads as a notch.
- Caves at z 2086 / 2198 / 2278 (pair 3 faces 64/60 - no equal flat wall near the end wall).
- Grove scatter: check flatness only ~2 studs round the trunk, or terraces reject most trees.
- Weather: green fog (150,176,128) on the floor rate 1.2 + plateau mist rate 0.7 -> map total ~1,997 live particles.

## 5m. Zone 10 reference values (Mountain Peaks, last zone)
- Palette: mauve-grey granite cliffs `86,80,94`..`206,200,202` with snow, slate-blue and lichen-orange extras, snowy lip; floor pale gravel `200,202,196`; patches snow / scree / alpine grass; specks white, gentian blue, pink, yellow. Ids in `zone10_mountain_peaks/texture_ids.json`.
- Props (`Peaks_Assets.glb`, `peaks_props.py`): tall stepped firs x3 (snow on tier edges), Tree_B + Larch_Big = golden larch, juniper, snowy shrub, granite rocks, alpine grass, gentian/edelweiss flowers, Cairn, FlagLine; **Chalet, Lookout, Mountain, Peak_A, Peak_B** (noise mountains: dark granite bands, alpine-grass foothills below 22% height, snow cap above 54%).
- **Hero Mountain on the RIGHT**: scale 1.5 x 1.75 x 1.5 -> 129 wide, **133 tall** (top y 199), canyon edge x 69, centre z 2440, base 66, terraces under it cleared.
- Left `ChaletPad` z 2322..2452 (top 83): Chalet x2.2 + Lookout x2.0 at the rim (warm window lights, beacon in the lantern room), flag line, cairns, larches.
- **Backdrop** (`MountainPeaks.Backdrop`, no collision/shadow): Peak_A x2.0 at (-105, z 2643), Peak_B x2.2 at (105, z 2648), Mountain x2.2/2.0 as Peak_C at (0, z 2730) - closes the map end so no sea shows.
- Weather: 6 big soft LowCloud volumes over the plateaus (rate .45, size 30->52, drift +x), no canyon mist -> map total ~2,030 live particles.

## 5n. Map-wide passes (2026-12-08, after zone 10)
- **Side props -40%** in every zone (user: "too many props in the sides"): grove + side-cliff props 1,320 -> 780; zone 10 scattered at the new density (trees 60, under 50, side 33). Removed props kept in `ServerStorage.ThinnedProps/<Zone>` (attribute `FromFolder`) to restore if bare.
- **Cave lanes clear**: no floor props within 12 studs (+ prop radius) of a cave pair's z - animals run straight across between paired caves (user: a log blocked a swamp cave). New zones: filter the floor scatter by cave z.
- VFX: the user will name the areas that need richer leaves/glows - don't add map-wide.

- The default **Baseplate** hides the canyon floor: it's moved to ServerStorage.
- With the place saved to Roblox, **HttpService to localhost is blocked** (Assistant HTTP allowlist): send Luau code inline, don't fetch.
- `require` in Edit mode caches: require a **Clone** of the module.
- SurfaceGui text didn't show until `SizingMode = PixelsPerStud`.
- Blender -Y becomes Roblox +Z after GLB import (barn front/windmill sails); yaw -90 on the right side and +90 on the left faces the canyon. **But it was wrong for the cabin and barn**: always **check each building's facing with a screenshot taken from the canyon side** (camera at x 0, y ~95, looking out at the building) and turn by 90/180 until the door/sails face the canyon.
- **Facing rule found on zones 1-2**: voxel_kit props face their **LookVector** after import (barn, cabin, shrine, scarecrow, well, lantern posts - all confirmed): `CFrame.lookAt(pos, pos + Vector3.new(-side, 0, 0))` faces the canyon. Windmill: sails read from both sides. Keep tall side pieces (silos, well) **beside** a building, never between its door and the canyon. Verify with a head-on screenshot from x ~0 at the building's z.
- **Bare tops after moving pads/clipping**: run the exposed-top scan (raycast down onto each Ground/Walls/Shelves/Terraces/SideCliffs/Pad part; if it's hit first and has no Top texture, add the zone's Base + Specks textures on Top).
- **Buildings at the absolute rim**: put the canyon-side face of each big building at abs(x) = 69 (inner edge of the pad + 1), using the world X half-extent `abs(Right.X)*Size.X/2 + abs(Look.X)*Size.Z/2` (MeshPart.Size is local). Small sets (campfire, crops, hay) go beside or behind them.

## 5o. Zones 11-16 (2026-12-08)
Built with the reusable shape template `ServerStorage.ZoneTemplates.slash_zone` (copy `Desktop\Biome Map\slash_zone.lua`) and dress template `ZoneTemplates.slash_dress` (copy `slash_dress.lua`). Palettes in each `zoneNN_*\<key>.json`, ids in `texture_ids.json`.
| Zone | Walls / floor | Pack (beyond the base names) | Landmarks |
|---|---|---|---|
| 11 Crystal Caves | violet amethyst `56,48,104`..`158,150,222` + cyan/pink flecks; floor `138,126,196`, patches shards / amethyst / glowmoss | Cluster_Pink, MineCart, LampPost, GiantCrystal, CaveMouth, Geode, MinerHut | GiantCrystal left (x -91, z 2687); `MinePad` right: cave mouth, geode, miner hut, cart, lamp posts |
| 12 Haunted Graveyard | teal-grey stone `64,86,90`..`170,192,188`; floor `124,132,98`, patches graves / fogmoss / bones | Gravestone(_B), Fence, GhostLantern, Pumpkins, GhostTree_Big, Mansion, Mausoleum, CryptGate + **Gothic pack**: GothicCathedral, SpikeFence, WeepingAngel, GargoylePillar, CelticCross, Candelabra, BlackRose | Cathedral right (z 2930), Mansion left (z 2862), mausoleum, crypt gate; `CemeteryR1/R2/L` pads with rows of tombs; spike fences + gargoyle pillars along both rims |
| 13 Ancient Ruins | rose sandstone `150,92,84`..`240,208,190` + ivy; floor `212,196,164`, patches grass / paving / petals | Cypress_Big, Column(_Tall), StoneLantern, StatueHead, RuinedTemple, Pagoda, GreatArch | **Only 2 BlossomTrees, mirrored at z 3187 x ±102**; RuinedTemple left, GreatArch + Pagoda right. Flipbook petal/flower particles (`petal_flipbook.py`, ids `sakura_vfx_ids.json`) fall into the canyon; `SakuraWind` gust script |
| 14 Deep Abyss | deep blue `28,40,86`..`118,160,200` + cyan/pink glow; floor `96,110,150`, patches glow / kelp / ooze | TubeWorms(_Big), CoralTree_Big, SunkenShip, Vent, GiantClam | SunkenShip right; `VentPad` left: vents, giant clam, tube worms, coral trees |
| 15 Thunder Highlands | storm slate `62,66,92`..`176,180,206` + gold flecks; floor `150,146,120`, patches scorch / quartz / stormgrass | Pine, StruckTree_Big, StormSpire, StoneCircle, LightningRod, Windmill | StormSpire left; `HighlandPad` right: windmill, lightning rods, stone circle, struck trees. `ThunderFlash` script flashes the sky |
| 16 Shadow Realm | void purple `34,24,44`..`140,104,164` + crimson/violet flecks; floor `70,56,84`, patches void / embers / ash | VoidCrystal(_Big), SpikeRock, ShadowPortal, Obelisk(_Tall), DarkThrone + **creatures** (`creature_props.py`): ShadowWolf, Wraith, VoidSerpent, ObsidianGolem, ShadowSpider, ShadePerch | ShadowPortal right (z 3937, vortex + sky beam), DarkThrone + tall obelisks left mirrored at z 3937; `Aura` folder (curtains, wisps, fog, embers); creature statues with glowing Neon eyes on both rims |

## 5q. Zones 17-20 (2026-12-08, place v95)
Same templates. Palettes in `zone17_dragon_peaks/dragon.json` (props `dragon_props.py`), zones 18-20 in `zoneNN_*/<key>.json` with ONE prop script `Biome Map/endgame_props.py <celestial|sky|mythic>` (`ONLY=A,B` env renders just those props for a close preview). Assets in `ServerStorage.DragonAssets / CelestialAssets / SkyKingdomAssets / MythicAssets`.
| Zone | Walls / floor | Hero (scale) | Other side |
|---|---|---|---|
| 17 Dragon Peaks | crimson basalt `92,30,26`..`226,130,84` + gold/ember; floor `120,96,88`, scorch / gold / bones | DragonStatue L x2.4 (127 x 110) | HoardPad: SkullGate x2.2, Nest x1.8 + eggs x2.2 (egg bottom = nest bottom + 9.6), gold piles, 3 banners x1.2 |
| 18 Celestial Heaven | pearl lavender `150,150,190`..`246,244,252` + gold/sky-blue; floor `212,210,236`, cloud / goldtile / starlight | PearlGate R x2.6 (107 x 114) | TemplePad: LightTemple x2.2, Fountain, Column(_Tall), StarLanterns, angels |
| 19 Sky Kingdom | azure `40,76,140`..`140,186,236` + white; floor `150,170,196`, cobble / meadow / cloudmoss | SkyCastle L x2.2 (90 x 123) | HarborPad: Airship x2.6 + Balloons floating (CanCollide off), FloatingIsle/Rock over the plateaus only |
| 20 Mythic Realm | teal `20,70,76`..`96,196,180` + aurora pink/gold/cyan; floor `70,120,126`, glowmoss / aurora / runes | WorldTree R x2.4 (84 x 101) | PhoenixPad: PhoenixStatue x2.4, RuneCircle x1.8, crystals, rune stones |
- Glow = PointLights only (no new particles; map stays ~2,011). Banners at x2.2 were far too big (a wall of banners) - keep them ~x1.2.
- **Trap:** a "floating prop" raycast must include the Landmarks pads, or it drops every pad prop into the pad. Rim props placed with `D:rim(..., 86)` where there is NO pad float ~30 studs - settle them onto the ledge.
- **Map end (user, v96):** backdrop mountains REMOVED (kept in `ServerStorage.EndBackdrop_Removed`). The map closes with `MythicRealm.EndCliffs`: full-width two-tier cliff x -260..260, z 5062..5130, tops y 92 / 112, Mythic low/rim textures, 26 Mythic trees + lit crystals on top. Biome zones are finished.

## 5p. Phone trim (2026-12-08)
- Map at **~2,011 live particles**: smoke rate x0.4 + size x1.5 (fewer, bigger puffs look the same), Shadow Realm x0.5. Emitters keep `OrigRate`/`OrigSize` attributes.
- **98 never-visible props** (hidden behind cliffs from the lobby/line views) moved to `ServerStorage.ThinnedProps/<Zone>/Hidden`.
- Budget is full: new zones must trade effects, not add.

## 6. SKY + LIGHTING: the sunset journey (2026-12-08, user: "perfect")
The whole course is one sunset: **golden hour at the lobby -> amber -> sunset -> dusk -> night from Shadow Realm on**, blended by camera z.
- **LocalScript `StarterPlayerScripts.WorldLight` is the ONLY owner of Lighting** (source copy `Desktop\Biome Map\sky\WorldLight.lua`). It blends keyframes with smoothstep and skips updates under 0.5 studs of camera movement.
- **Keyframes (z: sun elevation / Brightness)**: 0: 20 deg / 2.4 · 1600: 13 / 2.2 · 2600: 6 / 1.9 · 3400: 0 / 1.5 · 4100: -10 / 1.1 · 5062: -14 / 1.0. Each key also sets Exposure, Ambient, OutdoorAmbient, Atmosphere (Density, Color, Decay, Haze, Glare), `ZoneGrade` (Tint, Contrast, Saturation, Brightness), Bloom, SunRays and Clouds.Color (peach -> pink -> violet).
- **Shadow Realm overlay** (z 3812..4062, 40-stud fade): violet Atmosphere `150,45,190`, density .42, sun -10, purple ambient, tint `255,185,235`, saturation .45.
- **Sun placement table** `{elevation, ClockTime, Latitude}`: above 24 deg clock 12 and latitude 113 - elevation (exactly down the canyon); below 24 deg latitude 89, clock 13.6 (22 deg) .. 21.8 (-20 deg).
- **Painted skies** (`sky/skybox_art.py <set>`, ids in `sky/sky_ids.json`): golden < z 1100, amber < 2100, sunset < 3000, dusk < 3780, night after (stars). WorldLight swaps the Sky faces (Ft/Bk/Lf/Rt = side, Up, Dn) and preloads all of them. Original Roblox ids kept as `Orig*` attributes on the Sky.
- **Sun**: own texture `sky/sun_art.py` -> rbxassetid://74049411479494, SunAngularSize 22 (the stock one looked pixelated).
- **Clouds**: Density 0.62; `SkyLife` script sets Cover 0.67 at the lobby -> 0.5 by z 3800.
- Rejected: the black hole (3D, skybox and ray-traced versions - never re-propose), Creator Store skies.
- Edit-mode preview: see the trap in [[Lessons Learned]].
