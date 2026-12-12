---
tags: [project, roblox, character, r6, lessons]
---
# R6 Character Lessons
Everything that went wrong and the fix. Part of [[R6 Characters Home]]; the method itself is in [[R6 Character Pipeline]].

## Method
- **Projecting a photo onto the rig was rejected.** Hand-modelled clothes with self-painted textures (a method learned from a YouTube video) were rejected too. The user's sheet + the Ominia projection is the method.
- **The user makes the sheet and picks the face.** Don't generate the sheet; ask for catalog IDs.
- **Revisions overwrite the same file**, never a new one. The user reloads it with File → Revert.
- **One folder for all characters:** `Downloads\r6-characters\`. Each character's files are named after it.

## Sheet and texture
- **Padding:** `pad_sheet.py` uses a darkness test, so it turns black boots and pants grey. Use `pad_components.py` (pads by drawn shape) for any sheet with black clothes.
- **Box outlines on tops:** a top face (shoulders, torso top) mapped to a panel edge draws a pale outline. Use a plain colour patch instead.
- **Ragged panel edges:** if a panel's edge column is ragged (the drape's left side), start the UVs a few % in from it.
- **Face skin vs body skin:** catalog faces are paler and pinker than sheet skin. `tint_face.py` scales skin-coloured texels to the sheet's median skin; eyes and lines keep their colour. When the body only shows skin on the chest, sample the chest.

## Cloth pieces
- **Skirt opening:** on the squarish superellipse loop the parameter angle is not the geometric angle. An opening at −0.08 turn landed on the corner and hid the pants. Start an open skirt exactly at front centre (`D0 = 0`, `SPAN = 0.75`).
- **Patterned clothes must stay visible:** a full-length skirt hid Blackmore's comma-print pants, so it was cut to mid-thigh.
- **Bandana height comes from the face:** its lower edge must sit above the eyes (z ≥ 2.7 for the swordsman face). Tails go over the back hair, not under it.
- **Animation:** skirts and robes weighted only to the torso let the legs poke through when walking. `follow_legs()` shifts the lower rings to the legs (up to 60% at the hem). A short skirt barely moves, and that's fine.

## Face, hair, mask, hood
- **Turns are never constant.**
  - Faces were 180° each time.
  - Zoro hair needed 90°, Gintoki hair 180°, Blackmore hood 0°.
  - Render the head from 4 sides before the sweep.
  - The automatic "dark texels face front" check fails on pale faces (it printed (0, 0, 0)). Then judge by render.
- **Doubled pieces:** Zoro hair carried its own earrings, so the modelled ones were removed.
- **Mask gap:** a mask placed exactly on the face front floats in front of the hood. From the side the orange head showed through the gap. Fix: set the mask 0.08 back and colour the plain head like hood shadow.
- **Catalog items need backface culling** (they have an inverted-hull outline).

## Studio export
- **Studio can't reach the Explorer right-click menu** (one try selected the wrong row). The user does the Export as Obj clicks; Claude pre-selects each Handle and gives exact paths.
- **An export can go missing:** a second export most likely went to the last-used folder or was cancelled. Check each folder for its `.obj` first. If one is missing, select that Handle again and give the path again.
- **Use a blank Baseplate only.** Never load catalog items into the game place (Biome Map). Clear `R6_Candidates` afterwards and don't save the place.

## Blender and checks
- **"It doesn't show at all"** = Solid view (grey). Save files in Material Preview.
- **Script edits:** a comment inserted mid-line can swallow a comma or the rest of a line. Two runs broke this way; re-run and check the output after every patch.
- **Check order:** turnaround → head from 4 sides → 25-tile seam check → pose test → export → re-import the `.glb`.
