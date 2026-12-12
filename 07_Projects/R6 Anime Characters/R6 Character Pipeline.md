---
tags: [project, roblox, character, r6, pipeline]
---
# R6 Character Pipeline
The method that works, in order. Part of [[R6 Characters Home]]. Mistakes behind each rule: [[R6 Character Lessons]].

## 1. The sheet (the user)
- Make the clothing sheet in ChatGPT with the prompt in the skill's `photo-to-sheet-chatgpt.md`.
- Layout, left to right:
  - upper row: front torso+arms, back torso+arms, two arm sides, then extras (sash, belt, drape, cuffs)
  - lower row: pants front, pants back, two leg sides, boots and soles
- On a black background.
- Claude copies it to `references/<name>-sheet.png`.

## 2. Pad the sheet
- `py -3 -I pad_components.py references/<name>-sheet.png` → `<name>-sheet-padded.png`.
- It pads by **drawn shape**, so black pants and boots stay black.
- The skill's old `pad_sheet.py` pads by darkness and turns black clothes grey.

## 3. Measure the panels
- Label the drawn components (brightness > 12, closing 2) to get the box of each piece.
- Read row runs and column extents to split arms from torso. The arms are usually shorter than the torso in the drawing.
- Write the boxes into a `PNL` table, plus a few `PATCH` points (plain colour spots) for tops, insides and hands.

## 4. Build the outfit: `build_<name>.py`
Start from the last character's script: keep its helpers and swap the panel table, the body UVs and the cloth pieces.
- **Rig:** standard R6 from the skill (`assets/standard_r6_rigged.blend`).
  - Rig space is studs, Z up, front −Y.
  - Torso z 0..2, legs −2..0, arms |x| 1..2, head cylinder r 0.6 at z 1.9..3.1.
- **Body UVs:** each face picks a panel by its normal.
  - Front and back faces use the front and back panels.
  - Torso sides reuse the front panel's edge column, so there's no seam.
  - An arm with no side drawing reuses its own front panel.
  - Tops, insides and hands use plain patches.
- **Cloth pieces:** ring bands (sash, belt), a skirt or robe (a ring or an open arc), and boot shells (bottom face uses the sole drawing).
  - Give skirts a Solidify modifier.
  - Run `follow_legs()` on skirts so their lower part follows the legs in walk cycles.
  - Shape a jagged or asymmetric hem from the drawing's outline, one value per 1/12 of its width.
- **Material:** one material on the padded sheet. Emission for the flat unlit look, plus Principled wired in for export. UV layer named `SheetUV` only.
- **Rigging:** each piece is parented to the armature with identity inverse, a vertex group named after its bone (`Torso_00`, `Head_01`, `Left Leg_04`, `Right Leg_05`) and an Armature modifier.
- **Check:** render a turnaround. The garments must cover the right parts, and patterned clothes must stay visible.

## 5. Face and hair from Studio (the user picks, Claude loads)
- Load the catalog IDs in a **blank Baseplate** (never the game place) with `game:GetObjects`.
  - Hair handle at (0, 10, 0), face handle at (−3.6, 6, 0).
  - Log each attachment's position.
- Pre-select each Handle, then the user does right-click → Save / Export → Export as Obj to `hairface/<name>_face/` and `hairface/<name>_hair/`.
- **Before building, check that every folder has its `.obj`.**

## 6. Fit the head: `add_head_<name>.py -- <face turn> <hair turn>`
- Place each piece by its attachment. Blender point = (sx + ax, −(sz + az), sy + ay). Targets:
  - face centre → (0, 0, 2.5)
  - face front (masks) → (0, −0.52, 2.5)
  - hair or hat → head top (0, 0, 3.1)
- Turns: start at 180°, then **render the head from 4 sides and fix any turn that's wrong**. Turns are not constant.
- Turn backface culling on (catalog items have an outline shell).
- Hair under a bandana or hat: clamp it inside it.
- A face head replaces the plain head (hide `Object_18`). Masks and hoods keep it, coloured as hood shadow.
- Tint the face: `py -3 -I tint_face.py references/<name>-sheet.png x0 y0 x1 y1 hairface/<name>_face` (the box is a skin area of the sheet).

## 7. Check and ship
- **Seam check:** `join_sweep.py` + `join_sweep_sheet.py` → 25 close-ups in `sweep_<name>/`. Must be clean before showing.
- **Turnaround:** `render_eevee.py` + `montage.py` → `preview/<name>_vN_all.png`.
- **Pose test:** rotate a leg, an arm and the head 30°. Every piece on those bones must move.
- **Export:** `export.py` → `.glb` and `.fbx`. Re-import the `.glb` into an empty scene: the rig, every mesh and every texture must be there.
- **Save** the `.blend` in Material Preview (Solid view looks grey and textureless). Delete `.blend1` backups.
- **Clean up:** clear `R6_Candidates` from the Studio place, and don't save that place.
- **Revisions:** always update the same file. If the user has it open, tell them File → Revert.

## Commands
Blender, headless: `"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --factory-startup --python <script> -- <args>`
Skill tools: `C:\Users\mnaas\.claude\skills\roblox-character-modeling\tools\`. Always give them absolute paths.
