# Blender Animation Workflow
## Pass order
1. **Blocking**: key poses only, Constant interpolation (stepped)
2. **Breakdowns**: in-between poses that define arcs
3. **Spline**: switch to Bézier and fix curves in the Graph Editor
4. **Polish**: overlap, follow through, small details, contact points

## Editors
- **Timeline**: playback, keying, range
- **Dope Sheet / Action Editor**: timing, retime keys, manage actions
- **Graph Editor**: curve shape, easing, fixing pops
- **NLA Editor**: stack and blend clips (idle, walk, attack)

## Hotkeys
| Key | Action |
|---|---|
| I | Insert keyframe |
| Alt+I | Delete keyframe |
| K | Keying set menu |
| Space | Play |
| Shift+← / → | Jump to start/end |
| ↑ / ↓ | Jump between keyframes |
| T (graph/dopesheet) | Interpolation mode |
| V (graph) | Handle type |
| Alt+G/R/S | Clear transform (pose mode) |
| Ctrl+C / Ctrl+Shift+V | Copy / paste mirrored pose |

## Tips
- Turn on **Only Show Selected**, **Auto Keying** carefully, and **Motion Paths**.
- Use a fake user (shield icon) on actions so they are not deleted.
- Name actions clearly: `Chicken_Walk`, `Mummy_Attack`.
