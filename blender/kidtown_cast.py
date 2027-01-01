"""The cast of the town that children run. Imported by build_kidtown.py."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parts import *
SK = dict(robin='fad4b2', walter='f0c4a0', dot='966244', juno='e2aa7c', milo='f6d0a4', bea='fcdabe', ned='f4bea0', fay='fad2b4', sly='e8b892', kit='cc9268', lola='86563c')
def person(name, x): return character(name, (x, 0, 0), 0, skin=SK[name.lower()], neck=(.5, .22, .44, .3))
def ring(name, m, c, r, a, parent, axis='y', n=28):
    """A tube bent into a ring around the given axis."""
    o = lathe(name, m, c, [(r + a * math.cos(k * math.pi / 4), a * math.sin(k * math.pi / 4)) for k in range(9)], n, parent)
    if axis == 'z': o.rotation_euler.x = math.pi / 2
    if axis == 'x': o.rotation_euler.y = math.pi / 2
    return o
def rod(name, m, a, b, r, parent, n=10):
    """A straight round bar from a to b."""
    A, B = P(*a), P(*b); o = lathe(name, m, (0, 0, 0), [(0, 0), (r, 0), (r, (B - A).length), (0, (B - A).length)], n, parent); o.location = A; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference((B - A).normalized()); return o
def curls(name, m, h, rows, seed=1):
    """A mop of round curls: rows of (radius, height, count, size, first angle, last angle)."""
    q = random.Random(seed)
    for j, (r, y, n, s, a, b) in enumerate(rows):
        for i in range(n): th = a + (b - a) * (i + .5) / n; ball(f'{name}_K{j}{i}', m, H(th, r + q.uniform(-.03, .03), y + q.uniform(-.04, .04)), s * q.uniform(.9, 1.1), h, sub=2)
TAU = 2 * math.pi

# Robin, the narrator: a big mop of chestnut curls
h = person('Robin', 0); m = hairmat('hair_chestnut', .7); hair_cap('Robin_Cap', m, h, lambda th: 1.0 - .5 * step(.9, 1.15, ang(th)) - .2 * step(1.7, 2.4, ang(th)), e=.08, grooves=0, depth=0)
curls('Robin', m, h, [(.0, 1.44, 1, .34, 0, 1), (.36, 1.38, 6, .31, 0, TAU), (.62, 1.16, 9, .29, -1.5, TAU - 1.5), (.56, 1.06, 5, .24, -.95, .95), (.74, .82, 7, .28, 1.3, TAU - 1.3), (.7, .5, 6, .25, 1.65, TAU - 1.65)], 3)
# Walter, the dad: receding hazel hair, round glasses, soft stubble line
h = person('Walter', 5); m = hairmat('hair_hazel'); hair_cap('Walter_Cap', m, h, lambda th: 1.08 - .5 * step(.9, 1.1, ang(th)) - .18 * step(1.7, 2.4, ang(th)), e=.05, grooves=8, depth=.02)
for i, (a, y1, w) in enumerate([(-.75, 1.02, .2), (-.35, 1.06, .22), (.1, 1.1, .22), (.5, 1.04, .2)]): lock(f'Walter_F{i}', m, h, [(.25, 1.3, -.2), H(a * .6 + .2, .5, 1.42), H(a, .74, 1.26), H(a - .12, .72, y1)], w, .11, (.6, 1, .25), 9)
for s in (1, -1): ring(f'Walter_Lens{s}', flat('Frames', '2a2430', .4), (s * .215, .685, .61), .165, .022, h, 'z'); rod(f'Walter_Temple{s}', flat('Frames'  , '2a2430', .4), (s * .37, .7, .56), (s * .63, .7, .05), .02, h, 6); ball(f'Walter_Ear{s}', mat('Skin_f0c4a0'), (s * .62, .58, 0), .11, h, (.5, 1, .8), 2)
rod('Walter_Bridge', flat('Frames', '2a2430', .4), (-.06, .72, .64), (.06, .72, .64), .02, h, 6)
# Dot, the officer: two round bunches; her cap is a prop because it keeps slipping
h = person('Dot', 10); m = flat('DotHair', '1e1719', .95); hair_cap('Dot_Cap', m, h, lambda th: .98 - .36 * step(.85, 1.0, ang(th)) - .3 * step(1.6, 2.4, ang(th)), e=.05, grooves=0, depth=0)
for s in (1, -1): ball(f'Dot_Puff{s}', m, (s * .88, .56, -.12), .33, h); ring(f'Dot_Tie{s}', flat('TieYellow', 'ffd23c', .6), (s * .7, .66, -.1), .13, .06, h, 'x', 14)
# Juno, the judge: a cloud of a white wig with side rolls
h = person('Juno', 15); m = hairmat('hair_wig', .8); hair_cap('Juno_Cap', m, h, lambda th: 1.0 - .8 * step(.8, 1.05, ang(th)), e=.1, grooves=0, depth=0)
curls('Juno', m, h, [(.0, 1.5, 1, .36, 0, 1), (.36, 1.42, 6, .3, 0, TAU), (.62, 1.2, 10, .25, 0, TAU), (.78, .9, 9, .2, 1.1, TAU - 1.1), (.8, .6, 9, .2, 1.1, TAU - 1.1), (.78, .3, 9, .2, 1.1, TAU - 1.1), (.76, .04, 5, .18, 1.5, TAU - 1.5)], 5)
# Milo, the bank manager: slick side parting
h = person('Milo', 20); m = flat('MiloHair', '1b1a22', .35); hair_cap('Milo_Cap', m, h, lambda th: 1.0 - .4 * step(.85, 1.05, ang(th)) - .28 * step(1.6, 2.4, ang(th)), e=.06, grooves=14, depth=.018)
for i in range(4): lock(f'Milo_F{i}', m, h, [(.34, 1.3, -.3 + .16 * i), (.0, 1.4, -.16 + .17 * i), (-.42, 1.28, -.05 + .17 * i), (-.66, 1.02 - .02 * i, .02 + .14 * i)], .2, .09, (.8, 1, .3), 9)
# Bea, the chief of police: lemon bed-hair, a grown-up's cap with gold braid
h = person('Bea', 25); m = hairmat('hair_lemon', .6); hair_cap('Bea_Cap', m, h, lambda th: .96 - .72 * step(.85, 1.1, ang(th)), e=.1, grooves=0, depth=0)
for i in range(13): th = 1.0 + i * (TAU - 2) / 12; lock(f'Bea_B{i}', m, h, [H(th, .62, 1.1), H(th, .78, .7), H(th, .84, .3), H(th + .1 * (-1) ** i, .98, .02 + .08 * (i % 3))], .22, .12, (.85, 1, .1), 8)
def cap(e, c, band, peak, r=1, badge='ffd24a'):
    lathe('CpB', flat('CpBand' + band, band, .6), (0, 0, 0), [(.7 * r, 0), (.73 * r, .02), (.74 * r, .24), (.7 * r, .26)], 44, e); lathe('CpT', flat('CpTop' + c, c, .75), (0, 0, -.03), [(.7 * r, .22), (.94 * r, .42), (1.08 * r, .56), (1.06 * r, .66), (.66 * r, .76), (0, .78)], 44, e)
    brim('CpP', flat('Patent' + peak, peak, .2), e, .7 * r, 1.08 * r, 1.15, .07, -.08); st = star3(e, (0, .34, .9 * r), .2, flat('CpGold', badge, .3, .5), 8)
def star3(parent, c, r, m, tilt=0, th=.07, name='StarB'):
    """A raised five-point star facing the camera."""
    p = [((r if i % 2 == 0 else r * .46) * math.sin(i * math.pi / 5), (r if i % 2 == 0 else r * .46) * math.cos(i * math.pi / 5)) for i in range(10)]
    me = bpy.data.meshes.new(name); me.from_pydata([P(a, b, 0) for a, b in p] + [P(0, 0, th), P(0, 0, -th * .3)], [], [((i + 1) % 10, i, 10) for i in range(10)] + [(i, (i + 1) % 10, 11) for i in range(10)]); o = link(name, me, m, parent, P(*c), 0); o.rotation_euler.x = math.radians(-tilt); return o
e = empty('Bea_Hat', P(0, .94, 0), h); cap(e, '2a3f8f', 'ffd24a', '16161e', 1.12)
# the old council: Ned (bald, big moustache) and Fay (tower of lemon hair, earrings); Sly the thief (beanie)
h = person('Ned', 30); m = flat('NedHair', '8c8a92', .9)
for s in (1, -1):
    for i in range(5): ball(f'Ned_S{s}{i}', m, H(s * (1.45 + i * .36), .64, .6 + .05 * (i % 2)), .2, h, (.8, 1.1, .8), 2)
    lock(f'Ned_Tache{s}', m, h, [H(0, .66, .56), H(s * .24, .72, .6), H(s * .5, .72, .52), H(s * .72, .74, .68)], .11, .1, (.85, 1, .05), 9); lock(f'Ned_Brow{s}', m, h, [H(s * .14, .64, .9), H(s * .36, .67, .95), H(s * .58, .65, .87)], .07, .06, (.9, 1, .4), 6)
h = person('Fay', 35); m = hairmat('hair_lemon', .5); hair_cap('Fay_Cap', m, h, lambda th: 1.0 - .55 * step(.8, 1.1, ang(th)) - .2 * step(1.7, 2.5, ang(th)), e=.1, grooves=0, depth=0)
lathe('Fay_Tower', m, (0, 1.0, -.1), [(.6, -.1), (.76, .1), (.74, .3), (.62, .42), (.66, .55), (.6, .74), (.46, .84), (.48, .95), (.38, 1.12), (.16, 1.22), (0, 1.24)], 30, h, (4, 1)); ring('Fay_Band', flat('BandPurple', 'b04ac4', .5), (0, 1.38, -.1), .66, .05, h)
for s in (1, -1): ball(f'Fay_Ear{s}', flat('CpGold', 'ffd24a', .3, .5), H(s * 1.5, .68, .32), .11, h, sub=2)
h = person('Sly', 40); m = flat('Beanie', '23232e', .95); lathe('Sly_Beanie', m, (0, 0, 0), [(.68, .9), (.74, .92), (.74, 1.1), (.69, 1.12), (.66, 1.3), (.44, 1.46), (0, 1.52)], 40, h); ball('Sly_Pom', flat('PomRed', 'e2423c', .95), (0, 1.62, 0), .17, h, sub=2); hair_cap('Sly_Hair', flat('SlyHair', '4a3426', .9), h, lambda th: .98 - .4 * step(.9, 1.1, ang(th)), e=.03, grooves=0, depth=0)
for s in (1, -1): lock(f'Sly_Brow{s}', flat('SlyHair'), h, [H(s * .14, .64, .84), H(s * .36, .67, .88), H(s * .56, .65, .8)], .05, .05, (.9, 1, .4), 6)
# Kit, road works: hard hat; Lola, crossing patrol: pink bunches on top and a cap
h = person('Kit', 45); m = hairmat('hair_umber', .7); hair_cap('Kit_Hair', m, h, lambda th: .96 - .5 * step(.9, 1.1, ang(th)) - .2 * step(1.8, 2.5, ang(th)), e=.05, grooves=9, depth=.02); y = flat('HardHat', 'ffcf1e', .35)
lathe('Kit_Hat', y, (0, 0, 0), [(.98, .96), (1.0, .99), (.96, 1.02), (.78, 1.04), (.76, 1.2), (.62, 1.4), (.34, 1.52), (0, 1.55)], 44, h); lathe('Kit_HatIn', y, (0, 0, 0), [(.6, 1.0), (.98, .965)], 44, h); box('Kit_Ridge', y, (0, 1.42, 0), (.2, .24, 1.3), .09, 1, h, seg=4)
h = person('Lola', 50); m = flat('LolaHair', '2b1a1c', .95); hair_cap('Lola_Hair', m, h, lambda th: 1.0 - .4 * step(.85, 1.0, ang(th)) - .3 * step(1.6, 2.4, ang(th)), e=.05, grooves=0, depth=0)
for s in (1, -1):
    ball(f'Lola_Puff{s}', m, (s * .48, 1.44, -.1), .36, h); ring(f'Lola_Tie{s}', flat('TiePink', 'ff5aa8', .6), (s * .4, 1.24, -.08), .2, .07, h)
