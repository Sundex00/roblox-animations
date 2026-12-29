"""Paints outfits and hair for the original cast. Run: npm run cast:textures"""
import os, sys
import numpy as np
import textures as T
from textures import *
def cloth(c, amt=.02): return lambda h, w: col(*c) * (1 + amt * T.noise(h, w, 1.3, 1.3) + .012 * T.noise(h, w, 80, 34))[..., None]
poly = lambda pts: lambda d, s: d.polygon([(x * s, y * s) for x, y in pts], fill=255)
rect = lambda a, b, c, e: lambda d, s: d.rectangle((a * s, b * s, c * s, e * s), fill=255)
oval = lambda x, y, r, q=None: lambda d, s: d.ellipse(((x - r) * s, (y - (q or r)) * s, (x + r) * s, (y + (q or r)) * s), fill=255)
line = lambda pts, w: lambda d, s: d.line([(x * s, y * s) for x, y in pts], fill=255, width=int(w * s), joint='curve')
def soft(c, fn, a=.5, b=10): paint(c, (0, 0, 0), fn, b, a)
def piece(c, color, fn, sh=.5):
    """A layer of cloth with a soft shadow under it."""
    soft(c, fn, sh, 12); m = draw(c, fn); c[:] = mix(c, cloth(color)(*c.shape[:2]), m)
def heart(x, y, r): 
    a = np.linspace(0, 2 * np.pi, 60); return poly([(x + r * 16 * np.sin(t) ** 3 / 16, y - r * (13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)) / 16) for t in a])
TEAL, GOLD, CREAM = (24, 104, 112), (240, 178, 46), (246, 240, 226)
def open_neck(c, skin, d=.42):
    p = [(.68, -.02), (1, d), (1.32, -.02)]; soft(c, poly([(.6, 0), (1, d + .1), (1.4, 0)]), .35, 8); paint(c, skin, poly(p))
def crest(c, x, y):
    piece(c, GOLD, poly([(x - .14, y - .15), (x + .14, y - .15), (x + .14, y + .04), (x, y + .19), (x - .14, y + .04)]), .4); paint(c, TEAL, poly([(x + .01, y - .11), (x - .08, y + .03), (x - .01, y + .03), (x - .03, y + .13), (x + .08, y - .02), (x + .01, y - .02)]))

# the boy: school blazer worn open, loose tie, shirt untucked
def remy_torso(c, f):
    if f == 'back': soft(c, line([(1, .1), (1, 2)], .02), .5, 3); return
    if f != 'front': return
    piece(c, CREAM, poly([(.58, -.02), (1.42, -.02), (1.5, 2.02), (.5, 2.02)])); open_neck(c, SKINS['remy'], .5)
    soft(c, line([(1, .5), (1, 2)], .015), .3, 2)
    for x in (1, -1): piece(c, CREAM, poly([(1 - x * .36, -.02), (1 - x * .02, .5), (1 - x * .28, .56), (1 - x * .5, .1)]), .45)
    piece(c, GOLD, poly([(.92, .56), (1.1, .52), (1.16, .72), (.98, .74)])); piece(c, GOLD, poly([(1.0, .72), (1.15, .71), (1.3, 1.42), (1.14, 1.6), (.98, 1.46)]))
    for y in (.9, 1.1, 1.3): paint(c, (255, 226, 150), line([(1.0, y + .08), (1.24, y - .04)], .045))
    for x in (1, -1): piece(c, (18, 84, 92), poly([(1 - x * .46, -.02), (1 - x * .34, .9), (1 - x * .5, 1.12), (1 - x * .72, .62), (1 - x * .62, .52), (1 - x * .74, .34)]), .5); paint(c, GOLD, line([(1 - x * .47, 1.12), (1 - x * .52, 2.02)], .025))
    crest(c, 1.7, .86)
def gold_cuff(c, hand): soft(c, line([(0, hand - .2), (1, hand - .2)], .05), .4, 6); paint(c, GOLD, rect(0, hand - .22, 1, hand - .17)); paint(c, CREAM, rect(0, hand - .07, 1, hand))
# the girl: plum cardigan, big cream collar, ribbon and a heart pin; pleated skirt and dark tights
PLUM = (96, 34, 78)
def ivy_torso(c, f):
    if f in ('front', 'back', 'left', 'right'): paint(c, (30, 26, 40), rect(0, 1.74, 2, 2)); soft(c, line([(0, 1.74), (2, 1.74)], .05), .5, 6)
    if f == 'back': piece(c, CREAM, poly([(.5, -.02), (1.5, -.02), (1.62, .42), (.38, .42)]))
    if f != 'front': return
    piece(c, CREAM, poly([(.72, -.02), (1.28, -.02), (1.08, .9), (1, 1.05), (.92, .9)]))
    soft(c, line([(1, 1), (1, 1.74)], .03), .6, 4)
    for y in (1.2, 1.45, 1.66): soft(c, oval(1.07, y + .01, .045), .7, 3); paint(c, (250, 206, 120), oval(1.07, y, .038))
    for x in (1, -1): piece(c, CREAM, poly([(1 - x * .3, -.02), (1 - x * .02, .4), (1 - x * .34, .62), (1 - x * .72, .3), (1 - x * .64, -.02)]), .55)
    for x in (1, -1): piece(c, (226, 48, 98), poly([(1, .42), (1 - x * .3, .3), (1 - x * .32, .6)]), .4); piece(c, (200, 34, 82), poly([(1 - x * .02, .5), (1 - x * .2, .92), (1 - x * .06, .9)]), .3)
    piece(c, (236, 60, 110), oval(1, .47, .075), .5); piece(c, (255, 92, 142), heart(.4, 1.3, .13), .5); paint(c, (255, 200, 216), oval(.355, 1.26, .025), 1)
def ivy_leg(c, f):
    h, w = c.shape[:2]; y, x = grid(h, w); m = y < .62 * S
    k = (x / S * 5) % 1; sk = col(44, 38, 58) * (.62 + .5 * k)[..., None]; tight = col(34, 28, 40) * (1 + .12 * np.sin(x / S * np.pi) - .06)[..., None]
    c[:] = np.where(m[..., None], sk, tight); paint(c, (226, 48, 98), rect(0, .52, 1, .555)); soft(c, rect(0, .62, 1, .68), .7, 8)
# the strongest fighter: red track jacket, taped hands
RED = (206, 32, 34)
def bram_torso(c, f):
    paint(c, (150, 16, 20), rect(0, 1.82, 2, 2))
    if f in ('left', 'right'): return
    paint(c, CREAM, poly([(0, .62), (1, .9), (2, .62), (2, .8), (1, 1.08), (0, .8)])); paint(c, (26, 24, 30), poly([(0, .86), (1, 1.14), (2, .86), (2, .92), (1, 1.2), (0, .92)]))
    if f == 'back': return
    open_neck(c, SKINS['bram'], .3)
    for x in (1, -1): piece(c, (150, 16, 20), poly([(1 - x * .34, -.02), (1 - x * .02, .34), (1 - x * .12, .5), (1 - x * .54, .1)]))
    soft(c, line([(1, .36), (1, 2)], .03), .7, 3); paint(c, (214, 214, 220), line([(1, .38), (1, 1.95)], .02)); piece(c, (230, 230, 234), rect(.97, .5, 1.03, .64))
def bram_arm(c, f): paint(c, CREAM, rect(.36, 0, .47, 1.3)); paint(c, CREAM, rect(.55, 0, .66, 1.3))
def tape(c, hand):
    paint(c, (236, 226, 204), rect(0, 1.24, 1, 2))
def bram_leg(c, f):
    if f in ('left', 'right'): paint(c, RED, rect(.4, 0, .62, 1.62))
# the examiner: brown three-piece suit, bow tie, pocket watch chain
def holt_torso(c, f):
    if f != 'front': return
    piece(c, CREAM, poly([(.6, -.02), (1.4, -.02), (1, .8)])); vest = poly([(.6, .1), (1, .82), (1.4, .1), (1.42, 2.02), (.58, 2.02)]); piece(c, (150, 104, 50), vest)
    paint(c, CREAM, poly([(.62, -.02), (1.38, -.02), (1, .74)])); soft(c, line([(1, .8), (1, 2)], .02), .6, 3)
    for y in (1.0, 1.3, 1.6): soft(c, oval(1.06, y, .045), .6, 3); paint(c, (240, 210, 140), oval(1.06, y, .036))
    for x in (1, -1): piece(c, (156, 28, 40), poly([(1, .2), (1 - x * .3, .06), (1 - x * .3, .36)]), .5); piece(c, (72, 52, 44), poly([(1 - x * .42, -.02), (1 - x * .3, 1.2), (1 - x * .5, 1.36), (1 - x * .8, .6), (1 - x * .66, .5), (1 - x * .78, .3)]), .55)
    piece(c, (180, 36, 50), oval(1, .21, .07)); paint(c, (244, 206, 96), line([(1.06, 1.3), (1.2, 1.46), (1.36, 1.3)], .025)); piece(c, CREAM, poly([(1.6, .84), (1.72, .7), (1.8, .82), (1.88, .74), (1.88, .92), (1.6, .92)]))
# the agents: black uniform and armoured vest, no insignia
def agent_torso(c, f):
    piece(c, (44, 48, 56), rect(.12 if f in ('front', 'back') else 0, .14, 1.88 if f in ('front', 'back') else 2, 1.62)); paint(c, (12, 12, 15), rect(0, 1.72, 2, 1.9))
    for x in (.38, 1.62): paint(c, (30, 33, 40), rect(x - .13, 0, x + .13, .5))
    if f == 'front':
        for x in (.36, .82, 1.28): piece(c, (54, 58, 68), rect(x, 1.04, x + .38, 1.5), .6); paint(c, (24, 26, 32), rect(x, 1.04, x + .38, 1.16))
        paint(c, (222, 44, 44), rect(1.22, .56, 1.62, .62)); piece(c, (150, 154, 164), rect(.88, 1.73, 1.12, 1.89))
def agent_arm(c, f): piece(c, (44, 48, 56), rect(.08, .84, .92, 1.16)); paint(c, (222, 44, 44), rect(0, .5, 1, .56))
def agent_leg(c, f):
    if f == 'front': piece(c, (44, 48, 56), rect(.14, .7, .86, 1.14))
# a student: teal sweater vest, rolled sleeves
def pia_torso(c, f, who='pia'):
    h, w = c.shape[:2]; y, x = grid(h, w); c *= (1 + .05 * np.sin(x / S * 2 * np.pi * 14))[..., None]; paint(c, GOLD, rect(0, 1.7, 2, 1.76)); paint(c, CREAM, rect(0, 1.78, 2, 1.81))
    if f != 'front': return
    piece(c, CREAM, poly([(.6, -.02), (1.4, -.02), (1, .7)])); open_neck(c, SKINS[who], .26)
    for q in (1, -1): paint(c, GOLD, line([(1 - q * .42, -.02), (1, .74)], .05)); piece(c, CREAM, poly([(1 - q * .32, -.02), (1 - q * .02, .3), (1 - q * .3, .46), (1 - q * .5, .06)]))
    crest(c, 1.55, .92)
def pia_leg(c, f, who='pia'):
    h, w = c.shape[:2]; y, x = grid(h, w); k = (x / S * 5) % 1; m = (y < .66 * S)[..., None]
    c[:] = np.where(m, col(*TEAL) * (.6 + .5 * k)[..., None], np.where((y < .95 * S)[..., None], col(*SKINS[who]), col(*CREAM) * (1 + .03 * np.sin(x / S * 2 * np.pi * 16))[..., None])); soft(c, rect(0, .66, 1, .72), .6, 8); paint(c, GOLD, rect(0, 1.02, 1, 1.07))

SKINS = dict(remy=(250, 208, 166), ivy=(252, 222, 196), bram=(138, 86, 54), holt=(232, 184, 144), pia=(212, 154, 106), agent=(22, 24, 29), dex=(244, 200, 158), finn=(112, 70, 46), mae=(250, 214, 184), lou=(190, 132, 90), vera=(238, 190, 150))
def vera_torso(c, f):
    if f != 'front': return
    piece(c, CREAM, poly([(.6, -.02), (1.4, -.02), (1, .86)])); open_neck(c, SKINS['vera'], .36)
    for q in (1, -1): piece(c, (40, 52, 96), poly([(1 - q * .42, -.02), (1, .9), (1 - q * .46, .8), (1 - q * .7, .3)]), .5)
    for y in (1.1, 1.4): soft(c, oval(1.05, y, .05), .6, 3); paint(c, (240, 210, 140), oval(1.05, y, .04))
shirt_arm = lambda c, f: c.__setitem__(slice(None), cloth(CREAM)(*c.shape[:2]))
def paint_hair(name, stops):
    """Broad painted clumps with one clean highlight band: no fine stripes."""
    H, W = 512, 512; y, x = grid(H, W); v = y / H
    t = .42 + T.noise(H, W, 190, 34) * .07 + T.noise(H, W, 150, 12) * .025 + .3 * np.exp(-((v - .34 + .03 * T.noise(H, W, 120, 40)) / .1) ** 2) - .24 * smooth(.72, 1, v) - .12 * smooth(.2, 0, v)
    save(name, ramp(t, stops)); normal(name, t * 2, .8)

T.folds = lambda c, amt=.1: c.__imul__((1 + .025 * np.clip(T.noise(c.shape[0], c.shape[1], 120, 40), -2, 2))[..., None])      # calmer than the sample's cloth

if __name__ == '__main__':
    jobs = [lambda: atlas('remy', cloth(TEAL), cloth((62, 66, 84)), (244, 244, 240), torso=remy_torso, cuff=gold_cuff, skin=SKINS['remy'], sole=(240, 178, 46), leg=lambda c, f: None),
            lambda: atlas('ivy', cloth(PLUM), cloth((40, 34, 52)), (112, 22, 48), torso=ivy_torso, skin=SKINS['ivy'], sole=(40, 20, 30), leg=ivy_leg, cuff=lambda c, hand: paint(c, (74, 24, 60), rect(0, hand - .16, 1, hand))),
            lambda: atlas('bram', cloth(RED), cloth((30, 28, 34)), (236, 236, 236), torso=bram_torso, arm=bram_arm, cuff=lambda c, hand: paint(c, (150, 16, 20), rect(0, hand - .1, 1, hand)), hand=1.4, skin=(232, 222, 200), leg=bram_leg, sole=RED),
            lambda: atlas('holt', cloth((92, 68, 56)), cloth((80, 58, 48)), (50, 28, 20), torso=holt_torso, cuff=lambda c, hand: paint(c, CREAM, rect(0, hand - .07, 1, hand)), skin=SKINS['holt'], sole=(26, 16, 12)),
            lambda: atlas('agent', cloth((28, 30, 36)), cloth((26, 28, 34)), (14, 14, 17), torso=agent_torso, arm=agent_arm, leg=agent_leg, skin=(18, 19, 23), sole=(34, 36, 42), shoe_y=1.4),
            lambda: atlas('pia', cloth(TEAL), cloth(TEAL), (120, 62, 36), torso=pia_torso, arm=lambda c, f: c.__setitem__(slice(None), cloth(CREAM)(*c.shape[:2])), hand=1.0, skin=SKINS['pia'], leg=pia_leg, sole=(60, 30, 20)),
            lambda: atlas('dex', cloth(TEAL), cloth((62, 66, 84)), (60, 60, 70), torso=lambda c, f: pia_torso(c, f, 'dex'), arm=shirt_arm, hand=1.0, skin=SKINS['dex'], leg=lambda c, f: None, sole=(230, 230, 230)),
            lambda: atlas('finn', cloth(TEAL), cloth((62, 66, 84)), (206, 60, 40), torso=lambda c, f: pia_torso(c, f, 'finn'), arm=shirt_arm, hand=1.58, skin=SKINS['finn'], leg=lambda c, f: None, sole=(240, 240, 240)),
            lambda: atlas('mae', cloth(TEAL), cloth(TEAL), (40, 40, 52), torso=lambda c, f: pia_torso(c, f, 'mae'), arm=shirt_arm, hand=1.58, skin=SKINS['mae'], leg=lambda c, f: pia_leg(c, f, 'mae'), sole=(20, 20, 26)),
            lambda: atlas('lou', cloth(TEAL), cloth(TEAL), (230, 230, 226), torso=lambda c, f: pia_torso(c, f, 'lou'), arm=shirt_arm, hand=1.0, skin=SKINS['lou'], leg=lambda c, f: pia_leg(c, f, 'lou'), sole=(240, 178, 46)),
            lambda: atlas('vera', cloth((48, 62, 112)), cloth((40, 50, 92)), (30, 28, 40), torso=vera_torso, skin=SKINS['vera'], sole=(16, 16, 20), leg=lambda c, f: None),
            lambda: paint_hair('hair_coal', [(0, (12, 10, 12)), (.35, (30, 26, 30)), (.65, (56, 50, 58)), (1, (120, 112, 128))]),
            lambda: paint_hair('hair_sand', [(0, (120, 74, 34)), (.35, (190, 132, 66)), (.65, (232, 184, 104)), (1, (255, 236, 176))]),
            lambda: paint_hair('hair_night', [(0, (10, 7, 20)), (.35, (30, 20, 48)), (.65, (62, 42, 98)), (1, (150, 112, 206))]),
            lambda: paint_hair('hair_pink', [(0, (150, 22, 80)), (.35, (232, 56, 128)), (.65, (255, 112, 170)), (1, (255, 206, 226))]),
            lambda: paint_hair('hair_grey', [(0, (92, 92, 100)), (.35, (142, 142, 150)), (.65, (188, 188, 194)), (1, (240, 240, 244))]),
            lambda: paint_hair('hair_cocoa', [(0, (40, 18, 18)), (.35, (84, 40, 34)), (.65, (130, 66, 50)), (1, (206, 132, 100))])]
    pids = []
    for i in range(3):
        if os.fork() == 0:
            for j, f in enumerate(jobs):
                if j % 3 == i: T.rng = np.random.default_rng(300 + j); f()
            os._exit(0)
    sys.exit(any([os.wait()[1] for _ in range(3)]))
