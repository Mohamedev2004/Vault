# Katana Animation Pipeline (Xyzin R6 skill + katana wrist joint)

Used to build the 5 slash animations in `~/Documents/Animations`.

## Skill
- Source: https://github.com/XyzinNyan/Xyzins-R6-Animation-skill, copied to `~/Documents/Animations/anim/xyzin-r6-animation-skill`.
- Pose model m1 uses Roblox axes: forward is −Z and the torso rest centre is at y = 3.
- Pose groups:
  - T = [yaw, pitch, roll, x, y, z]
  - H = [yaw, pitch]
  - RA/LA = [swing, inward, twist, ox, oy, oz]
  - LF/RF = world foot targets
- Keys are splined with PCHIP. Gates:
  - peak speed ≤ 35°/f, broken on purpose for anime snap on strikes
  - legs ≤ 0.15 deep in the torso
- Generator: `anim/gen/katana_cuts.py`. Then run `preview.py` (contact sheets and gates), `export_studio.py` (writes clips.json) and `pack_clips.py` (base64 int16 at 30 fps).

## Katana wrist joint
- The held katana is a Model whose invisible root part, named `Katana`, sits at the grip. The other parts are WeldConstraint-ed to it.
- A Motor6D named `Katana` connects Right Arm → root. C0 = `KatanaClips.KatanaRest` (CFrame(0,−1,0) × rest rotation).
- Each animation keys a `Katana` pose under the `Right Arm` pose, so the blade can turn at the wrist.
- W = [w, r]:
  - w = blade angle from the arm axis toward the front; rest is 95.
  - r = roll about the arm.
- Model frame: +Y points grip → tip.

## Sheath draw (v2)
- The saya sits on the left hip. In torso space:
  - mouth M = (−0.7, −0.8, −0.85)
  - axis into the saya A = (−0.380, −0.199, 0.904)
  - edge-up direction E = (−0.077, 0.980, 0.183)
  - seat depth 0.35
- Sheathed katana frame: X = −E, Y = A, at M − A·0.35. The server welds a "SheathedKatana" copy there. The "Saya" model is built from the shop's Katana Display Set parts (Saya, CapMouth and WrapA), scaled to the blade length.
- **The clip keys the full katana joint Transform, translation included**: Transform = C0⁻¹ · Arm⁻¹ · K_world.
- A per-frame `kmode` blends the blade between two states:
  - 0 = on the saya line at depth s, the hand's projection on A
  - 1 = in the hand, from W
  - in between = slerp + lerp
- Draw (intro): kmode 0 until f124, then 1 by f130. Sheathe (outro): 1 until f50, then 0 by f58, with a slow slide in to the click at f110.
- **Arm IK** uses scipy L-BFGS-B over (swing, inward, twist, ox, oy, oz) to put the grip on the hilt. `RA_aligned(s)` solves the arm and W **together** so the blade lies along the saya axis (edge weight 3). Solving W alone left about 150° of error, and the blade swung through the body.
- Clip = intro (215 f: eyes, draw, face presentation) + the technique middle (the v1 clip, minus its first key) + outro (190 f).
- Code: `anim/gen/cutscenes.py`, `cs_preview.py` (contact sheets with the saya drawn in) and `cs_export.py` (writes `out/packed2`).

## Pack format 3
- Keys are reduced from 60 fps: keep a key wherever an interpolation error is > 0.008 pos or 0.004 quat, with a gap of at most 16 frames.
- Each key has 50 ints: t in ms, then 7 parts × (pos·250, quat·2000).
- Ints are stored as per-column deltas, as zigzag varints, in base64. The checksum is Σ v_i·(i % 97 + 1) mod 1e9+7.
- A clip packs to 12–16K chars, against 33K for the raw int16 format. `ServerStorage.ClipBuilder3` decodes it into `ReplicatedStorage.KatanaClips2`.

## Client timing
- Run the cutscene clock (events, end-of-clip hold, hand-off) on **Heartbeat**. Use RenderStep only for the camera.
- When the Studio window is hidden, RenderStepped doesn't fire, and a cutscene driven by RenderStep stalls with the root anchored.

## Getting it into Studio
- Studio refuses HTTP to localhost, so paste the packed text into `ServerStorage.ClipBuilder`, which builds a KeyframeSequence.
- **Always verify a paste with a per-keyframe checksum.** One wrong character in about 10k gets through the byte-count check; it happened once.
- `KeyframeSequenceProvider:RegisterKeyframeSequence` gives ids that work in Studio only. Live servers need the clips published.
- Root motion is baked into the Torso pose and the HRP pose has weight 0. During the clip, anchor the HRP. At the end, stop the track and move the HRP by EndX/EndZ/EndYaw in the same frame.
- The default player scripts are now built into the engine (no PlayerModule in PlayerScripts), so freeze the player by anchoring the HRP rather than calling GetControls().

Related: [[Slash Cutscene References]], [[Game Animation Rules]]
