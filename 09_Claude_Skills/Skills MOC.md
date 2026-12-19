# 🧠 Skills MOC
Every skill Claude has on this PC, sorted by area. One note per skill: what it does, how to ask for it, where its file is.

**How to use a skill:** just ask for the job in plain words ("cut the dead air from this transcript") or type `/skill-name` in Claude Code. Claude loads the matching skill itself.

## 🌍 World Building
*terrain, biomes, scatter, sky, weather*
- [[roblox-biome-zones]]: Generate new studded biome zones for a long Roblox distance course, the way the throw game's Meadow, Desert, Jungle, Cherry Grove, Snowy Taiga and later zones were made - a canyon stretch with stepped walls, layered non-repeating floors, noise-terraced plateaus, a studded voxel prop pack made in headless Blender, blended cliff textures, scattered groves and landmarks, its own lighting, HUD colours and distance lines.
- [[blender-environment-kits]]: Game environments in Blender 5.3 - terrain from noise or heightmaps (erosion, terraces, play areas, slope/height materials, 16-bit heightmaps + splat maps for UE/Unity), biome scatter by slope/height/mask with Poisson spacing, modular kit metrics and validation (grid, pivots, seams, texel density).
- [[blender-geometry-nodes]]: Geometry Nodes in Blender 5.3 - fields, domains, attributes, instancing, zones (simulation/repeat/for-each), closures/bundles, lists, SDF grids, node tools, baking, plus a JSON-to-node-tree builder and socket inspector.
- [[blender-time-of-day]]: Time of day and atmosphere in Blender 5.3 - measured sky + sun for dawn, morning, noon, golden hour, sunset, blue hour, overcast, night/moonlight with stars and city glow, exposure balance, height fog from visibility, god rays, Cycles vs EEVEE volumes, compositor grade, stylized moods (cyberpunk neon, horror, underwater, desert).
- [[blender-weather-fx]]: Weather effects in Blender 5.3 - looping Geometry Nodes rain, snow, dust, ash and embers with ground hits and splashes, wet surfaces, puddles with animated ripples, wall streaks, snow cover (shader + real snow geometry), storm lightning with multi-stroke flashes and bolts, engine-ready weather masks.
- [[blender-lighting-lookdev]]: Lighting, cameras and look-dev in Blender 5.3 - studio 3-point and product lighting, HDRI environments, sun/sky exteriors, interiors, light linking, physically based light units, camera focal lengths/composition/DOF, cyclorama backdrops, looping turntables for asset presentation.

## 🧱 Modeling & Characters
*props, creatures, sculpt, retopo, rigging, clothes, hair, faces*
- [[roblox-character-modeling]]: Use for ANY Roblox character modelling request - anime-style R6 characters from a photo ("make this R6"), outfits and clothing over the R6 body, hair, faces, hats, hand-painted or sheet-projected textures, Blender to Roblox Studio export.
- [[lihfolk-stud-voxel]]: Stud/LEGO-style voxel models for Roblox in headless Blender. Box-rig critters and pets with Luau clips; brick-pipeline bosses, mobs, vehicles, buildings and props as rigged GLBs. Copy the closest of 25 examples.
- [[blender-creature]]: Turn reference images of a character, creature, pet or prop into a clean, Roblox-ready 3D model in Blender.
- [[roblox-weapon-modeling]]: Model a stylized fantasy weapon (axe, sword, spear, staff, hammer) in Blender for Roblox, from a concept image to a textured low-poly mesh, using the high-to-low pipeline.
- [[roblox-r6-rig-blender]]: The real Roblox R6 rig in Blender, for modeling (clothes, armour, accessories, weapons-in-hand sized to R6) and for posing and animating R6 characters.
- [[blender-hardsurface-modeling]]: Hard-surface and prop modeling in Blender 5.3 - blockout-to-detail flow, non-destructive modifier stacks (Mirror, Boolean Exact/Manifold, Bevel, Weighted Normal, Smooth by Angle), mid-poly vs subdivision vs high-to-low workflows, shading/custom normals, cylinder segment budgets, edge attributes from Python.
- [[blender-sculpting]]: Sculpting in Blender 5.3 - base-to-detail workflow, voxel remesh, dyntopo, multires, 5.x brush types, masks/face sets, symmetry, plus headless-safe procedural ops for agents (remesh, symmetrize, multires, inflate, noise detail, smooth) and the sculpt-to-game handoff.
- [[blender-retopology-uv]]: Retopology and UVs in Blender 5.3 - auto retopo (Quadriflow, Decimate, planar), deformation edge flow, seams, unwrap (Angle Based, Minimum Stretch, Smart), pixel-margin packing, texel density measure/set, lightmap UV2, UDIMs, mirrored UVs.
- [[blender-character-rigging]]: Character rigging in Blender 5.3 - Rigify metarig fit/generate, bone naming/roll/collections, DEF/MCH/control layers, IK/FK, robust skinning (heat + proxy fallback), weight-painting rules, correctives, engine game skeletons (Unity, Unreal, Roblox R15), rig validation and deformation stress tests.
- [[blender-clothing]]: Game clothing in Blender 5.3 - garments from body regions (ease offset, thickness), skin-weight transfer, hiding covered body faces, cloth-sim draping for folds, body-morph shape keys on garments, layered clothing, pose-aware poke-through checks, sim-to-game-mesh cleanup.
- [[blender-hair-grooming]]: Hair and fur in Blender 5.3 - hair curves on a surface, guides + interpolated children with the bundled hair node assets (clump, curl, noise, droop), density masks, Principled Hair BSDF (melanin), Curves Sculpt combing, 5.2 node Hair Dynamics, game hair cards with a rendered strand atlas, Alembic/USD groom export.
- [[blender-facial-shapekeys]]: Facial rigs and shape keys in Blender 5.3 - ARKit 52 blendshapes, visemes for lip-sync, sculpting expressions, splitting symmetric shapes into Left/Right, mirroring, corrective and combination shapes, drivers and control rigs, bone+blendshape hybrids, export to engines (Unity, Unreal, Roblox dynamic heads, VRM/web).
- [[scenario-3d]]: Use when generating or handling 3D assets through the Scenario MCP server, including text-to-3D or image-to-3D meshes, editable meshes with named parts, GLB, FBX, OBJ, STL, or VOX files, PBR-textured or game-ready models, voxel models, multi-view reconstruction, editing a mesh by prompt, retexture, remesh, UV unwrap, auto-rigging a biped or quadruped, or retargeting an animation, previewing a mesh in the 3D viewer, or downloading a model for import into Unity, Unreal, Godot, or Blender.

## 🎞️ Animation
*keyframes, mocap, physics*
- [[janim]]: Copy a reference video 1:1 into a Roblox animation (R6 KeyframeSequence, R15 emote, Blender scene) by tracing every body block and fitting 3D blocks to the outlines.
- [[roblox-vfx-animation]]: Use for any Roblox visual effect or animation work through a Roblox Studio MCP - particles, beams, trails, slashes, hits, explosions, spells, auras, abilities, combat effects, camera shake, VFX textures and flipbooks, and R15/R6/creature animations (attacks, idles, walks, runs).
- [[blender-animation]]: Animation in Blender 5.3 - slotted/layered actions and the channelbag API, Python keyframing, F-curves, game loops with pop/hitch checks, NLA clips, pose library, mocap/BVH/Mixamo retargeting with auto bone maps, baking control rigs to export skeletons, root motion, per-clip export.
- [[scenario-roblox-animation]]: Use when animating Roblox characters, NPCs or creatures: animation not playing, wrong animation wins, animation priority or weight, blending, animation events and markers, hit timing, import from Blender or FBX, custom rig or creature rig, Motor6D or AnimationConstraint joints, procedural animation, IKControl look-at or foot and hand IK, FaceControls and dynamic head expressions, replacing the default Animate animations, KeyframeSequence or CurveAnimation built in code, Animator replication, AnimationController NPCs, Character Controller Library abilities, adaptive animation for custom humanoids.
- [[scenario-video-to-motion]]: Use when turning a reference video into 3D character animation through the Scenario MCP: markerless motion capture from a phone clip or generated performance, auto-rigging an uploaded FBX, GLB, or OBJ character with the captured motion, raw motion on a Mixamo or MetaHuman skeleton to retarget yourself, in-place locomotion, looping clips, facial capture, several or occluded performers, or FBX exports for Blender, Maya, Unreal, Unity, or Roblox.
- [[blender-simulation]]: Physics in Blender 5.3 - rigid bodies (density mass, shapes, bake to keys), classic cloth presets and pinning, new node-based Cloth/Hair Dynamics (XPBD, Collider, effectors), Mantaflow fluids, hair curves, GN simulation zones, headless baking.

## 🎨 Materials & Rendering
*PBR, texturing, baking, toon look, renders*
- [[blender-pbr-materials]]: Physically based materials in Blender 5.3 - metal/roughness rules, Principled BSDF inputs, color spaces (sRGB vs Non-Color), measured albedo/F0 values, texture-set auto-wiring, ORM channel packing, DirectX vs OpenGL normals, alpha modes, displacement, view transforms (AgX, Khronos PBR Neutral), engine-ready material rules.
- [[blender-texturing]]: Texture authoring in Blender 5.3 - smart-material layers (edge wear, cavity grime, dust, rust, roughness breakup) from curvature/AO masks, z-fight-safe decal and sticker placement, trim sheets, tiling + vertex-color blends, texture painting, baking the look to game texture sets.
- [[blender-texture-baking]]: Bake texture maps in Blender 5.3 Cycles - high-to-low normal maps with cage/extrusion, AO, curvature, ID, thickness, base color/roughness/metallic from procedurals, ORM packing, OpenGL vs DirectX, margins, GPU baking, fixing skewing/waviness/seams.
- [[blender-stylized-npr]]: Stylized / NPR looks in Blender 5.3 - toon and cel shading (bands, shadow tint, rim, hard specular), anime faces with custom normals, inverted-hull outlines with smoothed outline normals for game engines, Line Art and Freestyle lines, Grease Pencil drawing, unlit export.
- [[blender-rendering]]: Render with Blender 5.3 Cycles/EEVEE/Workbench - quality presets, GPU setup, adaptive sampling, denoising, light paths, color management (AgX, Khronos PBR Neutral, ACES), PNG/EXR/MP4 output, passes, the 5.0 compositor API, CLI and multi-camera batch rendering.

## 📦 Export & Pipeline
*export to Roblox/engines, budgets, QA, scene setup, automation*
- [[blender-export-pipelines]]: Export from Blender 5.3 with verified presets - Roblox (FBX/glTF, cages, R15, SurfaceAppearance), Unity (FBX, Humanoid), Unreal (FBX skeletal, Nanite, UCX), Godot/web (GLB, meshopt/Draco, WebP), USD.
- [[blender-game-optimization]]: Optimize Blender assets for real-time engines - triangle/material/texture/bone budgets per platform (mobile, Roblox, web, VR, console, PC), LOD chains, decimation modes, mesh cleanup, draw-call reduction (material merging, atlases, trim sheets), instancing, vertex-split costs, collision proxies, texture memory.
- [[blender-asset-qa]]: Mandatory review gate for any mesh or asset created or edited in Blender.
- [[blender-scene-setup]]: Set up and audit Blender scenes the way studios do - units and real-world scale, collection layout, naming conventions (SM_/SK_/T_/M_), origins, linking vs appending, library overrides, asset libraries and catalogs, collection exporters, orphan/path cleanup.
- [[blender-pipeline-automation]]: Automate Blender 5.3 at scale - headless CLI flags, batch convert/inventory/run-any-skill-script over folders of .blend/.fbx/.glb/.obj/.usd, sharding, bpy pip module, library linking, path management, render-farm and CI patterns.
- [[blender-addon-development]]: Write Blender 5.3 add-ons as extensions - blender_manifest.toml, operators/panels/menus/property groups/preferences, bpy.props rules after 5.0, undo/redo, modal and timer patterns, gpu drawing (no bgl), bundling Python wheels, CLI validate/build/install, testing headless, extensions platform publishing.
- [[blender-core]]: Foundation for any Blender 5.2+ task an agent drives - running bpy via MCP (live) or headless CLI, context overrides, locale-safe node lookup, enum discovery, 5.x API changes, verification.
- [[blender-workflow-recipes]]: End-to-end Blender 5.3 playbooks chaining the blender-* skills with QA gates - game props (mid-poly, high-to-low), game characters (sculpt/AI mesh to rigged, animated export), Roblox props/accessories/avatars, AI or downloaded asset cleanup, procedural environments, web/AR assets, product turntables, mood/weather shots (night, rain, snow, fog).
- [[scenario-blender]]: Use when an agent works in an open Blender scene through the Scenario for Blender extension's local MCP server (scenario-blender on 127.0.0.1:9876): connecting Claude Code, Cursor, Claude Desktop or Codex to Blender, the headless scenario_blender command, quoting and generating Scenario images, PBR materials, 3D meshes, video, audio or 360 environments from the scene, capturing the viewport or selected meshes as references, placing saved results, Render Video camera paths, or execute_python.

## 🎬 Video Editing & YouTube
*cutting footage, scripts, titles, SEO, Shorts, channel growth*
- [[watch]]: Watch a video (URL or local path).
- [[yt-edit]]: Turn a raw recording's transcript into an edit decision list - dead air, filler cues and retakes, with timecodes.
- [[yt-shorts]]: Find the Shorts hiding inside a long video and write them, using the transcript to pick self-contained moments.
- [[yt-chapters]]: Write YouTube chapters from a transcript, validated against YouTube's own rules so they actually render.
- [[blender-video-editing]]: Video in Blender 5.3 - Video Sequencer edits from Python (clips, image sequences, crossfades, titles, music fades, proxies, color management, H.264/AAC output) and motion tracking (feature detection, camera solve, scene orientation, tripod and plane tracking, stabilization) for VFX shots.
- [[yt-script]]: Write a YouTube video script from a raw idea - hook options off 21 formulas, scored, then the full spoken script with the retention beats marked.
- [[yt-package]]: Write and lint the title and thumbnail for a YouTube video as one pairing, checking truncation, duplication and vagueness before publish.
- [[yt-seo]]: Write the description, tags and search-facing text for a YouTube video, aimed at the query a real person types.
- [[yt-plan]]: Plan a week or a month of YouTube uploads - what to post, when, and in what order, sized to the creator's actual capacity.
- [[yt-retention]]: Read a YouTube Studio audience-retention export and find where viewers actually leave, then say what to change.
- [[yt-viral]]: Find what is actually working in the user's niche on YouTube and rank it by how far each video beat its own channel, then name the formula.
- [[yt-audit]]: Audit a YouTube channel end to end - packaging, consistency, the first fifteen seconds, and what to fix first.
- [[yt-comment]]: Draft replies to YouTube comments in the creator's voice, triaged by which ones are worth answering.

## 🎮 Roblox Game Code
*Luau, saving, remotes, UI, characters, physics, Studio workflow, simulator economy (+ Bevy/Pygame/LOVE/Defold)*
- [[roblox-luau]]: Roblox Luau scripting and code structure: services, Instances, Script vs LocalScript vs ModuleScript, the task library and typed Luau, with selene and luau-lsp checks.
- [[roblox-datastores]]: Roblox DataStoreService persistence: load on join, save on leave and BindToClose, UpdateAsync vs SetAsync, session locking and OrderedDataStore leaderboards.
- [[roblox-networking]]: Roblox client-server networking and anti-exploit: RemoteEvent and RemoteFunction contracts, server authority, rate limits, hit validation and replication.
- [[roblox-ui]]: Roblox UI with ScreenGui and PlayerGui: ResetOnSpawn, UDim2 scale and offset, UIListLayout flex, safe areas, StyleSheet, gamepad selection and touch controls.
- [[roblox-characters]]: Roblox player characters: CharacterAdded lifecycle, Humanoid and HumanoidRootPart, R6, R15 and custom rigs, respawn and Tools.
- [[roblox-physics]]: Roblox physics and spatial queries: assemblies, constraints, collision groups, Raycast and Shapecast, and network ownership.
- [[roblox-studio-workflow]]: Safely edits an existing Roblox place or Rojo project: finds the source of truth and proves changes with the right test mode or Studio MCP (execute_luau).
- [[roblox-simulator-economy]]: Roblox simulator, tycoon and idle-game economies in Luau: upgrade cost curves, income per second, rebirth pacing, big-number formatting and paid-egg odds, with a Lune calculator.
- [[bevy-ecs]]: Builds and debugs Bevy 0.20 games in Rust: components, Query and Commands systems, schedules, States, observers and headless tests.
- [[pygame-core]]: Builds and debugs 2D games in Python with pygame-ce (imported as pygame): the event-update-draw loop, delta time, Surfaces and Rects, Sprite groups and headless tests.
- [[love2d-core]]: Builds and debugs LÖVE (Love2D) 11.x games in Lua: main.lua callbacks, conf.lua, fixed steps, crisp pixel-art scaling, love.filesystem saves and a scripted run.
- [[defold-core]]: Builds and debugs Defold 1.14 games in Lua: collections, game objects, input focus, msg.post messaging, factories, collection proxies and Bob builds.

## 🖌️ Design & UI
*web/app screens that don't look AI-made*
- [[unslop]]: Turns vibecoded, AI-looking UI into a designed interface with its own character.

## 📄 Documents & Research
*learn from videos/podcasts, Word, PDF, slides, spreadsheets, Google, research*
- [[learn]]: Watch a YouTube video, playlist or podcast and turn what it teaches into a reusable skill.
- [[docx]]: Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx) or Word templates (.dotx).
- [[pdf]]: Use this skill whenever the user wants to do anything with PDF files.
- [[pptx]]: Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both.
- [[xlsx]]: Use this skill any time a spreadsheet file is the primary input or output.
- [[docs]]: docs (editable docs people share and comment on; the default for any document, named as a doc or not: a document, report, proposal, resume, cover letter, letter, contract, policy, form, template, worksheet, essay, handbook, guide, how-to, cheat sheet, SOP or other writing to keep, share, collaborate on, send, submit, print or sign; a doc exports to Word, PDF, Markdown or Google Docs, so needing a file to send, attach, upload, submit or print is no reason to pick Word, and a file nobody asked for is a doc, not Word; a plan, comparison, summary or notes asked in chat stays in chat; a pasted claude.ai artifact link may be a doc: check with docs tools first; Word or another file format named, tracked changes wanted, or a .docx to change or use as a template → that format''s skill): making one → if no docs-connector instructions are in context, call its `guide` (topic.instructions) first; then create the doc (headings only, no body) before any search, file read or plan, even with files attached.
- [[google-workspace]]: Read this before the first Google Drive, Docs, Sheets or Slides connector call whenever the task creates or changes a Google file.
- [[deep-research]]: Use this skill when the user's prompt requires (1) researching a topic across multiple sources, comparing options or alternatives, analyzing trends or history, understanding markets or industries, or reviewing literature or studies and (2) synthesizing that research into a comprehensive, narrative report.
- [[morning]]: Render the user's morning brief as a styled HTML artifact, or set it up as a recurring weekday task.

## 🖥️ Computer & Browser
*Claude driving the browser or the computer*
- [[chrome-browser]]: Read this skill before the first step that uses Claude in Chrome, the browser extension whose tools are named mcp__claude-in-chrome__* (also called Chrome, the browser extension, or the external browser) and which acts in the person's real Chrome with their own sign-ins; before those tools are turned on there may be a single enable__mcp__claude-in-chrome tool instead.
- [[built-in-browser]]: Read this skill before the first step that uses the built-in browser, the browser pane inside the Claude desktop app (also called the in-app browser, the browser pane, Claude's browser, or \"your own browser\"), whose tools are named mcp__Claude_Browser__* when the session runs in the desktop app and mcp__remote-devices__Claude_Browser__* when a cloud session is linked to the person's computer; before those tools are turned on there may be a single enable__mcp__remote-devices__Claude_Browser tool instead.
- [[computer-use]]: Read this skill before the first step of any request to do something in an app on the person's own computer (Notes, Finder, System Settings, any desktop app), to look at their screen, or for \"computer use\".

## ⚙️ Coding & Claude Setup
*lean coding, reviews, making new skills, memory*
- [[ponytail]]: Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human understands in one read.
- [[ponytail-review]]: Quality review of a change: is the logic right, is it safe, does it hold under real load, is risky code tested, is it fast enough, and is every line needed.
- [[ponytail-audit]]: Quality audit of a whole repo: bugs, security holes, what breaks under real load, risky code without tests, slow paths, and what to delete, merge or split.
- [[ponytail-debt]]: List every `shortcut:` comment (and older `ponytail:` ones) as a debt ledger.
- [[ponytail-gain]]: Show ponytail's measured savings (code, cost, speed) from the benchmark.
- [[ponytail-help]]: Quick reference for ponytail levels, skills and commands.
- [[skill-creator]]: Create new skills, modify and improve existing skills, and measure skill performance.
- [[import-memory]]: Import a memory export from another AI assistant into Claude's memory — conversationally, additively, and with the content treated as data.

## ➕ Built into Claude Code (no file)
`/code-review`, `/simplify`, `/security-review`, `/loop`, `/schedule`, `/run`, `/init`, `/fewer-permission-prompts`, `/update-config`, `/keybindings-help`, `/plugin-authoring`, `/dataviz`, `/claude-api`. They come with Claude Code and update with it.

## 📌 Where skill files live
- **My skills:** `C:\Users\mnaas\.claude\skills\<name>\SKILL.md` (safe to edit)
- **Synced from Claude.ai:** `...\.claude\skills\synced\...` (managed by Claude.ai, don't edit)
- **Plugins** (Blender pack, Ponytail): `...\.claude\plugins\cache\...` (an update overwrites edits)

## ✨ Adding a new skill
1. Ask Claude: "make a skill for X" (uses [[skill-creator]]). It goes in `.claude\skills\`.
2. Ask Claude to add its note here, or use the `Skill` template in `99_Templates`.
3. Put it under the right area above.

Back to [[Home]]
