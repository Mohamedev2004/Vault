---
tags: [project, roblox, character, r6]
status: active
started: 2026-12-09
---
# R6 Anime Characters
Anime-style R6 characters for Roblox, made in Blender with the [[roblox-character-modeling]] skill (the Ominia method).
**Decision (2026-12-09): this is how every character is made from now on.**

## Where everything is
- **All characters in ONE folder:** `C:\Users\mnaas\Downloads\r6-characters\`
- **The skill:** `C:\Users\mnaas\.claude\skills\roblox-character-modeling\`. Its worked runs are in `ominia/Roblox/Anime-Characters/techniques/photo-to-sheet-chatgpt.md`, sections 2d–2f.

## Notes
- [[R6 Character Pipeline]]: the step-by-step method, start to finish.
- [[R6 Character Lessons]]: every mistake and fix so far.
- [[R6 Character Roster]]: each finished character, with its sheet, catalog IDs, turns and fixes.

## Who does what
| Me (the user) | Claude |
|---|---|
| Make the clothing sheet in ChatGPT | Copies the sheet into `references/`, pads it, measures the panels |
| Pick the face and hair (or mask/hood) in the Roblox catalog and send the IDs | Loads them in a blank Studio place and pre-selects each Handle |
| Right-click → Save / Export → Export as Obj, to the paths Claude gives | Fits them, checks turns, tints skin, runs the seam check, exports |
| Look at the turnaround and say what's wrong | Fixes it in the **same file** |

## Status
| Character | File | Tris | State |
|---|---|---|---|
| Swordsman (green bandana) | `r6_swordsman` | 8,472 | ✅ done, robe follows legs, face tinted |
| Gintoki | `r6_gintoki` | 8,625 | ✅ done |
| Blackmore (mask + hood) | `r6_blackmore` | 5,462 | ✅ done |

None tested in Roblox Studio yet (Avatar tab → Import 3D, rig type R6).

Back to [[Projects Index]] · [[Modeling MOC]]
