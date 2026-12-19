---
tags: [slash-for-animals, eggs, voxel, lihfolk, brick-pipeline]
date: 2026-12-17
status: in the Animals place (saved)
---
# Zone Eggs

One egg per zone (20), **zone-based like the [[Plot Upgrade Tiers]]**: every egg wears its zone's colours, a zone marking and a zone ornament, and sits in a themed nest. They are built in the **Animals** place (cloud placeId 111291586162554), never in the UI place or the Biome Map. Method: [[lihfolk-stud-voxel]] brick pipeline, props path (`bld.Grid`), studs on every brick.

Related: [[Zone Tracker]] · [[Animal Roster Proposal]] · [[Brick Pipeline Animals]] · [[Lessons Learned]]

## Reference videos (user, 2026-12-17)
Frames in `refs/eggs/`.

**Video 1, "Eggs Animation"** (https://vt.tiktok.com/ZSGHPrKeB/, 22.7 s). Contact sheet: `refs/eggs/video1_volcano_egg_hatch_sheet.jpg`.
- A big **Volcano Egg** (about 2 players tall) sits in a **dark rocky nest**.
- Look: black faceted rock plates that stand proud, red lava seams between them, orange spikes on the sides, a few gold studs, and a crown of black rocks on top.
- Above it: the name ("Volcano Egg"), the rarity ("Divine") and a green HP bar (2500/2500): the egg is hit until it opens.
- Hatch sequence, in order:
  1. The egg flashes white and pulses bigger.
  2. Its silhouette alternates black and white.
  3. The view zooms out to a smoky vortex and a black hole with a ring of dots.
  4. The scene greys out.
  5. A burst of black and white sparkles swirls.
  6. The creature appears: Lava Wyrm, Divine, $1.25K/s, with "I made it!".
- **Later:** this hatch animation is a separate step ("firstly make the eggs").

**Video 2, "Did I cook with the egg design"** (https://vt.tiktok.com/ZSGHP942L/, 13.6 s). Contact sheet: `refs/eggs/video2_20_voxel_eggs_sheet.jpg`.
- **20 numbered voxel eggs**, one per zone: 01 Woodland, 03 Desert Relic, 05 Frostbound, 06 Magma, 07 Abyssal, 08 Primal, 09 Cosmic, 10 Sakura, 11 Titan, 12 Aether, 14 Mystic Grove, 15 Thunderstorm, 16 Royal Crystal, 17 Mechanical, 18 Shadow, 19 Solar, 20 Primordial Chaos.
- Each egg has:
  - a voxel shell in its theme colours with markings;
  - an **ornament on top** that hints at its creature (antlers for Woodland, crowns, horns, a halo, crystals);
  - orbit rings and floating voxel bits;
  - a label "NN NAME EGG" with the creature it hatches ("Woodland Guardian", "Primordial Chaos").
- **Taken from it:** the numbering, one theme per zone, the top ornaments and the zone markings.
- **Not taken:** the floating specks. The phone rule in [[Lessons Learned]] forbids tiny-speck particles.

## Design (one per zone)
| # | Egg | Shell + marking | Ornament | Nest |
|---|---|---|---|---|
| 1 | Meadow | cream, grass skirt, pink/yellow flower spots | leaf ring with daisies, wheat stalks | hay ring |
| 2 | Dark Forest | moss green, bark streaks, wisp spots | antlers with leaf tips (video 2's Woodland) | twig ring + mushrooms |
| 3 | Savanna | gold, hyena spots | wildebeest horns, dark mane tuft | dry grass ring |
| 4 | Frozen Tundra | ice blue, frost cracks, snow cap | ice-spike crown | snow blocks |
| 5 | Ocean Reef | turquoise, coral bands, bubbles, starfish | coral branches | sand, shells, seaweed |
| 6 | Volcano Island | black proud plates, lava seams (video 1) | black rock crown, orange side spikes | basalt rocks, lava cracks |
| 7 | Desert Dunes | sand, rattlesnake diamonds, gold band | oryx horns, gold crown | sandstone blocks |
| 8 | Jungle Canopy | green, macaw red/yellow/blue bands | jungle leaf fan, macaw feathers | vine ring, roots |
| 9 | Misty Swamp | murky green, mud drips | glowing mushroom cluster | mud, cattail reeds |
| 10 | Mountain Peaks | grey stone strata, snow cap | ibex ridged horns | rocks with snow |
| 11 | Crystal Caves | amethyst facets | glowing crystal cluster | geode rocks + crystals |
| 12 | Haunted Graveyard | teal-grey, cracks, ghost band | iron gothic crown, ghost lantern (glow inside the cage) | gravestones |
| 13 | Ancient Ruins | rose sandstone, gold runes, petals | sakura branch | sandstone ring, ivy |
| 14 | Deep Abyss | navy, cyan light spots | angler lure (glow) | vent rocks, tube worms, kelp |
| 15 | Thunder Highlands | storm slate, lightning zigzags | storm cloud + 3 bolts | stones + standing stones |
| 16 | Shadow Realm | void purple, violet runes, two eyes | shadow horns, violet tips | obsidian spikes |
| 17 | Dragon Peaks | crimson scales, gold flecks | bone horns, gold back ridge | gold coin hoard + gems |
| 18 | Celestial Heaven | pearl, gold bands, stars | glowing halo, small wings | cloud |
| 19 | Sky Kingdom | azure, cloud swirls | feathered wings, gold crown + gems | floating island chunk |
| 20 | Mythic Realm | teal with aurora bands | phoenix flame fan, gold crown | stone disc, glowing rune circle, crystals |

Zones 14-20 keep the same themes as the 7 smooth display eggs in the UI place's Sell shop (Abyss, Thunder, Shadow, Dragon, Celestial, Sky, Mythic).

## Files
- Builder: `~/Documents/Animals/eggs/zone_eggs_brick.py`. Run `Blender -b --factory-startup --python zone_eggs_brick.py -- render <Egg>`.
- Output: `out_EggNN_<Name>/` with `EggNN_<Name>_rig.glb` and `render/*_tex.png`. Contact sheet: `eggs_v1.jpg`; fix pass: `eggs_fix1.jpg`.
- Size:
  - Grid 30 × 48 × 30 fine bricks; R = 6, so 0.42 studs per brick.
  - The egg is 22 bricks tall, about 9 studs.
  - The whole piece with nest and ornament is up to about 20 studs.
- Cost: 2.7k-6.2k triangles per egg, one mesh plus one glow mesh where glow is used. Phone-safe.
- Glow only inside shaped pieces: mushroom caps, crystals, lantern core, lure bulb, halo, rune circle. Lava, lightning and runes are solid bright bricks.

## Lessons
- `fshape` masks receive the whole 3D grid, but colour functions receive flat lists. Wrap masks that compare against a point list (Voronoi seams, leaves) in `flat()`.
- Video 1's plates read only when the seams are **recessed** (`shell(..., recess=...)`) and bright. Thin flat seams disappear.

## In Studio (2026-12-17)
- **Upload:** the user approved it and added `~/Documents/Animals/eggs` to the MCP upload folders. All 20 GLBs went up as Model assets through Open Cloud and passed moderation. The IDs are in `~/Documents/Animals/eggs/asset_ids.txt` (Egg01 Meadow 94464055442303 ... Egg20 Mythic 111889141740154).
- **Placed** in the **Animals** place, in `workspace.ZoneEggs`:
  - Two rows of 10 facing the spawn (+Z): eggs 1-10 at z -40 and eggs 11-20 at z -66, x -81..81, 18 studs apart, with each egg's bottom on the baseplate.
  - Attributes: Zone, Title, AssetId, Style = brick.
  - Each egg is one MeshPart `root`. Glow eggs also have `root_glow2`, set to Neon in the zone's glow colour, plus an invisible `RootPart`.
  - Heights are 11-17 studs including the ornament.
- **Label:** a BillboardGui `NameTag` in **studs** (14 × 3.6), e.g. "03 SAVANNA EGG / Zone 3". A pixel-sized tag stacked into a mess when seen from far away.
- Screenshot check in Studio. Saved to Roblox.

## Next
1. Polish the Dragon egg's scales (they still read as rows).
2. Idle motion: a slow bob or glow pulse, client-side, phone-safe.
3. The hatch sequence from video 1, when the user asks for it.

## In the Sell shop (UI place, 2026-12-17)
- The 7 high-tier eggs in the UI place's `ReplicatedStorage.ZoneEggs` (Abyss, Thunder, Shadow, Dragon, Celestial, Sky, Mythic) were replaced by these brick eggs, loaded from the same asset IDs. They keep the old Zone, Title and Accent attributes, plus Style = brick and AssetId. The old smooth eggs are kept in `ServerStorage.ZoneEggs_smooth`.
- `build/Stalls.luau` `displayEgg(..., h)`: each egg is sized to its slot height (shelf 2.9 studs, counter Mythic 3.2) and sits in its own nest, so there are no pedestals. The client (`Shopkeepers`) turns it slowly; `Float = 0` means it doesn't bob. The name plates are unchanged.
- Rebuilt only the shelf in Studio and saved the UI place as version 23.
- Follow-up: the user asked to remove the name plates and make the eggs bigger. All 7 plates were removed. The shelf eggs went from 2.9 to 3.5 studs and Mythic to 3.7. The Sell stall's top shelf was raised from 12 to 12.4 (`shelfY` in the SellShop definition; the Sword Shop is unchanged). UI version 24.
