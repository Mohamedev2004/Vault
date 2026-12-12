# Session Log
Newest on top. Each entry: what we did, and the next step.

## 2026-12-08 (biome map, lobby polish + zone 3)
- Lobby: line at wall-top height, walls flush and symmetric with the line, plots 62 apart / pushed forward, back + side cliffs tight around the plots (upgrade room 60 x 64), spawn in front of plots.
- Course: walls +40 above the line, map narrowed to abs(x) 200, side cliffs every zone, zone 2 walls retextured purple-green, subtle per-zone weather (meadow leaves + fluff, forest purple fog, savanna dust).
- Landmarks moved to the canyon rim and turned to face the canyon (barn, windmill, cabin, shrine, scarecrow, well, lanterns).
- **Zone 3 Savanna dressed**: baobab + watering hole pad (right), outcrop + huts pad (left), acacia groves. Saved v34.
- Pending: witchy pack (`zone02_dark_forest/props/DarkForest_Witchy.glb`) still to import + place; zones 4-10.

## 2026-12-08 (biome map, zone 2)
**Done**
- User's zone 2 concept: animal caves in the walls, white lines between biomes; removed the grove behind the lobby plots (254 props)
- Zone 2 Dark Forest (z 312-562): textures, 20-prop pack + shared AnimalCave (ServerStorage.CommonAssets), shape (1,898 parts), groves, cabin + campfire pad, spirit shrine pad with Neon glows, wisps
- 6 animal caves each in zones 1 and 2 (with AnimalSpawn markers); white line at z 312. Saved (version 7)
- Recipe + Zone Tracker updated

**Next**
- Zone 3 Savanna (z 562-812): add caves + white line at 562

## 2026-12-08 (biome map, zone 1)
**Done**
- Biome map is for **Slash for Animals**: 10 zones from the user's list (Meadow Farm to Mountain Peaks). Map only; another dev does game logic
- Place: `Desktop\biome map.rbxl`. Work files: `Desktop\Biome Map\zone01_meadow_farm\`
- Installed ZoneKit / TerraceKit / LayeredFloor in ServerStorage (templates in ServerStorage.ZoneTemplates)
- Zone 1 Meadow Farm: textures made + uploaded (ids in texture_ids.json), 21-prop studded farm pack built in Blender (barn, silo, windmill, crops, hay, fences, trees...), canyon shape built (z 62-560, 3,563 parts) and saved
- Moved the default Baseplate to ServerStorage (it hid the canyon floor); spawn on the canyon floor at z 90

- (cont.)
- Place is now saved to Roblox: "Biome Map", placeId 132296658820318 (Team Create). Saving to Roblox turns on the Assistant HTTP allowlist, so localhost fetch no longer works: send Luau inline
- User imported MeadowFarm_Assets.glb with Studio's Import button (props now in ServerStorage.MeadowFarmAssets, white colour, anchored)
- Zone 1 dressed: 40 floor + 40 ledge props, ~300 grove props, 4 farmsteads on flat raised pads (2 barns, windmill, 5 silos, fenced pumpkin/wheat fields, orchard, well, scarecrows, hay), sunny-noon Lighting, pollen sparkles. 4,070 parts. Saved (version 3)

- User feedback: zones too big, players need their own area, add 6 animal plots (refs: a voxel animal-hunting lobby overlooking a canyon)
- Zone 1 rebuilt at **250 studs** (z 62-312): 2 farmsteads (barn/silos/pumpkins right, windmill/wheat left), orchard, groves
- **Lobby** (workspace.Lobby, z -170..62, top y 28, raised over the canyon): Plot1-Plot6 (45x45 fenced pens, gate + path facing the canyon, sign with SurfaceGui OwnerLabel, invisible AnimalArea + PlayerSpot parts, PlotId attribute), glowing orange SlashLine at the edge, invisible SlashBarrier (players can't enter the canyon), groves behind the plots, walkway, spawn at z -75. Saved (version 5)

**Next**
- Zone 2 Dark Forest at z 312-562 (250 long), same method: textures, Blender props, user imports GLB, shape, dress
- Per-zone lighting: ask whether to write a lighting-switch script (players stay in the lobby, so maybe one lobby look is enough)
- Optional: cave openings in the canyon walls for animals to come out of (seen in the refs)

## 2026-12-08
**Done**
- Deleted the old Roblox_Dev_Vault and built Blender_Vault
- Created this project hub, the roadmap, and the style, pipeline and world guides

- Locked direction: R15, swords + powers, JJK/Demon Slayer/Naruto mix (see [[Decisions]])

- Reviewed Richa's Zone Builder Pack, then installed the skill at the user's request: goal is a 20-biome map
- Installed numpy 2.5.5 + Pillow 13.0.0; registered the Roblox Studio MCP in Claude Code (user scope)
- Toolchain: Blender (Blender MCP) → Roblox Studio (Studio MCP); everything ends up in Studio

**Next**
- In Studio: enable "Studio as MCP server", open and save the map place, restart Claude Code
- Start biome zone 1 of 20
- Answer the remaining [[Open Questions]]
- Start Level 0: rig + pipeline test

### 2026-12-08 (biome map, zone 4 + lessons)
- Zone 4 Frozen Tundra built and dressed: icy blue walls, snow floor, ice spires + frozen lake (right rim), ice cave + igloo + snowman (left rim), snow pines, snowfall + frost haze. Place v36.
- Wrote [[Lessons Learned]] (the user's rules, workflow, technical traps) and linked it from the recipe, Projects Index, World Building MOC and Decisions.
- Open: witchy pack still not imported; zones 5-10 next (Ocean Reef first).

### 2026-12-08 (biome map, zone 5 + witch's clearing)
- Zone 5 Ocean Reef built and dressed: coral-pink walls, sandy floor with tide pools, lighthouse + shipwreck (right rim), coral arch + tiki hut + treasure chest (left rim), palm/coral groves, sea mist + spray. 
- Witchy pack imported and placed as a witch's clearing in Dark Forest with glowing lights. Place v39.
- Next: zone 6 Volcano Island.

### 2026-12-08 (biome map, zone 6 + paired caves)
- Zone 6 Volcano Island: scorched lava-fleck walls, 4 paired lavafalls, giant 122-tall volcano with glowing crater, smoke column and ember fountain; fire temple on the left rim; charred/fire-palm groves; ash + ember weather.
- All zones' animal caves re-placed as 3 facing pairs (Cave1<->4, 2<->5, 3<->6, attribute Pair). Place v43.
- Next: zone 7 Desert Dunes.

### 2026-12-08 (biome map, zone 7)
- Zone 7 Desert Dunes: golden sandstone walls, 92-tall pyramid (left), oasis + obelisk + ruins + arch (right rim), sparse cacti/tumbleweeds, strong sand blizzard. Place v46.
- Next: zone 8 Jungle Canopy.

### 2026-12-08 (biome map, phone pass + zone 8)
- Phone optimisation: removed all small-speck particle emitters map-wide (~6,600 -> ~1,800 live particles). Desert oasis swapped for a dry palm grove (no water in the desert).
- Zone 8 Jungle Canopy: mossy green walls, paired waterfalls, 101-tall overgrown temple (right), stone idol + treehouse + giant tree (left), dense jungle, soft mist only. Place v49.
- Next: zone 9 Misty Swamp.

### 2026-12-08 (biome map, zone 9)
- Zone 9 Misty Swamp: khaki-olive peat walls, 96-tall stilt hut hero (left), giant glowing mushrooms + dead tree + bog pond (right), willow/moss groves, green fog. Place v53.
- Next: zone 10 Mountain Peaks.

### 2026-12-08 (biome map, zone 10 + passes)
- Side props thinned 40% in all zones (kept in ServerStorage.ThinnedProps); floor props cleared from cave lanes in all zones.
- Zone 10 Mountain Peaks: granite walls, 133-tall snowy hero mountain (right), chalet + lookout (left), golden larches, backdrop peaks closing the map end, low clouds. Place v56. All 10 zones built.
- Next: VFX beauty in the areas the user names.

### 2026-12-08 (biome map, zones 11-16, phone trim, sky)
- Map extended to 20 zones. Zones 11-16 built and dressed: Crystal Caves, Haunted Graveyard (gothic pack), Ancient Ruins (two mirrored sakuras + falling petals), Deep Abyss, Thunder Highlands (lightning flashes), Shadow Realm (user's favourite: violet aura, portal, throne, shadow creatures).
- Phone trim: ~2,011 live particles; 98 unseen props moved to ServerStorage.
- Sky: black hole tried and dropped. Final look = sunset journey (golden lobby -> night at Shadow Realm) run by WorldLight, own painted skies, fuller clouds, smooth sun. User: "perfect". Place v88.
- Next: zones 17-20 as night biomes.

### 2026-12-08 (biome map, zones 17-20 - map complete)
- Zones 17-20 built and dressed: Dragon Peaks (jade dragon statue, skull gate, nest + eggs, hoard), Celestial Heaven (pearl gate, light temple), Sky Kingdom (sky castle, floating airship/balloons/islands), Mythic Realm (world tree, phoenix statue, rune circle). Lights only, no new particles (~2,011). End peaks moved past z 5062. Place v95.
- User: "perfect". End mountains removed, map closed by a Mythic end cliff (v96). Biome zones finished.
