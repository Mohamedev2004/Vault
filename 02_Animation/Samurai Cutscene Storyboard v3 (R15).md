# Samurai cutscene storyboard v3 (R15)

The v2 feedback was that all five clips looked the same: they shared the intro (eye glow, draw) and the outro (sheathe, click). The eye effect was overlay parts on the face, and the rig was R6.
v3 rules:
- Every clip has its own opening, technique, camera and finish.
- Eyes = the player's own face texture, recoloured (EditableImage on face.png), not parts.
- R15 rig, with AnimationConstraint-safe poses (joint Transforms from keyframes only).
- Motion rules, applied to every cut: anticipation, then a fast strike, then a hard stop (snap ease), then follow-through and settle.
- Every pose holds for at least 6 frames. The camera cuts on the action.

| # | Clip | Opening | Technique | Finish | Camera |
|---|---|---|---|---|---|
| 1 | Crimson Serpent | Seiza (kneeling), eyes closed, breathing | Eyes snap open red. Koiguchi (thumb on the guard), rise onto one knee with a horizontal nukitsuke, raise overhead (furikaburi), vertical kirioroshi: the two slashes fly as a cross | Chiburi (flick the blood off), slow noto (resheathe) kneeling; the cross bursts on the click | Low front, side dolly, push in on the eyes |
| 2 | Azure Crescent | Standing, wind, hand drifts to the hilt | Upward gyaku-kesa draw, then hasso stance hold (eyes flash blue), then step-in kesa down, then Tsubame Gaeshi (swallow return) up: a V of two crescents | Turns away with a fast spinning resheathe; the V shatters into ice | 3/4 orbit, whip-pan following the swallow return |
| 3 | Flame Dash | Deep crouched iai stance, lean forward, eyes flash orange | Shukuchi: vanishes 14 studs forward in 6 frames, a fire trail, one horizontal cut | Stands with its back to the cut, blade out. Beat. The fire line erupts behind, then chiburi and a slow sheathe while standing | Wide side, then over the shoulder behind the player |
| 4 | Void Iaido | Head bowed, still, purple void gathering | Head rises and the eyes flash. A slow tachi draw upward into jodan (above the head), held. One massive downward cut, and the slash travels far | Noto, click, and the void slash detonates (reference 8) | Slow push, low hero angle |
| 5 | Inferno Wheel | Draw, then a two-handed chudan stance, eyes flash gold | Two spinning horizontal cuts (wheel), a leap, a plunge into the ground with a fire pillar | Kneels with the blade planted; pulls it out, then resheathes | Overhead crane, then ground level |

## Status (2026-12-17)
- All five clips are authored in anim/r15/clips/*.py, exported as R15P3, built in Studio and playtested. Place saved as version 13.
- Each clip's Events attribute drives its FX and camera, using these markers:
  - Azure: Rise, EyesFlash, Kesa, Gaeshi, Seigan, Click
  - Flame: EyesFlash, Dash, Cut, Erupt, Chiburi, Click
  - Void: EyesFlash, Draw, Jodan, Cut, Click
  - Inferno: Draw, EyesFlash, Spin1, Spin2, Leap, Plunge, Click
- FlameDash ends 14.5 studs forward (EndZ −14.5). The root is handed off in the same frame.
- Lessons:
  - Keep body shots at least 6.5 studs from the avatar.
  - Big Neon spheres and rings wash the frame out; keep plunge and spin FX thin.
  - Positive pitch = lean forward in auth.py.
- Eye flash works (place v14): a classic-shaped face head is welded on for the cutscene because the R15 mesh head bakes its face into a texture scripts can't edit.

## Sound (2026-12-17)
- Uses the Audio API: AudioPlayer → Wire → AudioDeviceOutput (2D, local only).
- Each clip has a `sounds` cue list in CUTS, timed like its events. Shared helpers add sounds too: eye ignite = chime, every flying slash = whoosh (plus fire for fire slashes), click = sheathe + boom.
- Background: wind and taiko loops that fade out over 1.2 s at the end.
- Assets are free Creator Store audio, mostly Pro Sound Effects:
  - draw 9119744718, sheathe 99617664060068, slash 5789211405, chime 9125644905, boom 9117876706
  - fire 9125616715, dash 9113080422, rock 9118666794, wind 8202539690, taiko 106613656874802
- Avoid uploads ripped from other games (Zelda, JJK, Silksong and so on).
- Eye close-ups: camera at least 4.6 studs from the head, FOV at least 28.
- Lit eyes: a dark socket shade plus a solid saturated eye. A strong bloom or head light washes the pale face white and hides the eyes.

## Clips 6–7: slash travels and hits an object (2026-12-17)
Pattern (from the two TikTok refs): cool move, then the slash travels, then impact (hitstop + dust), then the object holds, then the sheathe click makes it fall apart.
Areas at x 96 / x 128; each has a `Target` model 34 studs ahead. The client hides the real target and plays the hit on a local copy (`targetBegin`/`targetEnd`), restored 3.5 s after the cutscene.

### 6. Golden Ascension (clips/golden.py, EndZ -0.8, katana RuinSovereign)
Hand to hilt → eyes gold (1.6 s) → draw into waki-gamae (2.0) → held breath while gold + black ink streaks gather (2.67) → KIRIAGE rising diagonal cut (4.3): gold crescent + ink shadow fly to the stone monolith, the cut glows → zanshin → chiburi (6.5) → noto click (8.43): the top half slides down the cut and topples.
Monolith = Lower/Upper groups split by two WedgeParts (seam invisible); attributes CutA/CutB/Depth.

### 7. Ember Piercer (clips/ember.py, EndZ -1.75, katana ScarletEmpress)
Quick draw (0.87) → kasumi guard, blade at the temple aimed at the boulder, eyes ember (1.73) → hiki pull-back with rings closing in (2.93) → TSUKI lunge (3.77): ember lance with spiralling embers pierces the boulder (glowing hole, cracks, fire) → recover → chiburi (5.87) → click (7.77): the boulder bursts into chunks.
Boulder = Core + 16 chunks, attribute Radius.

### Tools
RBXMonkey Blender add-on v3.1.3 (extensions.blender.org, still awaiting review, GPL-3, code scanned clean) installed in Blender 5.3.1; zip at ~/Documents/Animations/tools. Its live sync needs its own Studio plugin, so clips are still authored in anim/r15 and the add-on is used as a rig reference (template_r15_bones.json).

## v4 storyboard (2026-12-17): shared iai opening + long travel to a far target (all 7)
Request: "player pulls the knife out, cuts, the slash travels LONGER to the object and destroys it; exact opening like TikTok @skibidirizzler107 7687342361751407902; dopamine; no reward UI".
- **Shared opening** (anim/r15/opening.py, 0–2.2 s, every clip): crouched low iai stance, head bowed → snap close on head → extreme side close-up of the slow level draw (light burst + sigil ring at the scabbard mouth, sparkles run along the steel) → eyes ignite → horizontal nukitsuke cut. Markers Koi 0.733 / EyesFlash 1.333 / Nuki 1.733. Each clip's own tail is spliced after a 22-frame bridge (`with_opening`).
- **Travel** (client `travel()`): signature cut flies ~110 studs to a target at pad-local z −110; camera rides beside the crescent (FOV 74→58, radial speed lines) while the player's clip runs at 0.18 speed (`ctx.slow`), then an impact cam: white/black impact frames, shock rings, dust, boom → target destroyed. Click → `settle()` dissolves debris into sparks. No reward UI.
- Targets (SlashAreas/<clip>/Target, attrs Kind/Radius[/CutA/CutB/Depth]): Crimson torii (Split, vertical cut), Azure ice crystals (Shatter, twin V crescents), Flame 3 straw dummies (Shatter + burn, ground fire slash), Void stone tōrō (Split, giant ground void crescent), Inferno brick wall (Shatter, ground shockwave), Golden monolith (Split, gold + ink shadow), Ember boulder (Boulder, lance).
- Verified: packs checksums match, Crimson + Flame playtests recorded, console clean. Place saved v24.

## 8th cutscene: HEAVEN'S DEPARTURE (2026-12-18), ref YouTube H8Gj7VMpxFw (Divine Departure clash)
- Area SlashAreas/HeavensDeparture at x 160 (clone of Ember pad, red), katana CrimsonSun, clip KatanaClipsR15.HeavensDeparture (anim/r15/clips/heavens.py, export name "Heavens", 9.67 s, EndZ -10.1, chk 363115).
- Own opening (cut.noOpen = true skips the shared iai OPEN): stillness + red-black haki bolts, ground cracks, floating pebbles -> eye close-up + title -> one-handed draw (left hand stays on the saya) -> blade raised, sky lightning hits the tip -> crouch -> leaping dash (10 studs) -> frozen impact frame at the top -> diagonal down-cut into a lunge -> crescent + black shadow flies to the target (travel onHit hook) -> PHOENIX (procedural neon rig: body/neck/head/beak/crest, 3-bone wings x 15 feathers, 5 tail streamers) rises out of the hit, 2 beats, rears back, dives -> gold-core dome blast + feather rain -> chiburi, noto, click.
- Target: iron siege cannon on a carriage + shot pyramid + powder kegs (Shatter, Radius 4.5), z -110.
- Lessons: phoenix colours must stay deep red/gold (white-hot cores wash out under bloom); pebbles <= 0.28 studs or they fill low shots; trigger box spans z 0..5.2, teleport tests to z 2.6 (z 0 is on the edge).
- Verified by recorded playtest, console clean. Place saved v28.
- 2026-12-18 later: user asked to REMOVE the phoenix (code deleted; hit = cannon shatter + gold-core dome blast only; sign sub = "RED HAKI, CANNON BREAKER").
- Faster noto on ALL 8 clips: anim/r15/fastnoto.py (APPROACH 14 frames to the sheathe pose, NOTO 22 frames blade home; later keys/events shift earlier). Each clip file calls fast_noto(KEYS, EVENTS, NOTO_IN, NOTO_END) before export. Clips ~0.7-2 s shorter.

## 9. Stormstep · one flash (2026-12-18)
Reference studied for cinematography, not copied: a 29 s thunder-iai "first form" scene (youtube xIwSsfeuxo0, sound re-design cut).
**Why our older clips feel robotic/rushed:** constant tempo (a new pose, effect and camera move every second), pose-to-pose
snapping without anticipation/overshoot, the dash shown in full, slow motion on the travel instead of the impact, instant payoff.
**Rules taken from the reference (use for new cutscenes):**
- ~80% build-up, ~5% strike, ~15% aftermath. Build-up = sparse cuts of close-ups (feet, breath, hand on hilt, eyes), each held 1.5–3.5 s, slow dollies.
- Right before the strike: a tiny figure in a wide high shot + silence (music drops out).
- The strike itself is never shown: 1–2 white flash frames + after-image streak, then a BURST of rapid cuts (≈0.4 s each).
- Slow motion only on the aftermath (dust, debris, lightning on the floor, the cut on the target). Particle TimeScale 0.2–0.35 while the scene runs at real time.
- The hero holds the follow-through pose; a glint runs along the blade; the target breaks LATE, behind the still hero; slow fade to black.
- Low ground-level angles; one warm key light; darker colour correction.
**Build:** clip `anim/r15/clips/stormstep.py` (O_CROUCH stance with breath keys, koiguchi, eyes, coil, a 6-frame dash with the draw inside it,
landing on the right knee at z −20.9, held follow-through, fast_noto, release). Pack "Storm" → KS `StormstepIai` (15.77 s, chk 1566804, EndZ −20.9).
Area `workspace.SlashAreas.StormstepIai` at x 192 (clone of Heaven's, gold, katana RuinSovereign) with `Posts` (3 straw makiwara, Upper/Lower, CutY 2.6).
Client: `CUTS.StormstepIai` (noOpen) + helpers slowBurst/slowDust/breath/screenBand/floorLightning/posts*/fadeToBlack; bolt() got `o.core`.
Tested: recordings wob-69400000091/92, console clean. Place saved v34. Client hash 818802031 (106359 B).

**Rework (same day, user):** "instead of dash and cut bamboos make it slash and the slash travels and hit an object" + breath "sideways right and left his mouth".
- Clip rewritten: no dash; one horizontal draw-cut in place (O_KOI -> O_NUKI), held, fast_noto, stand. 454 frames, 15.1 s, chk 2727870, EndZ -0.3. Old dash clip backed up as scratchpad stormstep_dash.py.
- Posts deleted; new area `Target` = stone lantern at (192,0,-80): Lower (kiso, sao) / Upper (chudai, glowing hibukuro, kasa, hoju), Kind "Held", CutY 5.5, CutA/CutB.
- Cut event: flash + impact frames, arc, floor lightning at his feet, then travel() (gold crescent, chase cam, slow-mo) -> impact Kind "Held" = monolithHit (glowing seam, no break) + band/sparks/dust.
- Payoff: 0.1 s after the sheathe click the lantern top slides along the cut and topples (lanternTopple, 2.3 s), shot from behind him, then fade (delayed 0.45 s).
- breath(): two jets from the mouth corners, aimed along head RightVector +/-; breath shot moved in front of the face (fov 26).
- Tested wob-69400000095, console clean. Place saved v37. Client hash 690922652 (105063 B).
