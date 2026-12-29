"""Builds the sample short: living-room set plus three R6-style characters. Run: npm run short:model"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

# Dad: tall swept-back quiff with sideburns
h = character('Dad', (-1.95, 0, -4.25), 6, True); m = mat('HairDad', tex='hair_brown', rough=.5, bump=.6)
hair_cap('Dad_HairCap', m, h, lambda th: 1.0 - .52 * step(.85, 1.0, ang(th)) + .14 * step(1.45, 1.65, ang(th)) - .3 * step(1.8, 2.6, ang(th)), e=.1, grooves=20, depth=.07)
for i in range(9):
    x = -.52 + i * .13; k = 1 - abs(i - 3.4) / 6.5; z = math.sqrt(max(.05, .66 ** 2 - x * x)); j = rnd.uniform(-.03, .03)
    lock(f'Dad_Quiff{i}', m, h, [(x * 1.02, .98 + abs(x) * .06, z - .02), (x * 1.12, 1.2 + .1 * k, z + .1), (x * 1.2 + j, 1.4 + .16 * k + j, z - .2), (x * 1.12, 1.4 + .1 * k, -.2), (x * .9, 1.12, -.68)], .135, .15 + .04 * k, (.6, 1, .3), 10)
for s in (1, -1):
    for i in range(4):
        y = 1.24 - i * .15
        lock(f'Dad_Side{s}{i}', m, h, [H(s * (.92 + .05 * i), .64, y - .08), H(s * 1.3, .70, y), H(s * 1.95, .71, y - .02), H(s * 2.6, .67, y - .12), H(s * 3.0, .62, y - .2)], .15, .075, (.7, 1, .35), 10)
    lock(f'Dad_Burn{s}', m, h, [H(s * 1.12, .66, 1.0), H(s * 1.14, .69, .75), H(s * 1.1, .67, .44)], .12, .07, (1, 1, .55), 5)

# Mom: red hair, side-swept fringe, long face-framing locks and a spiky bun
h = character('Mom', (1.75, 0, -1.7), -20, True); m = mat('HairMom', tex='hair_red', rough=.45, bump=.6)
hair_cap('Mom_HairCap', m, h, lambda th: 1.02 - .74 * step(.95, 1.25, ang(th)) - .18 * step(1.6, 2.6, ang(th)), e=.12, grooves=18, depth=.08, crown=(-.1, -.15))
for i, (end, yend, w) in enumerate([(-1.15, .62, .2), (-.8, .7, .2), (.05, .92, .2), (.42, .84, .23), (.8, .66, .24), (1.12, .48, .22)]):
    lock(f'Mom_Fringe{i}', m, h, [(-.16, 1.36, -.1), (-.16 + .35 * math.sin(end), 1.36, .34), H(end * .8, .77, 1.12), H(end, .74, yend)], w, .11, (.5, 1, .12), 10)
for s in (1, -1):
    for i, (th, y1, w) in enumerate([(1.12, -.2, .19), (1.45, -.02, .2), (1.85, .05, .2)]):
        lock(f'Mom_Side{s}{i}', m, h, [H(s * th, .7, 1.14), H(s * th, .8, .82), H(s * (th + .06), .8, .4), H(s * (th - .06), .84 + .06 * (i == 0), y1)], w, .12, (.8, 1, .1), 10)
for i in range(7): th = math.pi + (i - 3) * .36; lock(f'Mom_Back{i}', m, h, [H(th, .7, .3), H(th, .78, .8), H(th, .66, 1.24), (0, 1.52, -.12)], .2, .1, (.6, 1, .5), 8)
lathe('Mom_BunCore', m, (-.02, 1.52, -.1), [(.02, -.2), (.24, -.14), (.3, .02), (.22, .16), (.02, .22)], 14, h, (3, 1))
for i in range(9):
    th = i * 2 * math.pi / 9 + .2; o = (-.02, 1.5, -.1); d = (math.sin(th), math.cos(th)); up = .34 + .08 * (i % 2)
    lock(f'Mom_Bun{i}', m, h, [(o[0] + d[0] * .12, o[1] - .16, o[2] + d[1] * .12), (o[0] + d[0] * .34, o[1] - .02, o[2] + d[1] * .34), (o[0] + d[0] * .33, o[1] + .2, o[2] + d[1] * .33), (o[0] + d[0] * .42, o[1] + up, o[2] + d[1] * .42)], .17, .1, (.7, 1, .25), 7, centre=o)

# Kid: auburn, combed over to one side, seen mostly from behind
h = character('Kid', (2.95, 0, 2.3), 194, False); m = mat('HairKid', tex='hair_auburn', rough=.45, bump=.6)
hair_cap('Kid_HairCap', m, h, lambda th: 1.0 - .46 * step(.8, 1.1, ang(th)) + .0 * th - .12 * step(1.9, 2.9, ang(th)), e=.13, grooves=24, depth=.07, crown=(.25, -.05), lift=lambda th, s: .07 * math.sin(math.pi * min(1, s * 1.2)))
for i in range(9):
    z = .58 - i * .15; r = math.sqrt(max(.04, .7 ** 2 - z * z))
    lock(f'Kid_Top{i}', m, h, [(r * .92, 1.02, z), (r * .75, 1.4 + .03 * (i % 2), z), (-r * .1, 1.5 + .05 * (i % 3), z + .03), (-r * .78, 1.42 + .05 * (i % 2), z + .04), (-r * 1.12, 1.16 + .1 * (i % 2), z)], .15, .14, (.7, 1, .12), 10)

# ================= set =================
# room shell: x -7.5..8, z -6..12, y 0..10.5
plane('Floor', mat('Floor', tex='floor', rough=.5, bump=.5), (.25, 0, 3), 15.5, 18, 'y', 9)
WALL = mat('Wall', tex='wall', rough=.95, bump=.3)
plane('WallL', WALL, (-7.5, 5.25, 3), 18, 10.5, 'x', 6)
plane('WallR', WALL, (8, 5.25, 3), 18, 10.5, '-x', 6)
c = plane('WallCeiling', mat('Ceiling', 'f1ead9', rough=.95), (.25, 10.5, 3), 15.5, 18, 'y')
wx0, wx1, wy0, wy1 = 3.7, 7.1, 3.3, 7.7        # window opening
for n, x0, x1, y0, y1 in (('A', -7.5, wx0, 0, 10.5), ('B', wx1, 8, 0, 10.5), ('C', wx0, wx1, 0, wy0), ('D', wx0, wx1, wy1, 10.5)): plane('WallB' + n, WALL, ((x0 + x1) / 2, (y0 + y1) / 2, -6), x1 - x0, y1 - y0, 'z', 6)
plane('View', mat('View', tex='view', rough=1, glow=.9), (5.4, 5.6, -8.2), 8, 8, 'z')
IV = mat('Ivory', tex='ivory', rough=.5)
for c, s in (((wx0 + .1, 5.5, -5.95), (.34, 4.7, .3)), ((wx1 - .1, 5.5, -5.95), (.34, 4.7, .3)), ((5.4, wy1, -5.95), (3.7, .36, .3)), ((5.4, wy0, -5.85), (3.9, .26, .55)), ((5.4, 5.5, -6), (.14, 4.4, .12)), ((5.4, 5.6, -6), (3.4, .14, .12))): box('WinFrame', IV, c, s, .04)
box('BaseB', IV, (.25, .28, -5.93), (15.5, .56, .14), .04); box('BaseL', IV, (-7.43, .28, 3), (.14, .56, 18), .04)
for s, x in ((-1, 3.35), (1, 7.45)):          # curtains
    n = 60; me = bpy.data.meshes.new('Curtain'); vs = [P(x + (i / n - .5) * 1.0, y, -5.55 + .11 * math.sin(i / n * 5 * 2 * math.pi)) for y in (8.35, .9) for i in range(n + 1)]
    me.from_pydata(vs, [], [(i + n + 1, i + n + 2, i + 1, i) for i in range(n)]); uv = me.uv_layers.new()
    for l in me.loops: j, i = divmod(l.vertex_index, n + 1); uv.data[l.index].uv = (i / n * .8, j * 3)
    link('Curtain', me, mat('Curtain', tex='curtain', rough=.95, bump=.4), None, None, 0)
box('CurtainRod', mat('Black', '121214', rough=.4), (5.4, 8.35, -5.55), (5.4, .1, .1), .045)
box('Rug', mat('Rug', tex='rug', rough=1, bump=1), (-1.6, .04, .1), (7.6, .09, 5.6), .03, 2.4)

# sofa
sx, sw = -1.55, 7.6
box('SofaBase', SOFA(), (sx, .5, -4.35), (sw, .72, 2.9), .08, 2.5)
box('SofaBack', SOFA(), (sx, 1.95, -5.45), (sw, 2.7, .7), .16, 2.5, seg=5)
for s in (1, -1): box('SofaArm', SOFA(), (sx + s * (sw / 2 - .35), 1.1, -4.3), (.72, 1.95, 3.05), .16, 2.5, seg=5)
for i in range(2): box('SofaSeat', SOFA(), (sx + (i - .5) * 3.06, 1.02, -4.05), (3.0, .5, 2.4), 0, 2.5, puff=.07); box('SofaCush', SOFA(), (sx + (i - .5) * 3.06, 2.15, -5.0), (2.95, 1.7, .55), 0, 2.5, puff=.16)
box('Pillow', mat('Mustard', tex='shade', rough=.95), (-4.35, 1.95, -4.6), (1.25, 1.2, .3), 0, 2, puff=.2, rot=(-14, 24, 6))
for x in (-4.9, 1.8):
    for z in (-3.2, -5.5): box('SofaFoot', WOOD(), (x, .08, z), (.3, .16, .3), .03)

# Mom's armchair, angled with her
e = empty('Armchair', P(1.75, 0, -1.7), None, -20); AC = mat('Armchair', tex='curtain', rough=.95, bump=.8)
box('ACBase', AC, (0, .55, .1), (2.5, .7, 2.3), .1, 2.5, e, seg=4); box('ACSeat', AC, (0, .97, .2), (2.3, .42, 2.0), 0, 2.5, e, puff=.05)
box('ACBack', AC, (0, 1.95, -.85), (2.5, 2.4, .55), .2, 2.5, e, seg=5, rot=(-5, 0, 0))
for sx_ in (1, -1):
    box('ACArm', WOOD(), (sx_ * 1.42, 1.42, .1), (.34, .18, 2.3), .06, 3, e)
    for z in (-.8, 1.05): box('ACLeg', WOOD(), (sx_ * 1.42, .68, z), (.24, 1.36, .24), .04, 3, e)

# coffee table, clipboard, mug, books
tx, tz = -2.35, -.2
box('TableTop', WOOD(), (tx, 1.42, tz), (4.0, .2, 2.1), .04, 3.4); box('TableApron', WOOD(), (tx, 1.2, tz), (3.6, .26, 1.7), .03)
for x in (-1.72, 1.72):
    for z in (-.8, .8): box('TableLeg', WOOD(), (tx + x, .7, tz + z), (.32, 1.3, .32), .03, 3)
e = empty('Clipboard', P(-1.45, 1.53, .2), None, 18)
box('ClipBoard', WOOD(), (0, .02, 0), (.8, .04, 1.05), .015, 3, e); box('Paper', mat('Paper', 'f7f4ea', rough=.9), (0, .05, .03), (.7, .02, .92), 0, 1, e); box('Clip', mat('Metal', 'b9bcc2', rough=.3, metal=.7), (0, .08, -.47), (.3, .06, .12), .02, 1, e)
for i in range(6): box('Ink', mat('Ink', '3a3a44', rough=.9), (-.04 - .05 * (i % 3), .063, -.26 + i * .11), (.5 - .1 * (i % 3), .004, .028), 0, 1, e)
e = empty('Books', P(-3.4, 1.52, -.35), None, -14)
for i, (c, w) in enumerate((('2f6db3', 1.05), ('d9a52a', .95), ('b8362f', .85))):
    box('Book', mat('Book' + c, c, rough=.6), (0, .09 + i * .16, 0), (w, .15, .74), .02, 1, e); box('Pages', mat('Paper'), (.02, .09 + i * .16, .02), (w - .03, .11, .73), 0, 1, e)
lathe('Mug', mat('MugRed', 'd8402c', rough=.3), (-2.45, 1.52, .45), [(0, 0), (.19, 0), (.21, .03), (.21, .42), (.2, .44), (.18, .42), (.18, .1), (0, .1)], 32)
bpy.ops.mesh.primitive_torus_add(major_radius=.12, minor_radius=.032, location=P(-2.24, 1.74, .45), rotation=(math.pi / 2, 0, 0), major_segments=24, minor_segments=10)
o = bpy.context.object; o.name = 'MugHandle'; o.data.materials.append(mat('MugRed')); o.data.shade_smooth()

# floor lamp
box('LampPole', mat('Black'), (-6.1, 2.7, -4.9), (.2, 5.2, .2), .03); box('LampFoot', mat('Black'), (-6.1, .08, -4.9), (1.2, .16, 1.2), .04)
box('LampShade', mat('Shade', tex='shade', rough=.95, glow=.45), (-6.1, 5.75, -4.9), (1.75, 1.35, 1.75), .05, 2.5, spin=True)
# framed picture
px, py, pw, ph = -.15, 7.15, 3.1, 2.15
plane('Picture', mat('Picture', tex='picture', rough=.8), (px, py, -5.86), pw, ph, 'z')
for c, s in (((px, py + ph / 2 + .1, -5.86), (pw + .56, .3, .24)), ((px, py - ph / 2 - .1, -5.86), (pw + .56, .3, .24)), ((px - pw / 2 - .1, py, -5.86), (.3, ph, .24)), ((px + pw / 2 + .1, py, -5.86), (.3, ph, .24))): box('Frame', WOOD(), c, s, .035, 2)
# plant beside the sofa
lathe('Pot', mat('Pot', 'c8683c', rough=.8), (3.3, 0, -5.0), [(0, 0), (.45, 0), (.62, .95), (.7, .95), (.7, 1.15), (.58, 1.15), (.56, 1.0), (0, 1.0)], 28)
LEAF = mat('Leaf', tex='leaf', rough=.6)
for i in range(13):
    a = i * 2.4; r = .7 + .5 * (i % 3) / 2; y = 3.3 - .1 * i; c = (3.3, -5.0)
    lock(f'Leaf{i}', LEAF, None, [(c[0], 1.0, c[1]), (c[0] + math.sin(a) * r * .35, y * .75, c[1] + math.cos(a) * r * .3), (c[0] + math.sin(a) * r * .9, y, c[1] + math.cos(a) * r * .5), (c[0] + math.sin(a) * r * 1.35, y - .45, c[1] + math.cos(a) * r * .6)], .26, .04, (.12, 1, .03), 9, centre=(c[0], 0, c[1]))
# wooden dining chair in the foreground
e = empty('Chair', P(3.75, 0, 5.3), None, 58)
box('ChSeat', WOOD(), (0, 2.0, 0), (2.1, .2, 2.0), .04, 3, e); box('ChBack', WOOD(), (0, 3.1, -.92), (2.1, 2.2, .2), .04, 3, e)
for x in (-.9, .9):
    for z in (-.88, .85): box('ChLeg', WOOD(), (x, .98, z), (.24, 1.94, .24), .03, 3, e)

for ob in scene.objects:                       # keep the glb small: share identical boxes' data where possible
    if ob.type == 'MESH' and not ob.data.uv_layers: ob.data.uv_layers.new()
for im in bpy.data.images: im.pack()
bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/blender/short.blend', compress=True)
bpy.ops.export_scene.gltf(filepath=f'{ROOT}/web/models/short.glb', export_format='GLB', export_apply=True, export_animations=False, export_yup=True, export_image_format='AUTO')
print('SHORT OK', len(scene.objects), 'objects', sum(len(o.data.polygons) for o in scene.objects if o.type == 'MESH'), 'faces')
