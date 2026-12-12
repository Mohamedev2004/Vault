"""R6 sword water combo, one clip (152 f), recreated pose by pose from the reference clip.

Reference: 60 fps, filmed from high behind the character (compare view yaw:180). Clip frame - 44 =
animation frame. Phases (animation frames):
    0-5      idle: upright, blade low across the front, pointing left
    5-13     wind-up: blade up behind the head, wide straddle, both hands at the right shoulder,
             blade level to the left at head height
    14       Hit "1" (ring slash)
    14-21    blade goes over the head to the right while the body turns right 180 deg into a low lunge
    22-44    bowed moving hold facing back, blade hanging to the ground, one sway
    46-56    deep crouch, blade raised straight up, then whipped down along the floor
    59       Hit "2" (reverse ring slash) -> spin A 59-74, spin B 74-87 (marker "Spin" at 74):
             two full turns to the right; the blade goes over the head, level, then sweeps low
    87-100   arm up, wide low stance, sword out to the right, then stabbed down at the right side
    100      Hit "3" (crescent), free arm thrown out; 106 "Slam" (burst / splash crown)
    110-124  very low crouch turned left, sword flat on the floor
    128-152  stand up and turn back to the idle

Directions are written as vectors: X the character's right, Y up, Z back (so forward is -Z).
W(...) is the same in world axes (X screen-right, Z toward the camera), for the blade in the spins.
"""
import math

import animkit as ak
from _sword import PROPS, g
from mathutils import Matrix, Vector

NAME = "R6_WaterCombo"
LENGTH = 152


class W(tuple):
    """A direction in world axes instead of the character's heading axes."""

    def __new__(cls, *v):
        return super().__new__(cls, v)


class T(tuple):
    """A direction in the torso's own axes (it follows the lean and roll)."""

    def __new__(cls, *v):
        return super().__new__(cls, v)


def _rot(deg, axis):
    return Matrix.Rotation(math.radians(deg), 3, axis)


def _limb(d):
    """Pose angles that point a hanging limb along d: raised through the front, then tilted sideways."""
    return (math.degrees(math.atan2(-d.z, -d.y)), 0.0, math.degrees(math.asin(max(-1.0, min(1.0, d.x)))))


def _blade(d):
    """Handle angles that swing the blade from its rest direction (the arm's front) to d the shortest way."""
    e = Vector((0, 0, -1)).rotation_difference(d).to_euler("ZYX")
    return (math.degrees(e.x), math.degrees(e.y), math.degrees(e.z))


def _mat(angles):
    return _rot(angles[0], "X") @ _rot(angles[1], "Y") @ _rot(angles[2], "Z")


def legs(spread, stride):
    """Feet apart by `spread`; stride > 0 puts the right foot back and the left forward."""
    return {"rl": (spread, -1, stride), "ll": (-spread, -1, -stride)}


def K(yaw, lean=0.0, roll=0.0, ra=(0.12, -1, -0.3), la=(-0.18, -1, 0.05), blade=(-1, -0.08, -0.3),
      rl=(0.05, -1, 0.15), ll=(-0.05, -1, -0.15), head=(0, 0, 0)):
    """A grounded key pose: the torso turns `yaw`, then leans (negative = forward) and rolls
    (positive = to its left) about its own axes; limbs and blade point along the given directions."""
    heading, tilt = _rot(yaw, "Y"), _rot(lean, "X") @ _rot(roll, "Z")

    def local(v):
        d = Vector(v).normalized()
        if isinstance(v, T):
            return d
        if isinstance(v, W):
            d = heading.transposed() @ d
        return tilt.transposed() @ d

    e = (heading @ tilt).to_euler("ZYX")
    arm = _limb(local(ra))
    return g({
        "Torso": (math.degrees(e.x), math.degrees(e.y), math.degrees(e.z), 0, 0, 0),
        "Head": head, "Right Arm": arm, "Left Arm": _limb(local(la)),
        "Handle": _blade(_mat(arm).transposed() @ local(blade)),
        "Right Leg": _limb(local(rl)), "Left Leg": _limb(local(ll)),
    })


def build():
    idle = K(0, -3)
    wind = K(8, 0, 4, ra=(0.55, 0.83, 0), la=(0.35, 0.55, -0.75), blade=(-0.9, -0.1, 0.42),
             head=(0, 10, 0), **legs(0.5, 0.05))
    bow = K(-185, -45, ra=(-0.3, -0.8, -0.5), la=(-0.55, -0.8, 0.25), blade=W(0.5, -0.45, 0.75),
            head=(-10, 0, 0), **legs(0.15, 0.25))
    sway = K(-200, -50, ra=(0.35, -0.8, -0.5), la=(-0.5, -0.8, 0.3), blade=W(-0.55, -0.45, 0.7),
             head=(-5, 0, 0), **legs(0.25, 0.45))
    low = K(90, -50, ra=(0.15, -0.9, -0.4), la=(-0.25, -0.8, -0.55), blade=(0, -0.1, -1),
            head=(20, 0, 0), **legs(0.35, 1.2))
    slam = K(0, -5, 30, ra=T(0.85, 0.05, -0.3), la=T(-0.85, 0.05, -0.4), blade=W(0.3, -0.95, 0),
             **legs(0.8, 0))
    drop = K(45, -40, 10, ra=(0.3, -0.8, -0.5), la=(-0.4, -0.8, -0.4), blade=W(-0.7, -0.5, 0.3),
             head=(20, 0, 0), **legs(0.5, 0.7))
    kneel = {"rl": (0.4, -1, 0.7), "ll": (-0.9, -0.8, -0.25)}

    def spin(y0):
        """The poses of one full turn to the right, starting back to the camera at yaw y0."""
        return [
            K(y0 - 38, -22, ra=W(0.35, 0.9, 0), blade=W(0.2, 0.97, 0.1), la=(-0.5, -0.8, 0.2),
              **legs(0.25, 0.4)),
            K(y0 - 76, -15, ra=W(0.7, 0.7, 0), blade=W(0.55, 0.83, 0), la=(-0.4, -0.85, 0.35),
              **legs(0.15, 0.45)),
            K(y0 - 108, -25, ra=W(0.97, 0.2, 0), blade=W(1, 0.05, 0), la=(-0.4, -0.6, -0.7),
              **legs(0.2, 0.8)),
            K(y0 - 148, -32, ra=W(0.9, 0, 0.4), blade=W(1, -0.05, 0.1), la=(-0.3, 0.1, -0.95),
              **legs(0.35, 0.5)),
            K(y0 - 185, -40, ra=(-0.45, -0.65, -0.6), blade=W(0.97, -0.12, 0.2), la=(-0.4, 0.9, 0),
              head=(15, 0, 0), **legs(0.5, -0.2)),
            K(y0 - 245, -50, ra=(-0.2, -0.8, -0.55), blade=W(0.55, -0.6, 0.58), la=(-0.4, 0.1, -0.9),
              **legs(0.4, 0.25)),
            K(y0 - 284, -58, 8, ra=W(-0.45, -0.85, 0.25), blade=W(-0.5, -0.8, 0.3), la=(-0.5, -0.5, -0.7),
              **legs(0.4, 0.2)),
            K(y0 - 320, -52, 12, ra=W(-0.9, -0.4, 0), blade=W(-0.97, -0.2, 0), la=(-0.5, -0.8, -0.2),
              **legs(0.35, 0.2)),
            K(y0 - 345, -25, 6, ra=W(-0.6, 0.3, -0.7), blade=W(-1, 0.1, 0), la=(-0.4, -0.9, 0),
              **legs(0.2, 0.15)),
        ]

    def up(yaw):
        """Upright between the spins, blade up over the left shoulder."""
        return K(yaw, -5, ra=(-0.2, 0.6, -0.75), la=(-0.3, -0.9, 0.1), blade=W(-0.5, 0.8, 0.3),
                 **legs(0.1, 0.1))

    keys = [
        (0, idle, "sine_inout"),
        (3, K(0, -2, ra=(0.2, -0.9, -0.5), blade=(-0.8, 0.4, -0.3), **legs(0.06, 0.14)), "linear"),
        (5, K(0, -2, ra=(0.25, -0.5, -0.85), blade=(-0.5, 0.85, -0.15), **legs(0.08, 0.12)), "linear"),
        (7, K(2, -1, ra=(0.4, 0.3, -0.85), la=(-0.2, -0.7, -0.6), blade=(-0.6, 0.8, 0.1),
              **legs(0.16, 0.1)), "linear"),
        (9, K(4, 0, ra=(0.6, 0.75, 0), la=(-0.15, -0.3, -0.95), blade=(-0.93, 0.3, 0.2),
              **legs(0.25, 0.08)), "sine_inout"),
        (11, wind, "sine_inout"),
        (13, ak.drift(wind, 2), "quad_in"),
        # hit 1: the blade leaves the shoulder, goes over the head, the body turns right 180 deg
        (14, K(-5, 0, -5, ra=(0.55, 0.83, 0), la=(0.1, 0.2, -0.95), blade=(-0.85, 0.35, 0.35),
               **legs(0.5, 0.05)), "linear"),
        (16, K(-25, 0, -15, ra=(0.7, 0.7, 0), la=(-0.5, -0.5, -0.7), blade=W(-0.2, 0.95, 0.2),
               **legs(0.45, 0.15)), "linear"),
        (18, K(-60, -5, -18, ra=W(0.7, 0.7, 0.1), la=(-0.7, -0.7, 0), blade=W(0.7, 0.7, 0),
               **legs(0.35, 0.3)), "linear"),
        (19, K(-100, -8, -10, ra=W(0.15, 0.98, 0), la=(-0.5, -0.8, 0.2), blade=W(0.05, 1, 0.05),
               **legs(0.3, 0.3)), "linear"),
        (21, K(-180, -30, ra=(0.9, -0.35, -0.2), la=(-0.85, -0.45, 0), blade=(0.95, -0.25, -0.15),
               head=(15, 0, 0), **legs(0.55, 0.3)), "sine_inout"),
        (25, bow, "sine_inout"),
        (31, ak.drift(bow, 2), "sine_inout"),
        (38, sway, "sine_inout"),
        (42, ak.drift(sway, 2), "sine_inout"),
        (44, K(-195, -50, ra=(-0.25, -0.8, -0.55), la=(-0.5, -0.8, 0.3), blade=W(0.05, -0.6, 0.8),
               head=(-5, 0, 0), **legs(0.15, 0.3)), "sine_inout"),
        # deep crouch: the blade rises straight up, tips back, whips down along the floor
        (46, K(-240, -45, ra=(0, -0.75, -0.65), la=(-0.4, -0.85, -0.3), blade=(0, 0.5, -0.85),
               **legs(0.3, 0.7)), "linear"),
        (48, K(-262, -48, ra=(0.05, -0.7, -0.7), la=(-0.4, -0.8, -0.4), blade=W(-0.35, 0.93, 0),
               head=(15, 0, 0), **legs(0.35, 1.0)), "linear"),
        (50, K(-270, -52, ra=(0.05, -0.65, -0.75), la=(-0.4, -0.8, -0.4), blade=W(0, 1, 0),
               head=(20, 0, 0), **legs(0.4, 1.2)), "sine_inout"),
        (52, K(-272, -54, ra=(0.05, -0.65, -0.75), la=(-0.4, -0.8, -0.4), blade=W(0.35, 0.93, 0),
               head=(20, 0, 0), **legs(0.4, 1.2)), "sine_inout"),
        (54, K(-275, -55, ra=(0.05, -0.5, -0.85), la=(-0.4, -0.8, -0.4), blade=W(0.7, 0.7, 0),
               head=(25, 0, 0), **legs(0.4, 1.2)), "quad_in"),
        (56, K(-300, -50, ra=W(-0.92, -0.3, 0.1), la=(-0.5, -0.8, 0), blade=W(-0.6, -0.75, 0.25),
               head=(25, 0, 0), **legs(0.4, 1.1)), "linear"),
        (59, K(-360, -45, ra=W(-0.75, -0.15, -0.65), la=(-0.4, -0.8, 0.45), blade=W(-1, 0.05, -0.1),
               head=(25, 0, 0), **legs(0.5, 0.35)), "linear"),
    ]
    keys += [(59 + f, p, "linear") for f, p in zip((2, 3, 5, 7, 9, 11, 12, 13, 14), spin(-360))]
    keys.append((74, up(-720), "linear"))
    keys += [(74 + f, p, "linear") for f, p in zip((1, 2, 4, 5, 7, 9, 10, 11, 12), spin(-720))]
    keys += [
        (87, up(-1080), "linear"),
        # finisher: arm up, sword out to the right, stabbed into the ground at the right side
        (89, K(0, 0, ra=(0.6, 0.75, 0), la=(-0.4, -0.9, 0), blade=(0.2, 0.95, 0.2),
               **legs(0.15, 0.05)), "linear"),
        (91, K(0, -8, -6, ra=T(0.97, 0.2, 0), la=(-0.5, -0.85, 0), blade=(0.9, -0.35, 0.1),
               head=(0, -35, 0), **legs(0.75, 0)), "sine_inout"),
        (94, K(0, -10, -8, ra=T(0.97, 0.2, 0), la=(-0.5, -0.85, 0), blade=(0.55, -0.8, 0.15),
               head=(-5, -35, 0), **legs(0.8, 0.05)), "quad_in"),
        (97, K(0, -12, -8, ra=T(0.95, 0.3, 0), la=(-0.4, -0.5, -0.75), blade=(0.12, -0.99, 0.05),
               head=(-10, -30, 0), **kneel), "linear"),
        (100, K(0, -12, -6, ra=T(0.95, 0.25, 0), la=(-0.5, 0.5, -0.7), blade=(0.05, -1, 0.05),
                head=(-10, -30, 0), **kneel), "linear"),
        (103, K(0, -5, ra=T(0.95, 0.25, 0), la=T(-0.97, 0.15, 0), blade=(0.05, -1, 0.05),
                head=(0, -20, 0), **legs(0.8, 0)), "sine_inout"),
        (106, slam, "linear"),
        (108, K(22, -22, 20, ra=(0.7, -0.3, -0.6), la=(-0.7, -0.5, -0.4), blade=W(-0.2, -0.9, 0.15),
                head=(10, 0, 0), **legs(0.65, 0.35)), "linear"),
        (110, drop, "sine_inout"),
        (113, low, "sine_inout"),
        (119, ak.drift(low, 2), "sine_inout"),
        (124, low, "sine_inout"),
        (128, K(90, -18, ra=(0.15, -0.95, -0.35), la=(-0.2, -0.95, -0.2), blade=(0, -0.05, -1),
                head=(-5, 0, 0), **legs(0.15, 0.5)), "sine_inout"),
        (132, K(88, -6, ra=(0.12, -0.95, -0.3), la=(-0.15, -1, 0), blade=W(-1, 0, 0.05),
                head=(-10, 0, 0), **legs(0.1, 0.25)), "sine_inout"),
        (136, K(75, -4, ra=(0.12, -1, -0.3), blade=W(-1, 0, 0.1), head=(-8, 0, 0),
                **legs(0.08, 0.2)), "sine_inout"),
        (140, K(28, -4, blade=W(-1, -0.04, -0.1), **legs(0.06, 0.18)), "sine_inout"),
        (145, K(5, -3, blade=W(-1, -0.08, -0.25), **legs(0.05, 0.16)), "sine_inout"),
        (LENGTH, idle, "linear"),
    ]

    a = ak.Anim(NAME, rig="R6", props=PROPS, length=LENGTH, priority="Action", style="snappy", slides=True)
    for f, pose, ease in keys:
        a.key(f, pose, ease)
    a.marker(12, "TrailOn").marker(14, "Hit", "1").marker(22, "TrailOff")
    a.marker(53, "TrailOn").marker(59, "Hit", "2").marker(74, "Spin").marker(87, "TrailOff")
    a.marker(92, "TrailOn").marker(100, "Hit", "3").marker(102, "TrailOff")
    a.marker(106, "Slam")  # the burst and splash crown after the stab
    return a
