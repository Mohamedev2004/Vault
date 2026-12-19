# Voxel Pets v2 (zones 1 and 2 restyled)

> **User feedback, 2026-12-15:** v2 was "all small": one chibi size and one template. It is replaced by v3, which uses real per-species sizes and anatomy: see [[Gameplay Reference - Animal Sizes]]. The chibi v2 set is kept in `creatures2_chibi/` and `out2_chibi/`.

Status: **all 20 Meadow Farm and Dark Forest animals rebuilt** on 2026-12-15 in the clip-2 pet style, after the frame-by-frame [[Animal Clips Style Study]]. They replace v1 in the same Studio place. v1 is kept in `out/` and `creatures/`. Earlier builds: [[Meadow Farm Animals Build]], [[Dark Forest Animals Build]].

## Where
- Sources: `~/Documents/Animals/creatures2/`
  - `voxlib.py`: voxel grid, greedy merge, tone noise
  - `chibi.py`: eyes, blush, nose and shared clips
  - `birdkit.py`, `forest2.py`, `_fork_bug_common.py`: family helpers
  - one `.py` per animal
- Build: `./build2.sh <animal>.py all` writes to `out2/<Name>/` (sheet, gif, Data/Clips luau, .blend).
- Studio: `studio/Animals.rbxlx`. `make_place.py` prefers `out2` over `out`. The showcase models were rebuilt in place, keeping position, Order, Highlight and NameTag; name tags now sit on the model top.
- Studlib export now writes a `NoStud` table, so v2 parts are SmoothPlastic with no 1-stud studs.
- Refs: `refs/voxel_pets_v2/` (all 20 sheets, `all_20_v2.jpg` montage, Studio screenshots).

## Numbers
- Voxel = 0.05 m = 0.25 stud. Pets are about 4.5 to 9.5 studs tall: ladybug smallest; donkey and moose biggest.
- 395 to 800 Parts each, about 11k in total.
- Largest Data module: Porcupine at about 165k chars, under the 199k cap.

## Still open / ideas
- Per-voxel stud tiles (the exact clip-2 tile look) need one uploaded stud image used as a Texture at StudsPerTile 0.25. Not done: it needs the user's OK to upload to their account.
- Minor: owlbear tufts read a bit like horns, moose antlers are thin side-on, the donkey kick is partly hidden, the pheasant tail is thin.
- Props (capybara-tangerine style charm items) and the clip-8 pet index card are good next steps. Glow/aura belongs to mutations (clip 6).
