"""Blender 5.x: build the layered waterfall meshes, export OBJ/FBX per part, save .blend and render a comparison still.

Run:  blender -b --python build_blender.py -- <study_root> [render_only_flag]
Layout: <study_root>/textures/{white,A_turquoise,B_blue}, outputs to <study_root>/blender and <study_root>/renders
"""
import bpy, bmesh, sys, os, math, random
from mathutils import Vector

ROOT = sys.argv[sys.argv.index("--") + 1]
TEX = os.path.join(ROOT, "textures")
BL = os.path.join(ROOT, "blender"); RN = os.path.join(ROOT, "renders")
for d in (BL, RN, os.path.join(BL, "mesh")): os.makedirs(d, exist_ok=True)

H = 4.5                         # fall height (Blender units; 1 unit = 1 m. Roblox: scale x3.571 -> studs)
def radius(v):                  # v: 0 lip -> 1 base. Bell flare measured from the video silhouette
    s = max(0.0, min(1.0, (v - 0.30) / 0.70)); s = s * s * (3 - 2 * s)
    return 1.14 + 0.34 * (v ** 1.3)

def clean():
    bpy.ops.wm.read_factory_settings(use_empty=True)

# ---------------------------------------------------------------- geometry
def shell(name, segs=96, rings=48, scale=1.0, disp=None, flip=False, arc=1.0, closed_bottom_uv=False):
    """Open cylinder shell along the bell profile. U around (0..1), V top->bottom stored as uv.v = 1 - v."""
    verts, uvs, faces = [], [], []
    for j in range(rings + 1):
        v = j / rings
        for i in range(segs + 1):
            u = i / segs; a = u * 2 * math.pi * arc
            r = radius(v) * scale
            d = disp(u, v) if disp else 0.0
            x = math.sin(a) * (r + d); y = -math.cos(a) * (r + d)   # u=0 faces the camera (-Y)
            verts.append((x, y, H * (1 - v))); uvs.append((u, 1 - v))
    for j in range(rings):
        for i in range(segs):
            a = j * (segs + 1) + i
            f = (a, a + 1, a + segs + 2, a + segs + 1)
            faces.append(f[::-1] if flip else f)
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces)
    uv = me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for li in poly.loop_indices:
            uv.data[li].uv = uvs[me.loops[li].vertex_index]
    me.update()
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    for p in me.polygons: p.use_smooth = True
    return ob

def ghost_disp(u, v):           # irregular flowing edge: slow wobble, strongest on the upper silhouette
    a = u * 2 * math.pi
    return 0.10 + 0.025 * math.sin(a * 2 + v * 5.0) + 0.015 * math.sin(a * 3 - v * 9.0 + 1.3) + 0.04 * (1 - v)

def ribbon(name, ang0, width=0.3, scale=1.025, segs=6, rings=48, wob=0.04, seed=0):
    rnd = random.Random(seed); verts, uvs, faces = [], [], []
    for j in range(rings + 1):
        v = j / rings
        for i in range(segs + 1):
            u = i / segs; a = ang0 + (u - 0.5) * width / radius(v) + wob * math.sin(v * 7 + seed)
            r = radius(v) * scale
            verts.append((math.sin(a) * r, -math.cos(a) * r, H * (1 - v))); uvs.append((u, 1 - v))
    for j in range(rings):
        for i in range(segs):
            a = j * (segs + 1) + i; faces.append((a, a + 1, a + segs + 2, a + segs + 1))
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces)
    uv = me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for li in poly.loop_indices: uv.data[li].uv = uvs[me.loops[li].vertex_index]
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob); return ob

def disc(name, rad, z=0.0, segs=64, rings=6, bowl=0.0, wobble=0.0):
    verts, uvs, faces = [(0, 0, z + bowl)], [(0.5, 0.5)], []
    for j in range(1, rings + 1):
        for i in range(segs):
            a = i / segs * 2 * math.pi; rr = rad * j / rings * (1 + wobble * math.sin(a * 3) * (j / rings))
            verts.append((math.cos(a) * rr, math.sin(a) * rr, z + bowl * (1 - (j / rings) ** 2)))
            uvs.append((0.5 + 0.5 * math.cos(a) * j / rings, 0.5 + 0.5 * math.sin(a) * j / rings))
    for i in range(segs): faces.append((0, 1 + i, 1 + (i + 1) % segs))
    for j in range(1, rings):
        for i in range(segs):
            a = 1 + (j - 1) * segs + i; b = 1 + j * segs + i
            faces.append((a, a - i + (i + 1) % segs, b - i + (i + 1) % segs, b))
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces)
    uv = me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for li in poly.loop_indices: uv.data[li].uv = uvs[me.loops[li].vertex_index]
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob); return ob

def card(name, w, h):
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name="UVMap")
    for li, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[li].uv = c
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob); return ob

# ---------------------------------------------------------------- materials
_img = {}
def img(path):
    if path not in _img:
        i = bpy.data.images.load(path); i.alpha_mode = "STRAIGHT"; _img[path] = i
    return _img[path]

def mat(name, path, tint=(1, 1, 1), opacity=1.0, emit=1.0, scroll=(0, 0), scale=(1, 1), cell=None, back=0.3):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    N = nt.nodes.new
    tc = N("ShaderNodeTexCoord"); mp = N("ShaderNodeMapping"); it = N("ShaderNodeTexImage")
    it.image = img(path); it.extension = "REPEAT" if cell is None else "CLIP"; it.interpolation = "Linear"
    loc = [scroll[0], scroll[1], 0]; sc = [scale[0], scale[1], 1]
    if cell:                      # (col, row, ncols, nrows): atlas cell, row 0 = top of the sheet
        c, r, nc, nr = cell; sc = [1 / nc, 1 / nr, 1]; loc = [c / nc, (nr - 1 - r) / nr, 0]
    mp.inputs["Location"].default_value = loc; mp.inputs["Scale"].default_value = sc
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], it.inputs["Vector"])
    mul = N("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"; mul.inputs[0].default_value = 1.0
    mul.inputs[7].default_value = (*tint, 1.0)
    nt.links.new(it.outputs["Color"], mul.inputs[6])
    gm = N("ShaderNodeNewGeometry"); bk = N("ShaderNodeMath"); bk.operation = "MULTIPLY_ADD"       # 1 - (1-back)*isBackfacing
    bk.inputs[1].default_value = -(1 - back); bk.inputs[2].default_value = 1.0
    nt.links.new(gm.outputs["Backfacing"], bk.inputs[0])
    em = N("ShaderNodeEmission"); em.inputs["Strength"].default_value = emit
    emx = N("ShaderNodeMath"); emx.operation = "MULTIPLY"; emx.inputs[1].default_value = emit
    nt.links.new(bk.outputs[0], emx.inputs[0]); nt.links.new(emx.outputs[0], em.inputs["Strength"])
    nt.links.new(mul.outputs[2], em.inputs["Color"])
    op = N("ShaderNodeMath"); op.operation = "MULTIPLY"; op.inputs[1].default_value = opacity
    nt.links.new(it.outputs["Alpha"], op.inputs[0])
    kk = N("ShaderNodeMath"); kk.operation = "MULTIPLY"; nt.links.new(op.outputs[0], kk.inputs[0]); nt.links.new(bk.outputs[0], kk.inputs[1])
    op = kk
    tr = N("ShaderNodeBsdfTransparent"); mx = N("ShaderNodeMixShader"); out = N("ShaderNodeOutputMaterial")
    nt.links.new(op.outputs[0], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    return m

def put(ob, m, loc=(0, 0, 0), rot=(0, 0, 0)):
    ob.data.materials.clear(); ob.data.materials.append(m)
    ob.location = loc; ob.rotation_euler = rot; return ob

# ---------------------------------------------------------------- palettes (see palette notes)
PAL = {
    "A": dict(rim=(0.455, 0.831, 0.831), glow=(0.78, 1.0, 0.965), cyan=(0.25, 0.9, 0.85)),
    "B": dict(rim=(0.427, 0.8, 0.855), glow=(0.72, 0.957, 1.0), cyan=(0.15, 0.78, 1.0)),
}
FOLDER = {"A": "A_turquoise", "B": "B_blue"}

def srgb2lin(c):
    return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c)

def build_fall(x, key, t=0.0, parts=None):
    p = PAL[key]; col = lambda n: os.path.join(TEX, FOLDER[key], n); wht = lambda n: os.path.join(TEX, "white", n)
    rim = srgb2lin(p["rim"]); glow = srgb2lin(p["glow"]); cyan = srgb2lin(p["cyan"])
    obs = []
    def add(ob, m, loc=(0, 0, 0), rot=(0, 0, 0)):
        put(ob, m, (loc[0] + x, loc[1], loc[2]), rot); obs.append(ob); return ob
    # --- body
    body = shell(f"{key}_Body_Main"); add(body, mat(f"{key}_body", col("T01_body_main.png"), emit=1.0, opacity=1.0, scroll=(0, t * 0.5)))
    sec = shell(f"{key}_Body_Secondary", scale=1.03); add(sec, mat(f"{key}_sec", col("T02_body_secondary.png"), emit=1.0, opacity=0.4, scroll=(0.3, t * 0.28)))
    stk = shell(f"{key}_Body_Streaks", scale=1.012); add(stk, mat(f"{key}_stk", wht("T03_streaks.png"), tint=rim, emit=1.5, opacity=0.4, scale=(1, 1), scroll=(0.1, t * 0.9)))
    hil = shell(f"{key}_Body_Highlights", scale=1.02); add(hil, mat(f"{key}_hil", wht("T05_highlights.png"), tint=glow, emit=2.4, opacity=1.0, scroll=(0.5, t * 0.35)))
    gh = shell(f"{key}_Ghost_Edge", scale=1.0, disp=ghost_disp, segs=96, rings=40, arc=1.0)
    add(gh, mat(f"{key}_ghost", wht("T04_edges.png"), tint=rim, emit=1.6, opacity=0.6, scale=(1, 1)))
    # --- ribbons (vertical flow strips, break up the cylinder surface)
    for i, ang in enumerate((-0.75, 0.45)):
        rb = ribbon(f"{key}_Ribbon_{i}", ang, width=0.28 + 0.1 * (i % 2), scale=1.035, seed=i * 3 + 1)
        add(rb, mat(f"{key}_rb{i}", wht("T03_streaks.png"), tint=glow, emit=1.8, opacity=0.5, scale=(1, 1), scroll=(0.2 * i, t * (1.1 + 0.2 * i))))
    # --- base
    ring = disc(f"{key}_Base_Ring", 3.5, 0.015, segs=96, wobble=0.02); add(ring, mat(f"{key}_ring", col("T14_water_ring.png"), emit=1.3, opacity=0.95))
    foam = disc(f"{key}_Base_Foam", 2.2, 0.04, segs=96, wobble=0.04); add(foam, mat(f"{key}_foam", wht("T12_foam_impact.png"), tint=(0.9, 0.97, 1.0), emit=2.6, opacity=1.0))
    rip = disc(f"{key}_Base_Ripple", 3.0, 0.06, segs=96); add(rip, mat(f"{key}_rip", wht("T11_ripple.png"), tint=rim, emit=1.4, opacity=0.6))
    rad = disc(f"{key}_Base_RadialSplash", 2.6, 0.08, segs=96); add(rad, mat(f"{key}_rad", wht("T13_radial_splash.png"), tint=glow, emit=1.6, opacity=0.6))
    # --- cards: lip splashes, orbs, droplets, foam clumps (facing camera = -Y)
    rnd = random.Random(7 if key == "A" else 21)
    def cardat(name, mtl, size, loc, roll=0.0):
        c = card(name, size, size); add(c, mtl, loc, (0, roll, 0))
    for i in range(7):
        cell = (rnd.randrange(4), rnd.randrange(4 if i < 4 else 3), 4, 4)
        xx = rnd.choice((-1, 1)) * rnd.uniform(0.7, 1.45) if i < 5 else rnd.uniform(-0.8, 0.8)
        cardat(f"{key}_LipSplash_{i}", mat(f"{key}_ls{i}", wht("T06_splash_sheet_4x4.png"), tint=cyan, emit=2.6, cell=cell),
               rnd.uniform(1.0, 1.7), (xx, -radius(0) * 0.9, H + rnd.uniform(0.0, 0.35)), rnd.uniform(-0.8, 0.8))
    for sgn in (-1, 1):
        cardat(f"{key}_LipOrb_{sgn}", mat(f"{key}_orb{sgn}", col("T09_cyan_particles_sheet_4x4.png"), emit=4.0, cell=(1, 0, 4, 4)), 0.85, (sgn * 1.05, -radius(0) * 0.95, H + 0.05))
    for i in range(10):
        cardat(f"{key}_Drop_{i}", mat(f"{key}_dr{i}", wht("T08_droplets_sheet_4x4.png"), tint=glow, emit=3.0, cell=(i % 4, rnd.randrange(4), 4, 4)),
               rnd.uniform(0.14, 0.3), (rnd.uniform(-1.6, 1.6), -radius(1) * 0.95, rnd.uniform(0.1, 0.55)))
    for i in range(4):
        cardat(f"{key}_FoamPuff_{i}", mat(f"{key}_fp{i}", wht("T07_foam_sheet_2x2.png"), tint=rim, emit=1.5, opacity=0.4, cell=(i % 2, i // 2, 2, 2)),
               rnd.uniform(0.7, 1.1), (rnd.uniform(-1.5, 1.5), -radius(1) * 0.9, rnd.uniform(0.25, 0.55)))
    return obs

def make_grid_png(path):
    import numpy as np
    n = 256; a = np.empty((n, n, 4), np.float32); a[..., :3] = (16 / 255, 19 / 255, 23 / 255); a[..., 3] = 1
    a[:3, :, :3] = (72 / 255, 78 / 255, 86 / 255); a[:, :3, :3] = (72 / 255, 78 / 255, 86 / 255)
    im = bpy.data.images.new("grid", n, n, alpha=False); im.pixels = a.ravel(); im.filepath_raw = path; im.file_format = "PNG"; im.save()
    bpy.data.images.remove(im)

def scene_setup(name, A_x=-3.2, B_x=3.2, t=0.0):
    bpy.ops.wm.read_factory_settings(use_empty=True); _img.clear()
    sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 40
    sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 64; sc.cycles.max_bounces = 64
    sc.render.resolution_x = 1616; sc.render.resolution_y = 816; sc.render.resolution_percentage = 100
    sc.view_settings.view_transform = "Standard"
    w = bpy.data.worlds.new("W"); w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.003, 0.004, 0.006, 1)
    sc.world = w
    gp = os.path.join(BL, "grid.png"); make_grid_png(gp)
    g = bpy.data.meshes.new("Ground"); g.from_pydata([(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [], [(0, 1, 2, 3)])
    uv = g.uv_layers.new(name="UVMap")
    for li, c in enumerate([(0, 0), (120, 0), (120, 120), (0, 120)]): uv.data[li].uv = c
    go = bpy.data.objects.new("Ground", g); bpy.context.collection.objects.link(go)
    gm = bpy.data.materials.new("GroundM"); gm.use_nodes = True; nt = gm.node_tree; nt.nodes.clear()
    it = nt.nodes.new("ShaderNodeTexImage"); it.image = img(gp); em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 0.9
    out = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(it.outputs[0], em.inputs[0]); nt.links.new(em.outputs[0], out.inputs[0]); go.data.materials.append(gm)
    go.location = (0, 0, -0.02)
    build_fall(A_x, "A", t); build_fall(B_x, "B", t)
    cam = bpy.data.cameras.new("Cam"); cam.lens = 55; co = bpy.data.objects.new("Cam", cam); bpy.context.collection.objects.link(co)
    co.location = (0, -19.5, 3.1); tgt = Vector((0, 0, 1.95)); d = tgt - co.location
    co.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); sc.camera = co
    return sc

def export_parts(key="B"):
    """One OBJ + FBX per reusable part (centered at origin) for Roblox import."""
    clean(); ob = []
    parts = {
        "Body_Out": shell("Body_Out"), "Body_In": shell("Body_In", flip=True),
        "Ghost_Edge": shell("Ghost_Edge", disp=ghost_disp, segs=96, rings=40),
        "Ribbon": ribbon("Ribbon", 0.0, width=0.3), "Base_Ring": disc("Base_Ring", 3.5, 0.0, segs=96),
        "Base_Foam": disc("Base_Foam", 2.2, 0.0, segs=96, bowl=-0.05), "Base_Ripple": disc("Base_Ripple", 3.0, 0.0, segs=96),
    }
    for n, o in parts.items():
        bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
        base = os.path.join(BL, "mesh", n)
        bpy.ops.wm.obj_export(filepath=base + ".obj", export_selected_objects=True, forward_axis="NEGATIVE_Z", up_axis="Y", export_materials=False)
        bpy.ops.export_scene.fbx(filepath=base + ".fbx", use_selection=True, axis_forward="-Z", axis_up="Y")
        print("exported", n, len(o.data.polygons), "faces")

if __name__ == "__main__":
    mode = next((a for a in sys.argv if a in ("export", "render")), "all")
    if mode in ("export", "all"): export_parts()
    if mode in ("render", "all"):
        for tag, t in (("t0", 0.0), ("t1", 0.37))[: 1 if "fast" in sys.argv else 2]:
            sc = scene_setup("W", t=t)
            if tag == "t0": bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BL, "waterfall_reconstruction.blend"))
            sc.render.filepath = os.path.join(RN, f"render_{tag}.png"); bpy.ops.render.render(write_still=True)
