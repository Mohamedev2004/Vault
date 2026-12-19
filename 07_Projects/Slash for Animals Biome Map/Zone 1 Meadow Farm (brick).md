# Zone 1 – Meadow Farm (brick rebuild, 2026-12-15)

Source: Zone_01 - Meadow Farm.pdf (8 concept sheets, in ~/Documents/Animals/zone1_brief/).
Built with the lihfolk-stud-voxel brick pipeline, one folder per creature in ~/Documents/Animals/zone1/<Name>/
(`*_brick.py`, `out_*_brick/<Name>_rig.glb`, `make_clips.py`, `<Name>Clips.luau`, `compare.png`).

| Creature | Size (studs, W×H×L) | Signature | Model asset | Clips asset |
|---|---|---|---|---|
| Chicken | 1.4×2.4×2.9 | Peck | 131267984149206 | 83154888787896 |
| Rabbit | 1.1×2.4×1.6 | Hop | 134392221899791 | 123362395141591 |
| Sheep | 4.0×4.6×6.2 | Bell | 128456204649347 | 76960277226843 |
| Pig | 4.7×3.8×7.5 | Wallow | 72658581199284 | 79995551674946 |
| Cow | 7.6×9.1×14.0 | Moo | 87930811215722 | 77644974320549 |
| Golden Goose | 9.1×5.6×7.7 | LayEgg | 138948830190094 | 128429728011795 |
| Golden Ram | 9.2×7.2×11.0 | Charge | 100455471337505 | 116858439183447 |
| Unicorn | 11.0×11.8×16.0 | Rear | 121309104081155 | 138841964292469 |

## Studio (Animals place 111291586162554)
- Folder `workspace.Zone1Showcase`, row along x = -44..40 at z = 0, sign "Meadow Farm" brought back from hidden storage.
- `ServerStorage.Zone1Placer` (ModuleScript): `place(name, modelId, clipsId)` loads model + clip pack, scales to sheet height, grounds it, adds NameTag. Re-running it swaps a creature (old one goes to HiddenAnimals as `<name>_old`).
- `zone1/pack_clips.py <Name> <Clips.luau> <out.rbxmx>` packs Clips + Data modules (escaped XML).
- AnimateShowcase now supports an optional `Events` table in clips: `{frame, "GemFlashOn"}` lights parts whose names start with `gem` (Neon + PointLight), `...Off` restores. Used by Cow (Moo gem) and Golden Goose (LayEgg egg).

## Review rounds
- Pig: sent back once (flat box body) → plated body, protruding snout, separate head, visible legs.
- Golden Ram: sent back once (horns hidden in fleece) → open banded horn coils, bigger head, cleaner gold fleece.

## Known gaps
- Chicken peck stops ~0.3 stud above ground (short neck on sheet).
- Golden Ram horn ring blockier than the sheet's smooth C.
- Unicorn horn glows constantly (no extra flash on Rear).
- Rabbit eyes amber (text) vs darker brown (art).

![[refs/zone1/studio_zone1.jpg]]
