---
tags: [project, roblox, character, r6, roster]
---
# R6 Character Roster
Every finished character. Files are in `C:\Users\mnaas\Downloads\r6-characters\`. Part of [[R6 Characters Home]].
All three are practice pieces (anime look-alikes), not for the game.

## Swordsman (green bandana)
- **Files:** `build_swordsman.py`, `add_head.py -- 180 90`, `tint_face.py` (defaults), `fix_pad.py`, `r6_swordsman.blend/.glb/.fbx`
- **Sheet:** `references/clothing-sheet.png`
- **Catalog:** face 17719663566 (picked by the user from the catalog), hair 87967233668831 ("Zoro Hair", has its own earrings)
- **Turns:** face 180, hair 90
- **Outfit:**
  - bare muscled torso with a scar
  - long green robe with gold toggles
  - knit belt, rolled waist drape, red sash
  - black bandana with knot and tails
  - boots
- **Fixes:**
  - boots greyed by padding
  - bandana over the eyes
  - doubled earrings
  - tails hidden under the hair
  - face skin tint
  - robe made to follow the legs
- **Result:** 8,472 tris. The user's verdict: "everything is perfect".

## Gintoki
- **Files:** `build_gintoki.py`, `add_head_gintoki.py -- 180 180`, `tint_face.py references/gintoki-sheet.png 170 90 300 260 hairface/gintoki_face`
- **Catalog:** face 78571598231521, hair 102022393264684 ("Gintoki Sakata Hair Alt")
- **Turns:** face 180, hair 180
- **Outfit:**
  - black shirt sleeve with a red cuff on his right arm, white kimono sleeve with blue waves on his left
  - open collar showing the chest
  - blue sash, with a black belt under it
  - kimono skirt open over his right leg
  - black pants, buckled boots
- **Fixes:**
  - padding would grey the pants (wrote `pad_components.py`)
  - kimono opening on the corner hid the pants
  - hair back to front
- **Result:** 8,625 tris. Not modelled: the high collar.

## Blackmore (mask + hood)
- **Files:** `build_blackmore.py`, `add_head_blackmore.py -- 180 0`
- **Catalog:** mask 115948292455052 (FaceFrontAttachment), hood 79673370277851 (HatAttachment)
- **Turns:** mask 180, hood 0
- **Outfit:**
  - purple coat with a gold-eyelet capelet, grey cuffs
  - wrapped sash, jagged waist skirt to mid-thigh
  - comma-print pants
  - tall grey boots with eyelets
- **Fixes:**
  - skirt hid the pants
  - hood back to front
  - orange gap between mask and hood
  - hood export missing on the first try
- **Result:** 5,462 tris.

## Next character checklist
1. The user sends the sheet + the face/hair (or mask/hood) IDs.
2. Follow [[R6 Character Pipeline]].
3. Add a section here and a row on [[R6 Characters Home]].
