"""A small town: cast, locations and props. Run: npm run town:model
Each location is an empty called Set_<name>; parts called Sw_<name> stay separate so a film can switch them off."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import town_cast
from town_cast import *
IVORY = lambda: mat('Ivory', 'f4f0e6', rough=.5); BLACK = lambda: mat('Black', '141418', rough=.5); METAL = lambda: mat('Steel', 'aab0ba', rough=.35, metal=.6); BRASS = lambda: flat('Brass', 'e8b85a', .3, .5)
GLOW = lambda: mat('View_Glow', 'ffdc9a', rough=1, glow=1); GROUND = lambda t, tile=None: mat('Floor_' + t, tex=t, rough=1, bump=.4); SHING = lambda: mat('Shingles', tex='shingles', rough=.9, bump=.6)
def siding(c): return mat('Siding_' + c, tex='siding_' + c, rough=.9, bump=.5)
SETS = {}
def begin(): global mark; mark = set(scene.objects)
def finish(name):
    e = empty('Set_' + name, (0, 0, 0)); SETS[name] = [o for o in scene.objects if o not in mark and o is not e]
    for o in SETS[name]:
        if not o.parent: o.parent = e
def wall(m, axis, at, u0, u1, y0, y1, hole=None, tile=6):
    """A wall in a room, facing in. axis z: back wall at z=at; l / r: side walls at x=at. hole: (u0, u1, y0, y1)."""
    F = {'z': 'z', 'f': 'z', 'l': 'x', 'r': '-x'}[axis]
    def p(a, b, c, d):
        if b - a > .01 and d - c > .01: plane('Wall', m, ((a + b) / 2, (c + d) / 2, at) if axis in 'zf' else (at, (c + d) / 2, (a + b) / 2), b - a, d - c, F, tile)
    if not hole: return p(u0, u1, y0, y1)
    a, b, c, d = hole; p(u0, a, y0, y1); p(b, u1, y0, y1); p(a, b, y0, c); p(a, b, d, y1)
def frame(x, y, z, w, h, ry=0, sill=True, bars=True, parent=None, t=.24):
    e = empty('Fr', P(x, y, z), parent, ry); f = lambda dx, dy, sx, sy, sz=.26: box('WinFrame', IVORY(), (dx, dy, 0), (sx, sy, sz), .03, 3, e)
    for s in (1, -1): f(s * w / 2, 0, t, h + t); f(0, s * h / 2, w + t, t)
    if bars: f(0, 0, .1, h, .12); f(0, 0, w, .1, .12)
    if sill: box('Sill', IVORY(), (0, -h / 2 - .1, .2 if sill is True else sill / 2 - .06), (w + .6, .14, .6 if sill is True else sill), .04, 3, e)
    return e
def skirt(x0, x1, z0, z1):
    for a, s in ((((x0 + x1) / 2, .25, z0 + .06), (x1 - x0, .5, .12)), ((x0 + .06, .25, (z0 + z1) / 2), (.12, .5, z1 - z0)), ((x1 - .06, .25, (z0 + z1) / 2), (.12, .5, z1 - z0))): box('Skirt', IVORY(), a, s, .03)
def gable(name, x, y, z, w, d, rise, m_wall, ry=0, over=.6, parent=None):
    """Pitched roof with its ridge along local x; the triangles at the ends take the wall colour."""
    e = empty(name, P(x, y, z), parent, ry); L = math.hypot(d / 2 + over, rise * (d / 2 + over) / (d / 2)); a = math.degrees(math.atan2(rise, d / 2))
    for s in (1, -1): box('RoofS', SHING(), (0, rise / 2 - over * rise / d + .1, s * (d / 4 + over / 2)), (w + 2 * over, .22, L), .03, 5, e, rot=(s * a, 0, 0), spin=True)
    for s in (1, -1):
        me = bpy.data.meshes.new('Gab'); me.from_pydata([P(s * w / 2, 0, -d / 2), P(s * w / 2, 0, d / 2), P(s * w / 2, rise, 0)], [], [(0, 1, 2) if s < 0 else (1, 0, 2)]); uv = me.uv_layers.new()
        for l in me.loops: v = me.vertices[l.vertex_index].co; uv.data[l.index].uv = (v.y / 6, v.z / 6)
        link('Gab', me, m_wall, e, None, 0)
    box('Ridge', SHING(), (0, rise + .14, 0), (w + 2 * over, .2, .5), .05, 5, e)
def house(x, z, ry, col, w=8, d=7, h=8.4, rise=3.4, tag=None, y=0, lit=True, door='7c3030'):
    e = empty('House', P(x, y, z), None, ry); m = siding(col); box('Body', m, (0, h / 2, 0), (w, h, d), .03, 6, e); gable('Rf', 0, h, 0, w, d, rise, m, 0, parent=e)
    for s in (1, -1):
        for q in (d / 2, -d / 2): box('Corner', IVORY(), (s * w / 2, h / 2, q), (.3, h, .3), .03, 3, e)
    f = d / 2; box('HDoor', flat('Door' + door, door, .5), (w * .22, 2.35, f + .06), (1.9, 4.1, .16), .04, 3, e); box('HDoorF', IVORY(), (w * .22, 2.4, f + .02), (2.4, 4.6, .14), .04, 3, e); box('HStep', mat('ConcreteB', tex='concrete', rough=.9), (w * .22, .15, f + .7), (3, .3, 1.5), .04, 5, e); ball('Knob', BRASS(), (w * .22 + .65, 2.2, f + .2), .1, e, sub=1)
    P1 = [(-w * .22, 3.3, 2.4, 2.6), (-w * .22, 6.9, 2.0, 2.0), (w * .22, 6.9, 2.0, 2.0)]
    for wx, wy, ww, wh in P1:
        box('Dark', flat('PaneDark', '1c2438', .25), (wx, wy, f + .03), (ww, wh, .06), 0, 1, e); frame(wx, wy, f + .1, ww, wh, 0, parent=e, t=.2)
        for s in (1, -1): box('Shutter', flat('Shut' + door, door, .7), (wx + s * (ww / 2 + .42), wy, f + .08), (.6, wh + .1, .12), .03, 3, e)
        if tag and lit: o = box(f'Lit{tag}', GLOW(), (wx, wy, f + .07), (ww, wh, .05), 0, 1, e); LIT.setdefault(tag, []).append(o)
    box('Chim', mat('Brick', tex='brick', rough=.95, bump=.6), (-w * .3, h + rise * .8, -d * .12), (1.1, rise * 1.3, 1.1), .04, 4, e); return e
LIT = {}
def bush(x, z, s=1): 
    for a, b, c, r in ((0, .6, 0, .9), (.7, .5, .2, .65), (-.7, .5, -.1, .7)): ball('Bush', mat('Leaf', tex='leaf', rough=.9), (x + a * s, b * s, z + c * s), r * s, None, sub=2)
def tree(x, z, s=1):
    lathe('Trunk', WOOD(), (x, 0, z), [(.5 * s, 0), (.34 * s, .8), (.3 * s, 4.4 * s)], 12)
    for a, b, c, r in ((0, 5.8, 0, 2), (1.3, 5.1, .5, 1.4), (-1.3, 5.2, -.3, 1.5), (.3, 7.2, 0, 1.4)): ball('Crown', mat('Leaf', tex='leaf', rough=.9), (x + a * s, b * s, z + c * s), r * s, None)

# ---------- main street: road runs away from the camera to the clock tower ----------
begin()
plane('Lawn', GROUND('grass'), (0, 0, -15), 90, 80, 'y', 9); plane('Road', GROUND('asphalt'), (0, .03, -10), 9, 60, 'y', 7); plane('Square', GROUND('cobble'), (0, .05, -32), 26, 16, 'y', 7)
for s in (1, -1): box('Pave', mat('ConcreteB', tex='concrete', rough=.9), (s * 5.9, .1, -8), (2.8, .24, 48), .05, 5); box('Kerb', IVORY(), (s * 4.55, .1, -8), (.2, .26, 48), .04, 5)
for i in range(12): box('Dash', flat('RoadLine', 'f0dc9a'), (0, .05, 14 - i * 4), (.24, .02, 2.2), 0)
for i, (s, z, c, dr) in enumerate([(-1, 5, 'sage', '7c3030'), (1, 3, 'cream', '2f5d74'), (-1, -6.5, 'blue', 'b8602e'), (1, -8.5, 'rust', '355c44'), (-1, -18, 'cream', '355c44'), (1, -20, 'sage', '7c3030')]): house(s * 12.4, z, -s * 90, c, 9, 7, tag=f'{i}', door=dr)
for i, z in enumerate((8, 0, -8, -16, -24)):
    for s in (1, -1):
        x = s * 5.2; lathe('Post', BLACK(), (x, .2, z + (1.6 if s > 0 else 0)), [(.26, 0), (.26, .3), (.12, .5), (.09, 6.1), (0, 6.1)], 12); box('Arm', BLACK(), (x - s * .4, 6.1, z + (1.6 if s > 0 else 0)), (1.0, .1, .1), .03, 1); lathe('Shade', BLACK(), (x - s * .85, 5.75, z + (1.6 if s > 0 else 0)), [(.55, 0), (.2, .34), (.06, .45), (0, .45)], 18)
        o = ball(f'Bulb{i}', GLOW(), (x - s * .85, 5.72, z + (1.6 if s > 0 else 0)), .24, None, sub=2); LIT.setdefault(f'Lamp{i}', []).append(o)
for x, z in ((-8.4, 9.5), (-8.5, .6), (8.6, -2.6), (8.4, 8.6), (-8.5, -12.4), (8.5, -14.6)): bush(x, z, 1.1)
tree(-10.5, -.8, .8); tree(11, -2.7, .85); tree(-16, -30, 1.3); tree(16, -31, 1.4)
TS = siding('cream'); box('Tower', mat('Brick', tex='brick', rough=.95, bump=.6), (0, 8, -34), (6.4, 16, 6), .05, 6); box('TBelt', IVORY(), (0, 11, -34), (7, .5, 6.6), .06); box('TTop', TS, (0, 14.6, -34), (6.8, 6.8, 6.4), .05, 6); box('TBelt2', IVORY(), (0, 18.2, -34), (7.6, .6, 7.2), .06)
lathe('Spire', SHING(), (0, 18.4, -34), [(5.2, 0), (2.4, 2.6), (.25, 7), (0, 7.1)], 4, uvs=(4, 3)).rotation_euler.z = math.pi / 4
lathe('ClockRim', BRASS(), (0, 14.6, -30.75), [(2.65, 0), (2.95, .05), (2.95, .3), (2.65, .34)], 56).rotation_euler.x = math.pi / 2
bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=64, radius=2.7); uv = bm.loops.layers.uv.verify()
for f in bm.faces:
    for l in f.loops: l[uv].uv = (l.vert.co.x / 5.4 + .5, l.vert.co.y / 5.4 + .5)
me = bpy.data.meshes.new('ClockFace'); bm.to_mesh(me); bm.free(); link('ClockFace', me, mat('View_Clock', tex='clockface', rough=1, glow=.35), None, P(0, 14.6, -30.62), 0).rotation_euler.x = math.pi / 2
box('TDoor', flat('Door7c3030', '7c3030', .5), (0, 2.3, -30.95), (2.4, 4.4, .2), .05)
finish('Street')

# ---------- a house front with rooms behind the windows ----------
begin()
plane('Lawn', GROUND('grass'), (0, 0, 8), 60, 40, 'y', 9); plane('Path', GROUND('concrete'), (2.5, .02, 6), 2.6, 20, 'y', 6); M = siding('blue')
W1, W2, DR = (-3.6, -.2, 2.5, 6.1), (-2.0, 1.8, 9.2, 12.4), (1.3, 3.7, .3, 5.5)
def solid(x0, x1, y0, y1): box('FWall', M, ((x0 + x1) / 2, (y0 + y1) / 2, -4), (x1 - x0, y1 - y0, .5), .01, 6, spin=(y1 - y0) > (x1 - x0))
solid(-9, -3.6, 0, 7.4); solid(-3.6, -.2, 0, 2.5); solid(-3.6, -.2, 6.1, 7.4); solid(-.2, 1.3, 0, 7.4); solid(1.3, 3.7, 5.5, 7.4); solid(3.7, 9, 0, 7.4); solid(-9, -2, 7.4, 14); solid(-2, 1.8, 7.4, 9.2); solid(-2, 1.8, 12.4, 14); solid(1.8, 9, 7.4, 14)
box('Belt', IVORY(), (0, 7.4, -3.74), (18, .4, .3), .05)
for a, b, c, d in (W1, W2): frame((a + b) / 2, (c + d) / 2, -3.76, b - a, d - c, bars=False); [box('FShut', flat('Shutb8602e', 'b8602e', .7), (x, (c + d) / 2, -3.66), (.95, d - c + .1, .16), .04) for x in (a - .72, b + .72)]
IN = flat('InWarm', 'e8bc80', .95); IN2 = flat('InRose', 'd99a80', .95)
for (a, b, c, d), m, y in ((W1, IN, .4), (W2, IN2, 7.4)):
    cx = (a + b) / 2; w = 6.5; plane('InB', m, (cx, y + 3.3, -9.5), w, 6.6, 'z'); plane('InL', m, (cx - w / 2, y + 3.3, -6.9), 5.2, 6.6, 'x'); plane('InR', m, (cx + w / 2, y + 3.3, -6.9), 5.2, 6.6, '-x'); plane('InF', WOOD(), (cx, y, -6.9), w, 5.2, 'y', 4); box('InPic', flat('PicTeal', '3f7f88'), (cx + 1.2, y + 4.4, -9.4), (1.3, 1.6, .1), .03); box('InPicF', BRASS(), (cx + 1.2, y + 4.4, -9.44), (1.55, 1.85, .1), .03)
box('PDoor', flat('Door355c44', '355c44', .5), (2.5, 2.85, -3.95), (2.3, 5.1, .2), .04); [box('PPan', flat('DoorDk', '2a4a36', .5), (2.5 + x, y, -3.84), (.8, 1.7, .06), .04) for x in (-.5, .5) for y in (1.6, 4.0)]; ball('PKnob', BRASS(), (1.62, 2.7, -3.7), .13, None, sub=2)
for x in (1.2, 3.8): box('PFr', IVORY(), (x, 2.85, -3.75), (.26, 5.5, .3), .04)
box('PFr', IVORY(), (2.5, 5.6, -3.75), (2.9, .3, .3), .04); box('PStep', mat('ConcreteB', tex='concrete', rough=.9), (2.5, .15, -2.9), (3.6, .3, 1.9), .05, 5); box('PMat', flat('Mat', '8a5a3c'), (2.5, .33, -2.7), (2, .06, 1.0), .02)
lathe('PLampB', BLACK(), (4.5, 4.7, -3.5), [(.1, -.2), (.3, 0), (.32, .1), (.1, .1)], 14); lathe('PLampT', BLACK(), (4.5, 5.35, -3.5), [(.36, 0), (.2, .2), (0, .3)], 14); o = lathe('PBulb', GLOW(), (4.5, 4.8, -3.5), [(0, 0), (.24, 0), (.27, .55), (0, .55)], 14); LIT['Porch'] = [o]
lathe('PLampOff', flat('GlassDim', '4c5260', .2), (4.5, 4.8, -3.5), [(0, .02), (.22, .02), (.25, .53), (0, .53)], 14)
for x in (-5.5, -3.4, -1.2): bush(x, -2.7, .85)
gable('FRoof', 0, 14, -8, 18, 8.4, 4, M)
finish('Front')

# ---------- the bedroom ----------
begin()
PB = mat('Wall_paper', tex='paper_blue', rough=.95, bump=.2); X, ZB, ZF, YC = 6, -6, 7, 9; WN = (.2, 4.2, 2.9, 7.3)
plane('Floor', mat('Floor_boards', tex='floor', rough=.5, bump=.35), (0, 0, .5), 12, 13, 'y', 9); wall(PB, 'z', ZB, -X, X, 0, YC, WN); wall(PB, 'l', -X, ZB, ZF, 0, YC); wall(PB, 'r', X, ZB, ZF, 0, YC); plane('Ceil', mat('Wall_Ceil', 'd8dcea', rough=.95), (0, YC, .5), 12, 13, 'y'); skirt(-X, X, ZB, ZF)
box('Reveal', IVORY(), (2.2, 2.85, -6.2), (4.2, .12, .5), .02); frame(2.2, 5.1, -6.0, 4, 4.4, sill=.34); box('Rod', BRASS(), (2.2, 7.75, -5.65), (5.6, .12, .12), .04); [ball('RodE', BRASS(), (2.2 + s * 2.9, 7.75, -5.65), .17, None, sub=2) for s in (1, -1)]
Q = mat('Quilt', tex='quilt', rough=.95, bump=.5); box('BedBase', WOOD(), (-3.7, .75, -2.7), (3.9, .7, 6.4), .06); box('Head', WOOD(), (-3.7, 2.1, -5.8), (4.1, 4.0, .3), .12); box('Foot', WOOD(), (-3.7, 1.4, .55), (4.1, 2.0, .25), .1); box('Mattress', flat('Linen', 'eef0f4', .95), (-3.7, 1.35, -2.7), (3.6, .7, 6.0), .14, seg=4); box('Duvet', Q, (-3.7, 1.55, -1.6), (3.95, .72, 4.0), .2, 4, seg=5); box('Pillow', flat('Pillow', 'ffffff', .95), (-3.7, 1.95, -4.9), (2.5, .5, 1.3), .2, puff=.12)
box('Stand', WOOD(), (-.85, 1.0, -5.0), (1.5, 2.0, 1.5), .06); box('StandD', flat('DrawerDk', '6c3a22', .6), (-.85, 1.3, -4.22), (1.2, .6, .06), .03); ball('StandK', BRASS(), (-.85, 1.3, -4.16), .08, None, sub=2)
lathe('LBase', flat('LampTeal', '3a8a90', .4), (-1.1, 2.0, -5.25), [(.24, 0), (.3, .2), (.12, .55), (.08, .9), (0, .9)], 20); o = lathe('LShade', mat('View_Shade', 'ffd9a0', rough=1, glow=.9), (-1.1, 2.75, -5.25), [(.52, 0), (.32, .7), (0, .7)], 24); LIT['Bedlamp'] = [o]; lathe('LShadeOff', flat('ShadeOff', '8f8a80', .95), (-1.1, 2.76, -5.25), [(.5, 0), (.3, .68), (0, .68)], 24)
box('RugB', flat('RugCream', 'e6d4ae', .95), (2.4, .03, .8), (5.2, .06, 4.8), .02); box('RugT', flat('RugTeal', '3f7480', .95), (2.4, .045, .8), (4.6, .06, 4.2), .02)
box('Desk', WOOD(), (4.6, 2.7, -4.4), (2.4, .2, 2.6), .05) if False else None
for y in (1.4, 3.2, 5.0): box('Shelf', WOOD(), (-5.55, y + 1.2, 3.2), (.9, .14, 3.2), .03)
for i in range(18): c = ('c65446', 'e0b050', '4a7a9c', '5c9c78')[i * 7 % 4]; box('Bk', flat('Bk' + c, c), (-5.6, 1.27 + 1.8 * (i // 6 + .75) + .55, 1.95 + (i % 6) * .3), (.6, 1.0 + .12 * (i * 5 % 3), .24), .02)
GS = flat('StickGold', 'f0c860', .6)
def starm(x, y, z, r, ry=0, m=GS):
    me = bpy.data.meshes.new('St'); p = [((r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]; me.from_pydata([P(a, b, 0) for a, b in p] + [P(0, 0, .05)], [], [((i + 1) % 10, i, 10) for i in range(10)]); o = link('St', me, m, None, P(x, y, z), 0); o.rotation_euler.z = math.radians(ry)
for x, y, r in ((-4.9, 6.6, .3), (-3.6, 7.4, .2), (-2.5, 6.3, .26), (-4.1, 5.4, .16), (-1.3, 7.3, .18)): starm(x, y, -5.95, r)
box('MirF', WOOD(), (5.88, 4.0, 1.0), (.2, 7.0, 3.9), .08); box('MirBack', BLACK(), (5.8, 4.0, 1.0), (.1, 6.5, 3.4), 0)
box('Post', flat('PosterRed', 'c4584a'), (-5.94, 6.6, -2.4), (.06, 2.4, 1.9), .01); lathe('PostP', flat('PosterCream', 'f4e2b8'), (-5.88, 6.7, -2.4), [(.55, 0), (0, .02)], 24).rotation_euler.y = math.pi / 2
plane('WallF', PB, (0, YC / 2, ZF), 12, YC, 'z', 6).scale = (-1, 1, 1)
finish('Bed')

# ---------- front hall ----------
begin()
WM = mat('Wall_mint', tex='plaster_mint', rough=.95, bump=.2); wall(WM, 'z', -6, -4, 4, 0, 9.5, (-1.5, 1.5, 0, 6.2)); wall(WM, 'l', -4, -6, 8, 0, 9.5); wall(WM, 'r', 4, -6, 8, 0, 9.5); plane('Floor', mat('Floor_boards'), (0, 0, 1), 8, 14, 'y', 9); plane('Ceil', mat('Wall_Ceil'), (0, 9.5, 1), 8, 14, 'y'); box('SkirtR', IVORY(), (-2.85, .25, -5.94), (2.3, .5, .12), .03); box('SkirtR', IVORY(), (-3.94, .25, 1), (.12, .5, 14), .03); box('SkirtR', IVORY(), (2.85, .25, -5.94), (2.3, .5, .12), .03); box('SkirtR', IVORY(), (3.94, .25, 1), (.12, .5, 14), .03)
for x in (-1.66, 1.66): box('EFr', IVORY(), (x, 3.15, -5.9), (.34, 6.3, .4), .04)
box('EFr', IVORY(), (0, 6.4, -5.9), (3.9, .4, .4), .04); plane('EDark', flat('NightOut', '10131f', 1), (0, 3, -9), 9, 8, 'z'); plane('EPorch', GROUND('concrete'), (0, .02, -7.4), 6, 3, 'y', 6)
box('Console', WOOD(), (3.3, 2.5, -2.4), (1.2, .18, 3.2), .05); [box('CLeg', WOOD(), (3.3 + a, 1.25, -2.4 + b), (.16, 2.5, .16), .03) for a in (-.45, .45) for b in (-1.4, 1.4)]; lathe('Vase', flat('VaseB', '4a7a9c', .3), (3.3, 2.6, -1.6), [(.18, 0), (.32, .3), (.2, .75), (.26, .95), (0, .9)], 22); box('Pic', BRASS(), (3.93, 5.6, -2.4), (.08, 2, 2.6), .03); box('PicI', flat('PicTeal', '3f7f88'), (3.88, 5.6, -2.4), (.06, 1.7, 2.3), .01)
box('Hooks', WOOD(), (-3.9, 5.4, -3), (.14, .4, 3), .04); [box('Coat' + c, flat('Coat' + c, c, .95), (-3.65, 4.1, z), (.5, 2.5, .95), .2, seg=4) for z, c in ((-3.8, 'c4584a'), (-2.5, 'd8a840'))]
box('RugB', flat('RugCream', 'e6d4ae', .95), (0, .03, -3.5), (3.9, .06, 2.7), .02); box('RugT', flat('RugRust', '9c4a3a', .95), (0, .045, -3.5), (3.4, .06, 2.2), .02); box('Ceiling', GLOW(), (0, 9.3, 0), (1.3, .2, 1.3), .08).name = 'CeilL'; LIT['Hall'] = [bpy.data.objects['CeilL']]
finish('Entry')

# ---------- up on the roof ----------
begin()
box('Deck', SHING(), (0, -.15, 0), (9, .3, 6.6), .04, 5); [box('Slope', SHING(), (0, -2.1, s * 5.55), (9, .3, 5.8), .03, 5, rot=(s * 42, 0, 0), spin=True) for s in (1, -1)]; [box('SlopeS', SHING(), (s * 6.75, -2.1, 0), (6, .3, 6.6), .03, 5, rot=(0, 0, -s * 42)) for s in (1, -1)]
for s in (1, -1): box('DeckE', IVORY(), (0, .02, s * 3.3), (9.2, .16, .22), .04); box('DeckE', IVORY(), (s * 4.55, .02, 0), (.22, .16, 6.8), .04)
box('Chimney', mat('Brick', tex='brick', rough=.95, bump=.6), (3.3, 1.3, -1.2), (1.6, 4, 1.6), .04, 4); box('ChimT', IVORY(), (3.3, 3.4, -1.2), (2, .3, 2), .05); [lathe('Pot', flat('Terra', 'b8603c'), (3.3 + a, 3.5, -1.2), [(.26, 0), (.22, .7), (.3, .8), (.18, .8)], 14) for a in (-.4, .4)]
for a, b, sx, sz in ((0, 1.25, 2.9, .24), (0, -1.25, 2.9, .24), (1.33, 0, .24, 2.7), (-1.33, 0, .24, 2.7)): box('Hatch', IVORY(), (-2.4 + a, .15, .4 + b), (sx, .4, sz), .04)
plane('HatchIn', flat('HatchDark', '0b0c12', 1), (-2.4, .012, .4), 2.5, 2.3, 'y'); box('Lid', flat('LidGrey', '5c6a78', .6), (-2.4, 1.35, -1.05), (2.9, 2.6, .16), .04, rot=(-14, 0, 0))
for i, (x, z, c, r) in enumerate([(-9, -17, 'cream', 0), (3, -19, 'rust', 90), (13, -16, 'blue', 0), (-18, -25, 'sage', 90), (-3, -28, 'blue', 0), (10, -28, 'cream', 90), (20, -27, 'rust', 0)]): house(x, z, r, c, 9, 7.5, y=-15)
for x, z in ((-3, -14), (8, -13), (-14, -14), (16, -20), (-10, -24)): lathe('TrunkF', WOOD(), (x, -15, z), [(.4, 0), (.3, 5)], 8); [ball('CrownF', mat('Leaf', tex='leaf', rough=.9), (x + a, -9 + b, z), r, None, sub=2) for a, b, r in ((0, 0, 2), (1.2, -.7, 1.4), (-1.2, -.6, 1.4))]
plane('LawnF', GROUND('grass'), (0, -15, -20), 90, 50, 'y', 9)
finish('Roof')

# ---------- hospital corridor ----------
begin()
WW = mat('Wall_mint', tex='plaster_mint', rough=.95, bump=.2); wall(WW, 'z', -20, -4, 4, 0, 9); wall(WW, 'l', -4, -20, 9, 0, 9); wall(WW, 'r', 4, -20, 9, 0, 9); plane('Floor', mat('Floor_ward', tex='tile_ward', rough=.4, bump=.3), (0, 0, -5.5), 8, 29, 'y', 7); plane('Ceil', mat('Wall_Ceil'), (0, 9, -5.5), 8, 29, 'y'); skirt(-4, 4, -20, 9)
for s in (1, -1): box('Rail', flat('RailTeal', '5a9c9c', .5), (s * 3.88, 2.9, -5.5), (.2, .4, 28), .08)
SL = flat('Slat', 'dfe4e4', .7)
for z in (-13, -7, -1, 5):
    plane('MoonPane', mat('View_Moonpane', 'b8ccff', rough=1, glow=.8), (3.97, 5.6, z), 3.6, 3.6, '-x'); frame(3.94, 5.6, z, 3.6, 3.6, -90, bars=False)
    for i in range(19): box('Slat', SL, (3.8, 3.9 + i * .19, z), (.05, .2, 3.5), 0, rot=(0, 0, 16))
for z in (-16, -9, -2.5): box('WDoor', flat('WardDoor', 'c89a68', .6), (-3.93, 2.9, z), (.14, 5.8, 2.6), .04); box('WDoorF', IVORY(), (-3.96, 3.0, z), (.12, 6.2, 3.0), .04); box('WDoorG', flat('PaneDark', '1c2438', .25), (-3.85, 4.4, z + .5), (.06, 1.5, .6), .02); box('WHand', METAL(), (-3.8, 2.8, z + .9), (.12, .12, .6), .03)
for i, z in enumerate((-15, -8, -1, 6)): box('WTube0', IVORY(), (0, 8.95, z), (2.8, .1, 1.2), .03); o = box(f'WTube{i}', mat('View_Tube', 'dff4ff', rough=1, glow=1), (0, 8.88, z), (2.5, .08, .9), .02); LIT[f'Tube{i}'] = [o]
for i in range(3): box('WSeat', flat('SeatTeal', '3a8a90', .6), (-3.2, 1.6, 1.0 + i * 1.5), (1.3, .16, 1.3), .06); box('WBack', flat('SeatTeal', '3a8a90', .6), (-3.8, 2.6, 1.0 + i * 1.5), (.14, 1.6, 1.3), .06); box('WLeg', METAL(), (-3.2, .8, 1.0 + i * 1.5), (.9, 1.6, .1), .03)
box('Cart', METAL(), (3.0, 1.6, -4.2), (1.5, .12, 2.4), .03); box('Cart', METAL(), (3.0, .6, -4.2), (1.5, .12, 2.4), .03); [box('CartP', METAL(), (3 + a, .95, -4.2 + b), (.08, 1.7, .08), .02) for a in (-.7, .7) for b in (-1.1, 1.1)]; box('Linen_', flat('Linen', 'eef0f4', .95), (3, 1.9, -4.5), (1.1, .5, 1.2), .1)
finish('Ward')

# ---------- the field, twenty years ago ----------
begin()
bpy.ops.mesh.primitive_grid_add(x_subdivisions=90, y_subdivisions=90, size=80); g = bpy.context.object; g.name = 'Field'
hill = lambda x, z: 1.8 * math.exp(-(x * x + (z + 2) ** 2) / 130) - 1.8 * math.exp(-4 / 130)
for v in g.data.vertices: v.co.z = hill(v.co.x, -v.co.y)
g.data.materials.append(GROUND('grass')); g.data.shade_smooth(); u = g.data.uv_layers[0] if g.data.uv_layers else g.data.uv_layers.new()
for l in g.data.loops: v = g.data.vertices[l.vertex_index].co; u.data[l.index].uv = (v.x / 9, v.y / 9)
for i in range(-9, 10): y = hill(i * 2.4, -9); box('FPost', WOOD(), (i * 2.4, y + 1.1, -9), (.3, 2.6, .3), .05); [box('FRail', WOOD(), (i * 2.4 + 1.2, (y + hill(i * 2.4 + 2.4, -9)) / 2 + h, -9), (2.4, .24, .12), .03) for h in (.9, 1.8)]
def treeh(x, z, s): 
    y = hill(x, z); lathe('Trunk', WOOD(), (x, y - .1, z), [(.6 * s, 0), (.36 * s, .9), (.3 * s, 4.6 * s)], 12); [ball('Crown', mat('Leaf', tex='leaf', rough=.9), (x + a * s, y + b * s, z + c * s), r * s, None) for a, b, c, r in ((0, 6, 0, 2.2), (1.5, 5.3, .5, 1.5), (-1.5, 5.4, -.3, 1.6), (.3, 7.6, 0, 1.6))]
treeh(5.6, -5, 1.05); treeh(-13, -16, 1.3); treeh(14, -20, 1.4); house(-8, -24, 25, 'cream', 10, 8, y=hill(-8, -24))
random_ = random.Random(4)
for i in range(220):
    x, z = random_.uniform(-9, 9), random_.uniform(-8, 7); y = hill(x, z)
    if abs(x) > 1.3 or abs(z) > 1.2: lathe('Tuft', flat('Tuft', '5c9a48'), (x, y - .03, z), [(.09, 0), (.05, .2), (0, random_.uniform(.3, .55))], 4)
finish('Field')

# ---------- standing on the moon ----------
begin()
bpy.ops.mesh.primitive_grid_add(x_subdivisions=220, y_subdivisions=220, size=70); g = bpy.context.object; g.name = 'Lunar'; r2 = random.Random(8); CR = [(r2.uniform(-30, 30), r2.uniform(-26, 14), r2.choice((.7, 1.1, 1.8, 2.8, 4.2))) for _ in range(70)]; CR = [c for c in CR if math.hypot(c[0], c[1]) > c[2] + 1.6]
def lunar(x, z):
    y = -(x * x + z * z) / 70
    for a, b, r in CR:
        d = math.hypot(x - a, z - b) / r
        if d < 1.7: y += r * (.22 * math.exp(-((d - 1) / .22) ** 2) - (.3 * (1 - d * d) if d < 1 else 0))
    return y + .02 * math.sin(x * 1.7 + z) * math.cos(z * 2.1)
for v in g.data.vertices: v.co.z = lunar(v.co.x, -v.co.y) - lunar(0, 0)
g.data.materials.append(mat('Floor_moon', tex='moondust', rough=1, bump=.15)); g.data.shade_smooth(); u = g.data.uv_layers[0]
for l in g.data.loops: v = g.data.vertices[l.vertex_index].co; u.data[l.index].uv = (v.x / 8, v.y / 8)
finish('Lunar')

# ---------- props ----------
def prop(n): return empty('Prop_' + n, P(0, -50, 0))
def umbrella(n, c):
    e = prop(n); m = mat('Umb' + c, c, rough=.6); N = 48; vs = []
    for j in range(9):
        t = j / 8
        for i in range(N): u = 2 * math.pi * i / N; k = abs(math.sin(u * 4)); r = 2.05 * math.sin(t * 1.35) / math.sin(1.35); vs.append(P(r * math.sin(u), 3.5 - 1.25 * (1 - math.cos(t * 1.35)) / (1 - math.cos(1.35)) + (.05 * k * t if j < 8 else .16 * k), r * math.cos(u)))
    me = bpy.data.meshes.new(n); me.from_pydata(vs, [], [(j * N + i, (j + 1) * N + i, (j + 1) * N + (i + 1) % N, j * N + (i + 1) % N) for j in range(8) for i in range(N)]); m.use_backface_culling = False; link(n, me, m, e, None, 25)
    lathe('UStick', METAL(), (0, -.3, 0), [(.045, 0), (.045, 4.0), (0, 4.1)], 8, e); lathe('UGrip', WOOD(), (0, -.75, 0), [(0, 0), (.1, 0), (.1, .7), (0, .7)], 10, e)
umbrella('Umbrella', '23252e'); umbrella('UmbrellaRed', 'a83a3a'); umbrella('UmbrellaTeal', '2c6f78')
def curtain(n, c):
    e = prop(n); m = mat('Curtain_' + n, c, rough=.95); N, K = 60, 10; vs = [P(i / N, -k / K, .13 * math.sin(i / N * 2 * math.pi * 5) * (.6 + .4 * k / K)) for k in range(K + 1) for i in range(N + 1)]
    me = bpy.data.meshes.new(n); me.from_pydata(vs, [], [(k * (N + 1) + i, (k + 1) * (N + 1) + i, (k + 1) * (N + 1) + i + 1, k * (N + 1) + i + 1) for k in range(K) for i in range(N)]); m.use_backface_culling = False; link('Curtain' + n, me, m, e, None, 0)
curtain('Curtain', '8a3444'); curtain('CurtainBlue', '3a4878')
e = prop('HandH'); box('HaH', BLACK(), (0, .55, 0), (.2, 1.6, .06), .02, 1, e); ball('HaP', BRASS(), (0, 0, .05), .2, e, (1, 1, .5), 2); e = prop('HandM'); box('HaM', BLACK(), (0, .9, .06), (.12, 2.3, .05), .02, 1, e)
e = prop('Phone'); box('PhB', flat('PhoneBody', '20232c', .3), (0, 0, 0), (.62, 1.2, .1), .06, 1, e, seg=4); plane('PhS', mat('View_Phone', tex='phone', rough=1, glow=1), (0, 0, .054), .56, 1.08, 'z', None, e)
for n, t in (('Alarm859', 'alarm_859'), ('Alarm900', 'alarm_900')): e = prop(n); box('AlB', flat('AlarmBody', '2f3444', .4), (0, .36, -.1), (1.35, .72, .6), .12, 1, e, seg=4); plane('AlS', mat('View_' + n, tex=t, rough=1, glow=1), (0, .38, .206), 1.1, .49, 'z', None, e)
e = prop('Hat'); s = flat('Straw', 'dcb878', .9); lathe('HtB', s, (0, 0, 0), [(.62, .02), (1.12, 0), (1.14, .04), (.66, .08), (.62, .5), (.52, .6), (0, .62)], 40, e); lathe('HtR', flat('HatBand', '7c3030', .7), (0, 0, 0), [(.655, .08), (.665, .1), (.645, .26), (.63, .27)], 40, e)
e = prop('Boots'); [(box('BtF', flat('BootBrown', '4a2c1e', .5), (x, .2, .12), (.72, .4, 1.1), .12, 1, e, seg=4), box('BtS', flat('BootBrown', '4a2c1e', .5), (x, .55, -.16), (.7, .8, .6), .1, 1, e, seg=4), box('BtI', BLACK(), (x, .955, -.16), (.5, .02, .4), 0, 1, e), box('BtL', flat('BootSole', '24140e', .8), (x, .04, .1), (.78, .1, 1.16), .03, 1, e)) for x in (-.5, .5)]
e = prop('Sign'); lathe('SgP', METAL(), (0, 0, 0), [(.12, 0), (.12, 6.8), (0, 6.85)], 12, e); box('SgB', flat('SignBack', 'c8c4b8', .6), (0, 4.9, .14), (2.7, 3.6, .08), .04, 1, e); plane('SgF', mat('Tx_nomoon', tex='nomoon', rough=.7), (0, 4.9, .19), 2.62, 3.5, 'z', None, e)
e = prop('Torch'); T1 = flat('TorchBlack', '1c1e26', .35); lathe('ToB', T1, (0, 0, 0), [(0, -.55), (.12, -.55), (.12, .3), (.22, .5), (.22, .68), (0, .66)], 18, e); lathe('ToL', mat('View_Torch', 'fff4d0', rough=1, glow=1), (0, .66, 0), [(.19, 0), (0, .02)], 18, e)
# front door with its locks: hinge at x=0, opens inward
e = prop('Door'); D = flat('Doorb8602e', 'b8602e', .5); box('DrB', D, (1.5, 3.05, 0), (2.94, 6.1, .22), .04, 1, e); [box('DrP', flat('DoorRustDk', '96491f', .5), (1.5 + x, y, .12), (1.05, h, .06), .05, 1, e) for x in (-.68, .68) for y, h in ((1.4, 2.0), (4.6, 2.2))]; ball('DrK', BRASS(), (2.66, 2.75, .28), .16, e, sub=2); [box('DrL', METAL(), (2.62, y, .16), (.5, .4, .12), .04, 1, e) for y in (3.4, 4.2, 5.0)]
e = prop('Bolt'); box('BoB', BRASS(), (0, 0, 0), (.8, .16, .16), .05, 1, e); box('BoK', BRASS(), (-.2, .12, .06), (.12, .22, .12), .03, 1, e)
# patrol car, drives towards +z
e = prop('Car'); W, K, G = flat('CarWhite', 'eef0f4', .25), flat('CarNavy', '232c48', .25), mat('CarGlass', '20293a', rough=.1, metal=.3)
box('CrB', K, (0, 1.25, 0), (3.9, 1.3, 9.2), .3, 1, e, seg=5); box('CrD', W, (0, 1.3, -.2), (3.96, 1.12, 3.9), .08, 1, e); box('CrC', W, (0, 2.45, -.5), (3.3, 1.35, 4.4), .35, 1, e, seg=5)
for z, a, d in ((1.72, -24, .12), (-2.72, 24, .12)): box('CrW', G, (0, 2.45, z), (2.9, 1.05, d), .04, 1, e, rot=(a, 0, 0))
for s in (1, -1):
    for z, w in ((.55, 1.7), (-1.5, 1.7)): box('CrG', G, (s * 1.65, 2.5, z), (.08, .85, w), .04, 1, e)
    box('CrH', mat('View_Glow'), (s * 1.4, 1.35, 4.58), (.75, .42, .1), .06, 1, e); box('CrT', mat('View_Tail', 'ff2a1e', rough=1, glow=1), (s * 1.45, 1.4, -4.58), (.7, .32, .1), .05, 1, e); lathe('CrS', BRASS(), (s * 1.99, 1.35, .3), [(0, -.02), (.42, 0), (0, .02)], 5, e).rotation_euler.y = math.pi / 2
    for z in (2.9, -2.9): o = lathe('CrWh', BLACK(), (s * 1.8, .72, z), [(0, -.26), (.5, -.26), (.72, -.2), (.72, .2), (.5, .26), (0, .26)], 26, e); o.rotation_euler.y = math.pi / 2; o = lathe('CrHb', METAL(), (s * 1.84, .72, z), [(0, -.27), (.34, -.27), (.34, .27), (0, .27)], 18, e); o.rotation_euler.y = math.pi / 2
box('CrBm', BLACK(), (0, .7, 4.6), (3.7, .36, .3), .08, 1, e); box('CrBm', BLACK(), (0, .7, -4.6), (3.7, .36, .3), .08, 1, e); box('CrBar', BLACK(), (0, 3.2, -.4), (2.4, .14, .5), .04, 1, e)
for n, s, c in (('CarRed', 1, 'ff3626'), ('CarBlue', -1, '3a6cff')): e = prop(n); box(n + 'G', mat('View_' + n, c, rough=1, glow=1), (s * .62, 3.38, -.4), (1.05, .3, .46), .1, 1, e, seg=4)
# Biscuit the dog, sitting: body, head and sleep mask
e = prop('Dog'); F1, F2 = flat('FurTan', 'd49a5a', .95), flat('FurCream', 'f4e2c4', .95)
box('DgB', F1, (0, 1.35, -.2), (1.25, 1.9, 1.15), .25, 1, e, rot=(-20, 0, 0), seg=5); box('DgC', F2, (0, 1.4, .32), (.8, 1.35, .4), .18, 1, e, rot=(-16, 0, 0), seg=5)
for s in (1, -1): box('DgL', F1, (s * .38, .62, .52), (.42, 1.3, .46), .12, 1, e, seg=4); box('DgP', F2, (s * .38, .14, .68), (.46, .3, .66), .12, 1, e, seg=4); box('DgH', F1, (s * .62, .5, -.4), (.5, .95, 1.2), .2, 1, e, seg=5); box('DgF', F2, (s * .66, .14, .2), (.46, .28, .7), .12, 1, e, seg=4)
lathe('DgCol', flat('CollarRed', 'c83a34', .5), (0, 2.18, .1), [(.55, 0), (.6, .04), (.6, .2), (.55, .24)], 22, e); ball('DgTag', BRASS(), (0, 2.05, .72), .13, e, (1, 1, .4), 2)
e = prop('DogTail'); box('DgT', F1, (0, .55, 0), (.26, 1.2, .26), .12, 1, e, seg=4)
e = prop('DogHead'); box('DhB', F1, (0, .55, .1), (1.35, 1.15, 1.15), .26, 1, e, seg=5); box('DhS', F2, (0, .32, .82), (.72, .55, .7), .2, 1, e, seg=5); ball('DhN', BLACK(), (0, .53, 1.17), .15, e, (1.2, .85, .8), 2); [box('DhE', flat('FurDark', '8a5a30', .95), (s * .78, .5, .02), (.24, .95, .6), .11, 1, e, rot=(0, 0, s * 12), seg=4) for s in (1, -1)]
e = prop('DogEyes'); [ball('DhY', BLACK(), (s * .32, .7, .68), .11, e, (1, 1.25, .5), 2) for s in (1, -1)]
e = prop('DogMask'); box('DmB', flat('MaskPlum', '5c3a78', .9), (0, .72, .62), (1.2, .5, .22), .1, 1, e, seg=4); box('DmS', flat('MaskStrap', '33214a', .9), (0, .72, .06), (1.42, .16, 1.22), .05, 1, e); [box('DmL', flat('MaskStitch', 'f4e2c4', .9), (s * .3, .7, .74), (.36, .06, .02), .01, 1, e) for s in (1, -1)]

# ---------- glow colours, then fewer draw calls ----------
for n, m in MATS.items():
    if n.startswith('View_'):
        b = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED')
        if not b.inputs['Emission Color'].links: b.inputs['Emission Color'].default_value = b.inputs['Base Color'].default_value[:]; b.inputs['Emission Strength'].default_value = 1.4
bpy.context.view_layer.update()
def join(obs, name, parent):
    for o in obs:
        if o.data.users > 1: o.data = o.data.copy()
    with bpy.context.temp_override(active_object=obs[0], object=obs[0], selected_objects=obs, selected_editable_objects=obs):
        if len(obs) > 1: bpy.ops.object.join()
    o = obs[0]; m = o.matrix_world.copy(); o.parent = parent; o.matrix_world = m; o.name = name
for ob in scene.objects:
    if ob.type == 'MESH':
        if not ob.data.uv_layers: ob.data.uv_layers.new()
        for l in list(ob.data.uv_layers)[1:]: ob.data.uv_layers.remove(l)
        ob.data.uv_layers[0].name = 'UVMap'
def root_of(o):
    while o.parent: o = o.parent
    return o
for tag, obs in LIT.items(): r = root_of(obs[0]); join(obs, 'Sw_' + (('Win' + tag) if tag.isdigit() else tag), r)
def under(root): return [o for o in root.children_recursive if o.type == 'MESH' and o.name != 'WallF' and not o.name.startswith('Sw_')]
def bymat(obs, tag, parent):
    g = {}
    for o in obs: g.setdefault(o.data.materials[0].name, []).append(o)
    for k, v in g.items(): join(v, f'{k}__{tag}', parent)
for r in [o for o in scene.objects if o.name.startswith(('Set_', 'Prop_'))]: bymat(under(r), r.name.removeprefix('Set_'), r)
for r in [o for o in scene.objects if o.name.endswith('_Head')]: bymat([o for o in under(r) if not o.name.endswith('_Face')], r.name, r)
for _ in range(4):
    for o in [o for o in scene.objects if o.type == 'EMPTY' and not o.children and not o.name.startswith(('Set_', 'Prop_'))]: bpy.data.objects.remove(o)
for im in bpy.data.images: im.pack()
bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/blender/town.blend', compress=True)
bpy.ops.export_scene.gltf(filepath=f'{ROOT}/web/models/town.glb', export_format='GLB', export_apply=True, export_animations=False, export_yup=True, export_image_format='AUTO')
print('TOWN OK', len(scene.objects), 'objects', sum(len(o.data.polygons) for o in scene.objects if o.type == 'MESH'), 'faces')
