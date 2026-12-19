# Plot Upgrade Tiers

Goal (user, 2026-12-14): many plot designs, **same dimensions**, each tier **looks better** than the one before. A player's plot swaps to the next design when they upgrade. The lobby still has 6 plot slots; each slot shows its owner's tier.

## Files (where everything is)
- **Place file (open in Studio): `/Users/bayamohamed/Documents/PlotTiers/studio/PlotTiers.rbxlx`**. It holds the 20 display plots (`workspace.PlotTiers`), the upgrade showcase (`workspace.UpgradeShowcase`, z = 175) and every script.
- Source of the two main modules, kept in step with the place (byte checksum match):
  - `~/Documents/PlotTiers/studio/PlotBuilder.luau` → `ServerStorage.PlotBuilder`. `require(...)()` rebuilds all 20 plots.
  - `~/Documents/PlotTiers/studio/UpgradeShowcase.luau` → `ServerStorage.UpgradeShowcase`. `.setup()` recopies the templates and rebuilds the showcase, its scripts, button and audio.
- Backup: `PlotTiers_upg3_backup.rbxlx` (same folder, from just before the last fixes).
- **Cleanup 2026-12-15:** the folder now holds only the place, the two modules and that one backup. The Blender v1/v2/v3 work (blends, GLBs, renders, `plot_tiers.py`), the v4 `build_plots.luau`, the old module versions and 5 older place backups were moved to the macOS Trash (`~/.Trash/PlotTiers_cleanup_2026-12-15`). `voxel_kit.py` was a copy; the original is in [[Zone Builder Pack]]. Paths in the v1–v4 sections below no longer exist.
- The Biome Map (placeId 132296658820318) is **read-only** for this project. Nothing in it was changed.

## Rules
- Every tier has the **same footprint** and the same **anchor points** in the same spots: gate, sign + `OwnerLabel`, `AnimalArea`, `PlayerSpot`, `PlotId`. Then the other dev's logic works on any tier unchanged.
- Keep the studded-voxel map style ([[Biome Map Art Recipe]]). Only materials, props and VFX get better.
- Store templates as `ServerStorage.PlotTiers.Tier1..TierN` (Packages, so a fix updates every copy). Upgrade = swap the slot's model for the next tier.

## Method
- Build the plot body in **Studio** (studded parts, same kit as the map).
- Make only special props in **Blender** (statue, fountain, fancy gate, crystals) and import them as GLB.
- Do lighting/VFX in Studio: subtle sparkles or glow on high tiers.

## v1 (rejected, 2026-12-14)
Full mini-gardens (floor, sheds, fountains, statues). User: "they look none like the one we made". Kept in `~/Documents/PlotTiers/v1_rejected/`. Lesson: see [[Plot Style References]].

## v2 (superseded, 2026-12-14): 5 fence styles, kept in `~/Documents/PlotTiers/v2_fences/`
- A tier = a **fence style**. No floor (the lobby ground shows through), empty inside for animals.
- Folder `~/Documents/PlotTiers/`: `PlotTiers.blend`, `Tier1_Wood.glb` .. `Tier5_Prismatic.glb`, `PlotTiers_All.glb`, `renders/` (overview, each tier, gate close-ups), `plot_tiers.py` (re-run: `Blender -b --factory-startup --python plot_tiers.py -- ~/Documents/PlotTiers`).
- Tiers: 1 **Wood** (honey wood, gold band) · 2 **Jungle** (mossy wood, braces, vines, green gems) · 3 **Frost** (ice stone, glowing ice band + rail line, icicles, snow caps) · 4 **Forge** (dark iron, lava band + rail line + cracks, gold rivets, spikes) · 5 **Prismatic** (pearl posts, violet rails, rainbow rail line, crystals on every post).
- Shared layout (all tiers): 45x45, fence line at +-20, 3x3 posts (body z0-4, band z5, cap z6, nub z7), rails z1 + z3-4 and 2 deep; gate gap |x| <= 3 on the FRONT (Blender -Y) between taller gate posts at x +-5; **sign panel** built into the front fence at x -14..-7, z1-6, face -Y (SurfaceGui for "8 > 10" + price). `AnimalArea` 35x35 centre, `PlayerSpot` inside the gate.
- Budget: 5.9k-8.6k tris per tier (phones OK), studs on every fence face like the refs; sign panel flat for the GUI.
- On import: MeshPart Color white; `Glow_*` -> Material Neon in that colour (+ maybe 1-2 PointLights, Shadows off); AnimalArea/PlayerSpot Transparency 1, CanCollide off; Fence CollisionFidelity Box. Optional upgrade VFX in Studio: one glow sweep around the ring when the style swaps (ref 2), within the phone particle budget.

## v3 (superseded, 2026-12-14): 5 mini ZONES - Blender only
User: "the ground is not always green herb, it changes as the plot" + "be inspired by our zones (waterfall, lava, blossom)". Ref 3 in [[Plot Style References]].
- Each tier = own **1-stud themed floor** (zone palette, faint checker + noise patches, themed entry path) + zone-style fence + sign + **small zone landmark in the two back corners only** (middle stays open for animals).
| Tier | Zone | Floor | Fence | Corners |
|---|---|---|---|---|
| 1 Meadow | 1 Meadow Farm | grass + lush patches, dirt entry | honey wood, gold band | hay bales; apple tree; flower tufts |
| 2 Sakura | 13 Ancient Ruins | cream paving, grass patches, pink petals | rose sandstone, cream caps, pink gate lanterns | blossom tree + fallen petals; stone lantern (pink glow) |
| 3 Jungle Falls | 8 Jungle | moss + fern/mud patches | mossy wood with vines, green gems | mossy cliff with a **waterfall** + pool and river stones; banana plant + ferns |
| 4 Volcano | 6 Volcano Island | ash + cinder/obsidian, **glowing lava cracks** | dark iron, lava band + rail line, rivets, ember caps | **lava pool** in a basalt rim; basalt columns with ember tips |
| 5 Crystal | 11 Crystal Caves | amethyst + shard patches, glowing moss specks | pearl posts, violet rails, rainbow line, crystal caps | 2 big glowing crystal clusters on dark rock |
- Files: `~/Documents/PlotTiers/` (`PlotTiers.blend`, `Tier1_Meadow.glb` .. `Tier5_Crystal.glb`, `PlotTiers_All.glb`, `renders/`, `plot_tiers.py`). 11k-14.6k tris per tier, every mesh < 20k.
- Pivot = plot root at floor bottom; floor top 1 stud above the lobby ground. Pieces: Floor, Fence, Sign, Decor, Water, Glow_<Colour>, AnimalArea, PlayerSpot.
- Studio: Water -> Glass/transparent (phone-safe slab method from the Jungle zone, no particles); Glow -> Neon; Decor CanCollide off. Level-up FX idea from ref 3: a yellow ring sweeping round the plot + "LEVEL UP" banner.

## v4 (superseded, 2026-12-14): built in Studio from the REAL zone recipe
User: "should look exactly like the zones in the map… lava moving, blossom flowers falling". Constraint: **Biome Map place is READ-ONLY** — read zone data from it, build in a brand new place.

- Place: `~/Documents/PlotTiers/studio/PlotTiers.rbxlx` (local file, own Studio window). Rebuild: `studio/build_plots.luau` (run in Edit via execute_luau).
- Read from Biome Map (Server datamodel, read-only): zone pad textures (Base top spt 8, cliff sides spt 32), `ServerStorage.<Zone>Assets` MeshIds + atlas TextureIDs, `JungleCanopy.Waterfalls` (12 FallBeams), `VolcanoIsland.Lavafalls` (4 beams, Golden Lava-01), `AncientRuins` PetalCrown/PetalRain/FloorDrift emitters, MeadowFarm Leaves.
- Meshes come in via `AssetService:CreateMeshPartAsync(rbxassetid)` + set TextureID — all 60+ loaded, 0 failures.

| Tier | Floor (zone pad) | Fence | Props (zone meshes) | Motion |
|---|---|---|---|---|
| 1 Meadow | FarmPad 116490263488538 / 139099951516702 | real farm `Fence` mesh ring | Tree_Apple, HayStack, HayBale, Wheat, Flowers, Grass | falling leaves |
| 2 Sakura | SakuraPad 70980332360432 / 135915073252911 | sandstone posts+rails, rose caps | BlossomTree, Blossom_Mid/Small, StoneLanterns (lit), Column | PetalCrown per tree, PetalRain, FloorDrift, pink lights |
| 3 Jungle Falls | IdolPad 85750243132025 / 85072163810130 | mossy timber (texture Color3 tint) | Tree_B, Tree_Small, Bush_Big, Flowers, rock ring | 12-beam waterfall (k=0.38, speed x0.7), spray, mist, leaves |
| 4 Volcano | TemplePad 121904009252877 / 91268284395893 | dark basalt + neon lava rails/caps | BasaltColumns, ObsidianSpire, SteamVent (steam), MagmaRocks | 4-beam lavafall, scrolling lava pool + river (beams speed 0.08–0.25), splash, sparks, embers, haze |
| 5 Crystal | MinePad 114894188484942 / 90863751596993 | violet stone + neon violet rails, cyan cap gems | GiantCrystal, Cluster_Pink, Geode, MineCart, LampPosts (lit) | neon floor veins, sparkle motes, crystal lights |

Lessons:
- Zone textures are pre-coloured → Part.Color does nothing under them; tint with `Texture.Color3`.
- Set Attachment.WorldCFrame **after** parenting, else the beam end flies off (lava beam went to the sky).
- Particles kept low (rates 0.3–6) for the phone budget.

## v5 (current, 2026-12-14): 20 plots = the 20 zones, in map order
User: "remove the stairs… don't make the interior too charged, animals will be there… 20 zones = 20 plots, outstanding adrenaline boost".
- Place `~/Documents/PlotTiers/studio/PlotTiers.rbxlx`; builder `studio/PlotBuilder.luau` (also inside the place as `ServerStorage.PlotBuilder`; run `require(game.ServerStorage.PlotBuilder)()`). Backup of v4: `PlotTiers_v4_backup.rbxlx`.
- **No step:** the floor is a 1-stud slab whose top is 0.05 above the ground (the old pad + under-tier made a 4–7 stud step).
- **Clear pen:** inside the fence only 4 tiny corner accents (≤3.5 studs). Each zone's landmark, falls and pools sit in a 14-deep **backdrop strip behind the back fence**, in the lobby's UpgradeArea (60×64, the floor only uses 45 of it).
- Order (Biome Map Z): Meadow, DarkForest, Savanna, Tundra, Reef, Volcano, Desert, Jungle, Swamp, Peaks, Crystal, Graveyard, Ruins, Abyss, Thunder, Shadow, Dragon, Celestial, Sky, Mythic.
- Each plot uses that zone's Base texture (spt 8), its own meshes (`ServerStorage.<Zone>Assets`) and its signature VFX copied value-for-value (Fog, Dust, Haze, Mist, LavaBubble/EmberFountain, Drift, Plankton/VentPlume, Thunder Sparks + flash, ShadowFog/Vortex, HeavenMist + light Beam 86084563378394, petals, waterfall/lavafall beams).
- Escalation: posts → coloured caps (all) → gate lanterns (7+) → neon cap gems (10+) → glowing top rail + gate arch/emblem + metal sign (13+) → corner light pillars (16+) → floating gate orb + spinning gems (19+). Fence height 5 → 6.5. Meadow uses the farm Fence mesh and Graveyard uses SpikeFence; Celestial's gate is the PearlGate.
- `ServerScriptService.PlotFX` handles PlotBob (floating isles), PlotSpin (gems, rune rings) and PlotFlash (Thunder strike flicker) in Play.

### 60×60 check (Biome Map, read-only)
Lobby plots are 62 studs apart (x = ±31, ±93, ±155), Floor 45×45, UpgradeArea 60×64. 60-wide floors leave only a 2-stud gap and the outer plots reach x = ±185, past the lobby top ground (±168) into the side cliffs. The code is fine: Server/Client read `AnimalArea`'s size dynamically. Verdict: 60 deep fits (grow backward), 60 wide needs the lobby re-spaced. Builder has `SIZE` at the top to try it.

### v6 look pass (2026-12-14), user picked ideas 1, 3, 4, 5, 6
- **Hero centrepiece:** each zone's main landmark is centred at the back, a bit bigger, on a zone-textured plinth with an accent-glow trim and light (motes from tier 10). Volcano and Jungle keep their fall cliff as the hero (glow only). Side props moved out to x ≈ ±15.
- **Unique gates (`gateBuild`)** standing just outside the gate gap: Meadow and Savanna get a gable roof, Ruins a red torii, Sky a cloud arch, Celestial the PearlGate. The rest use zone pillars plus a lintel and a zone topper (e.g. Desert obelisks, Dark Forest lantern posts with mushrooms, Dragon banner posts with a gold egg, Thunder a neon lintel that sparks and flashes). Tall meshes become full pillars; squat meshes sit as finials on block pillars. Lanterns (7+), emblem (13+) and crown (19+) now hang on that gate.
- **Matching corners:** the 4 corners use one repeated zone ornament facing the centre (lit for glowy zones, glow pad from tier 10). Mythic keeps its rune stones.
- **Signature colour per tier:** Thunder is now electric yellow, Shadow hot magenta, Abyss deep blue, Dragon red. Mythic cycles rainbow gems. Corner light pillars are toned down.
- **Edge outside the fence:** a 3-stud darker band of the zone floor on the left, right and front, scattered small zone props, lava/crystal cracks for Volcano and Crystal, cloud puffs for Celestial and Sky.
- Backup before this pass: `studio/PlotTiers_v5_backup.rbxlx`.

## Upgrade animation (2026-12-15)
User: "keep those 20 plots… on another side work on the plot upgrade animation… make the animation plot from 1 to 20, I go and update it myself".

### Reference videos (TikTok)
- https://vt.tiktok.com/ZSGUYNouG/ "Plot upgrading system". Uses an "Upgrade Pen" prompt at the sign. A big **"LEVEL UP!" + "Plot Level N"** title appears, a **yellow ring sweeps** across the ground, and the fence and floor swap to the next theme (wood → white picket → sand → lava blocks).
- https://vt.tiktok.com/ZSGUYrbf1/ "why is this actually so satisfying". The old fence vanishes and the **new fence builds piece by piece outward from the gate around both sides**. Each piece pops up, then the **gate arch lands last with a white glow flash**. Themes: ice → wood/blue lamps → neon green.
- https://vt.tiktok.com/ZSGUYCcqD/ "I improved the plot upgrade animation" (before vs after). The "after" version adds a **golden glow flood across the floor**, sparkles, a "LEVEL UP! / PLOT LEVEL n" title and a green **"PLOT UPGRADED!"** text.

### What was built (test place only, Biome Map untouched)
- `studio/UpgradeShowcase.luau` → `ServerStorage.UpgradeShowcase` (ModuleScript). `setup()` copies the 20 display plots into `ServerStorage.PlotTemplates` (FX tags become `FX_*` attributes). It also builds `workspace.UpgradeShowcase` at z = 175, in front of the grid, with its own ground, an **UpgradeStation** (ProximityPrompt **E = Upgrade**, **hold R = Reset to Tier 1**; at Tier 20 E restarts at 1) and a gold **ShowcaseSpawn**. Plus `ServerScriptService.PlotUpgradeShowcase`, `ReplicatedStorage.PlotUpgradeFX` and `StarterPlayerScripts.PlotUpgradeCamera` (camera shake).
- Sequence (~4 s): 0.0 the old plot sinks from the gate back → 0.5 a gold flood disc and white ring sweep the floor, and the floor swaps under it → 0.9 two spark orbs with trails run from the gate around both sides while the fence, edge and corners rise behind them (Back easing) → 1.95 the backdrop rises → 2.3 the hero rises (dust burst + small shake) → 2.75 the gate lands → 3.15 white flash, gold shockwave, spark burst, bigger shake, and the banner "LEVEL UP! / TIER n • ZONE / PLOT UPGRADED!". Effects and lights turn on, then bob, spin and thunder resume.
- Testing: in Play, set the `JumpTo` attribute on `workspace.UpgradeShowcase` (Properties) to jump to any tier. All 20 transitions ran without errors.
- Lessons: a UIScale must sit under a Frame, not directly on a BillboardGui. A banner set to always draw on top and centred too high ended up off screen, so it now sits in front of the gate and is sized in studs. One press could upgrade twice, so there is now a debounce plus a 0.8 s cooldown. Prompts can't be triggered by test scripts when the Studio window isn't rendering.

## Upgrade button + zone personality (2026-12-15)

**Button on the sign.** The test plot's sign board and its "TIER n / Zone" text are unchanged. A wooden panel (`UpgradeButton`, same wood as the board) hangs between the sign legs under it, holding a rounded pill button:
- Colours: zone accent with a darker outline and a top-to-bottom shine. Shows "UPGRADE / TIER n ▶ n+1", "UPGRADING..." while busy, and "MAX TIER! / RESTART ▶ 1" at tier 20.
- Hover: grows to 1.12× (Back easing). Press: shrinks to 0.93×. Click: fires `ReplicatedStorage.PlotUpgradeRequest`.
- The client script `StarterPlayerScripts.PlotUpgradeButton` keeps the SurfaceGui in PlayerGui and moves it to each new plot's panel (button clicks on SurfaceGuis need PlayerGui + Adornee).
- The server ignores players more than 90 studs away and repeat clicks within 0.5 s.
- The old Upgrade/Reset stand with E/R prompts was removed. The `JumpTo` attribute still works for testing.

**Zone personality.** Each zone has a ground colour, an accent colour and a signature moment (`ZONE` table in UpgradeShowcase):
- The flood is the ground colour mixed 45% with the accent (pure pale colours went white as neon).
- Rings, orbs, trails, sparks, the gate flash, the shockwave, dust and the LEVEL UP! gradient all use the zone colours.
- At 0.55 s a ghost of the hero piece in the accent colour (ForceField) appears where the hero will land. The real hero rises into it.
- When the floor swaps, the plot's own weather (fog, petals, snow and so on) gives a first puff.
- Signature moments: Meadow/Jungle falling leaves · Dark Forest green witch smoke · Savanna dust ring · Desert sand gust · Tundra snow + ice shards · Peaks snow · Reef bubbles · Abyss bubbles + plankton · Volcano ember fountain · Dragon ember fountain + fire breath sweep · Swamp fireflies · Crystal shards bursting up · Graveyard green wisps · Ruins blossom petal storm · Thunder 3 lightning strikes · Shadow void that collapses and pops · Celestial heaven beam · Sky cloud puffs · Mythic rainbow rings.

**Checks run:**
- All 20 transitions ran without errors. Every effect part was gone 7 s later.
- With the real mouse: hovering scaled the button to 1.12; clicking upgraded 1→2. The button turned the Dark Forest green afterwards.

## Fixes + game-style sign + sounds (2026-12-15)

**Gable gate gap fixed.** The two roof rafters left a V gap at the peak on Meadow and Savanna (the only gable gates). A `GateRidge` piece now fills the peak exactly (45° square, diagonal 0.4/cos30), with the same roof skin.

**Missing right leg during the animation.** The sign's right leg (x ≈ -9.5) counted as a "gate" piece, so it rose late. The sign is now its own group and rises as one piece at 1.55 s, 0.55 s, Back easing. When the old plot sinks, the sign goes with it at 0.05 s. Checked on video: both legs and the frame rise together.

**Sign = copy of the game's plot sign** (from the Biome Map's `Lobby.Plots.PlotN.Sign`, read only):
- Wooden posts with caps, a frame that takes the tier look (Wood → … → Celestial, the game's `Format.tier` names, 13 looks spread over the 20 tiers) and a gold board.
- Sits in front of the plot, left of the gate, turned 20° and tilted back 8°.
- Board shows: Animals paw icon · `slots > next` · price pill.
- Icon pulled straight from the game: `MainHUD.RightMenu.AnimalsButton` image `rbxassetid://114099722960111`. The UIverse kit was not used.
- Slots: tier t = 7+t slots (8 → 27). Price is the game's 5K doubling ($5K at tier 1 … $1.3B at tier 19). Tier 20 shows "27" plus a gold MAX pill.
- ⚠ The game caps at 20 slots (`Rules.MAX_SLOTS`), so tiers 14–20 (21–27 slots) go past the real cap. They need a new cap or a different mapping before going live.
- Button colours are per zone (`SIGN_BUTTON` table) rather than the reference red. It's a one-line change.

**Button only works on the test plot.** All 20 display signs draw the button with `Interactable = false` (checked: clicks hit the board and send nothing). The showcase sign's SurfaceGui is copied into PlayerGui by `PlotUpgradeButton` (the game's Signs pattern). Hover is 1.1× and press 0.94×.
- Bug found: scaling the button itself on a tilted board moved its own hit box, so hover kept going in and out. Fix: the hit box stays still and an inner `Visual` frame scales.
- Changing the mouse cursor icon also restarted hover, so the cursor swap was dropped.
- Testing note: in Play, `user_mouse_input` hits SurfaceGuis about 58 px (the top bar) above where they draw. Don't force a Scriptable camera from execute_luau (Studio resets it).

**Sounds (Audio API: AudioPlayer → Wire → AudioEmitter on `UpgradeShowcase.UpgradeAudio`; listener = Camera).** The server fires a `PlotUpgradeFX("sfx")` cue and the client plays it.
- Press 80736831159506 (UpgradeBought) on click.
- Zone intro at 0.1 s: Thunder 9126082657 for lightning; Bubbles 9125409816 for Reef/Abyss; Fire 103911273184692 for Volcano/Dragon; Wind 110536638811166 for dust/sand/snow/heaven/clouds.
- Build 99963459517796 (Magic Summon) at 1.2 s.
- Land 9113551983 (Boom Thump) + LevelUp 89481514209130 at 3.15 s.
- Picked from the store's "upgrade" search by measuring length and loudness peaks with AudioAnalyzer. Nobody has listened to them yet.
- Checked in Play: all 8 load; one click played Press → Build → Land + LevelUp.

### Follow-up fixes (2026-12-15)
- **Hover grows from the centre, like the game.** The scaling `Visual` layer was anchored top-left, and UIScale grows a frame from its AnchorPoint, so the button grew down and to the right (diagonally). It's now anchored at (0.5, 0.5). Checked: same centre, 1.1× in both directions.
- **Signs use their plot's look.** Legs and frame use the plot's own fence brick and colour (frame 12% darker), caps use the plot's cap colour, and the board's inner border is a dark shade of the fence colour. The tier-based frame looks (Wood → Celestial) were removed.
- **Meadow gate = its fence.** Meadow's fence is a mesh, so its gate fell back to the grass texture (olive) and a red roof. New `skin` on Meadow (brick 74611418599230, tan 236/196/146, caps 214/170/120, 3 studs per tile). `fenceSkin(zn)` now feeds the gable gate (pillars, lintel, roof, ridge), the fence gate posts and the signs. Savanna and the block-fence zones look the same as before.
- **Yellow square removed.** The gold neon ShowcaseSpawn pad is now invisible, can't be collided with and has no decal. It still works as the spawn point.
- Backups: `PlotBuilder_v7.luau`, `UpgradeShowcase_v3.luau`, `PlotTiers_upg3_backup.rbxlx`.

## Lessons learned (plot tiers + upgrade)
**Workflow**
- Change a module: edit the `.luau` file, **close the place**, inject it into the rbxlx (find `<string name="Name">X</string>`, go back to the `<Item class="ModuleScript"`, swap the `Source` CDATA), reopen, run the builder / `setup()`, save. Or, for small edits, find/replace `mod.Source` live in Studio, then compare a checksum (`h=(h*31+byte)%2147483647`) against the file so the two never drift.
- After any edit to a file, re-inject it **before** the final save. A fix that was only patched live into a Play session is lost when Play stops.
- `save_place` returns **Busy** while a playtest runs. Stop only your own playtest; if the user started one, the last Edit-mode save already holds everything.
- The studio_id changes after every close/open; call `list_roblox_studios` again.

**Testing in Play**
- `user_mouse_input` hits **SurfaceGuis ~58 px (the top bar) above where they draw**. Project the button with `WorldToViewportPoint`, then send y − 56. A click that lands shows `gp=true` on `UserInputService.InputBegan`.
- Don't force a Scriptable camera from `execute_luau`: Studio resets the camera type after each call, so what renders and where clicks hit drift apart. Move the character in front of the target and use the normal camera.
- The simulated cursor jumps back to the real cursor after the action, so hover only holds during the action list. Read hover state inside the same action list (with a `wait`) or log it with `Changed`.
- Debug hover by logging `MouseEnter`/`MouseLeave`/`MouseMoved` on every GuiObject, and sweep the cursor across a grid to map where the hit area really is.
- The showcase drops a `JumpTo` set during its 0.8 s cooldown; wait more than 1 s between jumps in test loops.
- Check timing and looks from a `video_capture` contact sheet: `ffmpeg -vf "fps=4,scale=640:-1,tile=4x4"`.

**SurfaceGui buttons**
- A SurfaceGui button only takes clicks from **PlayerGui** (clone the SignGui with `Adornee = board`, disable the original), the same pattern as the game's `Client.Features.Plots.Signs`.
- **Never scale the hit object.** A UIScale on the button itself moves its hit box on a tilted board, so hover goes in and out. Scale an inner `Visual` frame (Interactable = false) and keep the button still.
- **UIScale grows a frame from its AnchorPoint.** Use AnchorPoint (0.5, 0.5) with Position (0.5, 0.5), or it grows toward one corner (the "diagonal" look).
- Changing `UserInputService.MouseIcon` on MouseEnter restarts the hover test (flicker). Skip the cursor swap on 3D buttons.
- Display-only copies: `Interactable = false` on the button; checked that clicks hit the board and send nothing.

**Building**
- A gable roof made of two rotated rafters leaves a V notch at the peak. Fill it with a 45° square whose diagonal is 0.4/cos30 (rafter 0.8 thick, 30° pitch).
- Zones with a **mesh fence** (Meadow) have no brick to copy. Give them a `skin` (brick texture, tint, cap tint, studs per tile) and route every fence-like part (gate, gate posts, sign) through `fenceSkin(zn)` so the gate and sign match the fence.
- In the upgrade animation, give the sign its **own riser group** checked before the gate test, or parts near the gate (the sign's right leg) get counted as gate and rise late.
- A visible SpawnLocation reads as a "yellow square" on the map: Transparency 1, CanCollide false, no decal.

**Audio (best practice)**
- AudioPlayer (Asset) → Wire → AudioEmitter on a part, plus `SoundService.DefaultListenerLocation = Enum.ListenerLocation.Camera` (the enum is `ListenerLocation`, not `AudioListenerLocation`; a pcall hid that mistake).
- `AudioEmitter:SetDistanceAttenuation({[0]=1,[70]=1,[220]=0})` for range.
- Pick store sounds by measuring with AudioAnalyzer (length, RMS peak time); then *listen* before shipping.
- Server fires a cue event → the client plays `TimePosition = 0; Play()`. Log `IsPlaying` changes to check the order.

**Game data (read from the Biome Map)**
- Plot slots: `Rules.BASE_SLOTS 8`, `MAX_SLOTS 20`, prices from 5K doubling; `ReplicatedStorage.Plots.PlotN` attributes Slots / MaxSlots / NextSlotPrice / OwnerUserId; remote `BuyFarmSlot`.
- Animals icon = `rbxassetid://114099722960111` (`MainHUD.RightMenu.AnimalsButton`).
- Our 20 tiers go up to 27 slots, past the game's cap of 20. Decide on the cap or the mapping before wiring this into the game.
