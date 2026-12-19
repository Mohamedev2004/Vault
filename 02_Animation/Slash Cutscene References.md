# Slash Cutscene References (8 TikTok clips)

Studied for the Slash for Animals **Animations** place (Dec 2026). The clips are VFX showcases with music and no speech. Frames are in `~/Documents/Animations/anim/refs/ref1-7_sheet.jpg`.

| # | Link | What it shows | Used in |
|---|---|---|---|
| 1 | https://vt.tiktok.com/ZSG9MHA12/ | "Laser eye ability" (Astra 6.3): red caped figure; the laser draws a fiery S/8 on the ground, then the ground explodes | Crimson Serpent: S-shaped double diagonal, then a ground explosion with cracks |
| 2 | https://vt.tiktok.com/ZSG9MUsS9/ | Blue crescent slashes, a spin, a dash with blue VFX | Azure Crescent: spin sweep, flying crescent, dash-through cut |
| 3 | https://vt.tiktok.com/ZSG9MfHou/ | "Rengoku dash": fire dash with orange line trails and bursts | Flame Dash: iai charge, fire line on the ground, afterimages |
| 4 | https://vt.tiktok.com/ZSG9MamS8/ | Purple-eyed samurai: close-up with the blade across the face, dash past the enemy, crouch behind them, sheathe, purple dome | Void Iaido: the whole structure (present, vanish, delayed cuts, click, dome) |
| 5 | https://vt.tiktok.com/ZSG9MyDW3/ | Guts-style red/black berserk with heavy close cuts | Crimson palette, heavy slam, hit-stop |
| 6 | https://vt.tiktok.com/ZSG9MV85S/ | Fire spinning slashes around a white R6 | Inferno Wheel: horizontal spin, vertical fire wheel, slam pillar |
| 7 | https://vt.tiktok.com/ZSG9MftTR/ | "VFX mash up" (Anim: Juni, 5 VFX artists): katana cutscenes in gold, fire, sakura and dark styles | Overall cutscene language: letterbox, camera cuts, flashes |
| 8 | https://vt.tiktok.com/ZSG9fuVRG/ | **Main reference for v2** (21.7 s, two ~11 s takes): purple eyes ignite in a face close-up; iai draw across the face in front of vertical blue/magenta neon bars; spin leap with a purple swirl; slashes; crouch-sheathe close-up at the hip; purple dome; black/white manga impact frames; calm end pose with a hand on the hilt | All 5 cutscenes (v2): eyes → draw from the saya → technique → sheathe → click detonation. Frames: `refs/ref8/`, `refs/ref8_sheet.jpg` |

## The cutscene recipe they share
1. **Present the blade.** Start with a close-up of the character holding the katana.
2. **Snap.** The strike frames go far past 35°/f, and a dash is 2–4 frames.
3. **Hit-stop.** Freeze the animation for 0.08–0.1 s on contact (track:AdjustSpeed(0.03)).
4. **Reaction stack** on the hit, all at once:
   - screen flash in the theme colour
   - camera shake
   - FOV punch of 10–14°
   - an expanding ring and sphere
   - particles
   - target knockback
5. **Delayed cuts** (from ref 4): draw the slash lines on the target, hold them, then detonate them on the sheathe "click".
6. **Camera:** cut between 4–8 keyed shots, with a low angle for leaps and a wide side angle for dashes. Keep the camera at least 4 studs from the torso.
7. **One theme colour** per move (main, hot core, dark), plus a colour grade (ColorCorrection) during the cutscene.

## v2 structure (from ref 8, the user's pick): no opponent
The user said: "the animation shouldn't target an opponent … a cutscene performing a slash, and the slash travels in space … the eye glow, the sword open from its cover, and the slash then." It should also be longer.
1. **Eyes** (about 1.1 s in): a close-up on the head with neon streak bars behind it (a SurfaceGui backdrop that follows the camera). The eyes ignite with trails and a light.
2. **Draw**: the thumb pushes the guard, then the blade slides out of the saya along the saya axis and whips across the face. A glint at the mouth, then a held "presentation" shot with the move's title.
3. **Technique**: each slash is a neon crescent that **flies 50–70 studs** with trails. Where it stops it leaves a thin, flickering **scar hanging in the air**.
4. **Sheathe**: a twirl, the blade lined up with the saya, a slow slide in, then the **click**.
5. **Click**: hit-stop, then 4 impact frames alternating positive and inverted (flat silhouettes in a ViewportFrame). Every hanging scar detonates (sphere, ring, burst, then a ForceField dome).
6. **End pose**: hold for about 1.4 s with the eyes still glowing, then hand back control.
Each cutscene lasts about 9–9.4 s of clip plus a 1.4 s hold, so 10.5–11.5 s in total. v1 was about 4 s.

Related: [[Katana Animation Pipeline (Xyzin R6 + wrist joint)]], [[Game Animation Rules]], [[VFX Index]]

## Hit-the-object references (2026-12-17)
- **https://vt.tiktok.com/ZSGxrXmx6/**: "Golden Swordsman" by o_eduh_dev (open-source Roblox animation, 15 s).
  - Camera: very fast handheld cuts, extreme close-ups of the blade and torso, low hero angles.
  - Slashes: black ink-brush streaks layered with gold energy and sparks.
  - Finale: one big slash cuts the tall stone arch behind the swordsman.
  - Takeaway: contrast (black ink + gold) reads better than pure glow; the *object* sells the power.
- **https://vt.tiktok.com/ZSGxrgWP5/**: "vfx slash progression" by card_dev (17.7 s).
  - Slashes: layered fire crescents (dark-red outer arc, orange body, white-hot ember core), plus wide horizontal swing rings.
  - Finale: a horizontal slash cuts a rock; the halves slide apart with a dust burst.
  - Takeaway: the cut object should split along the slash plane and move *after* the hit (delay = power).
- **Pattern for "slash hits an object" cutscenes:** the move → the slash travels (camera follows it or cuts to the target) → impact (hitstop, flash, dust) → the object holds for a beat → the sheathe click makes it fall apart.
  - That last step is the classic samurai trope: the cut is only seen when the blade is sheathed.
