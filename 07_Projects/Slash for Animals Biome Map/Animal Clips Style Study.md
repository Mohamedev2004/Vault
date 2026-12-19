# Animal Clips Style Study (the 9 reference TikToks)

Studied frame by frame on 2026-12-15: dense frame sheets in `refs/animal_clips/study/` (`cN_study_*.jpg`). First contact sheets are in `refs/animal_clips/`. This study drives the **v2 voxel pets** ([[Voxel Pets v2]]): see [[Meadow Farm Animals Build]] and [[Dark Forest Animals Build]]. Roster: [[Animal Roster Proposal]].

## Clip by clip
| # | Creator | What it shows | What we take |
|---|---|---|---|
| 1 | @townstoryhuss | 13 voxel monsters "made by Claude in Blender", rigged, each with idle/walk/attack on a pale green turntable | Our pipeline already matches: box rig in Blender, 3 clips per creature, one accent colour |
| 2 | @pewburtpvb | **19 animated pets** (corgi, frog, capybara, hamster, duck, penguin, axolotl, koala, seal pup, red panda, bunny, owl, piglet, sloth, raccoon, arctic fox, sea turtle, hedgehog, baby dragon) | **The main target look**: see the rules below |
| 3 | @elfpy_ | Sakurayu sakura dragon: hundreds of small layered petals/scales, gold trim, full showcase scene with a name card | Layering and trim make the "wow" for top tiers. Showcase scenes sell a pet |
| 4 | @elfpy_ | Ocean serpent dragon: segmented sine-wave body, glowing fins and frills, bubbles | Segmented bodies plus a travelling wave. Glow is for later mutations/rarities |
| 5 | @dev.roblox5 | White spiked croc, built in Studio | One huge readable action (jaw snap) sells the creature |
| 6 | @fishaneggofficial | Pets "at the very beginning" vs late game | Early = simple boxy pets. Late game = auras, halos, rings, trails. That is our mutation/rarity layer, not base pets |
| 7 | @iag0d_ | Skeleton dragon pipeline: Blender anim (idle/walk/takeoff/fly), then textures, then VFX in game | Same order we use: model, then anim, then Studio, then VFX later |
| 8 | @rob_studios | Pet viewer cards (Glow Slug, Pebble, Cave Bat, Mole) made with Claude Design: rarity, %, boost, description, Idle/Walk/Spin buttons | **Dense voxels with per-voxel colour noise** and round blobby silhouettes. The card UI is a pet-index idea |
| 9 | @aetherblx | Clockwork phoenix: crude blockout, then layered final (gears, feather fringe, glow core) | Block it out first, then add layers of small detail |

## Clip 2 pet rules (applied in v2)
- **Proportions:** the head is as big as the body or bigger. Short stubby legs (2–4 voxels). All pets are roughly the same size.
- **Silhouette:** rounded-square heads and bodies made of small voxels, stepped edges, never one big box. About 14–16 voxels across the head.
- **Eyes:** big square dark eyes with a 2×2 white shine top-left plus 1 small shine bottom-right, on the same side for both eyes. Optional coloured iris band (blue fox, amber owl, brown corgi).
- **Face:** pink 2×1 blush below-outside the eyes, a tiny dark nose, a thin "w" or smile mouth. White or cream muzzle panel.
- **Panels:** cream/white belly patch, inner-ear colour (pink/lavender), contrast mask (raccoon, red panda).
- **Colour:** bright, clean, slightly pastel. Tops of surfaces read lighter. A per-voxel tile look.
- **Charm prop:** some carry a small prop (capybara tangerine, frog lily flower, koala leaf). Glows on a few are rarity flair.
- **Animation:** bobbing idle, hops for upright pets, waves, rolls (hedgehog). Simple and readable.

## How v2 builds it (no texture upload)
- `creatures2/voxlib.py`: sculpt on a 0.05 m voxel grid (superellipsoid blobs, rods, boxes, paint, face stamps). Then greedy-merge into studlib boxes. Interior voxels merge away; surface voxels get clustered ±8% tone noise (the clip 8 look).
- `creatures2/chibi.py`: eyes/blush/nose stamps plus shared clips (idle, walk, hop, flap, env, merge).
- Roblox only has a 1-stud `Studs` surface, too big for 0.25-stud voxels, so v2 pets are SmoothPlastic with tone noise. A per-voxel stud tile would need an uploaded image (Texture with StudsPerTile = voxel size). That is an optional later step.
- Budget: about 550–800 Parts per pet (Data module < 199k chars).
- Screenshot `refs/animal_clips/study/v2_chipmunk_vs_v1_studio.jpg`: the first v2 pet (chipmunk) beside v1 neighbours in Studio.
