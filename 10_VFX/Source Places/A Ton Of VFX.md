---
tags: [vfx, roblox, source-place, free-models]
added: 2026-12-10
source: "Downloads\\A Ton Of VFX.rbxl (copied here as A Ton Of VFX.rbxl)"
---
# A Ton Of VFX (source place)
A grab-bag of Roblox free-model effects in one place file: **8,431 ParticleEmitters, 653 Beams, 46 Trails, 141 scripts**. Copy effects out of it; don't build in it.

## Safety scan (2026-12-10): clean
All 141 scripts checked for `require(<id>)`, `require(var)`, `loadstring`, `getfenv/setfenv`, HttpService/HttpGet/PostAsync, InsertService, MarketplaceService, TeleportService, `Kick(`, BanAsync, SetCore, DataStore, `string.char`, `.reverse`, escaped `\ddd` strings, long hex strings, lines over 400 chars: **0 hits**. ServerScriptService is empty.
The scripts are plain free-model helpers (`Emit` on a loop, `GrowScript`, tween spheres). The `Rainbow Star Periastron` tool has a 30 KB `Server` script with damage code: **don't copy its scripts into a game**, take only its emitters.

## Textures
[[A Ton Of VFX - textures.tsv]] (**grep it by ID or name, don't open the whole 106 KB file**): 1,328 texture IDs, sorted by how often they're used, with class, flipbook grid and an example path.
- **716 are NEW** (not anywhere in the vault library). 612 were already in the library.
- To use one: `rbxassetid://<ID>`. The example path tells you where to see it in the place.

## What's inside (Workspace)
- **`VFX.Folder`** (910 emitters, 344 beams): the main anime-combat pile. Kaioken / SSJ / SSJ2 / SSJ3 / SSJG charge, Pure Majin, Omni, Mystic auras; Hit, BasicHit, Sword Hits, Slashes, Parry burst, guard break, Blocked, Block Break / Slash / Punch / HEAVY Punch "Genshin" packs; GiganticCrush, GigChain, Hiken, FireballJutsu, HealAoe; DarkOrbSkill, Dark Hole, Orb, Tech Sphere, Silva orbs2; Meteor, Meteor Spawn; Light Beam, Light Slash, Normal Light Beam; Jajanken Rock/Paper/Scissors; Electrocuted; Hit Effect [Kit]; ice body parts; Pheonix Slash/Punch; Diable Jambe; Buso; spiral and inward-shockwave mesh rings.
- **`VFX.vfx`**: Cero_FREE (16 beams), DarknessBallPart, AuraVFX, SasukeCurseAura, WindAwakening, FireVortexVFX, FLAME PILLAR, Fire fist.
- **`VFX`** loose models: many `Aura` rigs (one has 441 emitters), Tie Zombiee (death explode), Jump Trail Pack.
- **`SteaveTech MaterialService Texture Pack V1.6`**: MaterialVariants (tile, wood, ground, brick...) plus `Particle Pack`: ReiAkaris pack (water/steam/black hole), Golden Particle Pack, POF:RE AURA Blue Heat, water-based pack.
- Loose parts named by colour/type (Fire, Smoke, Sparks, Blood, Steam, Hearts, strobe...): old-style simple emitters, mostly not useful.

## Good starting points for Convergence (purple orb)
Cero_FREE, DarkOrbSkill, DarknessBallPart, Dark Hole, Tech Sphere, Silva orbs2, the `Red` / `Purple` parts in `VFX.Folder`, ReiAkaris `04 - BLACK HOLE`, Electrocuted (crackle), Meteor (travel + impact), GiganticCrush (ground hit).
