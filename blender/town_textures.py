"""Paints the small-town cast and locations. Run: npm run town:textures"""
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
import textures as T
from textures import *
import cast_textures as C, school_textures as SC
from cast_textures import cloth, poly, rect, oval, line, soft, piece, paint_hair
SKIN = dict(wren=(246, 205, 170), nell=(248, 212, 182), briggs=(196, 142, 104), otis=(236, 190, 152), tam=(120, 78, 54), ruth=(250, 216, 190), gus=(222, 170, 126), hollow=(6, 6, 9))
CREAM = (244, 236, 218)
def star(x, y, r, a=0): return poly([(x + (r if i % 2 == 0 else r * .45) * np.sin(a + i * np.pi / 5), y - (r if i % 2 == 0 else r * .45) * np.cos(a + i * np.pi / 5)) for i in range(10)])
def stars(c, seed, n, r=(.05, .1)):
    q = np.random.default_rng(seed); h, w = c.shape[:2]; done = []
    for _ in range(400):
        x, y = q.uniform(.1, w / S - .1), q.uniform(.1, h / S - .1)
        if len(done) >= n: break
        if all((x - a) ** 2 + (y - b) ** 2 > .1 for a, b in done): done.append((x, y)); paint(c, (250, 214, 110), star(x, y, q.uniform(*r), q.uniform(0, 1)))
def neck(c, who, d=.4): C.SKINS[who] = SKIN[who]; C.open_neck(c, SKIN[who], d)

# Wren, the narrator: star pyjamas under an open grey hoodie, odd socks
PJ, HOOD = (44, 58, 118), (146, 150, 162)
def wren_torso(c, f):
    if f in ('left', 'right'): return
    if f == 'back': piece(c, (128, 132, 146), poly([(.3, -.02), (1.7, -.02), (1.5, .62), (1, .78), (.5, .62)]), .6); return
    piece(c, PJ, rect(.52, -.02, 1.48, 2.02)); q = np.zeros_like(c); q[:] = c; stars(q, 5, 40); m = draw(c, rect(.6, .3, 1.4, 1.95)); c[:] = mix(c, q, m); neck(c, 'wren', .34)
    for x in (1, -1): piece(c, (58, 74, 142), poly([(1 - x * .34, -.02), (1 - x * .02, .36), (1 - x * .16, .52), (1 - x * .5, .1)]), .5)
    for y in (.7, 1.08, 1.46): soft(c, oval(1.0, y, .05), .5, 3); paint(c, CREAM, oval(1.0, y, .042))
    for x in (1, -1):
        piece(c, HOOD, poly([(1 - x * .36, -.02), (1 - x * .5, .5), (1 - x * .44, 2.02), (1 - x * 1.02, 2.02), (1 - x * 1.02, -.02)]), .6); paint(c, (206, 208, 216), line([(1 - x * .37, 0), (1 - x * .5, .5), (1 - x * .44, 2)], .03))
        piece(c, (134, 138, 151), poly([(1 - x * .58, 1.16), (1 - x * .96, 1.3), (1 - x * .96, 1.78), (1 - x * .54, 1.78)]), .5); paint(c, CREAM, line([(1 - x * .47, .3), (1 - x * .52, .86)], .03)); paint(c, CREAM, oval(1 - x * .52, .88, .03))
def rib_cuff(c, hand):
    h, w = c.shape[:2]; soft(c, line([(0, hand - .2), (1, hand - .2)], .04), .5, 6); piece(c, (124, 128, 141), rect(0, hand - .18, 1, hand), .3)
def wren_leg(side):
    def f(c, k):
        stars(c, 11 + len(k), 6 if c.shape[1] > 300 else 4); paint(c, (30, 42, 92), rect(0, 1.3, 1, 1.38))
        a, b = ((214, 72, 66), CREAM) if side else ((92, 176, 160), (246, 200, 84))
        paint(c, a, rect(0, 1.38, 1, 2))
        for y in (1.46, 1.58): paint(c, b, rect(0, y, 1, y + .05))
    return f
# Nell, the mum: teal scrubs, mustard cardigan, ID card on a cord
SCRUB, MUST = (62, 150, 156), (214, 158, 62)
def nell_torso(c, f):
    h, w = c.shape[:2]; y, x = grid(h, w); c *= (1 + .04 * np.sin(x / S * 2 * np.pi * 16))[..., None]; paint(c, (190, 134, 48), rect(0, 1.84, 2, 2))
    if f != 'front': return
    piece(c, SCRUB, rect(.44, -.02, 1.56, 2.02)); neck(c, 'nell', .46)
    for q in (1, -1): piece(c, (50, 130, 138), poly([(1 - q * .32, -.02), (1, .48), (1, .6), (1 - q * .44, -.02)]), .45)
    piece(c, (56, 140, 147), rect(.66, 1.34, 1.34, 1.84), .4); paint(c, (44, 116, 124), rect(.66, 1.34, 1.34, 1.39))
    for q in (1, -1): piece(c, MUST, poly([(1 - q * .38, -.02), (1 - q * .58, .9), (1 - q * .52, 2.02), (1 - q * 1.02, 2.02), (1 - q * 1.02, -.02)]), .6); paint(c, (236, 188, 96), line([(1 - q * .4, 0), (1 - q * .59, .9), (1 - q * .54, 2)], .05))
    for a, b in ((.68, .98), (1.32, 1.02)): paint(c, (40, 44, 70), line([(a, 0), (b, .94)], .035))
    piece(c, (250, 250, 248), rect(.87, .92, 1.13, 1.26), .6); paint(c, (236, 120, 130), rect(.87, .92, 1.13, .99)); paint(c, (150, 156, 170), rect(.91, 1.05, 1.0, 1.17)); paint(c, (170, 176, 190), rect(1.03, 1.06, 1.1, 1.09)); paint(c, (170, 176, 190), rect(1.03, 1.13, 1.1, 1.16))
# Briggs, the night patrol: long navy coat, brass buttons, belt, plain star badge
COAT = (38, 48, 78)
def briggs_torso(c, f):
    piece(c, (24, 24, 30), rect(0, 1.48, 2, 1.7), .6)
    if f == 'back': soft(c, line([(1, 0), (1, 2)], .025), .5, 3)
    if f != 'front': return
    piece(c, (210, 170, 84), rect(.86, 1.45, 1.14, 1.73)); paint(c, (24, 24, 30), rect(.92, 1.52, 1.08, 1.66)); soft(c, line([(1.16, .3), (1.16, 1.48)], .025), .6, 3); soft(c, line([(1.16, 1.7), (1.16, 2)], .025), .6, 3)
    piece(c, (232, 232, 236), poly([(.68, -.02), (1.32, -.02), (1, .5)])); piece(c, (20, 22, 32), poly([(.92, .1), (1.08, .1), (1.06, .5), (1, .56), (.94, .5)]))
    for q in (1, -1): piece(c, (48, 60, 96), poly([(1 - q * .34, -.02), (1, .56), (1 - q * .1, .74), (1 - q * .62, .5), (1 - q * .7, .1)]), .6)
    for y in (.86, 1.2):
        for x in (.8, 1.2): soft(c, oval(x, y, .06), .6, 3); paint(c, (232, 190, 96), oval(x, y, .05))
    piece(c, (238, 198, 98), star(1.62, .78, .17), .6); paint(c, (190, 144, 54), oval(1.62, .78, .05))
def briggs_leg(c, f): piece(c, COAT, rect(0, -.02, 1, .74), .7)
# Otis, twenty years ago: cream shirt, brown braces, rust neckerchief
def otis_torso(c, f):
    paint(c, (84, 60, 44), rect(0, 1.76, 2, 2))
    if f in ('left', 'right'): return
    for x in (.5, 1.5): piece(c, (122, 72, 42), rect(x - .08, -.02, x + .08, 1.8), .5)
    if f == 'back': return
    neck(c, 'otis', .3); soft(c, line([(1, .3), (1, 1.76)], .02), .4, 3)
    for y in (.7, 1.05, 1.4): paint(c, (150, 120, 84), oval(1.0, y, .035))
    for q in (1, -1): piece(c, (190, 84, 48), poly([(1, .3), (1 - q * .42, -.02), (1 - q * .14, .1), (1 - q * .12, .66)]), .5)
    piece(c, (204, 96, 56), oval(1, .32, .08), .5)
# neighbours
def tam_torso(c, f):                               # moss roll-neck
    h, w = c.shape[:2]; y, x = grid(h, w); c *= (1 + .07 * np.sin(x / S * 2 * np.pi * 12))[..., None]; paint(c, (70, 88, 58), rect(0, 1.82, 2, 2))
    if f in ('front', 'back'): piece(c, (122, 142, 96), rect(.5, -.02, 1.5, .2), .6)
def ruth_torso(c, f):                              # plum coat with a big cream scarf
    if f == 'front':
        soft(c, line([(1, .5), (1, 2)], .03), .6, 4)
        for y in (.95, 1.35, 1.75): soft(c, oval(1.12, y, .06), .6, 3); paint(c, (240, 220, 190), oval(1.12, y, .05))
    if f in ('front', 'back'): piece(c, CREAM, poly([(.4, -.02), (1.6, -.02), (1.5, .4), (1, .52), (.5, .4)]), .6)
    if f == 'front': piece(c, (232, 222, 200), rect(.64, .36, .92, 1.16), .6); [paint(c, (196, 92, 84), rect(.64, y, .92, y + .06)) for y in (.86, 1.0)]
def gus_torso(c, f):                               # yellow raincoat
    if f != 'front': return
    soft(c, line([(1, 0), (1, 2)], .04), .6, 4); neck(c, 'gus', .2)
    for q in (1, -1): piece(c, (250, 206, 84), poly([(1 - q * .24, -.02), (1 - q * .02, .24), (1 - q * .34, .44), (1 - q * .58, .1)]), .5); piece(c, (228, 176, 50), rect(1 - q * .56 - .26, 1.3, 1 - q * .56 + .26, 1.42), .5)
    for y in (.62, 1.0, 1.38, 1.76): piece(c, (70, 74, 88), rect(.9, y, 1.1, y + .07), .4)

def siding(name, a, rows=12, N=1024):
    y, x = grid(N, N); p = N / rows; d = (y % p) / p; h = smooth(0, .12, d) * (1 - .25 * d); save(name, col(*a) * (1 + .035 * T.noise(N, N, 3, 60) + .02 * T.noise(N, N, 60, 60))[..., None] * (.62 + .38 * h + .08 * d)[..., None]); normal(name, h * 4, 1)
def shingles(name, a, N=1024, rows=12, cols=10):
    y, x = grid(N, N); ph, pw = N / rows, N / cols; r = y // ph; u = (x + (r % 2) * pw / 2) % N; t = T.rng.uniform(.72, 1.15, (rows, cols))[r.astype(int), (u // pw).astype(int)]; d = (y % ph) / ph; e = np.minimum(u % pw, pw - u % pw); h = smooth(0, .14, d) * smooth(1, 6, e)
    save(name, col(*a) * (t * (.5 + .5 * h) * (1 + .05 * T.noise(N, N, 3, 3)))[..., None]); normal(name, h * 3 - d * 2, 1)
def wallpaper():
    N = 1024; im = np.ones((N, N, 3), np.float32) * col(74, 98, 142); y, x = grid(N, N); im *= (1 + .05 * np.sign(np.sin(x / N * 2 * np.pi * 8)))[..., None]; save('paper_blue', im * (1 + .02 * T.noise(N, N, 3, 3))[..., None]); normal('paper_blue', T.noise(N, N, 3, 3), .3)
def quilt():
    N = 1024; y, x = grid(N, N); k = 4; i, j = (x // (N / k)).astype(int), (y // (N / k)).astype(int); P = np.array([(196, 84, 70), (238, 214, 168), (70, 116, 150), (222, 168, 84)], np.float32); d = np.minimum(np.minimum(x % 256, 256 - x % 256), np.minimum(y % 256, 256 - y % 256)); h = smooth(0, 40, d)
    save('quilt', P[(i + j * 3) % 4] * (.72 + .28 * h + .03 * T.noise(N, N, 2, 2))[..., None]); normal('quilt', h * 6 + T.noise(N, N, 2, 2) * .3, 1)
def F(s): return ImageFont.truetype(T.TTF, s)
def clockface():
    W = 1024; im = Image.new('RGB', (W, W), (250, 240, 212)); d = ImageDraw.Draw(im); d.ellipse((10, 10, W - 10, W - 10), outline=(60, 44, 40), width=26)
    for i in range(60):
        a = i * np.pi / 30; r0 = 420 if i % 5 else 396; d.line([(512 + r * np.sin(a), 512 - r * np.cos(a)) for r in (r0, 450)], fill=(60, 44, 40), width=6 if i % 5 else 16)
    for i in range(1, 13): a = i * np.pi / 6; d.text((512 + 330 * np.sin(a), 512 - 330 * np.cos(a)), str(i), font=F(104), fill=(196, 40, 44) if i == 9 else (60, 44, 40), anchor='mm')
    im.save(f'{OUT}/clockface.jpg', quality=93)
def nomoon():
    W, H = 900, 1200; im = Image.new('RGB', (W, H), (246, 240, 224)); d = ImageDraw.Draw(im); d.rounded_rectangle((28, 28, W - 28, H - 28), 40, outline=(196, 34, 40), width=24)
    d.ellipse((230, 170, 670, 610), fill=(250, 214, 110)); d.ellipse((350, 120, 760, 540), fill=(246, 240, 224)); d.ellipse((160, 90, 740, 670), outline=(206, 30, 38), width=54); d.line((250, 180, 650, 580), fill=(206, 30, 38), width=54)
    d.text((450, 800), "DON'T", font=F(150), fill=(40, 40, 52), anchor='mm'); d.text((450, 960), 'LOOK UP', font=F(150), fill=(40, 40, 52), anchor='mm'); d.text((450, 1090), '9 PM - SUNRISE', font=F(66), fill=(196, 34, 40), anchor='mm'); im.save(f'{OUT}/nomoon.jpg', quality=93)
def phone():
    W, H = 600, 1160; y, x = grid(H, W); im = Image.fromarray(ramp(y / H, [(0, (34, 58, 92)), (1, (18, 24, 48))]).astype(np.uint8)); d = ImageDraw.Draw(im)
    d.ellipse((190, 190, 410, 410), fill=(240, 150, 170)); d.ellipse((262, 238, 338, 314), fill=(255, 238, 240)); d.pieslice((228, 326, 372, 470), 180, 360, fill=(255, 238, 240)); d.text((300, 520), 'MOM', font=F(130), fill=(255, 255, 255), anchor='mm'); d.text((300, 640), 'calling...', font=F(56), fill=(190, 204, 230), anchor='mm')
    for cx, c in ((160, (226, 58, 62)), (440, (66, 196, 104))): d.ellipse((cx - 78, 880, cx + 78, 1036), fill=c); h = Image.new('L', (160, 160), 0); q = ImageDraw.Draw(h); q.arc((22, 56, 138, 172), 200, 340, fill=255, width=20); [q.rounded_rectangle((u - 17, 82, u + 17, 116), 8, fill=255) for u in (35, 125)]; im.paste((255, 255, 255), (cx - 80, 878), h.rotate(0 if cx < 300 else 135, center=(80, 84)))  # hang up, pick up
    im.save(f'{OUT}/phone.jpg', quality=93)
def alarm(name, t): im = Image.new('RGB', (900, 400), (22, 10, 14)); d = ImageDraw.Draw(im); d.text((400, 200), t, font=F(260), fill=(255, 66, 52), anchor='mm'); d.text((800, 300), 'PM', font=F(76), fill=(255, 66, 52), anchor='mm'); im.save(f'{OUT}/{name}.jpg', quality=93)

if __name__ == '__main__':
    import subprocess
    T.TTF = SC.T.TTF = subprocess.run(['fc-match', '-f', '%{file}', 'DejaVu Sans:bold'], capture_output=True, text=True).stdout; none = lambda c, f: None
    odd = lambda: (atlas('wren', cloth(HOOD), cloth(PJ), (214, 72, 66), torso=wren_torso, cuff=rib_cuff, skin=SKIN['wren'], sole=(170, 48, 46), leg=wren_leg(1), shoe_y=1.96), atlas('wren_b', cloth(HOOD), cloth(PJ), (92, 176, 160), torso=wren_torso, cuff=rib_cuff, skin=SKIN['wren'], sole=(60, 140, 126), leg=wren_leg(0), shoe_y=1.96))
    jobs = [odd,
            lambda: atlas('nell', cloth(MUST), cloth(SCRUB), (244, 244, 246), torso=nell_torso, cuff=lambda c, h: paint(c, (190, 134, 48), rect(0, h - .16, 1, h)), skin=SKIN['nell'], sole=(214, 120, 130), leg=none, hand=1.5),
            lambda: atlas('briggs', cloth(COAT), cloth((30, 34, 50)), (20, 20, 24), torso=briggs_torso, cuff=lambda c, h: paint(c, (232, 190, 96), rect(0, h - .22, 1, h - .16)), skin=(26, 26, 32), sole=(12, 12, 14), leg=briggs_leg),
            lambda: atlas('otis', cloth(CREAM), cloth((84, 60, 44)), (62, 38, 26), torso=otis_torso, hand=1.1, skin=SKIN['otis'], sole=(40, 24, 18), leg=none, shoe_y=1.4),
            lambda: atlas('tam', cloth((104, 124, 80)), cloth((70, 66, 72)), (150, 92, 52), torso=tam_torso, skin=SKIN['tam'], sole=(60, 40, 30), leg=none),
            lambda: atlas('ruth', cloth((120, 58, 84)), cloth((58, 46, 60)), (56, 34, 40), torso=ruth_torso, skin=SKIN['ruth'], sole=(30, 20, 24), leg=lambda c, f: piece(c, (120, 58, 84), rect(0, -.02, 1, .6), .6)),
            lambda: atlas('gus', cloth((240, 192, 66)), cloth((64, 84, 112)), (44, 92, 84), torso=gus_torso, skin=SKIN['gus'], sole=(26, 60, 54), leg=lambda c, f: piece(c, (240, 192, 66), rect(0, -.02, 1, .5), .6), shoe_y=1.2),
            lambda: paint_hair('hair_umber', [(0, (22, 12, 12)), (.35, (54, 32, 28)), (.65, (92, 58, 46)), (1, (164, 116, 90))]), lambda: paint_hair('hair_copper', [(0, (74, 24, 12)), (.35, (136, 54, 26)), (.65, (186, 86, 42)), (1, (246, 166, 104))]),
            lambda: paint_hair('hair_silver', [(0, (110, 106, 112)), (.35, (164, 160, 164)), (.65, (206, 202, 202)), (1, (248, 246, 244))]), lambda: paint_hair('hair_wheat', [(0, (128, 88, 44)), (.35, (186, 140, 78)), (.65, (222, 182, 116)), (1, (252, 234, 188))]),
            lambda: siding('siding_sage', (136, 160, 134)), lambda: siding('siding_cream', (232, 214, 178)), lambda: siding('siding_blue', (112, 140, 172)), lambda: siding('siding_rust', (184, 100, 76)), lambda: shingles('shingles', (96, 78, 88)),
            lambda: SC.brick('cobble', (128, 118, 122), rows=14, cols=9), lambda: SC.ground('plaster_mint', (178, 206, 198), .012, 5), lambda: SC.tiles('tile_ward', (214, 224, 222), (190, 208, 208), 4),
            lambda: SC.ground('moondust', (182, 180, 184), .035, 9), wallpaper, quilt, clockface, nomoon, phone, lambda: alarm('alarm_859', '8:59'), lambda: alarm('alarm_900', '9:00')]
    for i in range(4):
        if os.fork() == 0:
            for j, f in enumerate(jobs):
                if j % 4 == i: T.rng = np.random.default_rng(900 + j); f()
            os._exit(0)
    sys.exit(any([os.wait()[1] for _ in range(4)]))
