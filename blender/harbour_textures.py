"""Paints the cast and surfaces of the harbour town. Run: npm run harbour:textures"""
import os, sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
import textures as T
from textures import *
import cast_textures as C, school_textures as SC
from cast_textures import cloth, poly, rect, oval, line, soft, piece, paint_hair
from town_textures import siding, shingles, F
SKIN = dict(theo=(206, 150, 108), pip=(214, 158, 116), mara=(210, 154, 112), noor=(248, 214, 188), amos=(236, 196, 168), hal=(226, 166, 130), bree=(140, 92, 64), dov=(244, 204, 172))
CREAM, BRASS = (240, 230, 208), (214, 164, 74)
def neck(c, who, d=.4): C.open_neck(c, SKIN[who], d)
def side(f): return f in ('left', 'right')
def dots(c, x, ys, color, r=.05):
    for y in ys: soft(c, oval(x, y + .015, r + .015), .5, 3); paint(c, color, oval(x, y, r))
def rib(c, color, y0, y1, n=9):
    piece(c, color, rect(-.1, y0, 2.1, y1), .5)
    for i in range(n * 2): soft(c, line([(i / n, y0), (i / n, y1)], .02), .3, 2)
none = lambda c, f: None
# Theo, the narrator: open charcoal duffel coat with wooden toggles over a rust jumper
COAT, RUST = (52, 58, 78), (186, 82, 48)
def theo_torso(c, f):
    if f == 'back': soft(c, line([(.3, .62), (1.7, .62)], .03), .6, 5); return
    if f != 'front': return
    piece(c, RUST, poly([(.62, -.02), (1.38, -.02), (1.42, 2.02), (.58, 2.02)]), .6)
    for y in np.arange(.34, 2, .15): soft(c, line([(.62, y), (1.38, y)], .03), .22, 4)
    for q in (1, -1): piece(c, (70, 78, 102), poly([(1 - q * .3, -.02), (1 - q * .42, .62), (1 - q * .66, .5), (1 - q * .62, -.02)]), .6); piece(c, (62, 69, 91), rect(1 - q * .72 - .2, 1.32, 1 - q * .72 + .2, 1.44), .5)
    for y in (.72, 1.1, 1.48): piece(c, (196, 140, 84), rect(1.4, y, 1.66, y + .09), .6); paint(c, (30, 30, 40), line([(1.66, y + .045), (1.84, y + .045)], .03)); paint(c, (30, 30, 40), line([(.36, y + .045), (.56, y + .045)], .03))
# Pip, the little brother: teal knitted jumper, cream snowflake band, brown dungaree shorts look, green wellies
TEAL = (38, 128, 132)
def pip_torso(c, f):
    for y in np.arange(.1, 2, .12): soft(c, line([(0, y), (2, y)], .025), .16, 3)
    piece(c, CREAM, rect(-.1, 1.0, 2.1, 1.36), .3)
    for i in range(8 if not side(f) else 4): x = .125 + i * .25; paint(c, (196, 82, 52), poly([(x, 1.05), (x + .09, 1.18), (x, 1.31), (x - .09, 1.18)]))
    rib(c, (30, 104, 110), 1.8, 2.02)
# Mara, mum: plum dress, cream apron with a pocket, rolled sleeves
def mara_torso(c, f):
    if side(f): paint(c, CREAM, rect(0, 1.16, 1, 1.28)); return
    if f == 'back': piece(c, CREAM, rect(-.1, 1.16, 2.1, 1.28), .4); [piece(c, CREAM, poly([(1, 1.22), (1 + q * .34, 1.02), (1 + q * .34, 1.42)]), .5) for q in (1, -1)]; return
    neck(c, 'mara', .34); piece(c, CREAM, poly([(.56, .56), (1.44, .56), (1.56, 1.2), (1.74, 2.02), (.26, 2.02), (.44, 1.2)]), .5)
    for q in (1, -1): piece(c, CREAM, line([(1 + q * .36, .6), (1 + q * .5, -.02)], .12), .4)
    piece(c, (228, 214, 188), rect(.68, 1.4, 1.32, 1.84), .5); paint(c, (176, 74, 92), line([(.68, 1.47), (1.32, 1.47)], .03)); paint(c, (176, 74, 92), line([(.5, 1.95), (1.5, 1.95)], .035))
def mara_leg(c, f): piece(c, (112, 48, 74), rect(-.1, -.1, 1.1, 1.18), .6); paint(c, CREAM, rect(.0, 0, 1, 1.02)) if f == 'front' else None
# Noor, the best friend: olive parka, striped shirt, camera strap
def noor_torso(c, f):
    if f != 'front': soft(c, rect(0, 1.14, 2, 1.18), .6, 5); return
    piece(c, CREAM, rect(.66, -.02, 1.34, 2.02), .6)
    for y in np.arange(.3, 2, .26): paint(c, (36, 52, 92), rect(.66, y, 1.34, y + .11))
    neck(c, 'noor', .22)
    for q in (1, -1): piece(c, (134, 138, 82), poly([(1 - q * .34, -.02), (1 - q * .36, 2.02), (1 - q * .5, 2.02), (1 - q * .5, -.02)]), .5); piece(c, (122, 126, 72), rect(1 - q * .74 - .18, 1.2, 1 - q * .74 + .18, 1.66), .5); dots(c, 1 - q * .74, [1.3], BRASS, .04)
    piece(c, (92, 54, 36), line([(.34, -.02), (1.62, 1.1)], .1), .5)
# Amos, the keeper of the clock: long midnight coat, two rows of brass buttons, green waistcoat
MID = (38, 42, 60)
def amos_torso(c, f):
    if f == 'back': soft(c, line([(1, .9), (1, 2)], .03), .6, 4); paint(c, BRASS, rect(.7, 1.1, 1.3, 1.15)); return
    if f != 'front': return
    piece(c, (52, 84, 70), poly([(.72, -.02), (1.28, -.02), (1.12, 1.3), (1, 1.5), (.88, 1.3)]), .6); dots(c, 1, [.72, .98, 1.22], BRASS, .04); soft(c, line([(1, 1.3), (1, 2)], .025), .6, 4)
    for q in (1, -1): piece(c, (54, 60, 84), poly([(1 - q * .26, -.02), (1 - q * .2, .84), (1 - q * .5, .6), (1 - q * .6, .1), (1 - q * .54, -.02)]), .6); dots(c, 1 - q * .46, [.98, 1.28, 1.58], BRASS, .065)
    paint(c, BRASS, line([(1.0, 1.0), (1.14, 1.14), (1.32, 1.06)], .025))
def amos_leg(c, f): piece(c, MID, rect(-.1, -.1, 1.1, 1.22), .8)
def hal_torso(c, f):                                              # cable-knit jumper, braces
    for x in np.arange(.2, 2, .4): [soft(c, oval(x, y, .09, .07), .22, 5) for y in np.arange(.1, 2, .2)]
    if f == 'front': rib(c, CREAM, -.02, .18)
    if not side(f):
        for q in (1, -1): piece(c, (166, 62, 44), rect(1 - q * .55 - .08, -.02, 1 - q * .55 + .08, 2.02), .5)
    rib(c, (222, 212, 190), 1.82, 2.02)
def bree_torso(c, f):                                             # florist: marigold dress, green apron
    if f == 'front': neck(c, 'bree', .3); piece(c, (62, 112, 74), rect(.4, .7, 1.6, 2.02), .6); [piece(c, (62, 112, 74), line([(1 + q * .5, .74), (1 + q * .42, -.02)], .1), .4) for q in (1, -1)]; piece(c, (48, 94, 62), rect(.62, 1.3, 1.38, 1.76), .5)
    if f == 'back': piece(c, (62, 112, 74), rect(-.1, 1.2, 2.1, 1.32), .5)
def dov_torso(c, f):                                              # sky waistcoat over a white shirt, bow tie
    if side(f): return
    if f == 'back': piece(c, (70, 96, 138), rect(.1, -.02, 1.9, 2.02), .4); return
    for q in (1, -1): piece(c, (86, 114, 158), poly([(1 - q * .3, -.02), (1, .8), (1, 2.02), (1 - q * .92, 2.02), (1 - q * .92, -.02)]), .5)
    dots(c, 1, [1.0, 1.26, 1.52, 1.78], BRASS, .04); neck(c, 'dov', .16); [piece(c, (178, 54, 60), poly([(1, .3), (1 + q * .26, .17), (1 + q * .26, .43)]), .6) for q in (1, -1)]
def clock():
    """The great clock laid into the paving of the square, drawn from above."""
    N = 2048; y, x = grid(N, N); X, Y = (x - N / 2) / (N / 2), (y - N / 2) / (N / 2); r = np.hypot(X, Y); a = np.arctan2(X, -Y)
    st = T.noise(N, N, 2, 2) * .03 + T.noise(N, N, 50, 50) * .03; im = np.ones((N, N, 3), np.float32) * col(204, 190, 162)
    w = (np.floor(a / (2 * np.pi) * 24 + .5) % 2); im = mix(im, col(184, 168, 140), w * (r < .6)); joint = np.abs(np.sin(a * 12)) * r < .01; im = mix(im, col(120, 106, 88), joint * (r < .6) * .8)
    for r0, r1, c in ((.6, .625, (176, 128, 58)), (.625, .9, (44, 66, 74)), (.9, .925, (176, 128, 58)), (.925, 1.5, (146, 134, 114)), (.15, .165, (176, 128, 58))): k = smooth(r0 - .002, r0 + .002, r) * smooth(r1 + .002, r1 - .002, r); im = mix(im, col(*c), k)
    im *= (1 + st)[..., None]; pic = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8))
    for i, t in enumerate('XII I II III IV V VI VII VIII IX X XI'.split()):
        g = Image.new('RGBA', (460, 460), (0, 0, 0, 0)); ImageDraw.Draw(g).text((230, 230), t, font=F(170 if len(t) < 4 else 140), fill=(238, 198, 112, 255), anchor='mm'); g = g.rotate(-i * 30, resample=Image.BICUBIC); q = i * np.pi / 6; pic.paste(g, (int(N / 2 + .765 * N / 2 * np.sin(q)) - 230, int(N / 2 - .765 * N / 2 * np.cos(q)) - 230), g)
    d = ImageDraw.Draw(pic)
    for i in range(60): q = i * np.pi / 30; s, k = np.sin(q), -np.cos(q); h = .945 if i % 5 else .935; d.line([(N / 2 * (1 + h * s), N / 2 * (1 + h * k)), (N / 2 * (1 + .985 * s), N / 2 * (1 + .985 * k))], fill=(66, 60, 54), width=7 if i % 5 else 18)
    pic.save(f'{OUT}/bigclock.jpg', quality=93)
def water(): N = 1024; n = T.noise(N, N, 9, 60) + .7 * T.noise(N, N, 5, 24); save('water', col(54, 84, 98) * (1 + .1 * n)[..., None]); normal('water', n * 2.4, 1)
if __name__ == '__main__':
    T.TTF = SC.T.TTF = subprocess.run(['fc-match', '-f', '%{file}', 'DejaVu Serif:bold'], capture_output=True, text=True).stdout; K = SKIN
    band = lambda col, a=.16: lambda c, h: (soft(c, line([(0, h - a), (1, h - a)], .03), .5, 5), paint(c, col, rect(0, h - a, 1, h)))
    jobs = [clock, water, lambda: atlas('theo', cloth(COAT), cloth((94, 78, 62)), (122, 70, 42), torso=theo_torso, cuff=band((38, 43, 60)), skin=K['theo'], sole=(226, 214, 190), leg=none),
            lambda: atlas('pip', cloth(TEAL), cloth((116, 82, 56)), (72, 128, 62), torso=pip_torso, cuff=band((30, 104, 110), .18), skin=K['pip'], sole=(48, 88, 44), leg=none, shoe_y=1.15),
            lambda: atlas('mara', cloth((138, 58, 88)), cloth((72, 50, 58)), (70, 42, 36), torso=mara_torso, cuff=band((112, 44, 70), .2), hand=.95, skin=K['mara'], sole=(40, 24, 20), leg=mara_leg),
            lambda: atlas('noor', cloth((112, 116, 64)), cloth((50, 60, 92)), (236, 230, 214), torso=noor_torso, cuff=band((92, 96, 52)), skin=K['noor'], sole=(200, 96, 60), leg=none),
            lambda: atlas('amos', cloth(MID), cloth((44, 40, 48)), (34, 28, 28), torso=amos_torso, cuff=band(BRASS, .08), skin=K['amos'], sole=(20, 16, 16), leg=amos_leg),
            lambda: atlas('hal', cloth(CREAM), cloth((62, 74, 88)), (58, 48, 42), torso=hal_torso, cuff=band((222, 212, 190), .18), skin=K['hal'], sole=(30, 26, 24), leg=none, shoe_y=1.2),
            lambda: atlas('bree', cloth((222, 158, 54)), cloth((196, 132, 44)), (110, 58, 40), torso=bree_torso, cuff=band((188, 122, 36)), hand=1.1, skin=K['bree'], sole=(60, 32, 24), leg=lambda c, f: piece(c, (222, 158, 54), rect(-.1, -.1, 1.1, 1.0), .6)),
            lambda: atlas('dov', cloth((244, 242, 234)), cloth((92, 84, 92)), (84, 50, 34), torso=dov_torso, cuff=band((224, 220, 210), .12), skin=K['dov'], sole=(44, 26, 20), leg=none),
            lambda: paint_hair('hair_flax', [(0, (150, 128, 92)), (.35, (222, 202, 158)), (.65, (246, 232, 196)), (1, (255, 250, 230))]), lambda: paint_hair('hair_russet', [(0, (74, 26, 14)), (.35, (134, 54, 28)), (.65, (176, 82, 44)), (1, (232, 150, 100))]),
            lambda: siding('siding_ochre', (222, 160, 78)), lambda: siding('siding_wine', (158, 66, 58)), lambda: siding('siding_slate', (92, 118, 140)), lambda: siding('siding_moss', (110, 130, 92)), lambda: shingles('shingles_slate', (92, 92, 112)),
            lambda: SC.ground('plaster_warm', (226, 190, 142), .014, 5), lambda: SC.ground('plaster_dusk', (104, 128, 142), .014, 5), lambda: (save('leaf_amber', ramp(np.clip(.5 + .22 * T.noise(512, 512, 5, 5), 0, 1), [(0, (150, 62, 24)), (.5, (222, 122, 38)), (1, (252, 190, 78))])), normal('leaf_amber', T.noise(512, 512, 5, 5), 2))]
    for i in range(4):
        if os.fork() == 0:
            for j, f in enumerate(jobs):
                if j % 4 == i: T.rng = np.random.default_rng(900 + j); f()
            os._exit(0)
    sys.exit(any([os.wait()[1] for _ in range(4)]))
