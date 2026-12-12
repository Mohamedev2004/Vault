# Scattering with Geometry Nodes
Basic scatter tree:
```
Group Input (ground) > Distribute Points on Faces (Poisson Disk, distance min)
  > Instance on Points (Instance = Collection Info, Separate Children + Pick Instance)
  > Random Rotation (Z) + Random Scale (0.8–1.2)
  > Realize Instances (only if exporting)
  > Join Geometry with the ground > Group Output
```
- Use a **vertex group / weight paint** as the density mask (paths with no trees).
- Use the slope (Normal.z) to keep trees off cliffs.
- Keep instances unrealized in Blender for speed.
