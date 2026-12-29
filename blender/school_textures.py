"""Paints the school locations. Run: npm run school:textures"""
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
import textures as T
from textures import *
FONT = f'{os.path.dirname(OUT)}/../web/fonts/'
def tiles(name, a, b, n, gap=5, N=1024, amt=.03):
    y, x = grid(N, N); p = N / n; k = ((x // p + y // p) % 2)[..., None]; c = col(*a) * (1 - k) + col(*b) * k
    d = np.minimum(np.minimum(x % p, p - x % p), np.minimum(y % p, p - y % p)); h = smooth(1, gap, d)
    save(name, c * (1 + amt * T.noise(N, N, 40, 40)[..., None]) * (.72 + .28 * h[..., None])); normal(name, h * 2, 1)
def brick(name, a, N=1024, rows=16, cols=8):
    y, x = grid(N, N); ph, pw = N / rows, N / cols; r = y // ph; u = (x + (r % 2) * pw / 2) % N; tint = T.rng.uniform(.82, 1.12, (rows, cols))[r.astype(int), (u // pw).astype(int)]
    d = np.minimum(np.minimum(u % pw, pw - u % pw), np.minimum(y % ph, ph - y % ph)); h = smooth(3, 8, d)
    save(name, mix(col(206, 190, 170) * np.ones((N, N, 1)), col(*a) * tint[..., None] * (1 + .05 * T.noise(N, N, 3, 6)[..., None]), h)); normal(name, h * 3 + .2 * T.noise(N, N, 3, 3), 1)
def ground(name, a, amt, s): n = T.noise(1024, 1024, s, s) * .6 + T.noise(1024, 1024, 60, 60) * .5; save(name, col(*a) * (1 + amt * n[..., None])); normal(name, n, .5)
def sky(name, stops, cloud):
    H, W = 1024, 1024; y, x = grid(H, W); a = ramp(y / H, stops); c = smooth(.6, 1.9, T.noise(H, W, 26, 90) + .4 * T.noise(H, W, 8, 24)); save(name, mix(a, col(255, 252, 246), c * cloud * smooth(1, .3, y / H)))
def skyline():
    W, H = 2048, 1024; y, x = grid(H, W); a = ramp(y / H, [(0, (10, 12, 38)), (.5, (34, 30, 82)), (.8, (92, 52, 112)), (1, (150, 82, 110))]); im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im); r = T.rng
    for _ in range(170): px, py, s = r.integers(0, W), r.integers(0, 560), r.uniform(.6, 2.2); d.ellipse((px - s, py - s, px + s, py + s), fill=(230, 230, 255))
    for layer, (c, lo, hi) in enumerate((((38, 32, 78), 380, 640), ((24, 21, 54), 280, 520), ((14, 13, 34), 160, 380))):
        px = -20
        while px < W:
            w, h = int(r.integers(80, 190)), int(r.integers(lo, hi)); d.rectangle((px, H - h, px + w, H), fill=c)
            for wx in range(px + 12, px + w - 14, 24):
                for wy in range(H - h + 16, H, 32):
                    if r.random() < .34: d.rectangle((wx, wy, wx + 10, wy + 14), fill=tuple(int(v * (.45 + .22 * layer)) for v in ((255, 206, 120) if r.random() < .8 else (150, 210, 255))))
            px += w + int(r.integers(-6, 22))
    im.save(f'{OUT}/skyline.jpg', quality=92)
def words(name, W, H, bg, items, extra=None):
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im); 
    if extra: extra(d)
    for t, x, y, s, c in items: d.text((x, y), t, font=ImageFont.truetype(f'{T.TTF}', s), fill=c, anchor='mm')
    im.save(f'{OUT}/{name}.jpg', quality=93)
def stamp(name, base, text, cx, cy, w, h, c, turn):
    """Presses an inked stamp onto a finished sheet: the text always fits inside its border."""
    im = Image.open(f'{OUT}/{base}.jpg').convert('RGB'); W, H = im.size; k = 2; m = Image.new('L', (W * k, H * k)); d = ImageDraw.Draw(m); x0, y0 = (cx - w / 2) * k, (cy - h / 2) * k; x1, y1 = x0 + w * k, y0 + h * k
    d.rounded_rectangle((x0, y0, x1, y1), 40 * k, outline=255, width=18 * k); d.rounded_rectangle((x0 + 30 * k, y0 + 30 * k, x1 - 30 * k, y1 - 30 * k), 18 * k, outline=255, width=6 * k)
    room, tall, size = (w - 152) * k, (h - 124) * k, 600 * k
    while True:
        f = ImageFont.truetype(T.TTF, size); l, t, r, b = d.textbbox((0, 0), text, font=f)
        if r - l <= room and b - t <= tall: break
        size -= 3
    d.text((cx * k - (l + r) / 2, cy * k - (t + b) / 2), text, font=f, fill=255); m = m.rotate(turn, Image.BICUBIC, center=(cx * k, cy * k)).resize((W, H), Image.LANCZOS)
    ink = np.asarray(m) / 255. * (.93 - .5 * smooth(1.1, 2.2, T.noise(H, W, 6, 6)) - .1 * smooth(0, 2, T.noise(H, W, 60, 60))); a = np.asarray(im).astype(float); Image.fromarray(np.clip(a * (1 - ink[..., None]) + np.array(c) * ink[..., None], 0, 255).astype(np.uint8)).save(f'{OUT}/{name}.jpg', quality=95)
def lines(d, x0, x1, ys, c=(150, 156, 170), w=5): [d.line((x0, y, x1 - (i * 53) % 130, y), fill=c, width=w) for i, y in enumerate(ys)]
def paper(d): lines(d, 60, 540, range(250, 760, 52)); d.line((60, 180, 540, 180), fill=(40, 44, 60), width=6)
def filecard(d):
    d.rectangle((40, 40, 1160, 1560), outline=(150, 120, 80), width=12); lines(d, 540, 1080, range(200, 620, 92), w=10); lines(d, 120, 1080, range(1240, 1520, 88), w=10)
    ph = Image.open(f'{OUT}/id_photo.jpg').convert('L'); W, H = ph.size; ph = np.asarray(ph.crop((int(W * .05), int(H * .1), W, H)).resize((356, 424), Image.LANCZOS)).astype(float) / 255; ph = 14 + 234 * np.clip(ph ** 1.9 * 1.04, 0, 1) + 2.5 * T.noise(424, 356, 1, 1)
    d.rectangle((100, 124, 486, 578), fill=(214, 196, 156)); d.rectangle((92, 112, 478, 566), fill=(250, 249, 246)); d._image.paste(Image.fromarray(np.clip(ph, 0, 255).astype(np.uint8)).convert('RGB'), (107, 127))      # black-and-white ID photo with a white edge
def file():
    words('file', 1200, 1600, (244, 226, 184), [('POWER', 600, 740, 140, (40, 44, 60))], filecard); stamp('stamped', 'file', 'CHARM', 600, 1004, 940, 292, (206, 22, 52), 5)
def board(d):
    for i in range(5): lines(d, 80 + i * 180, 220 + i * 180, range(120, 420, 60), (170, 200, 186), 6)
if __name__ == '__main__':
    import glob, subprocess
    T.TTF = subprocess.run(['fc-match', '-f', '%{file}', 'DejaVu Sans:bold'], capture_output=True, text=True).stdout
    dark = (40, 44, 60)
    jobs = [lambda: tiles('tile_hall', (226, 218, 200), (178, 206, 200), 4), lambda: tiles('tile_cafe', (240, 228, 204), (232, 170, 96), 4), lambda: tiles('tile_wall', (238, 238, 230), (228, 232, 226), 8, 6),
            lambda: brick('brick', (176, 84, 58)), lambda: ground('grass', (98, 164, 70), .13, 2.2), lambda: ground('concrete', (150, 146, 150), .06, 1.6), lambda: ground('asphalt', (72, 72, 80), .08, 1.3), lambda: ground('plaster', (240, 222, 186), .012, 5), lambda: ground('plaster_teal', (96, 158, 156), .015, 5), lambda: ground('plaster_plum', (120, 66, 74), .03, 5),
            lambda: sky('sky_day', [(0, (74, 160, 226)), (.6, (170, 220, 240)), (1, (232, 240, 226))], .85), skyline,
            lambda: words('sign', 1200, 240, (24, 104, 112), [('NOVA HIGH', 600, 122, 150, (250, 214, 120))]), lambda: words('test', 600, 800, (250, 248, 238), [('TEST', 170, 110, 90, dark), ('A+', 440, 420, 260, (222, 34, 40))], paper),
            file,
            lambda: words('board', 1200, 560, (38, 82, 66), [], board)]
    pids = 0
    for i in range(3):
        if os.fork() == 0:
            for j, f in enumerate(jobs):
                if j % 3 == i: T.rng = np.random.default_rng(700 + j); f()
            os._exit(0)
    sys.exit(any([os.wait()[1] for _ in range(3)]))
