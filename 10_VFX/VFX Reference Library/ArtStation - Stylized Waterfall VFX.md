---
aliases: [Stylized Waterfall VFX ArtStation]
tags: [roblox, vfx, texture, waterfall, seamless, reference-library]
type: reference
last_updated: 2026-11-10
status: complete
---
# ArtStation: Stylized Waterfall VFX (Tyier Godette)

Source: https://www.artstation.com/artwork/b5QVLg, posted 2022-12-10, researched 2026-11-10. All textures hand-painted; environment and character belong to VFX Apprentice (per page). Two day/night video clips are embedded (signed ArtStation embeds), **not downloaded or watched here**.

Saved originals (`ArtStation Images/b5QVLg_StylizedWaterfall/`):
1. `tyier-godette-waterfall-concept.jpg`
2. `tyier-godette-seemless-stylizedwater-foxiemoose.jpg` (sic "seemless")
3. `tyier-godette-tx-water-foam.jpg`

## Textures seen
- **tx-water-foam** (1024 square): pure black-and-white, a few large rounded black blobs plus tiny dots on white. Hard edge, no gradients, seamless (blobs cross the borders). Use as mask/cutout: foam = white or black depending on inversion; hard threshold gives the cel look.
- **seamless stylized water** (1920 square): black pebble/cell shapes separated by white veins, with three wavy horizontal white bands. Binary, seamless, high detail density, stylized ripples. As a scrolling texture the bands read as flow lines.

## Technique (Inferred)
Two binary tiling textures scrolled at different speeds on the waterfall mesh, foam texture scrolled/offset for splash; day/night = color change in the material.

## Roblox translation
Directly matches what the user's place does with beams: stacked Beams, different `TextureSpeed`, hard binary textures, see [[Waterfall Variants]] (WaterFoam, WaterElement, OverlayWhite…). My recommendation for reuse: import the foam image as Beam texture (white = visible; invert alpha in an editor first since the source is black on white), set `Segments` 14-28, `FaceCamera` false, `TextureMode = Wrap`, two beams at `TextureSpeed` 1 and -0.6, different `Width`. Control: [[StylizedWaterfallController]].

## Related
[[Source Tracking]] · [[Texture to VFX Reference Map]] · [[Beam Analysis]]
