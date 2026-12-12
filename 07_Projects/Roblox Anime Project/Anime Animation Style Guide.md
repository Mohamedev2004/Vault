# Anime Animation Style Guide
What separates *anime-looking* from *generic Roblox* animation.

## 1. Strong poses over smooth motion
- Anime is **pose-driven**: clear, extreme, readable silhouettes.
- Hit the pose fast, then **hold** it. Holds sell power.
- Test: every key pose should read as a black silhouette.

## 2. Timing: fast in, hold, ease out
- Anticipation: short and readable (3–8 frames)
- Action: very fast (1–3 frames), so the eye fills it in
- Impact: **hold** (4–12 frames), plus hitstop in the engine
- Recovery: ease out, overlapping hair/cloth/accessories

## 3. Stepped feel ("on 2s/3s")
- For key moves, use **Constant interpolation** in parts so poses snap.
- Mix: smooth on 1s for movement, stepped on 2s for attacks and specials.
- Roblox plays keyframes with easing styles. Use *Constant* easing for snaps.

## 4. Exaggeration & line of action
- Push the line of action (the curve through the spine): C or S curves.
- Wider stances, deeper crouches, stronger twists than realistic.
- Foreshortening toward the camera on punches and kicks.

## 5. Smears & speed
- Roblox animations carry **no bone scale**, so real squash/stretch smears are not possible in the rig.
- Fake them with: trails (Trail / Beam), slash meshes, speed-line particles, and afterimages (cloned transparent rig frames).

## 6. Impact = animation + engine
Impact comes from these working together:
1. Pose (animation)
2. Hitstop: `track:AdjustSpeed(0)` for ~0.05–0.1 s, on both attacker and victim
3. Camera shake + small FOV punch
4. VFX: flash, shockwave ring, particles, ground crack
5. Sound
6. Optional: impact frame (screen flash / inverted colors for 1–2 frames)

## 7. Secondary motion
- Hair, scarves, coats and weapons follow through and settle.
- Use extra bones in the rig, or physics constraints in Roblox.

## Reference to study
- Fight scenes: Jujutsu Kaisen, Demon Slayer, Mob Psycho 100, Naruto Shippuden
- Roblox: top anime battlegrounds games (study timing, hitstop and VFX, don't copy)
- Frame-by-frame: watch sakuga clips at 0.25× speed and count the hold frames

See also [[12 Principles of Animation]], [[Game Animation Rules]]
