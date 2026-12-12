"""Procedural reconstruction of the waterfall texture language (Roblox VFX study, 2026-11-10).

Run:  python gen_textures.py <out_dir>
Needs numpy + Pillow. Every scroll texture is periodic (FFT noise), so it tiles in U and V.
"""
import sys, os
import numpy as np
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
for d in ("white", "A_turquoise", "B_blue", "preview"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)

def hexc(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float) / 255.0

# ---- palettes (sampled from the video by k-means, brightened a little because the video shows them at partial alpha)
PAL = {
    "A": dict(deep="#0C4148", shade="#11555B", mid="#1F767E", teal="#34A2A3", band="#41BFBC",
              rim="#74D4D4", glow="#C8FFF6", white="#F2FFFD", ring="#1F8F94"),
    "B": dict(deep="#07334C", shade="#0B4666", mid="#0E577C", teal="#1E93B0", band="#25BACF",
              rim="#6DCCDA", glow="#B8F4FF", white="#EAFBFF", ring="#1E638F"),
}
for p in PAL.values():
    for k in p: p[k] = hexc(p[k])

# ---- numeric helpers -------------------------------------------------------
def smooth(a, b, x):
    t = np.clip((x - a) / (b - a + 1e-9), 0, 1)
    return t * t * (3 - 2 * t)

def pnoise(h, w, fu, fv, seed):
    """Periodic noise, fu/fv = feature count across width/height. Returns 0..1."""
    r = np.random.default_rng(seed)
    F = np.fft.fft2(r.standard_normal((h, w)))
    ku = np.fft.fftfreq(w) * w
    kv = np.fft.fftfreq(h) * h
    g = np.exp(-0.5 * ((ku[None, :] / fu) ** 2 + (kv[:, None] / fv) ** 2))
    n = np.real(np.fft.ifft2(F * g))
    lo, hi = np.percentile(n, 1), np.percentile(n, 99)
    return np.clip((n - lo) / (hi - lo), 0, 1)

def fbm(h, w, f, seed, octs=4, aniso=1.0):
    t = np.zeros((h, w)); a = 1.0; s = 0
    for o in range(octs):
        t += a * pnoise(h, w, f * 2 ** o, f * 2 ** o * aniso, seed + o * 17); s += a; a *= 0.5
    return t / s

def blur(a, s):
    h, w = a.shape[:2]
    ku = np.fft.fftfreq(w); kv = np.fft.fftfreq(h)
    g = np.exp(-2 * (np.pi * s) ** 2 * (ku[None, :] ** 2 + kv[:, None] ** 2))
    if a.ndim == 2:
        return np.real(np.fft.ifft2(np.fft.fft2(a) * g))
    return np.stack([blur(a[..., i], s) for i in range(a.shape[2])], -1)

def sample(a, x, y):
    h, w = a.shape[:2]
    x0 = np.floor(x).astype(int); y0 = np.floor(y).astype(int)
    fx = x - x0; fy = y - y0
    x0 %= w; y0 %= h; x1 = (x0 + 1) % w; y1 = (y0 + 1) % h
    if a.ndim == 3: fx = fx[..., None]; fy = fy[..., None]
    return (a[y0, x0] * (1 - fx) + a[y0, x1] * fx) * (1 - fy) + (a[y1, x0] * (1 - fx) + a[y1, x1] * fx) * fy

def grid(h, w):
    yy, xx = np.mgrid[0:h, 0:w]
    return xx / w, yy / h

def wave1d(w, seed, nf=3.0):
    r = pnoise(1, w, nf, 1, seed) if False else None
    n = pnoise(8, w, nf, 1, seed)[0]
    return n * 2 - 1  # -1..1

def over(dst, src_rgb, src_a):
    """straight-alpha 'over'. dst = (rgb, a)."""
    rgb, a = dst
    src_a = np.clip(src_a, 0, 1)[..., None] if np.ndim(src_a) == 2 else src_a
    oa = src_a + a[..., None] * (1 - src_a)
    orgb = (src_rgb * src_a + rgb * a[..., None] * (1 - src_a)) / np.maximum(oa, 1e-6)
    return orgb, oa[..., 0]

def solid(h, w, col):
    return np.broadcast_to(np.asarray(col, float), (h, w, 3)).copy()

def save(name, rgb, a, folder="white", prev=True):
    img = np.dstack([np.clip(rgb, 0, 1), np.clip(a, 0, 1)])
    Image.fromarray((img * 255 + 0.5).astype(np.uint8), "RGBA").save(os.path.join(OUT, folder, name + ".png"))

def white_tex(name, a, tint=None, folder="white"):
    col = np.ones(a.shape + (3,)) if tint is None else solid(*a.shape, tint)
    save(name, col, a, folder)

# ============================================================================
# 1. BODY: painted scrolling sheet  (512 x 1024, tileable)
# ============================================================================
def band_layers(h, w, seed, specs, pal, base_alpha=0.85):
    """Cel-painted body: dark base + scalloped teal bands with a bright rim line + one thin wavy line."""
    u, v = grid(h, w)
    n1 = fbm(h, w, 2, seed, 4, 1.0)
    # base: dark water with soft vertical drift, brighter toward the "lip" end of the tile
    t = np.clip(0.25 + 0.55 * n1 + 0.2 * np.sin(2 * np.pi * v), 0, 1)
    base = pal["deep"] * (1 - t[..., None]) + pal["shade"] * t[..., None]
    dst = (base, np.full((h, w), base_alpha))
    for i, (v0, thick, dip, tone) in enumerate(specs):
        wt = wave1d(w, seed + 10 * i, 3) * 0.02 + 0.012 * np.cos(2 * np.pi * (np.arange(w) / w) * 2)
        wb = wave1d(w, seed + 10 * i + 5, 3) * 0.02 - dip * (0.5 + 0.5 * np.cos(2 * np.pi * (np.arange(w) / w) * 1))
        tt = (v - v0) % 1.0
        top = wt[None, :]
        bot = thick + wb[None, :]
        # painted edge softness varies slightly with noise so edges feel brushed, not vector
        soft = 0.004 + 0.006 * n1
        m = smooth(top - soft, top + soft, tt) * (1 - smooth(bot - soft, bot + soft, tt))
        inner = np.clip(np.minimum(tt - top, bot - tt), 0, None)
        shade = np.clip(inner / 0.12, 0, 1)                      # lighter toward edges, darker deep inside
        col = pal[tone] * (0.55 + 0.45 * (1 - shade[..., None])) + pal["deep"] * 0.0
        dst = over(dst, col, m * (0.82 + 0.16 * (1 - shade)))
        # bright rim hugging the band edges
        rim = np.exp(-(np.minimum(np.abs(tt - top), np.abs(bot - tt)) / 0.006) ** 2) * m
        dst = over(dst, pal["rim"], rim * 0.55)
        # softer second shade inside the band (hand-painted value jump)
        dst = over(dst, pal["glow"], m * smooth(0.3, 1.0, fbm(h, w, 3, seed + 90 + i, 3)) * 0.18)
    # thin wavy highlight line
    lv = 0.30 + 0.016 * np.sin(2 * np.pi * u * 2 + 1.5 * (wave1d(w, seed + 77, 3)[None, :]))
    line = np.exp(-(((v - lv + 0.5) % 1 - 0.5) / 0.0035) ** 2)
    dst = over(dst, pal["glow"], line * 0.85)
    dst = over(dst, pal["glow"], np.exp(-(((v - lv + 0.5) % 1 - 0.5) / 0.012) ** 2) * 0.22)
    return dst

def body_main(pal, key):
    h, w = 1024, 512
    specs = [(0.04, 0.30, 0.30, "teal"), (0.42, 0.20, 0.20, "band"), (0.72, 0.20, 0.24, "mid")]
    rgb, a = band_layers(h, w, 100 if key == "A" else 200, specs, pal)
    # vertical streak overlay built from the same noise language as the streak sheet
    s = streak_mask(h, w, 5 if key == "A" else 9)
    rgb, a = over((rgb, a), pal["rim"], s * 0.4)
    save("T01_body_main", rgb, a, "A_turquoise" if key == "A" else "B_blue")

def body_secondary(pal, key):
    """Second translucent layer: big soft flowing blobs, stretched vertically. Rendered on a slightly bigger shell, scrolled slower."""
    h, w = 1024, 512
    n = fbm(h, w, 2, 300 + (0 if key == "A" else 40), 4, 0.45)
    m = smooth(0.46, 0.62, n)
    ed = np.exp(-((n - 0.54) / 0.025) ** 2)
    rgb = solid(h, w, pal["mid"]) * (1 - m[..., None]) + solid(h, w, pal["band"]) * m[..., None]
    a = 0.12 + 0.32 * m
    rgb, a = over((rgb, a), pal["rim"], ed * 0.45)
    rgb, a = over((rgb, a), pal["deep"], smooth(0.15, 0.35, 1 - n) * 0.3)
    save("T02_body_secondary", rgb, a, "A_turquoise" if key == "A" else "B_blue")

def streak_mask(h, w, seed):
    n = pnoise(h, w, 20, 2.0, seed)
    n2 = pnoise(h, w, 9, 1.4, seed + 3)
    m = smooth(0.66, 0.86, n) * (0.4 + 0.6 * smooth(0.35, 0.8, n2))
    m = blur(np.maximum(m, smooth(0.84, 0.94, pnoise(h, w, 48, 3, seed + 8)) * 0.45), 0.8)
    return m

def streaks():
    h, w = 1024, 256
    m = streak_mask(h, w, 5)
    # a handful of long, bright, crisp strands
    n = pnoise(h, w, 8, 1.2, 31)
    m = np.maximum(m, smooth(0.78, 0.9, n) * 1.0)
    white_tex("T03_streaks", np.clip(m, 0, 1))

def edges():
    """Ghost-shell edge texture: u=0 inside, u=1 silhouette. Brightest thin wobbly outline near the edge, tileable in V."""
    h, w = 1024, 256
    u, v = grid(h, w)
    wob = (pnoise(h, 8, 1, 2, 41) * 2 - 1)[:, :1]   # periodic in v
    wob2 = (pnoise(h, 8, 1, 9, 43) * 2 - 1)[:, :1]
    edge = 0.78 + 0.035 * wob + 0.01 * wob2
    fill = smooth(0.2, 0.85, u) * 0.18
    line = np.exp(-((u - edge) / 0.016) ** 2) * (0.55 + 0.45 * pnoise(h, w, 2, 5, 47))
    glow = np.exp(-((u - edge) / 0.07) ** 2) * 0.22
    a = np.clip(fill * (u < edge + 0.03) + line + glow, 0, 1)
    a *= 1 - smooth(edge + 0.02, edge + 0.06, u)
    a = np.maximum(a, np.exp(-((u - edge) / 0.012) ** 2) * 0.5)
    white_tex("T04_edges", a)

def highlights():
    h, w = 1024, 512
    u, v = grid(h, w)
    a = np.zeros((h, w))
    for i, (v0, amp, f, wd) in enumerate([(0.22, 0.02, 3, 0.0035), (0.55, 0.03, 2, 0.003), (0.83, 0.02, 4, 0.0028)]):
        lv = v0 + amp * np.sin(2 * np.pi * u * f + 5 * wave1d(w, 60 + i, 3)[None, :])
        d = ((v - lv + 0.5) % 1 - 0.5)
        a = np.maximum(a, np.exp(-(d / wd) ** 2) * (0.6 + 0.4 * pnoise(h, w, 5, 1, 70 + i)))
        a = np.maximum(a, np.exp(-(d / (wd * 5)) ** 2) * 0.18)
    # soft vertical gloss strips and a few glints
    g = smooth(0.7, 0.95, pnoise(h, w, 9, 1.2, 80))
    a = np.maximum(a, g * 0.5)
    gl = smooth(0.93, 0.99, pnoise(h, w, 20, 14, 82))
    a = np.maximum(a, blur(gl, 9.0) * 0.0)
    white_tex("T05_highlights", np.clip(a, 0, 1))

# ============================================================================
# 2. DETAILS: splashes, foam, droplets, particles, distortion
# ============================================================================
def splat_cell(n, seed, kind):
    r = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:n, 0:n]
    x = (xx - n / 2) / (n / 2); y = (yy - n / 2) / (n / 2)
    rad = np.hypot(x, y); th = np.arctan2(y, x)
    a = np.zeros((n, n))
    if kind == 0:   # ink splat: blob + tapered spikes + satellite drops
        th = th + r.uniform(-1.5, 1.5) * rad   # spiral warp -> curved tendrils
        r0 = r.uniform(0.18, 0.28); drops = np.zeros((n, n))
        R = r0 * (1 + 0.25 * np.sin(th * r.integers(2, 5) + r.uniform(0, 6)))
        for _ in range(r.integers(6, 9)):
            t0 = r.uniform(-np.pi, np.pi); L = r.uniform(0.25, 0.6); wd = r.uniform(0.11, 0.24)
            d = np.angle(np.exp(1j * (th - t0)))
            R = R + L * np.exp(-(d / wd) ** 2) * smooth(0, 0.5, 1 - np.abs(d))
            if L > 0.3:
                px, py = np.cos(t0) * (r0 + L + 0.08), np.sin(t0) * (r0 + L + 0.08)
                drops = np.maximum(drops, smooth(1, 0.8, np.hypot(x - px, y - py) / r.uniform(0.03, 0.07)))
        a = smooth(0.30, 0.55, blur(smooth(1.0, 0.82, rad / np.maximum(R, 0.02)), 3.0))
        a = np.maximum(a, drops)
    elif kind == 1:  # crescent / curl splash arc
        t0 = r.uniform(0, 2 * np.pi); span = r.uniform(1.6, 2.6); r0 = r.uniform(0.35, 0.55)
        d = np.angle(np.exp(1j * (th - t0))); k = np.clip(1 - np.abs(d) / (span / 2), 0, 1)
        thick = 0.05 + 0.15 * np.sin(np.pi * k) ** 0.8 * (k > 0)
        a = smooth(1, 0.75, np.abs(rad - r0 - 0.05 * np.sin(th * 3 + seed)) / (thick + 1e-3)) * (k > 0)
        for _ in range(r.integers(3, 6)):
            tt = t0 + r.uniform(-span / 2, span / 2); rr = r0 + r.uniform(0.08, 0.28)
            a = np.maximum(a, smooth(1, 0.7, np.hypot(x - rr * np.cos(tt), y - rr * np.sin(tt)) / r.uniform(0.03, 0.07)))
    else:            # spray: fan of drops
        t0 = r.uniform(-np.pi, np.pi)
        for _ in range(r.integers(14, 24)):
            tt = t0 + r.normal(0, 0.55); rr = r.uniform(0.1, 0.8)
            sx, sy = rr * np.cos(tt), rr * np.sin(tt); s = r.uniform(0.018, 0.075) * (1.2 - rr * 0.6)
            ex = np.hypot(x - sx, y - sy)
            # slightly elongated along the flight direction
            ax = (x - sx) * np.cos(tt) + (y - sy) * np.sin(tt); ay = -(x - sx) * np.sin(tt) + (y - sy) * np.cos(tt)
            e = np.hypot(ax / 1.6, ay)
            a = np.maximum(a, smooth(1, 0.7, e / s))
    a = blur(a, 0.6)
    edge = np.clip(a - blur(a, 3), 0, 1)       # brighter rim like painted splashes
    core = np.clip(blur(a, 5) * 1.4, 0, 1)
    return a, np.clip(0.55 + 0.9 * edge + 0.35 * core, 0, 1)

def splash_sheet():
    N = 256; sheet = np.zeros((4 * N, 4 * N)); lum = np.zeros_like(sheet)
    for i in range(16):
        a, l = splat_cell(N, 500 + i * 13, 0 if i < 6 else (1 if i < 10 else 2))
        cy, cx = divmod(i, 4)
        sheet[cy * N:(cy + 1) * N, cx * N:(cx + 1) * N] = a
        lum[cy * N:(cy + 1) * N, cx * N:(cx + 1) * N] = l
    rgb = np.dstack([np.clip(0.80 + 0.2 * lum, 0, 1)] * 3)
    save("T06_splash_sheet_4x4", rgb, sheet)

def foam_cell(n, seed):
    f = fbm(n, n, 4, seed, 5)
    clumps = smooth(0.5, 0.62, f)
    bub = np.zeros((n, n)); r = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:n, 0:n]
    for _ in range(46):
        cx, cy = r.uniform(0, n, 2); s = r.uniform(n * 0.012, n * 0.05)
        d = np.hypot(xx - cx, yy - cy)
        bub = np.maximum(bub, np.exp(-((d - s) / (s * 0.3 + 0.8)) ** 2) * 0.7)
    a = np.clip(clumps * 0.85 + bub * clumps * 0.6 + smooth(0.55, 0.9, f) * 0.3, 0, 1)
    yy, xx = (yy - n / 2) / (n / 2), (xx - n / 2) / (n / 2)
    a *= smooth(1, 0.6, np.hypot(xx, yy) * (1 + 0.2 * (f - 0.5)))
    return a

def foam_sheet():
    N = 512; sheet = np.zeros((2 * N, 2 * N))
    for i in range(4):
        cy, cx = divmod(i, 2); sheet[cy * N:(cy + 1) * N, cx * N:(cx + 1) * N] = foam_cell(N, 600 + i * 7)
    white_tex("T07_foam_sheet_2x2", sheet)

def droplet_sheet():
    N = 256; sheet = np.zeros((4 * N, 4 * N))
    yy, xx = np.mgrid[0:N, 0:N]; x = (xx - N / 2) / (N / 2); y = (yy - N / 2) / (N / 2)
    for i in range(16):
        k = i % 4; cy, cx = divmod(i, 4); r = np.random.default_rng(700 + i)
        sc = r.uniform(0.75, 1.15); x = ((xx - N / 2) / (N / 2)) / sc; y = ((yy - N / 2) / (N / 2)) / sc
        if k == 0:   # round drop with specular
            d = np.hypot(x, y); a = smooth(0.5, 0.45, d) * 0.7 + smooth(0.14, 0.0, np.hypot(x + 0.16, y + 0.16)) * 0.9
        elif k == 1:  # teardrop
            yt = np.clip((y + 0.55) / 1.0, 0, 1); wd = 0.36 * np.sin(np.pi * yt ** 0.7) * yt ** 0.2
            a = smooth(1, 0.8, np.abs(x) / (wd + 1e-3)) * (y > -0.55) * (y < 0.45)
        elif k == 2:  # bubble: clear centre, bright rim, tiny specular
            d = np.hypot(x, y); a = np.exp(-((d - 0.42) / 0.05) ** 2) * 0.9 + (d < 0.42) * 0.07
            a = np.maximum(a, smooth(0.1, 0.0, np.hypot(x + 0.2, y + 0.2)) * 0.95)
        else:         # elongated streak drop
            e = np.hypot(x / 0.14, (y + 0.05) / 0.62); a = smooth(1, 0.7, e)
        sheet[cy * N:(cy + 1) * N, cx * N:(cx + 1) * N] = a
    white_tex("T08_droplets_sheet_4x4", np.clip(blur(sheet, 0.5), 0, 1))

def particle_sheet(pal, key):
    N = 128; S = 4 * N; rgb = np.zeros((S, S, 3)); al = np.zeros((S, S))
    yy, xx = np.mgrid[0:N, 0:N]; x = (xx - N / 2) / (N / 2); y = (yy - N / 2) / (N / 2)
    d = np.hypot(x, y)
    for i in range(16):
        k = i % 4; cy, cx = divmod(i, 4)
        if k == 0: a = np.exp(-(d / 0.35) ** 2)                                           # soft orb
        elif k == 1: a = np.exp(-(d / 0.5) ** 2) * 0.55 + np.exp(-(d / 0.12) ** 2)          # hot core + halo
        elif k == 2: a = np.maximum(np.exp(-(np.abs(x) / 0.025) ** 2 - (np.abs(y) / 0.45) ** 2), np.exp(-(np.abs(y) / 0.025) ** 2 - (np.abs(x) / 0.45) ** 2)) + np.exp(-(d / 0.14) ** 2)  # sparkle
        else: a = np.exp(-((d - 0.36) / 0.07) ** 2) * 0.9 + np.exp(-(d / 0.5) ** 2) * 0.25   # glow ring
        a = np.clip(a, 0, 1)
        col = pal["rim"][None, None] * (1 - a[..., None]) + pal["white"][None, None] * a[..., None]
        sl = (slice(cy * N, (cy + 1) * N), slice(cx * N, (cx + 1) * N))
        rgb[sl] = col; al[sl] = a
    save("T09_cyan_particles_sheet_4x4", rgb, al, "A_turquoise" if key == "A" else "B_blue")

def distortion():
    h = w = 512
    n = fbm(h, w, 3, 800, 4, 1.0)
    # flow-style: mostly downward vectors modulated by noise, plus height in alpha-free channels
    gx = np.gradient(blur(n, 2), axis=1) * 90; gy = np.gradient(blur(n, 2), axis=0) * 90
    r = 0.5 + np.clip(gx, -0.5, 0.5); g = 0.5 + np.clip(gy, -0.5, 0.5)
    rgb = np.dstack([r, g, np.ones_like(r), ]); a = np.ones((h, w))
    save("T10_distortion_flow", rgb, a)
    save("T10b_distortion_height", np.dstack([n] * 3), a)

# ============================================================================
# 3. BASE: ripple, foam impact, radial splash, ring
# ============================================================================
def polar(n):
    yy, xx = np.mgrid[0:n, 0:n]; x = (xx - n / 2) / (n / 2); y = (yy - n / 2) / (n / 2)
    return np.hypot(x, y), np.arctan2(y, x), x, y

def ripple():
    n = 512; r, th, _, _ = polar(n)
    wob = (fbm(n, n, 3, 900, 3) - 0.5) * 0.08
    a = np.zeros((n, n))
    for i, (c, wd, amp) in enumerate([(0.30, 0.012, 0.9), (0.48, 0.014, 0.7), (0.66, 0.018, 0.5), (0.82, 0.02, 0.3)]):
        a = np.maximum(a, np.exp(-((r + wob - c) / wd) ** 2) * amp)
        a = np.maximum(a, np.exp(-((r + wob - c) / (wd * 4)) ** 2) * amp * 0.25)
    a *= smooth(1.0, 0.85, r) * (0.7 + 0.3 * fbm(n, n, 6, 901, 3))
    white_tex("T11_ripple", np.clip(a, 0, 1))

def foam_impact():
    n = 512; r, th, _, _ = polar(n)
    f = fbm(n, n, 8, 910, 5); f2 = pnoise(n, n, 60, 60, 911)
    edge = 0.78 + 0.18 * (fbm(n, n, 2, 912, 3) - 0.5)
    mask = smooth(edge, edge - 0.25, r)
    spk = smooth(0.52, 0.7, f) * (0.55 + 0.45 * smooth(0.45, 0.8, f2))   # speckled / torn foam
    clump = smooth(0.4, 0.8, fbm(n, n, 3, 913, 3))
    a = np.clip((spk * 1.1 + clump * 0.4) * mask, 0, 1)
    a = np.maximum(a, smooth(0.5, 0.0, r) * 0.45 * clump)
    white_tex("T12_foam_impact", a)

def radial_splash():
    n = 512; r, th, _, _ = polar(n)
    ang = (th + np.pi) / (2 * np.pi)
    # periodic angular noise -> long radial streaks
    st = pnoise(1, 4096, 90, 1, 920)[0]
    s = np.interp(ang, np.linspace(0, 1, 4096), st)
    s2 = np.interp(ang, np.linspace(0, 1, 4096), pnoise(1, 4096, 30, 1, 921)[0])
    streak = smooth(0.55, 0.85, s) * (0.5 + 0.5 * s2)
    length = 0.55 + 0.4 * s2
    a = streak * smooth(0.12, 0.28, r) * smooth(length, length - 0.25, r)
    a += np.exp(-((r - 0.2) / 0.03) ** 2) * 0.5
    a *= (0.6 + 0.4 * fbm(n, n, 10, 922, 3))
    white_tex("T13_radial_splash", np.clip(a, 0, 1))

def water_ring(pal, key):
    n = 512; r, th, _, _ = polar(n)
    wob = (fbm(n, n, 2, 930, 3) - 0.5) * 0.12
    rr = r + wob
    inner = smooth(0.82, 0.74, rr)
    a = inner * (0.5 + 0.2 * fbm(n, n, 4, 931, 3))
    rgb = solid(n, n, pal["deep"]) * (1 - inner[..., None]) + solid(n, n, pal["shade"]) * inner[..., None]
    rim = np.exp(-((rr - 0.80) / 0.028) ** 2)
    rim2 = np.exp(-((rr - 0.67 - 0.03 * np.sin(th * 3)) / 0.012) ** 2) * 0.6
    rgb, a = over((rgb, a), pal["teal"], np.clip(rim * 0.9 + rim2, 0, 1))
    rgb, a = over((rgb, a), pal["rim"], np.exp(-((rr - 0.80) / 0.01) ** 2) * 0.8)
    a *= smooth(1.0, 0.9, r)
    save("T14_water_ring", rgb, a, "A_turquoise" if key == "A" else "B_blue")

# ============================================================================
def main():
    streaks(); edges(); highlights(); splash_sheet(); foam_sheet(); droplet_sheet()
    distortion(); ripple(); foam_impact(); radial_splash()
    for key, pal in PAL.items():
        body_main(pal, key); body_secondary(pal, key); particle_sheet(pal, key); water_ring(pal, key)
    print("done")

if __name__ == "__main__":
    main()
