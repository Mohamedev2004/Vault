---
tags: [vfx, roblox, index, start-here]
added: 2026-12-09
source: "02 - VFX.zip (Downloads), unpacked here unchanged except for link paths"
---
# VFX: what goes where
**Start here.** This folder is the VFX pack from `Downloads\02 - VFX.zip` (2.6 GB, 30,164 files).
- It's a research library about Roblox effects: about 10,600 sorted textures, 685 dissected reference effects, several built effects with every setting, plus guides and tutorials.
- An earlier Claude session wrote these notes while studying Roblox places ("VFX trying", "VFX", `UNSORTED_OS_RESOURCES.rbxl`, "Chase Tag").
- The older hubs still work: [[VFX Index]], [[VFX Knowledge Index]], [[VFX Complete Knowledge and Workflow Guide]].
- **Source places** (`Source Places/`): [[A Ton Of VFX]] is a scanned, clean free-model pile (2026-12-10). It has 716 texture IDs that aren't in this library, plus ready anime effects (auras, orbs, hits, Cero, meteors).

**Every Roblox effect is built the same way:**
1. Pick a **texture** (white/grey shape on transparent).
2. Put it on a **ParticleEmitter, Beam or Trail**. Colour, size and fade come from the emitter, not the texture.
3. Stack **layers**: flash → core → ring → debris → smoke.
4. **Time** them with `EmitDelay` / `EmitCount` / `EmitDuration`.

---

## 0. Building it: use the roblox-vfx-animation skill
- **The skill [[roblox-vfx-animation]] is the method:** design (name the move, ~5 colours, dark layers, intensity curve) → build in `ReplicatedStorage.VFX` with its emit module → **capture frozen at 4–6 moments** → fix → repeat.
- **This library is the material:** texture IDs from section 1 and starting numbers from the RVS tables.
- Both use the same timing attributes (`EmitCount`, `EmitDelay`, `EmitDuration`), so library settings drop straight in.
- Build in a test place first. Every upload is permanent: ask first.

## 1. I want to make… → go here
For each effect: textures to use, an example to copy, and the starting settings. "RVS" = the 685-effect reference in `Effect Studies/reference vfx and settings/`.

| Effect | Textures (folder → catalog note) | Copy this example | Key settings to start from |
|---|---|---|---|
| **Sword slash / combo** | `Trails and Streaks` → [[Trails and Streaks - Plugin Textures 1]] (1,465); [[Tex05_ArcSlashGlow]], [[Tex06_ArcSlashFlat]]; Kenney `slash_*`, `trace_*` | RVS recipe 2 "Sword slash" in [[reference vfx and settings]]; [[Water combo recreation]] (sword combo on a player) | flat card `VelocityPerpendicular`, speed 0.001, 4x4 OneShot, life 0.3–0.55, size 8–24, RotSpeed 800–2000, LE 0 + Brightness 15; dark copy underneath for an outline |
| **Hit / impact / parry** | `Impact Textures` → [[Impact Textures - Plugin Textures 1]] (1,056); `Flares and Glows` for the flash; DAVFX `Flash_*`, `Crack_*`, `Shockwave_*` | [[Parry and Collide]]; RVS recipe 3 "Ground crack impact" | flash: life 0.2–0.75, LE 1, ZOffset 2+; burst only (`Enabled=false`, `EmitCount`) |
| **Ground explosion / meteor** | Impact + `Smoke and Clouds` + `Debris and Ground` | RVS recipes 1 "Ground explosion" and 10 "Meteor impact" | flash → shockwave ring (VelPerp, grows from 0, life 0.65) → debris (VelPar + squash, speed ~96, drag 5) → smoke (4x4 OneShot, LE 0, grows) |
| **Ground crack** | `Impact Textures`, `Debris and Ground` → [[Debris and Ground - Plugin Textures]] | RVS recipe 3 | flat card, random rotation, LE 0 (dark), life 0.5–3 s |
| **Shockwave / ring / wind ring** | `Shapes and Rings` → [[Shapes and Rings - Plugin Textures 1]] (1,747); [[Tex07_RingShockwaveFlipbook]], [[Tex10_SmokeRing]] | RVS "Wind ring" row in the settings table | VelPerp, size grows 0 → 15–30, RotSpeed 180–400, LE 1, fade in and out |
| **Dash / speed lines** | `Trails and Streaks`, `Particle Textures` | RVS recipe 4 "Dash burst"; RVS recipe 9 "Wind barrage" (trails) | speed lines: VelPar + squash, speed 50–180, drag 3, life 0.5 |
| **Charge-up** | `Energy and Magic` → [[Energy and Magic - Plugin Textures 1]]; `Flares and Glows` | RVS recipes 5 "Lightning charge" and 12 "Charge-up" | particles fly **inward**: negative speed or Sphere shape + `ShapeInOut Inward`, TimeScale 0.3–0.7 |
| **Aura (body / limbs)** | `Energy and Magic`, `Smoke and Clouds`, `Flares and Glows`; flipbooks [[Tex02_EmberFlameFlipbook]], [[Supplied Flipbooks 12-16]] | [[AuraVFX]], [[Sourcing Auras]], RVS recipe 8 "Limb aura"; tutorial [[VFX_Tutorial_TwistVFX_AuraIn1Hour]] | continuous, `LockedToPart`, dark copy + bright copy of the same layer, beams per limb, one hue + white core |
| **Fire / fire orb** | `Fire and Flames` → [[Fire and Flames - Plugin Textures]] (360); [[Tex02_EmberFlameFlipbook]] | RVS recipe 6 "Looping fire orb"; `Effect Studies/Stylized Fire Modes v2 - FlameBody` → [[Mode4 FlameBody - Textures and Properties]] | 4x4, life 0.8, grows, drag 4, LE 0 + Brightness 5–10; colour white → yellow → orange → dark red |
| **Smoke / dust** | `Smoke and Clouds` → [[Smoke and Clouds - Plugin Textures 1]] (836); [[Tex09_SoftSmokePuff]], [[Tex11_SolidSmokeBlob]], [[Tex03_SmokeCrownFlipbook]]; Kenney `smoke_01-10` | [[Movement dust and vault]] (landing, slide, vault puffs for parkour) | 4x4/8x8 OneShot, life 1.2, LE 0, ZOffset behind (−1 to −5), random rotation, fade in and out |
| **Lightning strike** | `Lightning and Electricity` → [[Lightning and Electricity - Plugin Textures]] (396); [[Tex04_LightningFlipbook]]; Kenney `spark_*` | [[Lightning Strike v6 - Textures and Properties]] (5 strikes + click-to-strike scripts); tutorial [[VFX_Tutorial_TwistVFX_LightningStrike]] | 4x4 OneShot, life 0.25–0.65, Brightness 15–100, squash; ground flash + lingering arcs + dust |
| **Sparks / glints / debris** | `Particle Textures` → [[Particle Textures - Plugin Textures 1]] (636); `Debris and Ground`; Kenney `star_*`, `spark_*` | RVS "Spark", "Star", "Debris" rows | sparks: VelPar + squash, speed 45, drag 5, shrink to 0; glints: Facing, Brightness 10, locked |
| **Water / splash / waterfall** | `Water and Liquids` → [[Water and Liquids - Plugin Textures]] (144); waterfall pack in `Effect Studies/Waterfall Reverse Engineering/original textures` ([[Texture Pack Index]]) | [[Waterfall Variants]], [[Waterfall Recolor - WaterfallP]], [[Water combo recreation]] (13 water attacks) | waterfall = scrolling **Beams** (`TextureSpeed` 0.6–6, Wrap) + foam particles; recolour by changing only `Color` |
| **Wind / tornado / whirlwind** | `Shapes and Rings`, `Energy and Magic` (swirls) | [[Tornado breakdown]], [[Tornado burst recreation]], [[Mint whirlwind cast]] (click-to-cast with scripts) | ring of curved scrolling beams (`CurveSize`, Stretch, TextureSpeed 1–5) + spinning disc particles |
| **Portal** | `Energy and Magic` (swirls), `Flares and Glows` | [[Portal]], RVS recipe 11 | black oval-fill disc behind (dark layer, low ZOffset) + bright outline ring + spinning swirls; high rate, short life |
| **Claws / blades (static)** | `Trails and Streaks`, `Gradients` → [[Gradients - Plugin Textures]] | RVS recipe 7 "Beam claws" | 4–5 stacked Beams per claw (black outline, colour, light core), `TextureSpeed 0`, taper width |
| **Magic circle / sigil / runes** | `Shapes and Rings` (sigils), `Text and Symbols` → [[Text and Symbols - Plugin Textures 1]] | none built; use the shockwave card settings | flat card VelPerp, slow RotSpeed, long life, LE 1 |
| **Distortion / noise detail** | `Noise and Distortion` → [[Noise and Distortion - Plugin Textures]] (64); [[Tex08_SquiggleDetailFlipbook]] | none | Roblox has no custom shaders: fake it with faint scrolling beams or overlay particles |
| **Mesh effects (rings, spirals, shells)** | modelled in Blender | [[VFX Mesh Modeling]], [[Blender to Roblox Workflow]], [[Mesh Based Effects]] | tween Size + Transparency on a MeshPart (snippet in [[Practical Implementation Guides]]) |

**Starting numbers for any layer type** (spark, smoke, shockwave, wind ring, slash, fire, flash, glow, debris, star, lightning, speed lines, crack, water): the table "Typical settings per layer type" in [[reference vfx and settings]]. It gives medians over thousands of real emitters, plus the most-used texture IDs per layer type.

---

## 2. Folder map: what each folder holds
| Folder | What's in it | Use it for |
|---|---|---|
| `VFX Textures/Texture Library/<category>/Plugin Textures/` | 10,627 textures from the **VFX Studio** and **easyVFX** plugins, sorted by look. Each has `originals/` (full PNG), `previews/`, `thumbs/`, and catalog notes with ID, grid (2x2/4x4/8x8), size, alpha | **Finding a texture.** The ID is a Roblox asset: use `rbxassetid://<id>` in Studio. Overview: [[Plugin Texture Index]] |
| `VFX Textures/Texture Library/` (category folders) | 10 hand-supplied textures `Tex02–Tex11` (flipbooks, slashes, smoke) | [[Texture Library]] |
| `VFX Textures/Packs/` | **Kenney Particle Pack 1.1** (CC0), **Kenney Foliage Sprites** (CC0), **DAVFX Free Textures 1.1** (license not verified) | free textures you can upload yourself: [[Kenney Particle Pack Analysis]], [[DAVFX Free Textures Analysis]], [[Kenney Foliage Sprites Analysis]] |
| `VFX Textures/Supplied Images/`, `Analysis Sheets/` | 5 more 4x4 flipbooks (12–16), contact sheets, metric CSVs | [[Supplied Flipbooks 12-16]] |
| `Effect Studies/reference vfx and settings/` | **685 effects** dissected layer by layer (12 big notes), 677 photos, `effects.jsonl` (every property, 12,278 records), 2,318-texture index | **Copying a real effect.** [[reference vfx and settings]] → [[RVS Effect index]] → detail note. Texture usage: [[RVS Texture index]] |
| `Effect Studies/<named study>/` | Effects built and measured: fire modes, lightning v6, tornado, tornado bursts, mint whirlwind, water combo, waterfall recolour, movement dust | Full worked examples with textures, settings and scripts |
| `Effect Studies/Individual Effects/` | Measured effects from the place "VFX trying": aura, sourcing auras, portal, parry/collide, waterfalls | [[AuraVFX]], [[Portal]], [[Parry and Collide]], [[Waterfall Variants]] |
| `Particle Systems/` | ParticleEmitter, Beam, Trail rules and limits (Rate max 400/s, 100 on mobile; flipbook max 30 fps) | [[Roblox_Particles_Beams_Trails]], [[Particle Systems]], [[ParticleEmitter Analysis]], [[Beam Analysis]] |
| `Texture Animation/` | flipbooks, scrolling beams, fake dissolve | [[Texture Animation]] |
| `VFX Color Theory/` | one hue + accent + white core; measured palettes | [[VFX Color Theory]], [[Color Palettes]] |
| `VFX Mesh Modeling/`, `Mesh-Based Effects/`, `Blender to Roblox Workflows/` | mesh VFX from Blender | [[VFX Mesh Modeling]] |
| `Practical Implementation Guides/` | Luau snippets (burst emit, tweened ring), layering, optimisation | [[Practical Implementation Guides]], [[Scripts and Implementation]] |
| `Tutorial Notes/` | TwistVFX aura-in-1-hour and lightning-strike tutorials, step by step; 10 mini recipes | [[VFX Tutorials]] |
| `VFX Reference Library/` | ArtStation breakdowns, showcase-video frames, sources | [[Texture to VFX Reference Map]], [[Source Tracking]] |
| `Project and Audit/` | the earlier VFX project's hub, audit, inventory, budget digest, X/Twitter references | [[VFX_Master_Project]], [[VFX_Design_and_Budget_Digest]], [[X_VFX_References]] |

---

## 3. How to find the right texture fast
1. Pick the category from the table in section 1.
2. Open its catalog note and scroll the previews. Each row has the ID, grid (4x4 = flipbook) and alpha.
   Or browse the `previews/` folder in Explorer.
3. Want what real effects use? Search [[RVS Texture index]] for the role (`slash`, `smoke`, `crack`) or a layer name (`Shockwave`, `Crescent`).
4. Need an exact value that isn't in the notes? Search `effects.jsonl` for the effect path.

## 4. Rules that apply to every effect
- **Textures are white/grey.** Colour comes from the emitter's `Color` sequence.
- **Blend modes:**
  - `LightEmission 1` is additive glow, for flashes, glows and rings.
  - `LightEmission 0` + high `Brightness` keeps colours saturated on bright maps.
  - Dark smoke or void needs `LightEmission 0`.
- **Dark copy under bright copy** gives an outline and depth, with no extra texture.
- **ZOffset:** smoke behind (−1 to −5), body 0–1, flashes in front (2–15).
- **Flat ground cards:** `VelocityPerpendicular` + `Speed 0.001` (not 0).
- **Flipbook OneShot:** the lifetime sets the playback speed. The frame count must match the grid.
- **Phones:** keep `Rate` low and lifetimes short, avoid huge overlapping transparent sprites, and destroy finished effects. For Slash for Animals: no tiny-speck particles, under ~2k live particles on the whole map.
- **Visuals run on the client.** The server only decides that the hit happened.

## 5. Honest notes about this pack
- **Scripts were copied, not run:** `.luau`, `.py`, a `.blend` and a Unity package (Kenney samples). Read any script before running it.
- **Licenses:** Kenney packs are CC0. The DAVFX license isn't verified (check its Patreon post before shipping). Plugin textures belong to their Roblox uploaders: use them by asset ID inside Roblox.
- **Some links lead nowhere.** A few notes link to notes from an older vault (`Roblox_Dev_MOC`, `Research_Index`, `VFX_Demo2_CosmicAura`…) that aren't here.
- **Changes made on import:**
  - The 21,073 preview links pointed at the old vault path (`Roblox Development Knowledge/02 - VFX/`). I rewrote them to `10_VFX/`.
  - Two notes were called "Texture Library". The one-line duplicate was merged into the real one.
  - Nothing else was changed. The original zip is still in Downloads.
- **Old paths in the notes:** some mention files in `C:\Users\justi\Downloads` (another machine). Those files aren't here.

Back to [[Home]]
