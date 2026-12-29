"""Builds everything the short needs: cast, extras, six locations and props. Run: npm run school:model
Each location is an empty called Set_<name> at the origin; the film shows one at a time."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cast
from cast import *

# ---------- extras ----------
def mop(n, h, m, ends=((-.98, .66), (-.6, .8), (-.2, .86), (.22, .9), (.6, .8), (.98, .64)), up=.0):
    hair_cap(n + '_Cap', m, h, lambda th: 1.0 - .42 * step(.8, 1.1, ang(th)) - .28 * step(1.7, 2.6, ang(th)), e=.1, grooves=9, depth=.03)
    for i, (a, y1) in enumerate(ends): lock(f'{n}_F{i}', m, h, [(a * .25 - .1, 1.33, -.15), H(a * .75 - .1, .56, 1.34 + up), H(a * .95, .76 + up, 1.08 + up), H(a + .06, .73 + up, y1 + 2 * up)], .21, .13, (.6, 1, .1), 9)
    for i in range(10): th = i * .628; lock(f'{n}_T{i}', m, h, [(0, 1.38, -.06), (.3 * math.sin(th), 1.44 + up, .3 * math.cos(th) - .06), (.62 * math.sin(th), 1.3 + up * 2, .62 * math.cos(th) - .04), (.8 * math.sin(th + .1), 1.05 + up * 3, .8 * math.cos(th + .1))], .24, .12, (.7, 1, .1), 8)
    for i in range(7): th = math.pi + (i - 3) * .5; lock(f'{n}_B{i}', m, h, [H(th, .6, 1.15), H(th, .76, .8), H(th, .76, .3)], .22, .1, (.8, 1, .1), 7)
def longhair(n, h, m, length, tie=False):
    hair_cap(n + '_Cap', m, h, lambda th: .98 - .6 * step(.9, 1.15, ang(th)) - .25 * step(1.7, 2.4, ang(th)), e=.11, grooves=8, depth=.03)
    for i, (a, y1) in enumerate([(-1.05, .5), (-.75, .74), (-.35, .9), (.1, .95), (.5, .84), (.9, .55)]): lock(f'{n}_F{i}', m, h, [(.2, 1.35, 0), H(a * .6 + .2, .6, 1.33), H(a, .77, 1.1), H(a - .04, .73, y1)], .2, .11, (.6, 1, .15), 9)
    if tie: 
        for i in range(5): lock(f'{n}_P{i}', m, h, [(0, 1.2, -.6), ((i - 2) * .12, 1.3, -.95), ((i - 2) * .16, .8, -1.15), ((i - 2) * .1, .1 - .06 * (i % 2), -.95)], .17, .12, (.5, 1, .1), 10)
    else:
        for i in range(9): th = math.pi + (i - 4) * .4; lock(f'{n}_L{i}', m, h, [H(th, .6, 1.24), H(th, .8, .8), H(th, .82, .3), H(th, .84, length - .05 * (i % 2))], .22, .11, (.8, 1, .4), 10)
h = person('Dex', 20, (244, 200, 158)); mop('Dex', h, hairmat('hair_cocoa'), up=.05)
h = person('Finn', 24, (112, 70, 46)); m = mat('CurlsDark', '241a1c', rough=.9); hair_cap('Finn_Cap', m, h, lambda th: 1.0 - .4 * step(.85, 1.0, ang(th)) - .25 * step(1.6, 2.4, ang(th)), e=.05, grooves=0, depth=0)
k = 0
for j, (y, r, q) in enumerate(((1.0, .62, 11), (1.2, .6, 11), (1.36, .4, 8), (1.42, .12, 3))):
    for i in range(q):
        th = (i + .5 * (j % 2)) * 2 * math.pi / q
        if y < 1.1 and ang(th) < .75: continue
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=rnd.uniform(.17, .23), location=P(*H(th, r, y + rnd.uniform(-.03, .03)))); o = bpy.context.object; o.name = f'Finn_C{k}'; k += 1; o.parent = h; o.data.materials.append(m); o.data.shade_smooth()
h = person('Mae', 28, (250, 214, 184)); longhair('Mae', h, hairmat('hair_sand'), 0, True)
h = person('Lou', 32, (190, 132, 90)); longhair('Lou', h, hairmat('hair_coal'), .1)
h = person('Vera', 36, (238, 190, 150)); longhair('Vera', h, hairmat('hair_grey', .6), .55); 
lathe('Vera_Bun', hairmat('hair_grey', .6), (0, 1.5, -.25), [(0, -.3), (.24, -.22), (.34, 0), (.22, .22), (0, .28)], 20, h, (3, 1))
people = [o for o in scene.objects]

# ---------- materials ----------
IVORY = lambda: mat('Ivory', 'f4f0e6', rough=.5); BLACK = lambda: mat('Black', '141418', rough=.5); METAL = lambda: mat('Steel', 'aab0ba', rough=.35, metal=.6)
def flat(n, c, r=.85): return mat(n, c, rough=r)
SETS = {}
def begin(): global mark; mark = set(scene.objects)
def finish(name):
    e = empty('Set_' + name, (0, 0, 0)); SETS[name] = [o for o in scene.objects if o not in mark and o is not e]
    for o in SETS[name]:
        if not o.parent: o.parent = e
def room(name, x, z0, z1, y, wall, floor, ft=6, base='f4f0e6'):
    w = mat('Wall_' + wall, tex=wall, rough=.95, bump=.2); plane('Floor', mat('Floor_' + floor, tex=floor, rough=.45, bump=.35), (0, 0, (z0 + z1) / 2), 2 * x, z1 - z0, 'y', ft)
    plane('WallL', w, (-x, y / 2, (z0 + z1) / 2), z1 - z0, y, 'x', 6); plane('WallR', w, (x, y / 2, (z0 + z1) / 2), z1 - z0, y, '-x', 6); plane('WallB', w, (0, y / 2, z0), 2 * x, y, 'z', 6)
    plane('WallC', mat('Wall_Ceil', 'ece4d6', rough=.95), (0, y, (z0 + z1) / 2), 2 * x, z1 - z0, 'y')
    for a, s in (((0, .25, z0 + .06), (2 * x, .5, .12)), ((-x + .06, .25, (z0 + z1) / 2), (.12, .5, z1 - z0)), ((x - .06, .25, (z0 + z1) / 2), (.12, .5, z1 - z0))): box('Skirt', IVORY(), a, s, .03)
GLOWW = lambda: mat('View_Glow', 'fff4d8', rough=1, glow=1.0)
def glowfix():
    m = MATS.get('View_Glow')
    if m: b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Emission Color'].default_value = (1, .92, .74, 1); b.inputs['Emission Strength'].default_value = 1.3
def window(x, y, z, w, h, facing='z'):
    """A daylight window: glowing pane, frame and sill."""
    plane('Pane', mat('View_Day', tex='sky_day', rough=1, glow=1.0), (x, y, z), w, h, facing); d = .12
    f = lambda dx, dy, sx, sy: box('WinFrame', IVORY(), (x + dx, y + dy, z) if facing == 'z' else (x, y + dy, z + dx), (sx, sy, .22) if facing == 'z' else (.22, sy, sx), .03)
    for s in (1, -1): f(s * w / 2, 0, .24, h + .24); f(0, s * h / 2, w + .24, .24)
    f(0, 0, d, h); f(0, h * .12, w, d)
def desk(x, z, ry=0, w=2.5):
    e = empty('Desk', P(x, 0, z), None, ry); box('DTop', WOOD(), (0, 2.76, 0), (w, .16, 1.5), .04, 3, e)
    for a in (1, -1):
        for b in (.6, -.6): box('DLeg', METAL(), (a * (w / 2 - .15), 1.35, b), (.12, 2.7, .12), .03, 3, e)
    return e
def chair(x, z, ry=0):
    e = empty('Chair_', P(x, 0, z), None, ry); m = flat('ChairBlue', '3c6fae', .6); box('CSeat', m, (0, 1.5, 0), (1.7, .16, 1.5), .06, 3, e); box('CBack', m, (0, 2.7, -.75), (1.7, 1.1, .14), .06, 3, e)
    for a in (.72, -.72): box('CLeg', METAL(), (a, .72, .6), (.1, 1.45, .1), .03, 3, e); box('CLeg', METAL(), (a, 1.3, -.72), (.1, 2.6, .1), .03, 3, e)

# ---------- yard: school front, path, road ----------
begin()
plane('Grass', mat('Floor_grass', tex='grass', rough=1, bump=.4), (0, 0, 0), 90, 80, 'y', 9); plane('Path', mat('Floor_concrete', tex='concrete', rough=.95, bump=.3), (0, .02, -5.5), 7, 17, 'y', 6)
plane('Road', mat('Floor_asphalt', tex='asphalt', rough=.95, bump=.4), (0, .03, 9), 90, 12, 'y', 7)
for i in range(-7, 8): box('Dash', flat('RoadLine', 'f0dc9a'), (i * 5, .05, 9), (2.4, .02, .22), 0)
box('Kerb', mat('ConcreteB', tex='concrete', rough=.9), (0, .14, 2.8), (90, .28, .4), .05, 5)
B = mat('Brick', tex='brick', rough=.95, bump=.6); box('Front', B, (0, 7, -17), (40, 14, 6), .02, 6); box('Porch', IVORY(), (0, 6.35, -13), (9, .6, 3), .08); box('Roofline', IVORY(), (0, 14.2, -17), (41, .8, 6.8), .1)
for s in (1, -1): lathe('Column', IVORY(), (s * 3.7, 0, -12), [(.5, 0), (.5, .3), (.36, .4), (.34, 5.7), (.5, 5.9), (.5, 6.1)], 20); box('Door', flat('DoorTeal', '186870', .5), (s * 1.25, 2.4, -13.9), (2.4, 4.8, .25), .04); box('DGlass', mat('View_Glow', 'fff4d8', rough=1, glow=1), (s * 1.25, 3.2, -13.76), (1.4, 1.9, .06), .02); box('Handle', METAL(), (s * .28, 2.2, -13.7), (.1, .9, .12), .03)
for i in range(3): box('Step', mat('ConcreteB'), (0, .14 + i * .0, -11.4 - i * .7), (8 - i, .28 + i * .22, .8), .03, 5)
plane('Sign', mat('Sign', tex='sign', rough=.7), (0, 7.6, -13.9), 9, 1.8, 'z'); box('SignB', IVORY(), (0, 7.6, -14), (9.4, 2.2, .16), .04)
for x in (-16, -12, -8, 8, 12, 16):
    for y in (3.2, 9.6):
        box('YWin', mat('View_Glow'), (x, y, -13.95), (2.2, 3, .1), .02)
        for dx, sx, sy in ((-1.15, .2, 3.4), (1.15, .2, 3.4), (0, .12, 3)): box('YFr', IVORY(), (x + dx, y, -13.88), (sx, sy, .22), .03)
        for dy in (1.6, -1.6, .2): box('YFr', IVORY(), (x, y + dy, -13.88), (2.6, .2 if dy != .2 else .12, .26), .03)
LEAF = mat('Leaf', tex='leaf', rough=.9)
for x, z, s in ((-9, -7, 1), (9.5, -6, 1.15), (-15, -3, 1.2), (16, -4, 1), (-11.5, 0, .8), (24, -8, 1.3), (-24, -8, 1.3)):
    lathe('Trunk', WOOD(), (x, 0, z), [(.5 * s, 0), (.34 * s, .8), (.3 * s, 4 * s)], 12)
    for a, b, c, r in ((0, 5.4, 0, 2), (1.2, 4.7, .5, 1.4), (-1.2, 4.8, -.3, 1.5), (.3, 6.8, 0, 1.4)):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=r * s, location=P(x + a * s, b * s, z + c * s)); o = bpy.context.object; o.name = 'Crown'; o.data.materials.append(LEAF); o.data.shade_smooth()
box('BenchSeat', WOOD(), (-4.9, 1.45, -3), (3.6, .2, 1.3), .05); box('BenchBack', WOOD(), (-4.9, 2.5, -3.6), (3.6, 1, .18), .05)
for x in (-6.2, -3.6): box('BenchLeg', BLACK(), (x, .7, -3), (.2, 1.4, 1.1), .03)
plane('SkyDay', mat('View_SkyDay', tex='sky_day', rough=1, glow=1), (0, 20, -46), 130, 70, 'z')
finish('Yard')

# ---------- exam room ----------
begin()
room('Exam', 6.5, -6, 9, 9.5, 'plaster_plum', 'floor', 9)
for x in range(-6, 7, 2): box('Panel', WOOD(), (x, 1.7, -5.9), (1.84, 3.0, .14), .05)
box('Rail', WOOD(), (0, 3.35, -5.86), (13, .22, .26), .04)
for s in (1, -1):
    for i in range(7): box('Drape', flat('DrapeRed', '8c1c2c', .95), (s * (2.6 + i * .28), 6.2, -5.7 + .1 * (i % 2)), (.34, 5.6, .3), .12)
box('Crest', flat('CrestGold', 'e8b440', .5), (0, 6.4, -5.8), (2.2, 2.4, .16), .3); box('CrestIn', flat('CrestTeal', '186870', .6), (0, 6.4, -5.7), (1.7, 1.9, .16), .25)
box('ExDesk', WOOD(), (0, 2.45, 0), (5.2, .24, 2.2), .06); box('ExFront', WOOD(), (0, 1.25, .75), (4.8, 2.3, .2), .04)
for s in (1, -1): box('ExSide', WOOD(), (s * 2.3, 1.25, 0), (.2, 2.3, 1.8), .04)
box('ExChair', flat('ChairRed', '7a1a26', .8), (0, 3.2, -2.75), (2.5, 4.4, .4), .18)
for i, c in enumerate(('c8a060', 'e0c080', 'b88848')): box('Folders', flat('Fold' + c, c), (1.9, 2.63 + i * .11, -.3), (1.1, .1, 1.4), .02, rot=(0, i * 7 - 5, 0))
plane('WallF', mat('Wall_plaster_plum'), (0, 4.75, 10.5), 13, 9.5, 'z', 6).scale = (-1, 1, 1)
finish('Exam')

# ---------- hallway ----------
begin()
room('Hall', 4.6, -20, 12, 9.5, 'plaster', 'tile_hall', 8)
LK = [flat('LockTeal', '2c8088', .6), flat('LockGold', 'e6a83a', .6)]; V = flat('Vent', '17484e', .8)
for s in (1, -1):
    for i in range(17):
        z = -18.6 + i * 1.72
        box('Locker', LK[i % 5 == 3], (s * 4.2, 3.05, z), (.75, 5.7, 1.64), .05)
        for k in range(3): box('VentB', V, (s * 3.81, 4.9 + k * .22, z), (.04, .08, .8), 0)
        box('LHandle', METAL(), (s * 3.79, 3.1, z + .5), (.08, .5, .12), .02)
for z in (-15, -8, -1, 6): box('HLight', mat('View_Glow'), (0, 9.42, z), (3, .12, 1.4), .03)
for s in (1, -1): box('HDoor', flat('DoorTeal', '186870', .5), (s * 1.15, 2.6, -19.9), (2.2, 5.2, .2), .04); box('HGlass', mat('View_Glow'), (s * 1.15, 3.6, -19.78), (1.3, 1.9, .06), .02)
for i, (z, c) in enumerate(((-12, 'd8443c'), (-3, 'e8b440'), (5, '3c6fae'))):
    for s in (1, -1): box('Poster', flat('Post' + c, c), (s * 4.55, 7.4, z + s), (.06, 1.7, 1.4), .01)
finish('Hall')

# ---------- classroom ----------
begin()
room('Class', 7.5, -7, 26, 9.5, 'plaster', 'floor', 9)
plane('Board', mat('Board_', tex='board', rough=.9), (0, 5.6, -6.88), 8, 3.7, 'z')
for a, b, c, d in ((0, 1.95, 8.4, .24), (0, -1.95, 8.4, .24), (4.1, 0, .24, 4.1), (-4.1, 0, .24, 4.1)): box('BFrame', WOOD(), (a, 5.6 + b, -6.85), (c, d, .22), .04)
for z in (-3.5, 1.5, 6.5): window(-7.4, 5.4, z, 3.4, 4.2, 'x')
for z in range(3):
    for x in (-1, 0, 1): desk(x * 4.2, z * 3.8 - 3.6, w=2.6); chair(x * 4.2, z * 3.8 - 5.1)
box('Shelf', WOOD(), (6.8, 2.2, -8.5), (1.3, 4.4, 4), .05)
for i in range(12): box('Bk', flat('Bk' + 'abcd'[i % 4], ('b8362f', 'e0a838', '2f6db3', '4c9c68')[i % 4]), (6.1, 3.0, -10.2 + i * .3), (.5, 1.1 + .1 * (i % 3), .24), .02)
finish('Class')

# ---------- cafeteria ----------
begin()
room('Cafe', 9, -8, 10, 9.5, 'tile_wall', 'tile_cafe', 8)
box('Stripe', flat('StripeTeal', '2c8088'), (0, 4.2, -7.94), (18, .5, .08), 0); box('Counter', METAL(), (0, 1.5, -6.6), (9, 3, 1.6), .06); box('Hatch', mat('View_Glow'), (0, 5.9, -7.9), (7, 2.6, .1), .02); box('Hood', METAL(), (0, 7.6, -7.2), (8, .8, 1.6), .06)
for s in (1, -1): window(s * 7, 6.2, -7.9, 2.6, 3, 'z')
for x, z in ((0, 0), (-6.2, -3), (6.2, -3)):
    box('TTop', IVORY(), (x, 2.75, z), (5.4, .2, 2), .06)
    for a in (1, -1): box('TLeg', METAL(), (x + a * 2.2, 1.35, z), (.24, 2.65, 1.4), .04)
    for a in (1.75, -1.75): box('Bench', flat('BenchRed', 'cc4436', .6), (x, 1.4, z + a), (5.2, .2, .95), .06); box('BLeg', METAL(), (x, .7, z + a), (4, 1.3, .2), .04)
finish('Cafe')

# ---------- rooftop ----------
begin()
C = mat('Floor_concrete'); plane('RFloor', C, (0, 0, 1), 26, 20, 'y', 6)
box('Parapet', mat('ConcreteB'), (0, .5, -8.6), (26, 1.0, .7), .06, 5)
for i in range(27): box('Bar', METAL(), (-13 + i, 3.0, -8.6), (.09, 4.2, .09), .02, seg=1)
for y in (1.4, 3.2, 5.05): box('RailB', METAL(), (0, y, -8.6), (26, .14, .14), .03)
D0, D1, DH = -4.95, -.05, 6.1            # doorway: from z, to z, height
for z0, z1, y0, y1 in ((-7, D0, 0, 8), (D1, 2, 0, 8), (D0, D1, DH, 8)): box('Hut', B, (-5.8, (y0 + y1) / 2, (z0 + z1) / 2), (.4, y1 - y0, z1 - z0), .02, 6)
for z in (-6.8, 1.8): box('Hut', B, (-8.8, 4, z), (5.6, 8, .4), .02, 6)
box('Hut', B, (-11.6, 4, -2.5), (.4, 8, 9), .02, 6); box('HutTop', IVORY(), (-8.7, 8.2, -2.5), (6.8, .5, 9.6), .08); IN = flat('HutIn', 'c89858', .9)
box('HutIn', IN, (-8.7, 3.05, D0 - .1), (5.5, 6.1, .1), 0); box('HutIn', IN, (-8.7, 3.05, D1 + .1), (5.5, 6.1, .1), 0); box('HutIn', IN, (-8.7, DH + .1, -2.5), (5.5, .1, 5), 0); box('HutBack', mat('View_Glow'), (-11.3, 3.05, -2.5), (.1, 6.1, 5), 0)
box('DFrameT', IVORY(), (-5.6, DH + .1, -2.5), (.4, .25, 5.3), .03)
for z in (D0, D1): box('DFrame', IVORY(), (-5.6, DH / 2, z + (.1 if z == D1 else -.1)), (.4, DH, .22), .03)
box('WallLamp', mat('View_Glow'), (-5.4, 7.0, -2.5), (.4, .4, .9), .1)
box('Unit', mat('ConcreteB'), (7.5, 1.3, -5.5), (3.2, 2.6, 2.6), .08, 5); lathe('Fan', BLACK(), (7.5, 2.6, -5.5), [(1, 0), (1, .2), (0, .2)], 24)
lathe('Tank', WOOD(), (10, 2.4, -1), [(1.7, 0), (1.7, 3.6), (0, 4.8)], 20)
for a in (1, -1): box('TankLeg', METAL(), (10 + a, 1.2, -1), (.2, 2.4, .2), .02)
plane('SkyNight', mat('View_SkyNight', tex='skyline', rough=1, glow=1), (0, 12, -44), 100, 50, 'z')
finish('Roof')

# ---------- props (each an empty the film places or puts in a hand) ----------
def prop(n): return empty('Prop_' + n, P(0, -50, 0))
e = prop('Backpack'); R = flat('PackRed', 'd8483c', .8); box('PkB', R, (0, .75, 0), (1.35, 1.6, .7), .22, 3, e, seg=5); box('PkP', flat('PackDark', '9c2c28', .8), (0, .48, .4), (1.0, .8, .3), .12, 3, e); box('PkT', BLACK(), (0, 1.62, 0), (.4, .18, .1), .04, 1, e)
for s in (1, -1): box('PkS', BLACK(), (s * .4, .8, -.42), (.18, 1.3, .08), .03, 1, e)
e = prop('Milk'); box('MkB', IVORY(), (0, .45, 0), (.6, .9, .6), .03, 1, e); box('MkL', flat('MilkBlue', '4aa0e0'), (0, .4, .01), (.61, .34, .61), .02, 1, e); box('MkT', IVORY(), (0, 1.05, 0), (.58, .34, .1), .03, 1, e)
def sheet(n, tex, back='f4e2b8'): e = prop(n); box('ShB', flat('Sheet' + back, back), (0, 0, -.015), (1.24, 1.64, .03), .01, 1, e); plane('ShF', mat('Tx_' + tex, tex=tex, rough=.9), (0, 0, .012), 1.2, 1.6, 'z', None, e); return e
sheet('Test', 'test', 'faf8ee'); sheet('File', 'file', 'c8a060'); sheet('Stamped', 'stamped', 'c8a060')
e = prop('Stamp'); box('StR', flat('StampInk', 'c01838', .5), (0, .035, 0), (1.0, .07, .4), .02, 1, e); box('StB', WOOD(), (0, .17, 0), (1.06, .2, .46), .05, 3, e); lathe('StC', flat('StampBrass', 'e0a83c', .35), (0, .26, 0), [(.2, 0), (.2, .05), (.12, .09), (0, .09)], 20, e); lathe('StH', flat('StampGrip', '2a1a18', .4), (0, .33, 0), [(.13, 0), (.1, .14), (.1, .5), (.15, .62), (.14, .72), (0, .76)], 20, e)
e = prop('Peace')                                                                                    # fingers for a hand: grows out of the end of an arm
for s in (1, -1): box('PcF', flat('Skin', 'fad0a6', .7), (s * .2, .34, 0), (.23, .86, .25), .11, 4, e, rot=(0, 0, -s * 13), seg=6)
for x in (-.27, .27): box('PcK', flat('Skin', 'fad0a6', .7), (x + .02, -.12, .52), (.4, .3, .2), .09, 4, e, seg=5)
box('PcT', flat('Skin', 'fad0a6', .7), (-.02, -.36, .56), (.62, .24, .22), .1, 4, e, rot=(0, 0, 14), seg=5)
e = prop('Tray'); box('TrB', flat('TrayTeal', '3c9aa0', .6), (0, .05, 0), (1.7, .1, 1.1), .05, 1, e); lathe('Bowl', IVORY(), (-.4, .1, 0), [(.16, 0), (.34, .22), (.3, .22), (0, .12)], 24, e); lathe('Soup', flat('Soup', 'e07a30'), (-.4, .24, 0), [(.31, 0), (0, .02)], 24, e); box('Bun', flat('Bun', 'd89a50'), (.38, .2, -.1), (.55, .26, .4), .12, 1, e, seg=4); lathe('Cup', flat('Cup', 'e8483c'), (.55, .1, .32), [(.1, 0), (.13, .34), (0, .3)], 18, e)
e = prop('Van'); K = mat('VanBlack', '17181d', rough=.3, metal=.1); G = mat('VanGlass', '2a3340', rough=.12, metal=.3)          # drives towards +x
box('VB', K, (-1.6, 3.0, 0), (9.6, 4.7, 3.5), .28, 3, e, seg=5); box('VN', K, (3.9, 1.75, 0), (2.4, 2.1, 3.4), .3, 3, e, seg=5); box('VW', G, (3.3, 3.7, 0), (.5, 1.7, 3.0), .1, 1, e, rot=(0, 0, 24)); box('VBum', BLACK(), (4.95, .95, 0), (.4, .5, 3.5), .1, 1, e); box('VSk', BLACK(), (-1, .75, 0), (10.6, .35, 3.4), .08, 1, e)
for s in (1, -1):
    box('VHole', flat('VanInside', '2a2224', 1), (-.75, 3.05, s * 1.76), (3.6, 4.1, .03), 0, 1, e); box('VStep', METAL(), (-.75, .92, s * 1.85), (3.5, .1, .3), .02, 1, e)
    box('VSW', G, (2.2, 3.9, s * 1.74), (1.5, 1.3, .08), .05, 1, e); box('VStripe', flat('VanRed', 'd82c2c', .5), (-4.5, 2.0, s * 1.76), (3.6, .16, .04), 0, 1, e); box('VH', mat('View_Glow'), (5.1, 1.8, s * 1.15), (.12, .46, .7), .04, 1, e); box('VT', mat('View_Tail', 'ff2a1e', rough=1), (-6.42, 2.0, s * 1.4), (.1, .7, .3), .03, 1, e)
    for x in (3.4, -4.6): o = lathe('Wheel', BLACK(), (x, .85, s * 1.62), [(0, -.3), (.6, -.3), (.85, -.22), (.85, .22), (.6, .3), (0, .3)], 28, e); o.rotation_euler = (math.pi / 2, 0, 0); o = lathe('Hub', METAL(), (x, .85, s * 1.66), [(0, -.32), (.4, -.32), (.4, .32), (0, .32)], 20, e); o.rotation_euler = (math.pi / 2, 0, 0)
b = next(n for n in MATS['View_Tail'].node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Emission Color'].default_value = (1, .05, .03, 1); b.inputs['Emission Strength'].default_value = 1.5
e = prop('VanDoor'); box('VDr', K, (0, 0, 0), (3.7, 4.2, .1), .06, 1, e, seg=3); box('VDs', flat('VanRed'  , 'd82c2c', .5), (0, -1.05, .06), (3.6, .16, .02), 0, 1, e); box('VDh', METAL(), (1.4, -.3, .08), (.5, .12, .08), .02, 1, e)
e = prop('RoofDoor'); box('RD', flat('DoorGrey', '5c6a78', .5), (0, 3.02, 1.2), (.16, 5.95, 2.38), .04, 3, e); box('RDh', METAL(), (.14, 2.7, 2.1), (.12, .2, .5), .03, 1, e)
glowfix()

# ---------- fewer draw calls: join pieces that never move separately ----------
for ob in scene.objects:
    if ob.type == 'MESH':
        if not ob.data.uv_layers: ob.data.uv_layers.new()
        for l in list(ob.data.uv_layers)[1:]: ob.data.uv_layers.remove(l)
        ob.data.uv_layers[0].name = 'UVMap'
def join(obs, name, parent):
    if not obs: return
    for o in obs:
        if o.data.users > 1: o.data = o.data.copy()
    with bpy.context.temp_override(active_object=obs[0], object=obs[0], selected_objects=obs, selected_editable_objects=obs): 
        if len(obs) > 1: bpy.ops.object.join()
    o = obs[0]; m = o.matrix_world.copy(); o.parent = parent; o.matrix_world = m; o.name = name
bpy.context.view_layer.update()
def bymat(obs, tag, parent):
    g = {}
    for o in obs: g.setdefault(o.data.materials[0].name, []).append(o)
    for k, v in g.items(): join(v, f'{k}__{tag}', parent)
def under(root): return [o for o in root.children_recursive if o.type == 'MESH' and o.name != 'WallF']
for n in SETS: r = bpy.data.objects['Set_' + n]; bymat(under(r), n, r)
for r in [o for o in scene.objects if o.name.startswith('Prop_')]: bymat(under(r), r.name, r)
for r in [o for o in scene.objects if o.name.endswith('_Head')]: bymat([o for o in under(r) if not o.name.endswith('_Face')], r.name, r)
for o in [o for o in scene.objects if o.type == 'EMPTY' and not o.children and not o.name.startswith(('Set_', 'Prop_'))]: bpy.data.objects.remove(o)
for im in bpy.data.images: im.pack()
bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/blender/school.blend', compress=True)
bpy.ops.export_scene.gltf(filepath=f'{ROOT}/web/models/school.glb', export_format='GLB', export_apply=True, export_animations=False, export_yup=True, export_image_format='AUTO')
print('SCHOOL OK', len(scene.objects), 'objects', sum(len(o.data.polygons) for o in scene.objects if o.type == 'MESH'), 'faces')
