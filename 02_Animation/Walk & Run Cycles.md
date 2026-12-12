# Walk & Run Cycles
## Walk (24 fps)
Key poses: **Contact > Down > Passing > Up > Contact**
- Normal walk: ~24–32 frames per full cycle (2 steps)
- Hips: lowest at Down, highest at Up
- Arms swing opposite to legs
- Hips rotate and tilt; shoulders counter-rotate

## Run
- ~16 frames per cycle, with a **flight** phase (both feet off the ground)
- More forward lean, bigger arm swing

## Looping in Blender
- Last frame = copy of the first; set the end frame one frame earlier for a seamless loop.
- Graph Editor > Channel > Extrapolation > **Make Cyclic**
- Animate **in place** for games (root stays at the origin).

## Creature/quadruped
- Animate the back legs first, then the front legs offset by about a quarter cycle.
