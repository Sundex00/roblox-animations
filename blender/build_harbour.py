"""The harbour town: cast, the street and square with the great clock, the family kitchen, and props.
Run: npm run harbour:textures, then npm run harbour:model"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parts; from harbour_cast import *
parts.SHING = SHING = lambda: mat('ShinglesSlate', tex='shingles_slate', rough=.9, bump=.6)
mat('Leaf', tex='leaf_amber', rough=.9, bump=.5); STONE = lambda: mat('Stone', tex='concrete', rough=.9); IRON = lambda: flat('Iron', '23262e', .5, .3); OAK = lambda: mat('Oak', tex='oak', rough=.6, bump=.5)
KNITS = [flat('Knit' + c, c, .95) for c in STRIPE]
def lampost(x, z, h=7.4):
    lathe('LP', IRON(), (x, 0, z), [(.42, 0), (.42, .3), (.2, .6), (.13, 1.2), (.11, h - .5), (.3, h - .3), (.34, h - .2), (0, h - .2)], 14); lathe('LC', IRON(), (x, h + .75, z), [(.5, 0), (.44, .1), (.12, .5), (0, .6)], 14)
    o = lathe('LitLamp', GLOW(), (x, h - .18, z), [(.0, 0), (.26, 0), (.36, .9), (0, .92)], 12); LIT.setdefault('Lamps', []).append(o)
def barrel(x, z, e=None, y=0, s=1): lathe('Brl', WOOD(), (x, y, z), [(0, 0), (.62 * s, 0), (.76 * s, .8 * s), (.76 * s, 1.1 * s), (.62 * s, 1.9 * s), (0, 1.9 * s)], 24, e, (4, 1)); [ring('Hoop', IRON(), (x, y + v * s, z), .69 * s + (.03 if 0 < i < 3 else -.03) * s, .04, e) for i, v in enumerate((.25, .7, 1.2, 1.65))]
def crate(x, z, s, ry): e = empty('Crate', P(x, 0, z), None, ry); box('CrB', OAK(), (0, s / 2, 0), (s, s, s), .04, 4, e); [box('CrS', WOOD(), (0, y, 0), (s + .08, .16, s + .08), .03, 4, e) for y in (.1, s - .1)]
def potted(x, y, z, c, s=1, e=None):
    lathe('Pot', flat('Terracotta', 'b8603c', .8), (x, y, z), [(0, 0), (.24 * s, 0), (.34 * s, .5 * s), (.4 * s, .5 * s), (.4 * s, .62 * s), (0, .6 * s)], 16, e); q = random.Random(x * 7 + z)
    for i in range(7): a = i * 2.4; r = .24 * s * (i > 0); ball('PF', flat('Fl' + c, c, .8), (x + r * math.sin(a), y + (.84 + .1 * (i % 2)) * s, z + r * math.cos(a)), .17 * s, e, sub=1)
    ball('PL', flat('PotLeaf', '4f7a46', .9), (x, y + .7 * s, z), .34 * s, e, (1, .7, 1), 2)
def awning(x, y, z, w, c, ry):
    e = empty('Aw', P(x, y, z), None, ry); n = 8
    for i in range(n): box('AwS', flat('Aw' + (c if i % 2 else 'f2e6cc'), c if i % 2 else 'f2e6cc', .9), (-w / 2 + (i + .5) * w / n, 0, 1.0), (w / n, .08, 2.3), .02, 2, e, rot=(24, 0, 0))

# ---------- the street down to the harbour, and the square with the clock in its paving ----------
begin()
plane('Ground', GROUND('cobble'), (0, 0, 22), 90, 100, 'y', 7); disc = lathe('FloorClock', mat('Floor_bigclock', tex='bigclock', rough=.75), (0, .05, 0), [(0, 0), (10.6, 0)], 72); uv = disc.data.uv_layers[0]
for l in disc.data.loops: v = disc.data.vertices[l.vertex_index].co; uv.data[l.index].uv = (.5 + v.x / 21.2, .5 + v.y / 21.2)
ring('ClockRim', BRASS(), (0, .05, 0), 10.65, .14, None, n=72)
for s in (1, -1): box('Pave', STONE(), (s * 6.6, .1, 39), (2.2, .24, 50), .05, 5)
HS = [(-1, 17, 'ochre', 11.5, 5, '2f5d62'), (1, 17.5, 'wine', 10.4, 4.6, 'e0b052'), (-1, 27, 'slate', 9.8, 4.4, 'b8452f'), (1, 27.6, 'moss', 11.8, 5.2, '7c3030'), (-1, 37, 'wine', 11.4, 5, '2f5d62'), (1, 37.4, 'ochre', 9.8, 4.4, '35507c'), (-1, 47, 'moss', 10.2, 4.8, 'e0b052'), (1, 47.4, 'slate', 11.6, 5.2, 'b8452f'), (-1, 57, 'ochre', 10.8, 4.6, '35507c'), (1, 57.4, 'wine', 10.4, 5, '2f5d62')]
for s, z, c, h_, r, d in HS: house(s * 11.2, z, -s * 90, c, 9, 7, h_, r, 'Town', door=d)
for s, z, c, h_, r, d in [(-1, 6, 'moss', 10.6, 4.8, '7c3030'), (1, 6.4, 'ochre', 11.4, 5, '2f5d62'), (-1, -4, 'ochre', 11.6, 5, '35507c'), (1, -3.6, 'slate', 10.2, 4.6, 'b8452f'), (-1, -14, 'wine', 10.4, 4.8, 'e0b052'), (1, -13.6, 'moss', 11.4, 5, '7c3030')]: house(s * 19.5, z, -s * 90, c, 9, 7, h_, r, 'Town', door=d)
TH = siding('slate'); box('Hall', TH, (0, 7, -26), (26, 14, 9), .05, 6); gable('HallR', 0, 14, -26, 26, 9, 6, TH)                                           # the town hall
for i in range(4): box('HStep', STONE(), (0, .18 + .32 * i, -18.2 - .6 * i), (14 - i, .36, 1.3), .04, 4)
for i in range(4): lathe('HCol', IVORY(), (-4.8 + 3.2 * i, 1.3, -20.4), [(.66, 0), (.66, .3), (.46, .5), (.42, 7.2), (.66, 7.5), (.66, 7.8), (0, 7.8)], 22)
box('HPorch', IVORY(), (0, 9.5, -20.9), (12.6, 1, 3), .06); gable('HPG', 0, 10, -20.9, 12.6, 3, 1.6, IVORY()); box('HPl', STONE(), (0, .7, -21), (12.6, 1.4, 2), .04, 4); box('HDoor', flat('Door35507c', '35507c', .5), (0, 4, -21.4), (3.4, 5.4, .2), .05)
for x in (-9.6, 9.6):
    for y in (4, 9.6): box('Dark', flat('PaneDark', '1c2438', .25), (x, y, -21.46), (2.6, 3.2, .1), 0); frame(x, y, -21.4, 2.6, 3.2); LIT['Town'].append(box('LitTown', GLOW(), (x, y, -21.42), (2.6, 3.2, .05), 0))
for x, z in ((-4.9, 13.5), (4.9, 13.5), (-5.9, 32), (5.9, 32), (-5.9, 52), (5.9, 52), (-12.4, -7), (12.4, -7), (-12.4, 8.6), (12.4, 8.6)): lampost(x, z)
for x, z, s in ((-13.6, 1.2, 1.05), (13.6, 1.6, .95), (-10.8, -14.6, 1.15), (10.8, -14.8, 1.1), (-6.9, 42, .8)): tree(x, z, s)
for x, z, s, c, ry in ((-7.4, 27, 1, 'b8452f', 90), (7.4, 37.4, -1, '35507c', -90), (-7.4, 47, 1, '2f5d62', 90)): awning(x + .25 * s, 5.3, z, 8, c, ry)
for x, z in ((-6.7, 22.4), (6.9, 41.9), (6.5, 43.3), (-6.9, 52.9)): barrel(x, z)
for x, z, s, r in ((6.7, 32.8, 1.5, -8), (-6.8, 33.2, 1.2, 20), (6.8, 53.4, 1.6, 9)): crate(x, z, s, r)
for i, (x, z) in enumerate([(-6.9, 29.4), (-6.9, 30.5), (6.9, 29.2), (6.9, 30.2), (-7, 19.2), (7, 19.6), (6.9, 47), (-6.9, 39.8)]): potted(x, .22, z, ('e0503f', 'f0c040', 'e890b0', 'f2f0ea')[i % 4], 1.15)
for i, (z, s) in enumerate([(17 + 2, -1), (27 - 2, -1), (37 + 2, -1), (37.4 - 2, 1), (47.4 + 2, 1), (27.6 - 2, 1)]): potted(s * 7.35, 5.72 + .25, z, ('e890b0', 'f0c040', 'e0503f')[i % 3], .9)
me = flat('LeafA', 'd9802e', .9); mb = flat('LeafB', 'b8502a', .9); mc = flat('LeafC', 'e6b04a', .9)
for i in range(330):                                                                         # fallen leaves
    a = rnd.uniform(0, TAU); r = rnd.uniform(5, 15); x, z = (r * math.cos(a), r * math.sin(a)) if i % 2 else (rnd.choice((1, -1)) * rnd.uniform(3, 7.2), rnd.uniform(13, 60)); box('Lf', (me, mb, mc)[i % 3], (x, .1 if abs(x) < 5.4 or z < 13 else .25, z), (rnd.uniform(.16, .3), .02, rnd.uniform(.12, .22)), 0, 1, rot=(rnd.uniform(-20, 20), rnd.uniform(0, 360), rnd.uniform(-14, 14)))
box('Quay', STONE(), (0, -1, 68), (90, 2.1, 8), .05, 5); plane('ViewSea', mat('Floor_water', tex='water', rough=.35, bump=.8), (0, -1.4, 130), 220, 120, 'y', 16)
for i in range(9): lathe('Bollard', IRON(), (-14 + 3.5 * i, 0, 70.8), [(.3, 0), (.22, .2), (.22, .8), (.36, .95), (.3, 1.15), (0, 1.2)], 12)
for x, z, c, r in ((-9, 80, 'b8452f', 12), (3, 84, '2f5d62', -8), (13, 79, 'e0b052', 20), (-20, 92, '35507c', 0)):
    e = empty('Boat', P(x, -1.3, z), None, r); lathe('Hull', flat('Hull' + c, c, .6), (0, 0, 0), [(0, 0), (1.6, .2), (2.3, 1.2), (2.5, 2), (2.3, 2), (2.0, 1.2), (0, 1.1)], 28, e).scale = (1, 2, 1); rod('Mast', WOOD(), (0, 1, 0), (0, 13, 0), .14, e); rod('Boom', WOOD(), (0, 3.6, 0), (0, 3.9, 4), .09, e); box('Furl', flat('Canvas', 'efe2c6', .95), (0, 4.0, 2), (.4, .5, 3.6), .15, 3, e); box('Cabin', IVORY(), (0, 2.4, -1.6), (1.9, 1.8, 2), .08, 3, e); [rod('Stay', IRON(), (0, 12.8, 0), (0, 2, q), .025, e, 4) for q in (4.8, -4.8)]
finish('Town')

# ---------- the family kitchen ----------
begin()
W = mat('Wall_Warm', tex='plaster_warm', rough=.95); T = mat('Wall_Dusk', tex='plaster_dusk', rough=.95); X, ZB, ZF, Y = 7, -6, 10, 9.5
plane('Floor', GROUND('floor'), (0, 0, 2), 14, 16, 'y', 6); wall(W, 'z', ZB, -X, X, 0, Y, (-3.4, 1.0, 3.4, 7.2)); wall(T, 'l', -X, ZB, ZF, 0, Y); wall(T, 'r', X, ZB, ZF, 0, Y, (-3.6, -.6, 0, 6.6)); wall(W, 'f', ZF, -X, X, 0, Y); plane('Ceil', mat('Wall_Ceil', 'e8dcc4', rough=.95), (0, Y, 2), 14, 16, 'y'); skirt(-X, X, ZB, ZF)
box('Pane', mat('View_Pane', '9fa09c', rough=1, glow=1), (-1.2, 5.3, ZB - .2), (4.4, 3.8, .05), 0); frame(-1.2, 5.3, ZB + .02, 4.4, 3.8)
for s in (1, -1): box('CurtK', KNITS[1], (-1.2 + s * 2.7, 5.2, ZB + .3), (.9, 4.6, .22), .1, 3, puff=.08)
rod('CRod', BRASS(), (-4.6, 7.7, ZB + .3), (2.2, 7.7, ZB + .3), .07, None)
for i in range(6): box('Beam', WOOD(), (0, 9.25, -4.8 + 2.8 * i), (14, .5, .6), .05, 5)
box('Dresser', OAK(), (4.6, 1.6, -5.2), (4, 3.2, 1.5), .05, 4); [box('DrD', WOOD(), (4.6 + q, 1.6, -4.42), (1.7, 2.5, .08), .04, 4) for q in (-.95, .95)]; [ball('DrK', BRASS(), (4.6 + q, 1.8, -4.33), .1, None, sub=1) for q in (-.25, .25)]
for y in (5, 6.5): box('Shelf', WOOD(), (4.6, y, -5.5), (4, .16, .9), .03, 4); [lathe('Jar', flat('Jar' + c, c, .4), (3.1 + .62 * i, y + .08, -5.5), [(0, 0), (.22, 0), (.24, .5), (.16, .6), (.18, .7), (0, .7)], 14) for i, c in enumerate(('c2506e', 'e0b052', '2f8086', 'efe2c6', 'b8603c', '4f7a46'))]
box('Stove', IRON(), (-5.6, 1.7, -4.6), (2.4, 3.4, 2.4), .08, 3); box('StoveDoor', mat('View_Ember', 'ff8a3c', rough=1, glow=1), (-5.6, 1.4, -3.38), (1.1, .7, .06), .02); rod('Flue', IRON(), (-5.6, 3.3, -5.2), (-5.6, 9.5, -5.2), .32, None, 14); lathe('Kettle', flat('Teal', '2f8086', .35), (-5.2, 3.4, -4.3), [(0, 0), (.5, 0), (.56, .3), (.4, .7), (.12, .8), (0, .95)], 20)
lathe('TblTop', OAK(), (0, 2.62, .2), [(0, 0), (2.5, 0), (2.56, .08), (2.5, .18), (0, .18)], 48); lathe('TblLeg', WOOD(), (0, 0, .2), [(1.1, 0), (1.0, .2), (.3, .5), (.26, 2.2), (.6, 2.62)], 24); plane('Rug', mat('Rug', tex='quilt', rough=1), (0, .02, .4), 8, 7, 'y')
for x in (-5.2, 5.6): box('Pic', WOOD(), (x, 6.3, ZB + .08), (1.4, 1.7, .1), .03) if x < 0 else None
rod('LCord', IRON(), (0, 9.4, .2), (0, 7.6, .2), .03, None, 6); lathe('LShade', KNITS[0], (0, 6.9, .2), [(.95, 0), (.9, .05), (.28, .72), (0, .74)], 28); LIT.setdefault('Bulb', []).append(ball('LitBulb', GLOW(), (0, 6.95, .2), .24, None, sub=2))
box('DoorF', IVORY(), (X - .02, 3.4, -3.7), (.3, 6.9, .22), .03); box('DoorF', IVORY(), (X - .02, 3.4, -.5), (.3, 6.9, .22), .03); box('DoorF', IVORY(), (X - .02, 6.75, -2.1), (.3, .28, 3.5), .03); box('DoorK', flat('Door2f5d62', '2f5d62', .6), (X + 1.4, 3.3, -3.55), (2.8, 6.5, .16), .04, 4); plane('HallW', T, (X + 3, 4.7, -2.1), 8, 9.5, '-x', 6); plane('HallF', GROUND('floor'), (X + 1.5, 0, -2.1), 3, 8, 'y', 6)
finish('Home')

# ---------- props ----------
e = prop('Scarf')                                                                            # one link of the scarf; hangs from its origin
for i in range(2): box(f'ScB{i}', KNITS[i], (0, -.19 - .36 * i, 0), (.62, .39, .17), .06, 2, e)
e = prop('ScarfEnd'); [box('ScF', KNITS[1], (-.24 + .12 * i, -.14, 0), (.08, .3, .1), .03, 2, e) for i in range(5)]
e = prop('Staff'); rod('St', BRASS(), (0, -2.6, 0), (0, 3.2, 0), .1, e, 12); [ring('StR', BRASS(), (q * .5, 3.75, 0), .42, .1, e, 'z') for q in (1, -1)]; ball('StC', BRASS(), (0, 3.4, 0), .22, e, sub=2); box('StT', BRASS(), (.28, -2.3, 0), (.5, .5, .16), .03, 1, e); box('StT', BRASS(), (-.28, -2.15, 0), (.5, .22, .16), .03, 1, e)
def hand(n, L, w):
    e = prop(n); m = flat('HandDark', '1d2530', .45, .3); pts = [(-w * .5, L * .16), (-w * .32, -L * .55), (-w * 1.35, -L * .66), (0, -L), (w * 1.35, -L * .66), (w * .32, -L * .55), (w * .5, L * .16)]; me = bpy.data.meshes.new(n)
    k = len(pts); me.from_pydata([P(x, y, z) for y in (.18, 0) for x, z in pts], [], [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)]); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); link(n + 'M', me, m, e, None, 30); ring(n + 'R', BRASS(), (0, .1, -L * .36), w * .5, .07, e)
hand('HandM', 8.6, .85); hand('HandH', 5.8, 1.15); e = prop('Hub'); lathe('HubM', BRASS(), (0, 0, 0), [(0, .5), (.6, .5), (.8, .34), (.86, 0)], 32, e)
e = prop('Cake')
for y, r, c in ((0, 1.0, 'f6e6c8'), (.55, .7, 'f2a8b4')): lathe('Ck', flat('Icing' + c, c, .6), (0, y + .08, 0), [(0, 0), (r, 0), (r, .45), (r - .08, .54), (0, .55)], 36, e); [ball('CkD', flat('IcingW', 'fffaf0', .6), (r * math.cos(i * TAU / 12), y + .62, r * math.sin(i * TAU / 12)), .1, e, sub=1) for i in range(12)]
lathe('CkP', IVORY(), (0, 0, 0), [(0, 0), (1.2, .02), (1.3, .1), (0, .1)], 36, e)
for i in range(3): a = i * TAU / 3; rod('Cd', KNITS[i % 2], (.32 * math.cos(a), 1.15, .32 * math.sin(a)), (.32 * math.cos(a), 1.6, .32 * math.sin(a)), .05, e, 8); ball('CdF', mat('View_Flame', 'ffc860', rough=1, glow=1), (.32 * math.cos(a), 1.74, .32 * math.sin(a)), .09, e, (.8, 1.5, .8), 2)
e = prop('Boat'); lathe('Bt', KNITS[1], (0, 0, 0), [(0, -.2), (.22, -.16), (.34, .1), (.3, .1), (0, .06)], 20, e).scale = (1, 1.8, 1); rod('BtM', WOOD(), (0, 0, 0), (0, 1.0, 0), .035, e, 6)
me = bpy.data.meshes.new('Sail'); me.from_pydata([P(0, .95, .03), P(0, .2, .03), P(0, .2, .55), P(.03, .95, .03), P(.03, .2, .03), P(.03, .2, .55)], [], [(0, 1, 2), (5, 4, 3)]); link('Sail', me, flat('Canvas', 'efe2c6', .95), e, None, 0)
e = prop('Camera'); box('CaB', flat('CamBlack', '24252c', .5), (0, 0, 0), (.86, .56, .34), .06, 1, e); box('CaT', METAL(), (0, .33, 0), (.5, .16, .3), .04, 1, e); lathe('CaL', METAL(), (0, 0, .16), [(.24, 0), (.24, .2), (.2, .22), (0, .16)], 24, e).rotation_euler.x = math.pi / 2
e = prop('Barrel'); barrel(0, 0, e, s=1.75); e = prop('FlowerPot'); potted(0, 0, 0, 'e890b0', 1.5, e)
e = prop('WaterCan'); lathe('Wc', flat('Teal', '2f8086', .35), (0, -1.1, 0), [(0, 0), (.42, 0), (.46, .1), (.4, .8), (.3, .84), (0, .84)], 24, e); ring('WcH', flat('Teal'), (0, -.28, 0), .3, .05, e, 'z'); rod('WcS', flat('Teal'), (0, -.9, .36), (0, -.2, 1.05), .07, e); ball('WcR', BRASS(), (0, -.18, 1.08), .15, e, sub=2)
e = prop('Chair'); box('ChS', OAK(), (0, 1.9, 0), (1.9, .2, 1.8), .05, 4, e); [box('ChL', WOOD(), (a * .8, .95, b * .75), (.18, 1.9, .18), .03, 4, e) for a in (1, -1) for b in (1, -1)]; [box('ChB', WOOD(), (a * .8, 3.1, -.8), (.18, 2.5, .18), .03, 4, e) for a in (1, -1)]; [box('ChR', OAK(), (0, y, -.8), (1.7, .34, .12), .04, 4, e) for y in (3.2, 4.0)]
e = prop('Bowl'); lathe('Bw', flat('Teal'), (0, 0, 0), [(0, .04), (.26, 0), (.5, .36), (.45, .36), (.2, .1), (0, .1)], 28, e); lathe('BwM', flat('Milk', 'f6efe0', .6), (0, .27, 0), [(0, 0), (.42, 0)], 24, e)
e = prop('Mug'); lathe('Mg', KNITS[1], (0, 0, 0), [(0, 0), (.2, 0), (.22, .46), (.18, .46), (.17, .06), (0, .06)], 20, e); ring('MgH', KNITS[1], (.26, .24, 0), .13, .035, e, 'z', 14)
e = prop('PartyHat'); lathe('Ph', flat('HatRed', 'e0503f', .7), (0, 0, 0), [(.42, 0), (0, 1.0)], 28, e); ball('PhP', flat('PetalGold', 'ffd060', .7), (0, 1.02, 0), .13, e, sub=2)
e = prop('Armchair'); AC = flat('ArmGreen', '3f6a5a', .95); box('AcS', AC, (0, 1.2, 0), (2.6, 1.3, 2.4), .2, 3, e, puff=.1); box('AcB', AC, (0, 3, -1.1), (2.8, 3.4, .7), .2, 3, e, puff=.12); [box('AcA', AC, (s * 1.6, 1.8, 0), (.7, 1.5, 2.4), .2, 3, e, puff=.08) for s in (1, -1)]
e = prop('Duster'); rod('DuH', WOOD(), (0, -.6, 0), (0, 1.3, 0), .05, e, 8); [box('DuB', flat('Straw', 'd9b060', .95), (-.3 + .15 * i, 1.7, 0), (.13, .9, .2), .04, 1, e, rot=(0, 0, (i - 2) * -5)) for i in range(5)]
export('harbour')
