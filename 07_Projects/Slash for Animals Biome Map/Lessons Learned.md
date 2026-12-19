# Lessons Learned - Slash for Animals Biome Map
Everything learned building the lobby, zones 1-16 and the sky (2026-12-08). Read this **with** the [[Biome Map Art Recipe]] before touching the map.

Related: [[Biome Map Art Recipe]] · [[Zone Tracker]] · [[World Building MOC]]

---

## 1. What the user wants (taste + rules)
| The user said | What it means in practice |
|---|---|
| "your map art is incredible... keep making this same art" | Never change the studded-voxel style or the method; only palette, props and mood change per biome |
| Zones "shouldn't be that big" | Every zone is **250 studs** long |
| Players stay in a lobby with 6 plots, "limited by a line to slash" | Players never enter the canyon; they slash from the yellow line |
| "the yellow line should not exceed the wall" | Orange strip only between the canyon walls (x -60..60), walls flush with it, perfectly **symmetrical** |
| "there should be a canyon, not same level" | Lobby high, canyon floor far below (52-stud drop) |
| "raise the biome walls higher than the yellow line... just the walls" | Walls stand **+40 above the line** (55 was too much: "slightly lower") |
| "close the map from the sides, no void" | Every zone + the lobby has outer **side cliffs**; nothing open on the sides |
| "map smaller from the sides" | Map edge at **abs(x) 200** |
| Plots "closer to each other", "push forward", "walls near the plots" | Tight lobby: plots 62 apart, no middle gap, back/side cliffs right behind the upgrade room |
| Space for "shop and upgrade wheels" | Keep the open strip between spawn and line empty (another dev builds them) |
| Upgrade 8 -> 20 animals | Each plot keeps an invisible `UpgradeArea` (now 60 x 64, "medium room") |
| "each zone walls should be different and not blend" | Every zone gets its **own cliff colour family**, clearly unlike its neighbours |
| "subtle weather... subtle but beautiful" | Local particle weather per zone, low rates, gentle |
| "props should be seen on top of the wall, not very far" / "turn to face the canyon" / "absolute side" | Landmark pads **hug the canyon rim**, big buildings at the very edge, **all fronts face the canyon** |
| "make all mini caves symmetrical to the one in front of them" | Caves come in **facing pairs** at the same z (Cave1<->4, 2<->5, 3<->6) - animals run across |
| "volcano should be impressive to the eye" | Hero landmarks must be **huge from the lobby** (volcano 122 tall), glowing, with motion (smoke, embers) |
| "it should have sand blizzard as visual" | When the user names a weather effect, make it clearly visible (not the default subtle) but keep the canyon readable |
| "we need game optimized for phone so remove those small particles" | **No tiny-speck particle emitters** (snowflakes, ash, spray, motes, sand grains, floor embers). Weather = a few big soft clouds/fog/haze only; keep total live particles low (map was ~6,600, now ~1,800). Landmark fire effects (crater, lavafall sparks, temple flame) and Meadow leaves stay |
| "remove these from the ground those colors it should be clean green... in all zones" (2026-12-11) | **No coloured Specks textures on floors.** All 14,459 `Specks` Textures removed map-wide; ground = Base + patches only. New zones: skip the Specks layer |
| "make the green leaves go down more on the wall, the wall looks dull" (2026-12-11) | All 6,282 `Walls.Drip` parts lengthened +3..9 (1 in 4: +10..16), clamped above lower ledges (attr `OrigSizeY`). Meadow rim texture swapped to a deep-lip version (`Biome Map/deep_lip.py`, id 121729557448234, attr `OrigTexture`). New zones: drips 5-20 long |
| "push plots slightly back for more space" (2026-12-11) | Lobby plots, BackCliff and BackWall moved 10 studs back (-z); back TopCells grown to z -81, side barriers lengthened |
| "better lava and water and leaves, use the vfx pack; shadow realm should have shadow fog" (2026-12-11) | Jungle waterfalls + Volcano lavafalls = vault 12-beam stylized waterfall (`ServerStorage.ZoneTemplates.FallBeams`, source `Biome Map/vfx/fall_beams.lua`; water = B + celeste gradients, lava = L + warm-tinted foam layers); old slabs Transparency 1 (attr `OrigTransparency`). **Beam width follows the attachment's Y axis**: Y along the wall, X out of the wall (curve). Foam spray (vault foam 71442436964949) / lava splash (pack 247236503) at the feet. Shadow Realm `Aura.ShadowFloorFog`: pack Fog 2 flipbook 114486438983624, near-black LE 0 layer + violet rim, ZOffset 6-7 so puffs don't clip the floor; old ShadowFog emitters disabled. Leaves: kept the voxel leaf (pack leaves are outlined cartoons, clash), Meadow + autumn layer, new LeafBoxes in Dark Forest + Jungle. Dark Forest fog x0.7 as a trade. Map ~2,355 live particles |
| "water flow too contrast, should be light blue; volcano thicker, not water texture; shadow realm too dark, players must see animals" (2026-12-11) | Water beams: light-blue gradients at Brightness 1.6, overlayblack nearly off, no deep navy. Lava: NOT the water stack: 3 slow beams from pack Golden Lava-01 textures (12781828706 solid body 18-22 wide orange-red, LE 0.2; core 9-11 orange 45% transp; 12781780964 dark crust cells on top, LE 0), speed ~0.2-0.3. Shadow floor fog transparency ~0.62-0.78: fog must never hide animals |
| "shadow realm fog less dark and more realistic, not cartoonish" (2026-12-11) | Fog = soft featureless textures, no curly flipbooks: vault Smoke and Clouds `9345352897` "Mist Particle" (grey-violet 120,100,145, transp 0.72, size 26-58) over `132732458998500` soft dark smoke (46,30,62, transp 0.82); life 12-16, slow drift, LE 0, LightInfluence 0.35. User approved lava + water ("perfect") |
| "ground of all zones only props and one unified colour, remove the different colours" (2026-12-11) | All 20 `Ground.Patches` folders (3,268 parts) moved to `ServerStorage.RemovedPatches.<Zone>`; 2,483 terrace/hill/side-cliff `Base` Top textures set to the zone's FloorCells texture (attr `OrigTexture`); 9 leftover speck "Texture"s deleted. New zones: **no floor patches, one floor texture per zone**, variety comes from props only |
| "remove colorful specks from walls" (2026-12-11) | Wall/rim textures regenerated per zone with NO `extras` (`Biome Map/clean_walls.py`, same seeds; old->new ids in `clean_walls/swap_ids.json`, attr `FleckTexture` holds the old id). New zones: `extras: []` |
| "blossom tree leaves way more beautiful, more realistic, more leaves there and in meadow" (2026-12-11) | Sakura petals = zone13 `sakura_petal_flip` 85498699167415 (3D tumbling petal, Grid4x4 Loop, 5-13 fps, LightInfluence .75, LE .05); flower icons only as accents (rate 1.2). `AncientRuins.Weather.PetalRain` boxes over canyon + plateaus. Leaves = `zone01/leaf_flipbook.py` (green 136377334275629, autumn 70601485797312) in Meadow, Dark Forest, Jungle; no more pixel leaf 
| "leaves look like they are spawning and cartoonish" (2026-12-11) | Leaves v2: muted natural greens, darker rim, mottling, autumn blemishes, 95% alpha (green 85870162804954, autumn 133843971535918); size 1.0 +/-0.35; **Transparency 1 -> 0 over the first 12% and back to 1 in the last 15%** so particles never pop; LightInfluence 1, LE 0; emit downward, slow. Every ambient particle needs a fade-in |
| "celestial heaven light heavenly vfx; tone down shadow realm, too dark" (2026-12-11) | `CelestialHeaven.Heavenly`: 6 FaceCamera god-ray Beams (`zone_celestial_vfx/heaven_textures.py` shaft 86084563378394, transp .6-.68, LE 1) + rising gold orb motes (78435466121992, size 1.3-1.7, never specks) + floor Mist 9345352897 at .66. Edit-mode daylight washes additive FX out: judge them stronger than looks right. Shadow Realm: WorldLight `SHADOW.V` lightened (Density .3, Haze .9, Contrast .1, Brightness 2.2, brighter Ambient); ShadowFog_ rate x.55 (attr OrigRate) and 35% more transparent |
| "i dont want water in desert dunes" | No water props or water textures in the desert (oasis swapped for a dry palm grove) |
| "too many props in the sides" | Side-cliff trees + plateau groves at ~60% of the old density (zone 10: ~60 grove trees, ~33 side trees) |
| A prop "blocking the cave where the animals go in" | Keep the canyon floor clear between each cave pair (±12 studs of the pair's z) |
| "add beauty more in vfx" | Richer leaves/glows only where the user points; phone budget still applies |
| "graveyard should be really cool and gothic" | Add-on gothic pack (cathedral hero, weeping angels, gargoyle pillars, spiked fences on the rim, candelabras) on top of the base pack |
| Ancient Ruins: "only two big sakuras... symmetric" | Exactly two blossom trees mirrored at the zone middle (z 3187, x ±102) over the middle cave pair; petals fall INTO the canyon |
| Shadow Realm is "my favourite... the coolest" | Strongest mood of the map: violet aura overlay, curtains/wisps/fog, portal vortex, sky beam, creature statues with glowing eyes |
| "trim excess trees people won't see... I shouldn't notice it" | Cull only props hidden from the lobby/line view (raycast from viewpoints); keep them in ServerStorage to restore |
| Black hole in the sky (tried 3D, skybox, ray-traced) -> "remove black hole it didn't work" | **Dropped for good. Never re-propose it.** |
| Creator Store skies "didn't show" / "didn't like nothing" | Use our own painted skies, driven by WorldLight |
| "sunset similar vibe golden hour that gradually goes dark towards shadow realm" | The sky journey (recipe section 6): golden at the lobby -> night at Shadow Realm. User: "perfect" |
| "more clouds and sun is pixelated" | Clouds Cover 0.67 (0.78 = grey overcast), own 1024 px sun texture |
| Stays original | Original voxel designs only, no Toolbox/downloads, no copying a real game's assets |
| "they look none like the one we made" (plot tiers v1, 2026-12-14) | A plot = **fence ring + upgrade sign only**, no floor, no buildings or props inside. Tiers change the fence style (wood -> glowing). See [[Plot Style References]] |

**How the user gives feedback:** short messages + screenshots, often small iterative nudges ("slightly", "a bit more"). Make the change, screenshot it from the player's view, save, and confirm in plain words. Ask only when a request conflicts with an earlier one (e.g. walls closer vs upgrade room) - offer 2-3 options with a recommendation.

## 2. Workflow that works
1. Textures (Python generator) -> contact sheet -> `upload_image` from a localhost server (stop it after).
2. Props in headless Blender (voxel_kit) -> **look at the preview** and fix (squat pines, hidden snow) before the user imports.
3. The user imports the GLB (Studio Import button) -> `workspace.Scene` -> move `_Node`s to `ServerStorage.<Zone>Assets`.
4. Build the shape inline while waiting for the import (order in the recipe, section 5d).
5. Dress: pads at the rim first, then groves / floor / ledge / side-cliff trees.
6. Check every landmark **head-on from the canyon** (camera x ~0, y ~95, at the landmark's z).
7. `save_place`, then update Zone Tracker, recipe values, Session Log.

## 3. Technical traps (and fixes)
- **Edit mode only:** `execute_luau` on Edit fails while the user is play-testing ("Edit datamodel is not available in Play mode") -> ask them to stop the test.
- **Studio restarts change the `studio_id`** -> call `list_roblox_studios` again.
- **Camera lock:** screenshots can leave `CurrentCamera.CameraType = Scriptable`, which can survive a reopen and stops the user's camera turning. Reset to **`Fixed`** (Edit-mode default) after every capture. `Custom` is wrong in Edit mode.
- **Screenshots time out** from high/far cameras -> use low, close cameras; stop the background task and retry closer.
- **Particles** don't show in a capture taken right after creating them -> `:Emit()` then wait a few seconds.
- **Dark colours read navy** under the blue sky (zone 2 walls). Use saturated mid tones and darken with `Texture.Color3` tint instead.
- **Fog too transparent = invisible:** peak transparency ~0.58-0.72, not 0.82+.
- **MeshPart.Size is local** -> world X half-extent = `abs(Right.X)*Size.X/2 + abs(Look.X)*Size.Z/2`.
- **Facing:** voxel_kit props face their **LookVector** (`CFrame.lookAt(pos, pos + (-side,0,0))`). Windmill reads from both sides. Don't trust the old "+Z front" note - verify by screenshot.
- **Moving/clipping terrain leaves bare tops** (no Top texture) -> run the exposed-top scan and add Base + Specks.
- **Moving pads:** lower terrace cells poking through the pad top, clear grove props on the new footprint, extend the pad bottom down (y 48) so it sits in the wall.
- **Raising walls:** stretch `T1_`/`End1_` non-rim parts and `PlateauFill` upward; move rims, T2, Shelves, Terraces, landmarks, groves, ledge props. Floor, caves, floor props, biome lines stay.
- **Shelves copied from a raised zone are already raised** - don't raise them twice.
- **Blender preview path:** give `vk.finish` an **absolute** out dir, or the preview lands in `C:\props`.
- **HttpService to localhost is blocked** once the place is saved to Roblox -> send code inline.
- **Imports can silently not arrive** (the witchy pack) -> always check `workspace` for `Scene` and tell the user which pack is missing.
- **Two imports at once** both land as `workspace.Scene`; tell them apart by a known child (e.g. `WitchHut_Node`).
- **Luau has no `math.hypot`** - use `math.sqrt(dx*dx+dz*dz)`.
- **One MeshPart max 20k tris**: shrink the voxel model and scale it up in Studio (non-uniform scale is fine for a cone).
- **Studio camera looking +Z: world +X is on the LEFT of the screenshot.**
- **Only ONE script may own Lighting**: two scripts writing Lighting fight each frame. `WorldLight` owns it; the old ShadowAura sits disabled in `ServerStorage.OldScripts`.
- **A Sky must exist in Lighting** for WorldLight to swap faces (it looks it up once at start). Store/test skies that are only in edit, not saved, never show in play.
- **Sun below the horizon dims the whole custom skybox** (hard switch near 0 deg elevation). Painted night skies still read; plan for it.
- **Sun direction**: ClockTime + GeographicLatitude from a measured table (recipe 6). Above 24 deg it sits exactly down the canyon (+z); lower it swings up to 24 deg sideways.
- **SkyboxBk is the +z face** (down the canyon) - verified.
- **Stock sun texture looks pixelated** when SunAngularSize is raised: use our own 1024 px sun (`sky/sun_art.py`), black edges (it's drawn additively).
- **Clouds.Cover > ~0.7 = flat grey overcast** that hides the sun.
- **Fresh uploads take ~10 s to appear** in edit; wait before judging a capture. Upload can return HTTP 500 - just retry.
- **Preview a client lighting script in edit**: clone its source into a ModuleScript, replace `RunService.RenderStepped:Connect(` with `local _ = (`, append `return _G.__worldLightAt`, require it and call it with a z. Call it with 0 afterwards to restore the lobby look.
- **Blank grey captures** (only the view cube) = Studio viewport hidden/minimized or a script tab in front; check values in a playtest instead or ask the user to show the viewport.
- **Particle budget audit**: sum Rate x avg Lifetime over enabled emitters; emitters keep `OrigRate`/`OrigSize` attributes after trims.
- **3D objects far away vanish in Atmosphere haze** beyond ~300 studs; sky features belong in the skybox, not in workspace.
- **Safety:** temp files in the scratchpad, no `rm -f` in home, uploads are permanent assets on the user's account.

## 4. Open items
- ~~Witchy pack~~ placed 2026-12-08 (recipe 5f).
- ~~Zones 9-20~~ all built (map complete, 2026-12-08). Not yet checked under the night lighting in a playtest (pale Celestial walls may glare).
- Check a thin bright line seen on the canyon floor at a low sun.

## 5. Plot tiers + upgrade (2026-12-15)
Full notes and file paths are in [[Plot Upgrade Tiers]] ("Files" and "Lessons learned"). The short version:
- Place file: `/Users/bayamohamed/Documents/PlotTiers/studio/PlotTiers.rbxlx`. The Biome Map is read-only for that work.
- `user_mouse_input` hits SurfaceGuis ~58 px above where they draw. Don't force a Scriptable camera from execute_luau.
- SurfaceGui buttons: clone into PlayerGui with an Adornee; scale an inner Visual frame (not the button) with a centred AnchorPoint.
- Audio: AudioPlayer → Wire → AudioEmitter + `DefaultListenerLocation = Enum.ListenerLocation.Camera`.
- Re-inject edited `.luau` files into the rbxlx before the final save; `save_place` is Busy during a playtest.


## 6. Meditation areas (2026-12-15)
Full notes are in [[Meditation Areas]]. Key lessons:
- Once a place is published, localhost HTTP is blocked. Paste sources inline as long strings instead.
- Open Cloud Model and Animation uploads work once the user has approved the source folder.
- R15 rest joints are world-aligned. Author poses as aim targets, then bake densely with Linear easing.
- BillboardGuis don't render inside a ScreenGui or Folder. Parent them to the HRP. `screen_capture` skips AlwaysOnTop billboards.
- Client per-frame idle motion overrides server tweens. Skip models flagged `Leaving`.
- v2 feedback (user): every tier must have its own personality and components, not a recolour. Meditation needs its own upgrade animation and sounds, not the plot ones. The pose should be a stoic samurai seiza. The HUD must match the reference pixel for pixel, so sample colours from frames and measure sizes in reference points.
- Vault `voxel_kit` colours are 0-255: a 0-1 tuple turns almost black, and Roblox multiplies vertex colour into neon parts.
- Each Open Cloud upload is capped at 20 MB, so split large GLB packs.
- v3 feedback: a seated player must read clearly, so keep a generous clearance box and check it in Blender. Upgrade buttons are floor pads with the native ProximityPrompt, as in the reference. Upgrades pop up from the ground like the plots. No yellow flash on x2. Calm ambient audio while meditating. Pack many scripts into an rbxmx Model upload to install them.
- **Roblox GLB import turns meshes 180° about Y.** If a design depends on which way a piece faces, compare the Studio front with the Blender render before shipping. Symmetric pieces hide the flip. Fix it with a per-piece `CFrame.Angles(0, math.pi, 0)` after positioning.
- v5 auras (place version 22): a client LocalScript draws an aura for any character with an `AuraTier` attribute. It is local only, under `workspace.CurrentCamera`. Details are in [[Meditation Areas]].
- SurfaceGui ImageLabels have no additive blending.
  - Black-background textures (alpha RGB or L) show as dark squares on plates.
  - Use LA or RGBA textures on plates. Use black-background textures only on LightEmission 1 particles.
- Aura colours must contrast with the shrine itself. Same colour on same colour washes out. Fix it with a deeper per-theme colour and a dark underlay under the sigil.
- No solid black shapes behind the player. The user read the black eclipse disc as "something off". A glowing core (bright soft glow over a turning vortex or sun) works.
- HRP.LookVector is -Z. To place things behind the body, rotate the frame by π about Y and use negative z. Keep them inside the shrine clearance box so shrine walls don't hide them.
- Particle ZOffset < 0 keeps particles drawing behind the body, which protects the visibility rule.
- `_G` in game scripts can't be read from execute_luau (separate VM). Test with visuals and attributes. A Server execute `_G` helper persists between Server calls in the same Play session.



## Meadow Farm animals (2026-12-15)
- Studded box-rig colours must be light (pack-level values); the renderer darkens mid-tones.
- Studio rewrites a local .rbxlx on close: only edit the file while the place is closed.
- Details: [[Meadow Farm Animals Build]]

## Dark Forest animals (2026-12-15)
- Rear-up / handstand clips: offset root_loc so the planted feet stay on the ground (rotations are world-space around bone heads).
- Roblox shows ~31 Highlights at once; past that, enable outlines by distance.
- Details: [[Dark Forest Animals Build]]

## Voxel pets v2 (2026-12-15)
- v1 box-rig animals were "voxel" but too coarse next to the reference pets. Study the user's clips frame by frame **before** modelling, not only when writing the roster.
- Fine voxels (0.25 stud) plus greedy merge plus tone noise give the clip-2 look at about 600 Parts per pet. Roblox `Studs` surfaces are fixed at 1 stud, so finer studs need an uploaded tile image.
- Details: [[Animal Clips Style Study]]
