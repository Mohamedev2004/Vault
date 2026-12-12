# Decisions
Locked-in choices, newest on top. Change one only on purpose, and write down why.

| Date | Decision | Why |
|---|---|---|
| 2026-12-08 | Zones are **250 studs**; players stay in a raised **lobby** with 6 plots behind a slash line and never enter the canyon | User feedback after zone 1 + reference screenshots |
| 2026-12-08 | Biome map = Slash for Animals' 10 zones; ~500 studs each (not the +180 growth rule); no gates or logic, only openings between zones | Fighting game, not a throw course; another dev owns logic |
| 2026-12-08 | Zone Builder skill **installed** (~/.claude/skills/roblox-biome-zones); goal: a map with **20 biomes** | User wants the studded biome course map (separate from the anime look) |
| 2026-12-08 | Targets: Slash for Animals, an anime RPG, and cinematics | The same animation library serves gameplay and trailers |
| 2026-12-08 | Rig: **R15 player avatar** | Works on every player; weapon is a separate part on a Motor6D so it can be animated |
| 2026-12-08 | Style mix: **JJK VFX**, **Demon Slayer sword technique**, **Naruto ninja movement** | Each covers a different layer: effects, combat, movement |
| 2026-12-08 | Combat: **swords/weapons + powers/magic** (no fist-only style) | Matches Slash for Animals and the sword-technique focus |
| 2026-12-08 | Obsidian vault is the shared project memory | Both of us can read and update it between sessions |

## 2026-12-08 - Slash for Animals biome map decisions
- Zones 250 studs; lobby at canyon-wall-top height (y 28), canyon floor 52 below; walls +40 above the line.
- Yellow slash strip only between the walls, walls flush and symmetrical with it; glow line on the lobby side.
- Map edge abs(x) 200; outer side cliffs on every zone and the lobby (no void).
- Lobby: 6 plots 62 apart, no middle gap, spawn in front, shop/upgrade-wheel strip kept free, plot upgrade room 60 x 64 ("medium room").
- Each zone has its own wall colour family; subtle local weather per zone.
- Landmarks on rim pads, at the very edge, all facing the canyon.
- Full detail: [[Lessons Learned]], [[Biome Map Art Recipe]].

## 2026-12-09 - R6 character decisions
- Every character is made with [[roblox-character-modeling]] (the Ominia method): the user makes the sheet in ChatGPT and picks the face/hair in the catalog.
- All characters live in one folder: `Downloads\r6-characters\`.
- Revisions update the same file. Full detail: [[R6 Character Pipeline]], [[R6 Character Lessons]].

## 2026-12-09 - Animation and VFX split
- **Animations: R15, made in Blender** (graph editor, IK, timing control), imported to Studio with the Animation Editor. Quick or simple ones may be posed directly with the [[roblox-vfx-animation]] skill's `animate.mjs`.
- **VFX: made in Roblox Studio** with [[roblox-vfx-animation]] + the [[VFX - What Goes Where|10_VFX library]]. Blender only makes the textures, flipbooks and meshes for them.
- Effects fire from **animation markers** (`GetMarkerReachedSignal`), not timers.
- The R6 characters in `Downloads\r6-characters` can't play R15 animations. They stay R6 showcase pieces unless rebuilt on R15 later.
