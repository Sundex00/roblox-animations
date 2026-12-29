"""Builds the original cast on a plain studio backdrop. Run: npm run cast:model"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
hx = lambda c: '%02x%02x%02x' % c
NECK = (.5, .22, .44, .3)                      # taller, wider neck: no gap when a head tilts back
def person(name, x, skin): return character(name, (x, 0, 0), 0, skin=hx(skin), neck=NECK)
def hairmat(n, r=.5): return mat(n, tex=n, rough=r, bump=.35)
gap = 4.1; X = lambda i: (i - 2.5) * gap

# Remy: messy sandy mop with a cowlick
h = person('Remy', X(2), (250, 208, 166)); m = hairmat('hair_sand')
hair_cap('Remy_HairCap', m, h, lambda th: 1.0 - .42 * step(.8, 1.1, ang(th)) - .28 * step(1.7, 2.6, ang(th)), e=.1, grooves=9, depth=.03)
for i, (a, y1, w) in enumerate([(-.98, .66, .2), (-.62, .8, .22), (-.2, .84, .22), (.22, .9, .2), (.6, .8, .22), (.98, .64, .2)]):
    lock(f'Remy_Fringe{i}', m, h, [(a * .25 + .1, 1.33, -.15), H(a * .75 + .1, .56, 1.34), H(a * .95, .76, 1.08), H(a - .06, .73, y1)], w, .13, (.6, 1, .1), 10)
for ring, (n, r0, r1, y0, y1) in enumerate([(9, .2, .72, 1.34, 1.13), (7, .06, .56, 1.42, 1.33), (4, .0, .36, 1.47, 1.45)]):   # overlapping layers from the crown
    for i in range(n):
        th = i * 2 * math.pi / n + ring * .5; k = .05 * (i % 2)
        lock(f'Remy_Top{ring}{i}', m, h, [(r0 * math.sin(th), y0, r0 * math.cos(th) - .06), ((r0 + r1) / 2 * math.sin(th), y0 + .07 + k, (r0 + r1) / 2 * math.cos(th) - .06), (r1 * math.sin(th + .12), y1 + .04 + k, r1 * math.cos(th + .12) - .04), ((r1 + .14) * math.sin(th + .25), y1 - .06 + 2 * k, (r1 + .14) * math.cos(th + .25) - .04)], .25 - .03 * ring, .13, (.75, 1, .1), 8)
for i in range(9):
    th = math.pi + (i - 4) * .42; lock(f'Remy_Back{i}', m, h, [H(th, .6, 1.15), H(th, .76, .85), H(th, .74, .5), H(th + .05, .8, .22 + .08 * (i % 2))], .2, .1, (.8, 1, .08), 8)
lock('Remy_Cowlick', m, h, [(.08, 1.3, -.25), (.16, 1.62, -.3), (.34, 1.74, -.28), (.5, 1.62, -.24)], .11, .08, (.9, 1, .04), 10)

# Ivy: long straight hair, blunt fringe, one pink streak, heart clip
h = person('Ivy', X(3), (252, 222, 196)); m = hairmat('hair_night', .38); pk = hairmat('hair_pink', .4)
hair_cap('Ivy_HairCap', m, h, lambda th: .98 - .7 * step(.9, 1.15, ang(th)) - .2 * step(1.7, 2.4, ang(th)), e=.12, grooves=7, depth=.025)
for i in range(7):
    a = (i - 3) * .29; lock(f'Ivy_Fringe{i}', m, h, [(a * .3, 1.36, .05), H(a * .9, .6, 1.33), H(a, .77, 1.1), H(a, .72, .865 - .02 * (i % 2))], .15, .1, (.7, 1, .82), 9)
for s in (1, -1):
    for i, (th, x, z, y1, w) in enumerate([(1.0, .62, .6, -.95, .2), (1.3, .8, .58, -.7, .22), (1.65, .92, .5, -.35, .22)]):
        lock(f'Ivy_Side{s}{i}', pk if s == 1 and i == 1 else m, h, [H(s * th, .62, 1.24), H(s * th, .8, .85), H(s * th, .8, .35), (s * x, -.05, z + .02), (s * x * .96, -.45, z), (s * x * .9, y1, z)], w, .09, (.85, 1, .42), 14)
for i in range(9):
    th = math.pi + (i - 4) * .36; x = math.sin(th) * .9; lock(f'Ivy_Back{i}', m, h, [H(th, .6, 1.24), H(th, .8, .8), H(th, .82, .3), (x, -.2, min(-.62, math.cos(th) * .8)), (x * 1.02, -.8, -.66), (x * .98, -1.3 + .08 * (i % 2), -.66)], .21, .11, (.8, 1, .35), 14)
e = empty('Ivy_Clip', P(*H(-.98, .84, 1.0)), h, -56); PIN = mat('PinkGloss', 'ff4f8f', rough=.25)
me = bpy.data.meshes.new('Heart'); pts = [(.17 * math.sin(t) ** 3, .17 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16) for t in (2 * math.pi * k / 40 for k in range(40))]
me.from_pydata([P(x, y, z) for z in (-.03, .05) for x, y in pts] + [P(0, .02, .1)], [], [(k, (k + 1) % 40, 40 + (k + 1) % 40, 40 + k) for k in range(40)] + [(40 + k, 40 + (k + 1) % 40, 80) for k in range(40)]); link('Ivy_ClipGeo', me, PIN, e, None, 50)

# Bram: bleached high-top
h = person('Bram', X(1), (138, 86, 54)); m = mat('Curls', 'ecdcb4', rough=.85); dk = mat('Fade', '3a2418', rough=.95)
hair_cap('Bram_Fade', dk, h, lambda th: 1.0 - .36 * step(.85, .95, ang(th)) - .2 * step(1.6, 2.4, ang(th)), e=.03, grooves=0, depth=0)
lathe('Bram_Core', m, (0, 0, 0), [(.58, .97), (.64, 1.05), (.66, 1.5), (.56, 1.62), (0, 1.66)], 28, h, (3, 1))
def curl(i, c, r):
    r *= rnd.uniform(.8, 1.45); c = [v + rnd.uniform(-.055, .055) for v in c]                                # chunky uneven knobs of hair
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=r, location=P(*c)); o = bpy.context.object; o.name = f'Bram_Curl{i}'; o.parent = h; o.data.materials.append(m); o.data.shade_smooth()
n = 0
for j in range(4):
    for i in range(15): th = (i + .5 * (j % 2)) * 2 * math.pi / 15; curl(n, H(th, .6 + .02 * j, 1.05 + j * .165), .15 + .012 * (n * 7 % 3)); n += 1
for r, q in ((.42, 10), (.22, 6), (0, 1)):
    for i in range(q): curl(n, H(i * 2 * math.pi / q + r, r, 1.63), .15 + .012 * (n * 7 % 3)); n += 1
box('Bram_Brow', mat('Tape', 'f1e6cc', rough=.9), (.3, .9, .585), (.24, .075, .05), .02, 1, h, rot=(0, 26, -14))

# Holt: bald crown, grey side hair, moustache, round glasses, clipboard
h = person('Holt', X(0), (232, 184, 144)); m = hairmat('hair_grey', .6); gold = mat('Gold', 'e0b050', rough=.3, metal=.7)
for s in (1, -1):
    for i in range(3): y = .98 - i * .17; lock(f'Holt_Side{s}{i}', m, h, [H(s * 1.3, .62, y - .02), H(s * 1.7, .72, y + .03), H(s * 2.4, .73, y), H(s * 3.05, .68, y - .06)], .13, .1, (.6, 1, .6), 10)
    lock(f'Holt_Tache{s}', m, h, [H(0, .66, .545), H(s * .2, .7, .56), H(s * .42, .7, .5), H(s * .6, .7, .56)], .085, .09, (.8, 1, .05), 9)
    lock(f'Holt_Brow{s}', m, h, [H(s * .12, .64, .86), H(s * .34, .67, .92), H(s * .52, .64, .86)], .05, .06, (.8, 1, .3), 7)
    bpy.ops.mesh.primitive_torus_add(major_radius=.15, minor_radius=.02, location=(0, 0, 0), major_segments=40, minor_segments=8)
    o = bpy.context.object; o.name = f'Holt_Lens{s}'; o.parent = h; o.location = P(*H(s * .315, .665, .69)); o.rotation_euler = (math.pi / 2, 0, s * .3); o.data.materials.append(gold); o.data.shade_smooth()
box('Holt_Bridge', gold, (0, .7, .655), (.12, .03, .03), .01, 1, h)
arm = bpy.data.objects['Holt_LeftArm']; e = empty('Holt_Clip', P(-.28, -1.45, .62), arm); e.rotation_euler = [math.radians(v) for v in (62, 0, 0)]
box('Holt_Board', mat('Board', '8a5a34', rough=.7), (0, 0, 0), (1.0, 1.3, .06), .02, 3, e); box('Holt_Paper', mat('Paper', 'f7f4ea', rough=.9), (0, -.04, .045), (.86, 1.1, .02), 0, 1, e); box('Holt_ClipTop', mat('Metal', 'b9bcc2', rough=.3, metal=.7), (0, .58, .07), (.4, .12, .06), .02, 1, e)

# Agent: smooth helmet and mirrored visor
h = person('Agent', X(5), (22, 24, 29)); hm = mat('Helmet', '25282f', rough=.42); vz = mat('Visor', '701418', rough=.12, metal=.35)
lathe('Agent_Helmet', hm, (0, 0, 0), [(.66, .3), (.76, .3), (.78, .5), (.78, .98), (.72, 1.2), (.56, 1.34), (.3, 1.41), (0, 1.42)], 48, h)
def patch(name, m, r, a, y0, y1, bulge):
    N, K = 32, 8; vs = [P((r + bulge * math.sin(math.pi * k / K)) * math.sin(-a + 2 * a * i / N), y0 + (y1 - y0) * k / K, (r + bulge * math.sin(math.pi * k / K)) * math.cos(-a + 2 * a * i / N)) for k in range(K + 1) for i in range(N + 1)]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], [(k * (N + 1) + i, k * (N + 1) + i + 1, (k + 1) * (N + 1) + i + 1, (k + 1) * (N + 1) + i) for k in range(K) for i in range(N)]); return link(name, me, m, h, None, 60)
patch('Agent_VisorRim', mat('Black', '0c0c0e', rough=.5), .775, 1.22, .42, 1.0, .03); patch('Agent_Visor', vz, .79, 1.12, .48, .94, .045)

# Pia: two buns and a swept fringe
h = person('Pia', X(4), (212, 154, 106)); m = hairmat('hair_cocoa')
hair_cap('Pia_HairCap', m, h, lambda th: 1.0 - .4 * step(.85, 1.1, ang(th)) - .3 * step(1.6, 2.5, ang(th)), e=.09, grooves=9, depth=.03)
for i, (a, y1) in enumerate([(-1.05, .6), (-.7, .8), (-.3, .9), (.12, .93), (.55, .86), (.95, .66)]): lock(f'Pia_Fringe{i}', m, h, [(-.25, 1.33, .0), H(a * .6 - .25, .6, 1.33), H(a, .76, 1.1), H(a + .06, .72, y1)], .19, .11, (.6, 1, .12), 10)
for s in (1, -1):
    lathe(f'Pia_Bun{s}', m, (s * .52, 1.42, -.12), [(0, -.3), (.2, -.25), (.32, -.08), (.33, .08), (.2, .26), (0, .31)], 20, h, (3, 1)); lathe(f'Pia_Tie{s}', mat('Tie', 'f0b22e', rough=.6), (s * .47, 1.2, -.11), [(.24, 0), (.27, .04), (.24, .09)], 20, h)
    lock(f'Pia_Wisp{s}', m, h, [H(s * 1.1, .7, 1.0), H(s * 1.12, .76, .7), H(s * 1.06, .74, .3), H(s * .98, .76, .12)], .1, .07, (.9, 1, .06), 9)

# studio backdrop: floor curving up into a wall
prof = [(18, 0), (-3, 0)] + [(-3 - 4 * math.sin(a), 4 - 4 * math.cos(a)) for a in (k / 12 * math.pi / 2 for k in range(1, 13))] + [(-7, 22)]
me = bpy.data.meshes.new('Studio'); n = len(prof); me.from_pydata([P(x, y, z) for x in (-45, 45) for z, y in prof], [], [(i, n + i, n + i + 1, i + 1) for i in range(n - 1)]); link('Studio', me, mat('Studio', '8fb9cc', rough=1), None, None, 80)

for ob in scene.objects:
    if ob.type == 'MESH' and not ob.data.uv_layers: ob.data.uv_layers.new()
for im in bpy.data.images: im.pack()
bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/blender/cast.blend', compress=True)
bpy.ops.export_scene.gltf(filepath=f'{ROOT}/web/models/cast.glb', export_format='GLB', export_apply=True, export_animations=False, export_yup=True, export_image_format='AUTO')
print('CAST OK', len(scene.objects), 'objects')
