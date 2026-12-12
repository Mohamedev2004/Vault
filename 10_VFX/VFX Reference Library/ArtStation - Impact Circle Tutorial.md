---
aliases: [Impact Circle Tutorial]
tags: [roblox, vfx, texture, impact, substance-designer, reference-library]
type: reference
last_updated: 2026-11-10
status: partial
---
# ArtStation: VFX Impact Circle texture tutorial (Pawel Margacz)

Source: https://www.artstation.com/artwork/OmmmBb, posted 2021-12-07 (author header "www.1MAFX.com - Tutorials"), researched 2026-11-10.

## What the page says
"This time I wanted to show my process of creating textures for various impact effects. We will make a texture using a substance designer in this tutorial, which can be used for stylized impact or possibly as a decal."

## What I could and could not inspect
- Inspected: description, date, author, the only page image (`pawel-margacz-promo.gif`, saved in `ArtStation Images/OmmmBb_ImpactCircle/`).
- **Not watched:** the tutorial itself is a YouTube embed (`youtube.com/embed/0s0Oqol7SPg`) plus an ArtStation video clip. No steps, node names or settings are documented from it, to avoid inventing them.
- No texture download on the page.

## What it implies (Docs-General)
Substance Designer builds procedural, tileable grayscale/radial shapes (node graph: shapes, warps, blends), exported as a PNG for the particle system. For Roblox this means exporting a square grayscale PNG with alpha, then coloring in the ParticleEmitter. Related measured impacts: [[Parry and Collide]], shockwave textures in [[DAVFX Free Textures Analysis]].

## Related
[[Source Tracking]] · [[Practical Implementation Guides]]
