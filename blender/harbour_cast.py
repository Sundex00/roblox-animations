"""The cast of the harbour town. Imported by build_harbour.py."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parts import *
SK = dict(theo='ce966c', pip='d69e74', mara='d29a70', noor='f8d6bc', amos='ecc4a8', hal='e2a682', bree='8c5c40', dov='f4ccac')
TAU = 2 * math.pi
def person(name, x): return character(name, (x, 0, 0), 0, skin=SK[name.lower()], neck=(.5, .22, .44, .3))
def ring(name, m, c, r, a, parent, axis='y', n=28, sy=1):
    o = lathe(name, m, c, [(r + a * math.cos(k * math.pi / 4), sy * a * math.sin(k * math.pi / 4)) for k in range(9)], n, parent)
    if axis == 'z': o.rotation_euler.x = math.pi / 2
    if axis == 'x': o.rotation_euler.y = math.pi / 2
    return o
def rod(name, m, a, b, r, parent, n=10):
    A, B = P(*a), P(*b); o = lathe(name, m, (0, 0, 0), [(0, 0), (r, 0), (r, (B - A).length), (0, (B - A).length)], n, parent); o.location = A; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference((B - A).normalized()); return o
def sphere_ears(name, h, skin): [ball(f'{name}_Ear{s}', mat('Skin_' + skin), (s * .62, .58, 0), .11, h, (.5, 1, .8), 2) for s in (1, -1)]
STRIPE = ('d9a441', 'b8452f')

# Theo, the narrator: thick russet hair swept up and back from the brow
h = person('Theo', 0); m = hairmat('hair_russet', .6); hair_cap('Theo_Cap', m, h, lambda th: 1.04 - .5 * step(.85, 1.1, ang(th)) - .24 * step(1.7, 2.5, ang(th)), e=.09, grooves=0, depth=0)
for i, (a, x, up) in enumerate([(-.95, -.5, .1), (-.5, -.28, .2), (0, 0, .28), (.5, .3, .22), (.95, .52, .1)]): lock(f'Theo_F{i}', m, h, [H(a, .6, 1.02), H(a * .9, .82, 1.34 + up * .6), (x * .95 + .08, 1.5 + up, .22), (x * 1.1 + .2, 1.42 + up, -.28)], .27, .17, (.7, 1, .08), 10)
for i, (x, z) in enumerate([(-.42, -.1), (.02, -.2), (.44, -.12), (-.2, -.45), (.26, -.48)]): lock(f'Theo_T{i}', m, h, [(x, 1.3, z + .2), (x * 1.2, 1.5, z - .05), (x * 1.45 + .06, 1.36, z - .42), (x * 1.6 + .12, 1.16, z - .6)], .28, .16, (.7, 1, .08), 9)
for s in (1, -1): [lock(f'Theo_S{s}{i}', m, h, [H(s * th, .62, 1.12), H(s * th, .78, .9), H(s * (th + .1), .76, y), H(s * (th + .24), .84, y - .1)], .2, .11, (.85, 1, .06), 9) for i, (th, y) in enumerate([(1.3, .62), (1.75, .42), (2.25, .32)])]
for i in range(4): th = math.pi + (i - 1.5) * .46; lock(f'Theo_B{i}', m, h, [H(th, .6, 1.2), H(th, .8, .8), H(th, .76, .36), H(th, .84, .16)], .25, .12, (.8, 1, .08), 9)
lathe('Theo_Roll', flat('RustKnit', 'ba5230', .95), (0, 1.98, 0), [(.5, -.06), (.62, 0), (.64, .1), (.58, .18), (.5, .16)], 32, bpy.data.objects['Theo_Torso'])
# Pip, the little brother: soft round hair with one stubborn tuft, and a scarf far too long for him
h = person('Pip', 5); m = hairmat('hair_russet'); hair_cap('Pip_Cap', m, h, lambda th: .92 - .42 * step(.75, 1.05, ang(th)) - .14 * step(1.8, 2.6, ang(th)), e=.12, grooves=0, depth=0)
for i in range(11): th = -2.9 + i * 5.8 / 10; lock(f'Pip_L{i}', m, h, [(.08 * math.sin(th), 1.35, -.1 + .08 * math.cos(th)), H(th, .5, 1.37 + .03 * (i % 2)), H(th + .12, .76, 1.14), H(th + .2, .79, .8 if abs(th) < 1 else .5)], .24, .1, (.35, 1, .1), 10)
for i, (x, dx, dz, u) in enumerate([(-.1, -.34, -.12, .1), (.1, .3, -.28, .2), (0, .05, -.45, .14)]): lock(f'Pip_T{i}', m, h, [(x, 1.28, .2), (x + dx * .3, 1.42 + u * .7, .06), (x + dx, 1.4 + u, dz), (x + dx * 1.5, 1.24 + u, dz * 1.5 - .1)], .2, .12, (.7, 1, .05), 9)
t = bpy.data.objects['Pip_Torso']; A, B = [flat('Knit' + c, c, .95) for c in STRIPE]
for k, (y, r) in enumerate([(1.8, .78), (1.96, .74), (2.08, .68)]): ring(f'Pip_Wrap{k}', (A, B)[k % 2], (0, y, 0), r, .16, t, sy=.7)
e = empty('Pip_Tail', P(.34, 1.74, .64), t)
for i in range(4): box(f'Pip_TailB{i}', (A, B)[i % 2], (0, -.16 - .34 * i, .02 * i), (.5, .35, .16), .06, 2, e, rot=(3, 0, 0))
for i in range(5): box('Pip_Fr', B, (-.2 + .1 * i, -1.5, .07), (.06, .24, .08), .02, 2, e)
# Mara, mum: plum headscarf, one thick plait over her shoulder
h = person('Mara', 10); m = hairmat('hair_umber'); K = flat('ScarfPlum', 'c2506e', .9); hair_cap('Mara_Cap', m, h, lambda th: 1.0 - .46 * step(.6, 1.15, ang(th)) - .2 * step(1.7, 2.5, ang(th)), e=.08, grooves=7, depth=.02)
for s in (1, -1): [lock(f'Mara_F{s}{i}', m, h, [(0, 1.3, .24 - .1 * i), H(s * a * .55, .62, 1.3), H(s * a, .75, 1.1), H(s * (a + .4), .75, y)], w, .11, (.5, 1, .3), 10) for i, (a, y, w) in enumerate([(.3, 1.0, .2), (.75, .78, .22), (1.15, .5, .2)])]
lathe('Mara_Kerchief', K, (0, 0, -.06), [(.72, .98), (.775, 1.0), (.76, 1.14), (.7, 1.28), (.5, 1.42), (.2, 1.48), (0, 1.49)], 40, h); [lock(f'Mara_Knot{s}', K, h, [(0, 1.0, -.72), (s * .2, 1.06, -.9), (s * .4, .9, -.98), (s * .5, .66, -.94)], .16, .07, (.4, 1, .5), 8) for s in (1, -1)]
for i, (x, y, z) in enumerate([(.5, .3, -.45), (.66, .16, -.2), (.74, .18, .12), (.72, .1, .44), (.68, -.12, .66), (.64, -.36, .7), (.61, -.6, .7), (.58, -.83, .69)]): ball(f'Mara_Plait{i}', m, (x, y, z), .2 - .008 * i, h, (1, .85, .9), 2)
ball('Mara_Tie', K, (.57, -1.0, .69), .11, h, sub=2); sphere_ears('Mara', h, SK['mara'])
# Noor, the best friend: blunt black bob, mustard beret
h = person('Noor', 15); m = flat('NoorHair', '1d1a26', .42); hair_cap('Noor_Cap', m, h, lambda th: .9 - .78 * step(.8, .95, ang(th)), e=.12, grooves=12, depth=.018); Y = flat('Mustard', 'd99a2b', .95)
bt = empty('Noor_Beret', P(.1, 1.06, -.1), h, 0); bt.rotation_euler.y = math.radians(12); bt.rotation_euler.x = math.radians(6)
lathe('Noor_B', Y, (0, 0, 0), [(.74, -.02), (.8, .02), (.98, .18), (.96, .34), (.7, .46), (.3, .5), (0, .5)], 40, bt); ball('Noor_BS', Y, (0, .54, 0), .07, bt, sub=2)
# Amos, keeper of the clock: bald crown, a beard down to his belt, heavy brows, small round glasses
h = person('Amos', 20); m = hairmat('hair_flax', .8)
for s in (1, -1):
    for i in range(6): th = s * (1.35 + i * .33); lock(f'Amos_S{s}{i}', m, h, [H(th, .6, .96), H(th, .76, .74), H(th, .84, .3), H(th + s * .1, 1.0, -.02 + .05 * (i % 2))], .22, .15, (.8, 1, .1), 9)
    lock(f'Amos_Brow{s}', m, h, [H(s * .1, .66, .86), H(s * .34, .72, .94), H(s * .58, .7, .9), H(s * .84, .78, .74)], .1, .1, (.9, 1, .05), 8); lock(f'Amos_Tache{s}', m, h, [H(0, .66, .46), H(s * .24, .76, .45), H(s * .5, .78, .3), H(s * .74, .86, .1)], .12, .12, (.9, 1, .05), 9)
    ring(f'Amos_Lens{s}', BRASS(), (s * .21, .67, .625), .15, .02, h, 'z'); rod(f'Amos_Arm{s}', BRASS(), (s * .35, .69, .58), (s * .63, .69, .05), .016, h, 6)
rod('Amos_Br', BRASS(), (-.06, .71, .655), (.06, .71, .655), .016, h, 6)
for j, (y0, n, L, r) in enumerate([(.34, 7, .62, .62), (.24, 6, 1.1, .68), (.14, 5, 1.6, .74), (.1, 3, 1.95, .78)]):
    for i in range(n): a = (i - (n - 1) / 2) / max(1, (n - 1) / 2) * (1.05 - .2 * j); k = math.cos(a); lock(f'Amos_Beard{j}{i}', m, h, [H(a, .58, y0), H(a, r + .06, y0 - L * .3 * k), (r * math.sin(a) * .72, y0 - L * .7 * k, .66 + .04 * j), (r * math.sin(a) * .38, y0 - L * k, .62 + .05 * j)], .2, .13, (.8, 1, .08), 10)
sphere_ears('Amos', h, SK['amos'])
# Hal, the fisherman: navy beanie, ginger whiskers. Bree, the florist: cloud of curls with a flower. Dov, the baker: white cap, moustache
h = person('Hal', 25); m = flat('HalHair', 'a8501f', .95); W = flat('NavyKnit', '28395c', .95); lathe('Hal_Hat', W, (0, 0, 0), [(.68, .88), (.75, .9), (.76, 1.1), (.7, 1.13), (.68, 1.3), (.46, 1.46), (0, 1.52)], 40, h)
for s in (1, -1): [ball(f'Hal_W{s}{i}', m, H(s * (1.5 - i * .24), .64, .62 - .1 * i), .17, h, (.9, 1, .9), 2) for i in range(5)]; lock(f'Hal_Brow{s}', m, h, [H(s * .14, .64, .84), H(s * .36, .67, .88), H(s * .58, .65, .8)], .07, .07, (.9, 1, .4), 6); lock(f'Hal_T{s}', m, h, [H(0, .64, .46), H(s * .3, .72, .46), H(s * .62, .72, .3)], .12, .12, (.9, 1, .1), 8)
q = random.Random(4); h = person('Bree', 30); m = flat('BreeHair', '2b1a17', .9); hair_cap('Bree_Cap', m, h, lambda th: .98 - .7 * step(.85, 1.05, ang(th)), e=.1, grooves=0, depth=0)
for j, (r, y, n, z, a, b) in enumerate([(.0, 1.5, 1, .38, 0, 1), (.42, 1.42, 7, .33, 0, TAU), (.74, 1.16, 9, .31, -.2, TAU - .2), (.86, .8, 8, .32, 1.15, TAU - 1.15), (.84, .42, 8, .31, 1.2, TAU - 1.2), (.74, .1, 6, .27, 1.5, TAU - 1.5)]): [ball(f'Bree_K{j}{i}', m, H(a + (b - a) * (i + .5) / n, r, y + q.uniform(-.04, .04)), z * q.uniform(.92, 1.08), h, sub=2) for i in range(n)]
for i in range(6): ball('Bree_Petal', flat('PetalRed', 'e0503f', .7), (.62 + .14 * math.cos(i * TAU / 6), 1.02 + .14 * math.sin(i * TAU / 6), .62), .1, h, (1, 1, .5), 2)
ball('Bree_Bud', flat('PetalGold', 'ffd060', .7), (.62, 1.02, .68), .08, h, sub=2)
h = person('Dov', 35); m = flat('DovHair', 'c9c4c0', .9); hair_cap('Dov_Cap', m, h, lambda th: .94 - .4 * step(.9, 1.1, ang(th)) - .12 * step(1.7, 2.4, ang(th)), e=.05, grooves=0, depth=0); lathe('Dov_Hat', flat('BakerWhite', 'f6f0e4', .9), (0, 0, -.02), [(.68, .94), (.72, .96), (.73, 1.16), (.86, 1.26), (.9, 1.42), (.7, 1.54), (0, 1.58)], 40, h)
for s in (1, -1): lock(f'Dov_T{s}', m, h, [H(0, .64, .47), H(s * .28, .74, .48), H(s * .6, .76, .4), H(s * .8, .84, .56)], .12, .12, (.9, 1, .05), 9); lock(f'Dov_Br{s}', m, h, [H(s * .14, .64, .88), H(s * .36, .67, .93), H(s * .58, .65, .86)], .06, .06, (.9, 1, .4), 6)
sphere_ears('Dov', h, SK['dov'])
