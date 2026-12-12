---
aliases: []
tags: [roblox, vfx, audit, studio-mcp]
type: reference
last_updated: 2026-11-10
status: complete
---
# VFX Stage 1 Audit

**Measured 2026-11-10** via Studio MCP (Edit mode), place "VFX trying".

| Check | Result |
|---|---|
| Studio MCP | connected, studio_id changes every session: re-list with `list_roblox_studios` |
| ReplicatedStorage | **empty** (0 children): no `EmitModule`, no `shared.vfx` |
| Workspace | only `Terrain`, `Baseplate`, `Camera` |
| Scripts | LocalScript `StylizedWaterfallController` in `StarterPlayerScripts` (not opened) |
| StreamingEnabled | true: templates for the client go in `ReplicatedStorage` |
| VFX Forge plugin | file `VFX.rbxmx` v**1.4.5** on disk (1,240,067 bytes, 2026-10-28); loading in Studio not verified |
| Node/npm/npx | OK |

## Notes
- The directive mentions VFX Forge v2.4.0-rc1, but only 1.4.5 is on the PC: we work with 1.4.5.
- `search_game_tree` requires `datamodel_type` and `studio_id`; `execute_luau` requires `datamodel_type`; `screen_capture` requires `capture_id`.
- `EmitModule` is per place: the plugin generates it, it is never rewritten by hand; the user accepts VFX-DL.

## Related
[[VFX_Master_Project]] · [[Roblox_Particles_Beams_Trails]]
