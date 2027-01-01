"""Paints the cast, papers and signs of the town that children run. Run: npm run kidtown:textures"""
import os, sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
import textures as T
from textures import *
import cast_textures as C, school_textures as SC
from cast_textures import cloth, poly, rect, oval, line, soft, piece, paint_hair, heart
from town_textures import star, siding, shingles, F
SKIN = dict(robin=(250, 212, 178), walter=(240, 196, 160), dot=(150, 98, 68), juno=(226, 170, 124), milo=(246, 208, 164), bea=(252, 218, 190), ned=(244, 190, 160), fay=(250, 210, 180), sly=(232, 184, 146), kit=(204, 146, 104), lola=(134, 86, 60))
WHITE, CREAM, GOLD, INK = (250, 250, 250), (250, 242, 224), (246, 196, 62), (40, 40, 56)
def neck(c, who, d=.4): C.open_neck(c, SKIN[who], d)
def buttons(c, x, ys, color, r=.045):
    for y in ys: soft(c, oval(x, y + .01, r + .01), .5, 3); paint(c, color, oval(x, y, r))
def side(f): return f in ('left', 'right')

# Robin, the narrator: striped tee under violet dungarees with a patch pocket
YEL = (122, 88, 214)
def stripes(c, a, b, n=7):
    h, w = c.shape[:2]; y, x = grid(h, w); k = smooth(-.12, .12, np.sin(y / S * np.pi * n)); c[:] = mix(cloth(a)(h, w), cloth(b)(h, w), k)
def robin_torso(c, f):
    stripes(c, WHITE, (255, 196, 60))
    if f == 'front': neck(c, 'robin', .2); piece(c, YEL, rect(.38, .62, 1.62, 2.02)); piece(c, (104, 72, 190), rect(.68, .84, 1.32, 1.34), .45); paint(c, (176, 150, 244), line([(.7, .94), (1.3, .94)], .025)); piece(c, (238, 84, 92), heart(1, 1.14, .12), .4)
    if f == 'back': piece(c, YEL, rect(.38, .9, 1.62, 2.02))
    if side(f): piece(c, YEL, rect(0, 1.25, 1, 2.02))
    else:
        for x in (.5, 1.5): piece(c, YEL, rect(x - .11, -.02, x + .11, .95), .45)
        if f == 'front': buttons(c, .5, [.74], (238, 84, 92), .07); buttons(c, 1.5, [.74], (238, 84, 92), .07)
def robin_arm(c, f): stripes(c, WHITE, (255, 196, 60))
def robin_leg(c, f): soft(c, rect(0, 1.3, 1, 1.34), .4, 5); paint(c, (160, 130, 236), rect(0, 1.34, 1, 1.62))
# Walter, the dad: rumpled blue shirt, loosened coral tie, one tail untucked
def walter_torso(c, f):
    if f == 'back': soft(c, line([(1, .1), (1, 2)], .02), .4, 3)
    if f != 'back': paint(c, (92, 60, 40), rect(0, 1.84, 2, 2)) if side(f) else piece(c, (92, 60, 40), rect(0, 1.84, 1.2, 2), .2)
    if f != 'front': return
    neck(c, 'walter', .46); soft(c, line([(1, .4), (1, 2)], .016), .4, 3)
    for q in (1, -1): piece(c, (172, 208, 240), poly([(1 - q * .34, -.02), (1 - q * .02, .46), (1 - q * .26, .56), (1 - q * .52, .1)]), .5)
    piece(c, (240, 96, 78), poly([(.94, .6), (1.1, .56), (1.16, .74), (.98, .78)])); piece(c, (240, 96, 78), poly([(1.0, .76), (1.15, .74), (1.32, 1.4), (1.16, 1.58), (.98, 1.46)]))
    for y in (.92, 1.12, 1.32): paint(c, (255, 214, 120), line([(1.0, y + .08), (1.25, y - .04)], .05))
    piece(c, (160, 198, 234), rect(1.4, .78, 1.8, 1.18), .4); paint(c, INK, line([(1.52, .68), (1.52, .96)], .035)); paint(c, (226, 64, 60), line([(1.62, .7), (1.62, .96)], .035))
# Dot, the officer: bright police blue, big gold badge, belt with pouches
BLUE = (38, 92, 206)
def dot_torso(c, f):
    piece(c, (26, 28, 44), rect(0, 1.5, 2, 1.74), .6)
    if side(f): piece(c, (46, 48, 68), rect(.25, 1.44, .75, 1.86), .5); return
    if f == 'back': return
    piece(c, GOLD, rect(.84, 1.46, 1.16, 1.78)); paint(c, (26, 28, 44), rect(.92, 1.54, 1.08, 1.7)); soft(c, line([(1, .4), (1, 1.5)], .02), .5, 3); buttons(c, 1, [.72, 1.0, 1.28], GOLD, .05)
    piece(c, (206, 226, 255), poly([(.66, -.02), (1.34, -.02), (1, .5)])); piece(c, (22, 30, 60), poly([(.91, .1), (1.09, .1), (1.08, .56), (1, .66), (.92, .56)]))
    for q in (1, -1): piece(c, (58, 116, 232), poly([(1 - q * .34, -.02), (1, .46), (1 - q * .12, .62), (1 - q * .56, .36), (1 - q * .62, .06)]), .5)
    piece(c, GOLD, star(1.58, .84, .27), .6); paint(c, (255, 232, 150), oval(1.58, .84, .09)); piece(c, (58, 116, 232), rect(.22, .72, .66, 1.1), .45); paint(c, (206, 226, 255), rect(.22, .72, .66, .8))
def dot_arm(c, f): piece(c, GOLD, star(.5, .5, .2), .4) if side(f) else None; paint(c, GOLD, line([(0, 1.28), (1, 1.28)], .05))
def dot_leg(c, f): paint(c, GOLD, rect(.44, 0, .56, 1.5)) if side(f) else None
# Juno, the judge: black robe with a red sash line, big white lace collar
def juno_torso(c, f):
    for x in ((.3, .62, 1.38, 1.7) if not side(f) else (.3, .7)): soft(c, line([(x, .5), (x, 2)], .05), .5, 9); paint(c, (70, 64, 92), line([(x + .07, .5), (x + .07, 2)], .02), 4, .6)
    if f == 'front':
        for q in (1, -1): piece(c, (196, 38, 56), poly([(1 - q * .5, -.02), (1 - q * .3, -.02), (1 - q * .22, 2.02), (1 - q * .44, 2.02)]), .5)
        for i, (w, y) in enumerate([(.44, 1.0), (.36, .74), (.28, .48)]): piece(c, WHITE, poly([(1 - w * .7, y - .46), (1 + w * .7, y - .46), (1 + w, y), (1 + w * .5, y - .07), (1, y + .03), (1 - w * .5, y - .07), (1 - w, y)]), .5)
    elif f == 'back': piece(c, WHITE, rect(.5, -.02, 1.5, .18), .5)
def juno_leg(c, f): soft(c, line([(.5, 0), (.5, 1.4)], .05), .4, 9); paint(c, (196, 38, 56), rect(0, 1.3, 1, 1.38))
# Milo, the bank manager: tiny emerald suit, waistcoat, red bow tie
def milo_torso(c, f):
    if f != 'front': return
    piece(c, WHITE, poly([(.5, -.02), (1.5, -.02), (1.16, 1.0), (.84, 1.0)])); piece(c, (246, 196, 62), poly([(.66, .44), (1, .86), (1.34, .44), (1.3, 1.6), (1, 1.8), (.7, 1.6)]), .5); buttons(c, 1, [1.02, 1.24, 1.46], INK, .04)
    for q in (1, -1): piece(c, (30, 142, 102), poly([(1 - q * .42, -.02), (1 - q * .2, .98), (1 - q * .5, .78), (1 - q * .42, .6), (1 - q * .7, .46)]), .55); piece(c, (28, 128, 92), poly([(1 - q * .22, .96), (1 - q * .44, 2.02), (1 - q * 1.02, 2.02), (1 - q * 1.02, .9)]), .3)
    for q in (1, -1): piece(c, (232, 46, 58), poly([(1, .2), (1 - q * .34, .04), (1 - q * .34, .42)]), .45)
    piece(c, (200, 30, 44), oval(1, .22, .08), .5); piece(c, (255, 250, 240), rect(1.52, .72, 1.8, .84), .4)
# Bea, the chief of police: pink moon-and-cloud pyjamas with a gold chain of office
def bea_all(c, seed):
    q = np.random.default_rng(seed); h, w = c.shape[:2]; done = []
    for _ in range(300):
        x, y = q.uniform(.12, w / S - .12), q.uniform(.1, h / S - .1)
        if all((x - a) ** 2 + (y - b) ** 2 > .11 for a, b in done):
            done.append((x, y)); k = len(done) % 3
            if k == 0: paint(c, GOLD, star(x, y, .1, .2))
            elif k == 1: [paint(c, WHITE, oval(x + d, y + e, r)) for d, e, r in ((-.07, 0, .05), (0, -.03, .07), (.07, 0, .05))]
            else: paint(c, (214, 84, 150), oval(x, y, .035))
def bea_torso(c, f):
    bea_all(c, 3 + len(f))
    if f != 'front': return
    neck(c, 'bea', .32); soft(c, line([(1, .32), (1, 2)], .02), .45, 3); buttons(c, 1, [.6, .96, 1.32, 1.68], WHITE, .05)
    for q in (1, -1): piece(c, (255, 176, 206), poly([(1 - q * .32, -.02), (1 - q * .02, .34), (1 - q * .2, .54), (1 - q * .56, .12)]), .5)
    a = np.linspace(0, np.pi, 15); [piece(c, GOLD, oval(1 - .62 * np.cos(t), .1 + .84 * np.sin(t), .07), .4) for t in a]; piece(c, GOLD, star(1, 1.06, .24), .6); paint(c, BLUE, oval(1, 1.06, .09))
# the grown-ups of the old council
def ned_torso(c, f):
    if f != 'front': return
    piece(c, WHITE, poly([(.54, -.02), (1.46, -.02), (1, 1.1)])); piece(c, (236, 160, 40), poly([(.9, .06), (1.1, .06), (1.16, 1.0), (1, 1.16), (.84, 1.0)]))
    for q in (1, -1): piece(c, (126, 92, 62), poly([(1 - q * .44, -.02), (1, 1.16), (1 - q * .1, 1.26), (1 - q * .58, .74), (1 - q * .5, .6), (1 - q * .74, .46)]), .6)
    buttons(c, 1.0, [1.42, 1.7], (70, 46, 30), .055)
def plaid_suit(h, w): y, x = grid(h, w); a = .5 + .5 * np.sin(x / S * 2 * np.pi * 3); b = .5 + .5 * np.sin(y / S * 2 * np.pi * 3); return col(160, 118, 78) * (.9 + .09 * smooth(.6, .9, a) + .09 * smooth(.6, .9, b))[..., None]
def fay_torso(c, f):
    if f != 'front': return
    neck(c, 'fay', .5); soft(c, line([(1, .5), (1, 2)], .025), .5, 4)
    for q in (1, -1): piece(c, (176, 74, 196), poly([(1 - q * .34, -.02), (1, .62), (1 - q * .14, .84), (1 - q * .66, .5), (1 - q * .62, .06)]), .55)
    buttons(c, 1, [1.0, 1.34, 1.68], GOLD, .065)
    for t in np.linspace(.15, np.pi - .15, 11): piece(c, WHITE, oval(1 - .34 * np.cos(t), .02 + .4 * np.sin(t), .05), .4)
def sly_torso(c, f): stripes(c, (34, 34, 44), WHITE, 6); neck(c, 'sly', .16) if f == 'front' else None
# Kit, who fixes the road; Lola, who stops the traffic
def kit_torso(c, f):
    for x in ((.5, 1.5) if not side(f) else ()): piece(c, (232, 236, 240), rect(x - .12, -.02, x + .12, 2.02), .4)
    piece(c, (232, 236, 240), rect(0, 1.2, 2, 1.44), .4)
    if f == 'front': piece(c, WHITE, poly([(.72, -.02), (1.28, -.02), (1.06, 2.02), (.94, 2.02)]), .5); neck(c, 'kit', .2)
def lola_torso(c, f):
    piece(c, (255, 232, 60), poly([(0, .1), (.36, -.02), (2, 1.5), (2, 1.86)] if f == 'front' else [(0, 1.5), (0, 1.86), (2, .3), (2, -.02), (1.7, -.02)]), .45) if not side(f) else None
    piece(c, (255, 232, 60), rect(0, 1.62, 2, 1.86), .45); neck(c, 'lola', .22) if f == 'front' else None

# ---------- papers and signs ----------
def page(W, H, bg=(255, 250, 236)): im = Image.new('RGB', (W, H), bg); return im, ImageDraw.Draw(im)
def txt(d, x, y, s, z, c=INK, a='mm', **k): d.text((x, y), s, font=F(z), fill=c, anchor=a, **k)
def wax(d, pts, c, w=14):
    """A crayon line: a few wobbly passes."""
    q = np.random.default_rng(4)
    for _ in range(3): d.line([(x + q.normal(0, 2.4), y + q.normal(0, 2.4)) for x, y in pts], fill=c, width=w - 4, joint='curve')
def sun_doodle(d, x, y, r, c=(250, 176, 30)):
    d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    for i in range(10): a = i * np.pi / 5; wax(d, [(x + r * 1.25 * np.cos(a), y + r * 1.25 * np.sin(a)), (x + r * 1.7 * np.cos(a), y + r * 1.7 * np.sin(a))], c)
def slip(name, what, stamp=True):
    im, d = page(900, 1100); d.rectangle((0, 0, 900, 190), fill=(64, 132, 232)); txt(d, 450, 62, 'PERMISSION', 92, WHITE); txt(d, 450, 144, 'SLIP', 74, (255, 226, 100))
    txt(d, 70, 290, 'NAME:', 58, a='lm'); txt(d, 290, 290, 'DAD', 100, (232, 62, 62), 'lm'); txt(d, 70, 430, 'MAY:', 58, a='lm')
    txt(d, 450, 570, what, 118 if len(what) < 8 else 96, (40, 150, 90)); d.line((70, 660, 830, 660), fill=(190, 190, 200), width=6); sun_doodle(d, 720, 320, 52); txt(d, 70, 740, 'SIGNED:', 50, a='lm'); wax(d, [(330, 770), (380, 700), (420, 770), (470, 710), (500, 770), (560, 700), (600, 760), (700, 720)], (150, 70, 210))
    if stamp: q = Image.new('RGBA', (900, 300), (0, 0, 0, 0)); e = ImageDraw.Draw(q); e.rounded_rectangle((140, 50, 760, 250), 30, outline=(222, 40, 50, 255), width=20); e.text((450, 150), 'ALLOWED', font=F(98), fill=(222, 40, 50, 255), anchor='mm'); q = q.rotate(7, resample=Image.BICUBIC); im.paste(q, (0, 800), q)
    im.save(f'{OUT}/{name}.jpg', quality=93)
def law():
    im, d = page(1000, 1400, (252, 238, 202)); d.rectangle((34, 34, 966, 1366), outline=(178, 128, 56), width=14); d.rectangle((58, 58, 942, 1342), outline=(178, 128, 56), width=5)
    txt(d, 500, 200, 'TOWN LAW', 130); txt(d, 500, 340, 'No. 1', 100, (196, 52, 52)); d.line((200, 430, 800, 430), fill=(178, 128, 56), width=8)
    for i, s in enumerate(('FROM TODAY,', 'CHILDREN', 'ARE IN', 'CHARGE.')): txt(d, 500, 540 + i * 140 - (20 if i == 0 else 0), s, 70 if i == 0 else 128, INK if i == 0 else (38, 92, 206))
    txt(d, 110, 1130, 'SIGNED, THE MAYOR:', 44, a='lm'); d.line((110, 1290, 700, 1290), fill=INK, width=5)
    wax(d, [(130, 1190), (160, 1280), (195, 1215), (230, 1280), (262, 1185), (280, 1262), (310, 1232), (330, 1270), (352, 1190), (360, 1270), (390, 1268), (400, 1200), (420, 1268), (455, 1240), (480, 1270), (520, 1236), (560, 1262), (680, 1210)], (26, 44, 130), 13)
    d.ellipse((740, 1120, 920, 1300), fill=(200, 40, 44)); d.polygon([(x * 1, y * 1) for x, y in [(830 + (62 if i % 2 == 0 else 28) * np.sin(i * np.pi / 5), 1210 - (62 if i % 2 == 0 else 28) * np.cos(i * np.pi / 5)) for i in range(10)]], fill=(240, 120, 110)); im.save(f'{OUT}/law.jpg', quality=93)
def sign(name, lines, bg, fg=WHITE, W=1024, H=384, z=150, edge=GOLD):
    im, d = page(W, H, bg); d.rounded_rectangle((16, 16, W - 16, H - 16), 30, outline=edge, width=14)
    for i, s in enumerate(lines): txt(d, W / 2, H / 2 + (i - (len(lines) - 1) / 2) * z * 1.08, s, z, fg)
    im.save(f'{OUT}/{name}.jpg', quality=93)
def stop():
    im, d = page(600, 600, (226, 40, 44)); a = [(300 + 262 * np.cos(np.pi / 8 + i * np.pi / 4), 300 + 262 * np.sin(np.pi / 8 + i * np.pi / 4)) for i in range(8)]; d.line(a + a[:2], fill=WHITE, width=22); txt(d, 300, 300, 'STOP', 136, WHITE); im.save(f'{OUT}/stop.jpg', quality=93)
def plan():
    im, d = page(1200, 800, WHITE); txt(d, 600, 80, 'POTHOLE PLAN 217', 84, (196, 52, 52)); d.line((130, 180, 130, 680, 1100, 680), fill=INK, width=10); d.line([(140, 660), (320, 560), (480, 600), (680, 380), (840, 430), (1070, 210)], fill=(226, 60, 60), width=18, joint='curve'); txt(d, 620, 740, 'MEETINGS', 56); txt(d, 1000, 560, '?', 200, (38, 92, 206)); im.save(f'{OUT}/plan.jpg', quality=93)
def drawing():
    im, d = page(900, 700, WHITE); d.rectangle((0, 560, 900, 700), fill=(140, 208, 110)); sun_doodle(d, 770, 120, 58)
    for x, s, c in ((300, 1.3, (70, 130, 220)), (540, .8, (255, 196, 42))): wax(d, [(x, 560 - 200 * s), (x, 560 - 80 * s), (x - 40 * s, 560)], c, 24); wax(d, [(x, 560 - 80 * s), (x + 40 * s, 560)], c, 24); wax(d, [(x - 70 * s, 560 - 130 * s), (x, 560 - 170 * s), (x + 70 * s, 560 - 140 * s)], c, 22); d.ellipse((x - 46 * s, 560 - 290 * s, x + 46 * s, 560 - 198 * s), fill=(250, 206, 170), outline=INK, width=6); d.arc((x - 22 * s, 560 - 262 * s, x + 22 * s, 560 - 218 * s), 10, 170, fill=INK, width=7)
    txt(d, 420, 90, 'ME + DAD', 92, (226, 60, 90)); im.save(f'{OUT}/drawing.jpg', quality=93)

def oak():
    """The shared wood grain in a light honey colour."""
    a = np.asarray(Image.open(f'{OUT}/wood.jpg').convert('L'), np.float32) / 255; a = np.clip((a - a.min()) / (a.max() - a.min()), 0, 1); save('oak', ramp(a, [(0, (150, 92, 48)), (.4, (206, 142, 84)), (1, (246, 196, 132))])); Image.open(f'{OUT}/wood_n.jpg').save(f'{OUT}/oak_n.jpg', quality=92)

if __name__ == '__main__':
    T.TTF = SC.T.TTF = subprocess.run(['fc-match', '-f', '%{file}', 'DejaVu Sans:bold'], capture_output=True, text=True).stdout; none = lambda c, f: None; K = SKIN
    band = lambda col, a=.16: lambda c, h: paint(c, col, rect(0, h - a, 1, h))
    PJ = (255, 150, 190)
    jobs = [oak, lambda: atlas('robin', cloth(WHITE), cloth(YEL), (255, 138, 60), torso=robin_torso, arm=robin_arm, hand=.9, skin=K['robin'], sole=WHITE, leg=robin_leg),
            lambda: atlas('walter', cloth((184, 216, 244)), cloth((150, 110, 78)), (92, 58, 36), torso=walter_torso, cuff=band((160, 198, 234), .2), hand=1.2, skin=K['walter'], sole=(50, 32, 22), leg=none),
            lambda: atlas('dot', cloth(BLUE), cloth((30, 58, 138)), (24, 24, 32), torso=dot_torso, arm=dot_arm, cuff=band((30, 58, 138), .2), skin=K['dot'], sole=(14, 14, 18), leg=dot_leg, shoe_y=1.5),
            lambda: atlas('juno', cloth((46, 40, 62)), cloth((46, 40, 62)), (240, 90, 140), torso=juno_torso, cuff=lambda c, h: (paint(c, WHITE, rect(0, h - .2, 1, h)), soft(c, line([(0, h - .2), (1, h - .2)], .03), .5, 5)), skin=K['juno'], sole=WHITE, leg=juno_leg),
            lambda: atlas('milo', cloth((34, 158, 112)), cloth((28, 122, 88)), (30, 28, 34), torso=milo_torso, cuff=band(WHITE, .1), skin=K['milo'], sole=(16, 16, 18), leg=none),
            lambda: atlas('bea', cloth(PJ), cloth(PJ), (255, 250, 250), torso=bea_torso, arm=lambda c, f: bea_all(c, 21 + len(f)), leg=lambda c, f: bea_all(c, 31 + len(f)), cuff=band((255, 176, 206)), skin=K['bea'], sole=(240, 170, 196)),
            lambda: atlas('ned', plaid_suit, plaid_suit, (70, 42, 28), torso=ned_torso, cuff=band(WHITE, .1), skin=K['ned'], sole=(36, 22, 16), leg=none),
            lambda: atlas('fay', cloth((200, 98, 216)), cloth((170, 74, 188)), (250, 210, 70), torso=fay_torso, cuff=band(GOLD, .07), skin=K['fay'], sole=(190, 150, 40), leg=none),
            lambda: atlas('sly', cloth(WHITE), cloth((56, 60, 78)), (40, 40, 48), torso=sly_torso, arm=lambda c, f: stripes(c, (34, 34, 44), WHITE, 6), skin=K['sly'], sole=(20, 20, 24), leg=none),
            lambda: atlas('kit', cloth((255, 122, 30)), cloth((66, 108, 168)), (196, 130, 60), torso=kit_torso, arm=lambda c, f: piece(c, (232, 236, 240), rect(0, .5, 1, .7), .4), skin=K['kit'], sole=(90, 56, 26), leg=none, shoe_y=1.4),
            lambda: atlas('lola', cloth((38, 190, 182)), cloth((232, 74, 150)), WHITE, torso=lola_torso, hand=.8, skin=K['lola'], sole=(232, 74, 150), leg=lambda c, f: paint(c, WHITE, rect(.44, 0, .56, 1.6)) if side(f) else None),
            lambda: paint_hair('hair_chestnut', [(0, (70, 32, 20)), (.35, (122, 62, 38)), (.65, (158, 86, 54)), (1, (222, 160, 118))]), lambda: paint_hair('hair_hazel', [(0, (70, 46, 32)), (.35, (120, 84, 60)), (.65, (156, 116, 86)), (1, (214, 180, 148))]),
            lambda: paint_hair('hair_wig', [(0, (196, 196, 210)), (.35, (232, 232, 240)), (.65, (248, 248, 252)), (1, (255, 255, 255))]), lambda: paint_hair('hair_lemon', [(0, (200, 140, 40)), (.35, (246, 196, 84)), (.65, (255, 222, 124)), (1, (255, 246, 200))]),
            lambda: siding('siding_mint', (150, 224, 196)), lambda: siding('siding_pink', (255, 176, 190)), lambda: siding('siding_sun', (255, 220, 120)), lambda: siding('siding_sky', (140, 204, 246)), lambda: shingles('shingles_red', (214, 92, 78)),
            lambda: SC.ground('plaster_sun', (255, 224, 150), .012, 5), lambda: SC.ground('plaster_sky', (168, 216, 240), .012, 5), lambda: SC.ground('plaster_peach', (255, 200, 170), .012, 5), lambda: SC.ground('plaster_beige', (206, 186, 156), .014, 5), lambda: SC.tiles('tile_kitchen', (255, 250, 240), (116, 198, 196), 4), lambda: SC.tiles('tile_bank', (250, 240, 214), (64, 158, 124), 4),
            lambda: slip('slip_drive', 'DRIVE'), lambda: slip('slip_coffee', 'COFFEE'), lambda: slip('slip_blank', 'DRIVE', False), law, stop, plan, drawing,
            lambda: sign('sign_bank', ['BANK'], (24, 122, 88), z=230), lambda: sign('sign_hall', ['TOWN HALL'], (38, 92, 206), z=150), lambda: sign('sign_bed', ['BEDTIME 7:30', 'NO EXCEPTIONS'], (88, 70, 160), z=104), lambda: sign('sign_sorry', ['SORRY', 'PARK'], (232, 90, 60), z=140), lambda: sign('sign_mayor', ['MAYOR'], (120, 72, 40), (255, 224, 140), z=210), lambda: sign('sign_secret', ['DO NOT SAY', 'HIS NAME'], (255, 250, 236), (222, 40, 50), z=130, edge=(222, 40, 50)), lambda: sign('sign_money', ['TOWN MONEY'], (24, 122, 88), z=130), lambda: sign('sign_order', ['ORDER!', '(AND SNACKS)'], (196, 38, 56), z=112)]
    for i in range(4):
        if os.fork() == 0:
            for j, f in enumerate(jobs):
                if j % 4 == i: T.rng = np.random.default_rng(700 + j); f()
            os._exit(0)
    sys.exit(any([os.wait()[1] for _ in range(4)]))
