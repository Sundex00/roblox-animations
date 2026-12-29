"""Paints every texture used by the short. Run: npm run textures"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'textures')
rng = np.random.default_rng(7)

# ---------- helpers ----------
def noise(h, w, sy, sx):
    """Tileable smooth noise, mean 0, std 1. sy/sx are blur sizes in pixels."""
    f = np.fft.rfft2(rng.standard_normal((h, w)))
    f *= np.exp(-2 * (np.pi * np.fft.fftfreq(h)[:, None] * sy) ** 2 - 2 * (np.pi * np.fft.rfftfreq(w)[None] * sx) ** 2)
    n = np.fft.irfft2(f, (h, w))
    return ((n - n.mean()) / n.std()).astype(np.float32)
def blur(a, r):
    h, w = a.shape
    k = np.exp(-2 * (np.pi * r) ** 2 * (np.fft.fftfreq(h)[:, None] ** 2 + np.fft.rfftfreq(w)[None] ** 2))
    return np.fft.irfft2(np.fft.rfft2(a) * k, (h, w)).astype(np.float32)
def grid(h, w): return np.mgrid[0:h, 0:w].astype(np.float32)
def col(*c): return np.array(c, np.float32)
def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, t): return a + (b - a) * t[..., None]
def ramp(t, stops):
    t = np.clip(t, 0, 1); xs = [s[0] for s in stops]
    return np.stack([np.interp(t, xs, [s[1][k] for s in stops]) for k in range(3)], -1)
def save(name, a, q=91): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(f'{OUT}/{name}.jpg', quality=q, subsampling=0)
def normal(name, h, k):
    dx, dy = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k, (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k
    n = np.stack([-dx, dy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
    save(name + '_n', n * 127.5 + 127.5)

# ---------- set ----------
def grain(h, w, rings=20):
    y, x = grid(h, w)
    warp = noise(h, w, 60, 260) * .035 + noise(h, w, 14, 120) * .008
    r = np.sin((y / h + warp) * 2 * np.pi * rings)
    return .5 + .2 * r + .17 * noise(h, w, 1.1, 45) + .12 * noise(h, w, 4, 110)
def wood():
    g = grain(1024, 1024)
    pores = smooth(1.3, 2.4, noise(1024, 1024, .9, 16))
    save('wood', ramp(g, [(0, (58, 20, 10)), (.35, (100, 42, 23)), (.65, (138, 65, 38)), (1, (172, 92, 56))]) * (1 - .45 * pores[..., None]))
    normal('wood', g - pores * .5, 1.6)
def floor():
    N, rows = 2048, 6; ph = N / rows
    y, x = grid(N, N); out = np.zeros((N, N, 3), np.float32); H = np.zeros((N, N), np.float32)
    big = .5 + (grain(N, N, 22) - .5) * .7
    for r in range(rows):
        ys = slice(int(r * ph), int((r + 1) * ph)); off = (r * 0.37 % 1) * N
        for k in range(2):
            tint = rng.uniform(.8, 1.12); sh = rng.integers(0, N); warm = rng.uniform(-6, 6)
            m = (((x[ys] - off) % N) // (N / 2)) == k
            c = ramp(np.roll(big, (sh, sh // 3), (0, 1))[ys], [(0, (112, 58, 24)), (.4, (164, 95, 42)), (.7, (194, 121, 58)), (1, (218, 150, 82))]) * tint + col(warm, 0, -warm)
            out[ys][m] = c[m]
        d = np.minimum(y[ys] - r * ph, (r + 1) * ph - y[ys])
        e = np.abs((((x[ys] - off) % (N / 2)) + N / 4) % (N / 2) - N / 4)
        H[ys] = np.minimum(smooth(1, 6, d), smooth(1, 6, e))
    save('floor', out * (.35 + .65 * H[..., None])); normal('floor', H * 3 + big * .5, 1.0)
def fabric(name, c, sy, sx, amt, k):
    n = noise(1024, 1024, sy, sx) * .6 + noise(1024, 1024, 1.2, 1.2) * .3 + noise(1024, 1024, 60, 60) * .25
    save(name, col(*c) * (1 + amt * n[..., None])); normal(name, n, k)
def rug():
    y, x = grid(1024, 1024)
    rib = np.sin(x / 1024 * 2 * np.pi * 64 + .5 * noise(1024, 1024, 20, 20)) * np.sin(y / 1024 * 2 * np.pi * 96 + (x // 16 % 2) * np.pi)
    n = rib * .6 + noise(1024, 1024, 1.5, 1.5) * .4
    save('rug', col(206, 58, 30) * (1 + .2 * n[..., None] + .04 * noise(1024, 1024, 90, 90)[..., None])); normal('rug', n, .9)
def picture():
    """An original painting: hot-air balloons over hills."""
    W, H = 1200, 820; im = Image.new('RGB', (W, H), (146, 200, 224)); d = ImageDraw.Draw(im)
    for y in range(H): d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * y / H) for a, b in zip((112, 178, 216), (206, 232, 232))))
    d.ellipse((-300, 500, 760, 1300), fill=(94, 170, 84)); d.ellipse((420, 560, 1600, 1400), fill=(70, 146, 72))
    for cx, cy, r, c, c2 in ((300, 270, 120, (222, 44, 44), (250, 206, 70)), (660, 220, 92, (48, 98, 196), (240, 240, 240)), (940, 380, 72, (244, 190, 34), (222, 90, 40))):
        d.polygon([(cx - r * .8, cy + r * .6), (cx + r * .8, cy + r * .6), (cx + r * .2, cy + r * 1.5), (cx - r * .2, cy + r * 1.5)], fill=c)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c); d.ellipse((cx - r * .4, cy - r, cx + r * .4, cy + r), fill=c2)
        d.rectangle((cx - r * .2, cy + r * 1.62, cx + r * .2, cy + r * 1.95), fill=(110, 66, 36))
    save('picture', np.asarray(im).astype(np.float32) + noise(H, W, 2, 9)[..., None] * 3)
def view():
    """What you see through the window."""
    W, H = 1024, 1024; y, x = grid(H, W)
    a = ramp(y / H, [(0, (70, 160, 214)), (.6, (170, 218, 236)), (1, (200, 230, 236))])
    cl = smooth(.5, 1.8, noise(H, W, 24, 90) + .4 * noise(H, W, 8, 24)); a = mix(a, col(250, 250, 248), cl * .8 * (y < 520))
    for base, amp, ph, c in ((470, 70, .4, (104, 176, 96)), (600, 60, 2.2, (72, 150, 70)), (760, 40, 4, (54, 128, 54))):
        top = base + amp * np.sin(x / W * 5 + ph); a = np.where((y > top)[..., None], col(*c) * (1 + .05 * noise(H, W, 3, 6)[..., None]) * (1.08 - .25 * np.clip((y - top) / 300, 0, 1))[..., None], a)
    save('view', a)
def hair(name, stops):
    """Painted strands. v runs root to tip; u across the lock."""
    H, W = 1024, 512; y, x = grid(H, W); v = y / H
    s = noise(H, W, 170, 2.6) * .13 + noise(H, W, 220, 9) * .15 + noise(H, W, 260, 26) * .1
    gloss = np.exp(-((v - .36 + .04 * noise(H, W, 200, 14)) / .13) ** 2) * .42 + np.exp(-((v - .72 + .05 * noise(H, W, 200, 10)) / .09) ** 2) * .2
    t = .4 + s + gloss * (.75 + .5 * noise(H, W, 200, 5)) - .3 * smooth(.8, 1, v) - .22 * smooth(.16, 0, v)
    save(name, ramp(t, stops)); normal(name, s * 3, 1.2)

# ---------- outfits: one atlas per character, 512 px per stud ----------
S = 512; SKIN = (247, 206, 162)
CELLS = {}
for part, x0, y0, w in (('torso', 0, 0, 2), ('arm', 0, 2 * S, 1), ('leg', 4 * S, 2 * S, 1)):
    x = x0
    for face, fw in (('front', w), ('back', w), ('left', 1), ('right', 1)): CELLS[part, face] = (x, y0, fw * S, 2 * S); x += fw * S
CELLS['torso', 'top'], CELLS['torso', 'bottom'] = (6 * S, 0, 2 * S, S), (6 * S, S, 2 * S, S)
for i, k in enumerate([('arm', 'top'), ('arm', 'bottom'), ('leg', 'top'), ('leg', 'bottom')]): CELLS[k] = (i * S, 4 * S, S, S)
AW, AH = 8 * S, 5 * S

def draw(c, fn, blur=0):
    """Vector shapes on a cell, drawn at 2x. fn(d, s) uses studs * s."""
    h, w = c.shape[:2]; m = Image.new('L', (w * 2, h * 2), 0); fn(ImageDraw.Draw(m), 2 * S)
    if blur: m = m.filter(ImageFilter.GaussianBlur(blur * 2))
    return np.asarray(m.resize((w, h), Image.LANCZOS)).astype(np.float32) / 255
def paint(c, color, fn, blur=0, a=1): c[:] = mix(c, col(*color), draw(c, fn, blur) * a)
def edges(c, amt=.3, width=.16):
    h, w = c.shape[:2]; y, x = grid(h, w)
    d = np.minimum(np.minimum(x, w - x), np.minimum(y, h - y) * 1.3) / S; c *= (1 - amt * np.exp(-(d / width) ** 2 * 1.6))[..., None]
def folds(c, amt=.1):
    h, w = c.shape[:2]; n = noise(h, w, 90, 34) + .7 * noise(h, w, 34, 80); c *= (1 + amt * np.clip(n, -2, 2))[..., None]

def knit(h, w, ox=0):
    y, x = grid(h, w); P = S * .36; u = ((x + ox) % P) / P * 2 - 1; ph = y / (S * .3) * 2 * np.pi
    dome = lambda d: np.sqrt(np.clip(1 - d * d, 0, 1))
    cx = u / .62; a, b = .42 * np.cos(ph / 2), -.42 * np.cos(ph / 2); up = .3 * np.sin(ph / 2) * np.sign(np.cos(ph / 2) + 1e-6)
    cable = np.maximum(dome((cx - a) / .52) * (.9 + up), dome((cx - b) / .52) * (.9 - up)) * (np.abs(cx) < 1)
    rib = .42 * dome((np.abs(u) - .82) / .13)
    st = .09 * np.sin(y / 5.2 + 2.4 * np.abs(cx - np.where(cx > 0, a, b)))
    H = np.maximum(cable + st * (cable > .1), rib)
    H = blur(H, 2.4)
    light = (np.roll(H, 3, 1) - np.roll(H, -3, 1)) * -.9 + (np.roll(H, 3, 0) - np.roll(H, -3, 0)) * -.7
    return H, np.clip(.80 + .24 * H + light * .75, .45, 1.3)
def plaid(h, w):
    y, x = grid(h, w)
    def bands(p):
        q = (p / (S * .5)) % 1
        return .2 + .5 * (smooth(.05, .08, q) - smooth(.32, .35, q)) + .24 * (smooth(.52, .54, q) - smooth(.60, .62, q)) + .14 * (smooth(.70, .72, q) - smooth(.86, .88, q))
    wob = noise(h, w, 90, 90) * 5
    a, b = bands(x + wob), bands(y + wob); tw = .5 + .5 * np.sign(np.sin((x + y) * 1.15))
    t = (a * tw + b * (1 - tw)) * .55 + a * b * .95
    t = blur(t, 1.1) + noise(h, w, 1.2, 1.2) * .025
    return ramp(t, [(0, (13, 13, 15)), (.3, (52, 49, 47)), (.6, (142, 132, 118)), (1, (232, 222, 202))])
def denim(h, w, c=(44, 62, 98)):
    y, x = grid(h, w); n = noise(h, w, 9, 1.1) * .1 + noise(h, w, 1.1, 7) * .07 + noise(h, w, 80, 50) * .1
    fade = np.exp(-(((x / w) - .5) / .3) ** 2) * np.exp(-(((y / h) - .42) / .3) ** 2)
    return mix(col(*c) * (1 + n[..., None]), col(136, 156, 186), fade * .5)
def stitch(c, pts, color=(205, 160, 92)):
    def f(d, s):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(1, int(np.hypot(x1 - x0, y1 - y0) / .045))
            for i in range(n):
                a, b = i / n, (i + .6) / n; d.line([(s * (x0 + (x1 - x0) * k), s * (y0 + (y1 - y0) * k)) for k in (a, b)], fill=255, width=int(.012 * s))
    paint(c, (10, 12, 20), lambda d, s: d.line([(x * s, (y + .012) * s) for x, y in pts], fill=255, width=int(.03 * s)), 2, .5); paint(c, color, f)

def atlas(name, shirt, pants, shoe, hand=1.58, shoe_y=1.62, torso=None, cuff=None, sole=(225, 220, 210), ankle=None, skin=SKIN, arm=None, leg=None):
    A = np.zeros((AH, AW, 3), np.float32); cell = lambda p, f: A[CELLS[p, f][1]:CELLS[p, f][1] + CELLS[p, f][3], CELLS[p, f][0]:CELLS[p, f][0] + CELLS[p, f][2]]
    for (p, f), (_, _, w, h) in CELLS.items():
        c = cell(p, f)
        if p == 'leg': c[:] = pants(h, w)
        else: c[:] = shirt(h, w)
        folds(c, .07)
        if f in ('top', 'bottom'):
            if (p, f) == ('arm', 'bottom'): c[:] = skin
            if (p, f) == ('leg', 'bottom'):
                c[:] = shoe; edges(c, .5, .2)
                paint(c, sole, lambda d, s: d.rounded_rectangle((.03 * s, .84 * s, .97 * s, .99 * s), .06 * s, fill=255))
                paint(c, tuple(min(255, v + 34) for v in shoe), lambda d, s: d.arc((.14 * s, .2 * s, .86 * s, 1.2 * s), 190, 350, fill=255, width=int(.035 * s)), 2, .8)
                paint(c, tuple(min(255, v + 60) for v in shoe), lambda d, s: d.ellipse((.25 * s, .1 * s, .6 * s, .3 * s)), 30, .5)
            else: edges(c, .16)
            continue
        if p == 'torso':
            if torso: torso(c, f)
            if f in ('left', 'right'): edges(c, .34, .22)
            else: edges(c, .3)
        if p == 'arm':
            if arm: arm(c, f)
            edges(c, .3); y0 = int(hand * S)
            if cuff: cuff(c, hand)
            c[y0:] = skin; paint(c, (120, 60, 30), lambda d, s: d.rectangle((0, hand * s, s, (hand + .05) * s), fill=255), 9, .55); c[:y0] = c[:y0]
            y, x = grid(2 * S, S); c[y0:] *= (1 - .10 * smooth(1.8 * S, 2 * S, y[y0:]))[..., None]
        if p == 'leg':
            if leg: leg(c, f)
            if f in ('left', 'right'): c *= .9
            if not leg: stitch(c, [(.06, 0), (.06, 1.55)], tuple(np.clip(c[200, 260] * 1.45, 0, 255))) if f == 'front' else None
            edges(c, .34); y0 = int(shoe_y * S)
            paint(c, (0, 0, 0), lambda d, s: d.rectangle((0, (shoe_y - .07) * s, s, shoe_y * s), fill=255), 10, .5)
            c[y0:] = shoe; paint(c, tuple(min(255, v + 45) for v in shoe), lambda d, s: d.rectangle((.1 * s, (shoe_y + .05) * s, .9 * s, (shoe_y + .09) * s), fill=255), 8, .7)
            paint(c, sole, lambda d, s: d.rectangle((0, 1.9 * s, s, 2 * s), fill=255))
    save(name, A, 92)

def dad_torso(c, f):
    if f != 'front': return
    neck = [(.56, -.1), (1.0, .56), (1.44, -.1)]
    paint(c, (0, 0, 0), lambda d, s: d.polygon([(.4 * s, 0), (1.02 * s, .78 * s), (1.62 * s, 0)], fill=255), 14, .6)
    paint(c, (20, 18, 18), lambda d, s: d.line([(1.0 * s, .5 * s), (1.0 * s, 2 * s)], fill=255, width=int(.03 * s)), 4, .75)
    pl = plaid(*c.shape[:2])
    for pts in ([(.42, -.02), (.62, -.02), (.98, .52), (.78, .66), (.40, .28)], [(1.58, -.02), (1.38, -.02), (1.02, .52), (1.24, .66), (1.60, .28)]):
        m = draw(c, lambda d, s: d.polygon([(x * s, y * s) for x, y in pts], fill=255)); c[:] = mix(c, np.roll(pl, 130, 1) * 1.12, m)
        paint(c, (8, 8, 8), lambda d, s: d.line([(x * s, y * s) for x, y in pts[2:]], fill=255, width=int(.022 * s)), 2, .8)
    m = draw(c, lambda d, s: d.polygon([(x * s, y * s) for x, y in neck], fill=255)); c[:] = mix(c, col(*SKIN) * .95, m)
    paint(c, (120, 60, 30), lambda d, s: d.line([(x * s, y * s) for x, y in neck], fill=255, width=int(.05 * s)), 8, .5)
    for y in (.82, 1.17, 1.52, 1.85):
        paint(c, (0, 0, 0), lambda d, s: d.ellipse(((1.07 - .045) * s, (y - .03) * s, (1.07 + .055) * s, (y + .065) * s), fill=255), 3, .8)
        paint(c, (92, 54, 40), lambda d, s: d.ellipse(((1.07 - .04) * s, (y - .04) * s, (1.07 + .04) * s, (y + .04) * s), fill=255))
        paint(c, (190, 150, 120), lambda d, s: d.ellipse(((1.07 - .022) * s, (y - .03) * s, (1.07 + .0) * s, (y - .008) * s), fill=255), 1)
    paint(c, (10, 10, 10), lambda d, s: d.rounded_rectangle((1.28 * s, .84 * s, 1.72 * s, 1.3 * s), .04 * s, outline=255, width=int(.018 * s)), 2, .8)
def mom_torso(c, f):
    if f != 'front': return
    paint(c, (30, 60, 5), lambda d, s: d.ellipse((.56 * s, -.62 * s, 1.44 * s, .62 * s), fill=255), 10, .7)
    paint(c, SKIN, lambda d, s: d.ellipse((.62 * s, -.62 * s, 1.38 * s, .54 * s), fill=255))
    paint(c, (150, 80, 40), lambda d, s: d.arc((.62 * s, -.62 * s, 1.38 * s, .54 * s), 0, 180, fill=255, width=int(.04 * s)), 8, .5)
def kid_torso(c, f):
    dk = (6, 84, 150)
    paint(c, dk, lambda d, s: d.rectangle((0, 1.84 * s, 2 * s, 2 * s), fill=255), 1, .9)
    if f == 'back':
        paint(c, dk, lambda d, s: d.arc((.52 * s, -.6 * s, 1.48 * s, .5 * s), 0, 180, fill=255, width=int(.1 * s)), 2, .9)
        for x0, x1 in ((.35, .5), (1.65, 1.5)): paint(c, (8, 96, 165), lambda d, s: d.line([(x0 * s, .3 * s), (x1 * s, 1.7 * s)], fill=255, width=int(.1 * s)), 26, .6)
        paint(c, (90, 200, 250), lambda d, s: d.ellipse((.6 * s, .7 * s, 1.4 * s, 1.4 * s), fill=255), 90, .35)
    if f == 'front':
        paint(c, dk, lambda d, s: d.ellipse((.5 * s, -.6 * s, 1.5 * s, .5 * s), fill=255)); paint(c, SKIN, lambda d, s: d.ellipse((.6 * s, -.6 * s, 1.4 * s, .4 * s), fill=255))
def blue_cuff(c, hand):
    paint(c, (6, 84, 150), lambda d, s: d.rectangle((0, (hand - .16) * s, s, hand * s), fill=255), 1, .9)
    paint(c, (80, 196, 250), lambda d, s: d.ellipse((.25 * s, .3 * s, .75 * s, 1.2 * s), fill=255), 80, .4)
def knit_shirt(h, w): return col(126, 188, 48) * knit(h, w)[1][..., None]
def blue(h, w): return col(18, 140, 214) * (1 + .05 * noise(h, w, 90, 30) * .6 + .02 * noise(h, w, 1.5, 1.5))[..., None]
def khaki(h, w): return col(176, 140, 98) * (1 + .03 * noise(h, w, 1.2, 1.2) + .05 * noise(h, w, 70, 12))[..., None]
def dark(h, w): return denim(h, w, (30, 32, 42)) * .8

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    jobs = [wood, floor, rug, picture, view,
            lambda: fabric('sofa', (62, 92, 140), 9, 1.6, .1, .8), lambda: fabric('shade', (226, 214, 184), 9, 1.4, .05, .7),
            lambda: fabric('wall', (244, 226, 190), 5, 5, .012, .25), lambda: fabric('ivory', (244, 240, 230), 4, 4, .01, .1),
            lambda: fabric('curtain', (222, 206, 176), 5, 1.4, .05, .6), lambda: fabric('leaf', (62, 128, 56), 20, 20, .12, .3),
            lambda: hair('hair_brown', [(0, (18, 9, 5)), (.35, (66, 36, 16)), (.62, (132, 80, 34)), (.85, (186, 126, 60)), (1, (228, 180, 108))]),
            lambda: hair('hair_red', [(0, (84, 6, 2)), (.35, (180, 22, 6)), (.62, (232, 62, 12)), (.85, (254, 142, 40)), (1, (255, 220, 130))]),
            lambda: hair('hair_auburn', [(0, (18, 5, 3)), (.35, (74, 24, 12)), (.62, (124, 46, 22)), (.85, (182, 84, 42)), (1, (228, 146, 92))]),
            lambda: atlas('dad', plaid, khaki, (24, 24, 27), torso=dad_torso),
            lambda: atlas('mom', knit_shirt, dark, (74, 40, 26), torso=mom_torso, sole=(40, 26, 20)),
            lambda: atlas('kid', blue, denim, (228, 228, 230), torso=kid_torso, cuff=blue_cuff)]
    for i in range(3):
        if os.fork() == 0:
            for j, f in enumerate(jobs):
                if j % 3 == i: rng = np.random.default_rng(100 + j); f()
            os._exit(0)
    bad = [os.wait()[1] for _ in range(3)]
    sys.exit(any(bad))
