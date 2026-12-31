"""The small-town cast. Imported by build_town.py."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
SK = dict(wren='f6cdaa', nell='f8d4b6', briggs='c48e68', otis='ecbe98', tam='784e36', ruth='fad8be', gus='deaa7e')
def person(name, x): return character(name, (x, 0, 0), 0, skin=SK[name.lower()], neck=(.5, .22, .44, .3))
def hairmat(n, r=.55): return mat(n, tex=n, rough=r, bump=.35)
def flat(n, c, r=.85, metal=0): return mat(n, c, rough=r, metal=metal)
def ball(name, m, c, r, parent, s=(1, 1, 1), sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=P(*c)); o = bpy.context.object; o.name = name; o.scale = (s[0], s[2], s[1]); o.parent = parent; o.data.materials.append(m); o.data.shade_smooth(); return o
def brim(name, m, parent, r0, r1, a, y0, y1, th=.05):
    """Curved peak of a cap: a sector reaching out from the front."""
    N = 24; vs = []
    for t in (0, th):
        for i in range(N + 1):
            u = -a + 2 * a * i / N; k = math.cos(u / a * math.pi / 2) ** .6; r = r0 + (r1 - r0) * k; vs += [P(r0 * math.sin(u), y0 - t, r0 * math.cos(u)), P(r * math.sin(u), y0 + (y1 - y0) * k - t, r * math.cos(u))]
    m2 = 2 * (N + 1); f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(N)]; f += [tuple(m2 + v for v in q[::-1]) for q in f]; f += [(2 * i + 1, m2 + 2 * i + 1, m2 + 2 * i + 3, 2 * i + 3) for i in range(N)]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], f); return link(name, me, m, parent, None, 50)

# Wren: thick bed-hair pushed to one side, tufts sticking out by the ears
h = person('Wren', 0); m = hairmat('hair_umber'); b = mat('wren_b_Outfit', tex='wren_b', rough=.82)
bpy.data.objects['Wren_RightLegGeo'].data.materials[0] = b
hair_cap('Wren_Cap', m, h, lambda th: 1.0 - .5 * step(.85, 1.15, ang(th)) - .22 * step(1.7, 2.6, ang(th)), e=.12, grooves=7, depth=.03)
for i, (a, y1, w) in enumerate([(-1.0, .52, .24), (-.62, .7, .27), (-.18, .84, .27), (.28, .96, .25), (.7, .98, .22)]):      # one heavy sweep across the brow
    lock(f'Wren_F{i}', m, h, [(.5, 1.36, -.1), H(a * .5 + .42, .62, 1.42), H(a + .2, .84, 1.2), H(a - .1, .76, y1)], w, .16, (.6, 1, .12), 10)
for i, (x, z, dx, dz, up) in enumerate([(.15, .15, -.6, .28, .2), (.2, -.15, -.72, -.05, .24), (.2, -.4, -.55, -.42, .14), (.3, .1, .4, .2, .1), (.3, -.2, .44, -.1, .1), (.1, -.45, .28, -.4, .06), (.1, -.3, -.15, .1, .3)]):
    lock(f'Wren_T{i}', m, h, [(x, 1.32, z), (x + dx * .45, 1.42 + up, z + dz * .5), (x + dx, 1.28 + up * .6, z + dz), (x + dx * 1.25, 1.12 + up, z + dz * 1.3)], .27, .15, (.7, 1, .06), 9)
for s in (1, -1):
    for i, (th, y, o) in enumerate([(1.25, .72, 1.0), (1.7, .5, 1.04), (2.15, .36, 1.0)]): lock(f'Wren_S{s}{i}', m, h, [H(s * th, .64, 1.15), H(s * th, .8, .9), H(s * th, .8, y), H(s * (th + .1), o, y - .1 + .06 * i)], .2, .12, (.85, 1, .05), 9)
for i in range(5): th = math.pi + (i - 2) * .42; lock(f'Wren_B{i}', m, h, [H(th, .62, 1.2), H(th, .82, .8), H(th, .8, .35), H(th, .86, .16 + .06 * (i % 2))], .24, .12, (.8, 1, .06), 9)
t = bpy.data.objects['Wren_Torso']; box('Wren_Hood', flat('HoodGrey', '92969f', .9), (0, 1.86, -.58), (1.5, .62, .42), .2, 2, t, seg=5, rot=(-12, 0, 0))

# Nell: copper hair, centre parting, low bun, small earrings
h = person('Nell', 5); m = hairmat('hair_copper', .45)
hair_cap('Nell_Cap', m, h, lambda th: 1.02 - .5 * step(.55, 1.2, ang(th)) - .2 * step(1.7, 2.5, ang(th)), e=.09, grooves=7, depth=.025)
for s in (1, -1):
    for i, (a, y1, w) in enumerate([(.3, 1.0, .2), (.72, .8, .22), (1.12, .52, .2)]): lock(f'Nell_F{s}{i}', m, h, [(0, 1.31, .22 - .1 * i), H(s * (a * .55), .62, 1.32), H(s * a, .75, 1.12), H(s * (a + .42), .74, y1)], w, .11, (.5, 1, .3), 10)
    lock(f'Nell_W{s}', m, h, [H(s * .95, .7, 1.0), H(s * 1.05, .76, .7), H(s * 1.0, .78, .35), H(s * .9, .74, .14)], .075, .06, (.8, 1, .05), 9); ball(f'Nell_Ear{s}', flat('Pearl', 'fff4e4', .25), H(s * 1.62, .66, .36), .06, h)
lathe('Nell_Bun', m, (0, .52, -.86), [(0, -.32), (.2, -.27), (.34, -.08), (.34, .1), (.2, .28), (0, .33)], 22, h, (3, 1)); lathe('Nell_Band', flat('BandTeal', '2f8f96', .6), (0, .72, -.7), [(.2, -.05), (.25, 0), (.2, .05)], 20, h)

# Briggs: peaked patrol cap, short dark sides, heavy brows
h = person('Briggs', 10); m = flat('BriggsHair', '2a1c18', .95); cap = flat('CapNavy', '262f4c', .75)
hair_cap('Briggs_Hair', m, h, lambda th: 1.0 - .3 * step(.8, 1.0, ang(th)) - .3 * step(1.5, 2.2, ang(th)), e=.04, grooves=0, depth=0)
lathe('Briggs_CapBand', flat('CapBand', '14161f', .6), (0, 0, 0), [(.7, .88), (.72, .9), (.72, 1.08), (.7, 1.1)], 44, h); lathe('Briggs_CapTop', cap, (0, 0, -.03), [(.7, 1.06), (.88, 1.24), (.97, 1.34), (.95, 1.42), (.6, 1.5), (0, 1.52)], 44, h)
brim('Briggs_Peak', flat('Patent', '0d0e13', .2), h, .7, 1.04, 1.15, .94, .8); lathe('Briggs_Badge', flat('Brass', 'e8b85a', .3, .5), (0, 1.2, .84), [(0, -.12), (.12, 0), (0, .12)], 5, h)
for s in (1, -1): lock(f'Briggs_Brow{s}', m, h, [H(s * .12, .635, .8), H(s * .33, .65, .85), H(s * .52, .635, .78)], .055, .05, (.9, 1, .5), 6)

# Otis: wheat curls under his hat, big moustache (the hat is a prop: it gets left behind)
h = person('Otis', 15); m = hairmat('hair_wheat', .6)
hair_cap('Otis_Cap', m, h, lambda th: 1.0 - .42 * step(.8, 1.05, ang(th)) - .2 * step(1.6, 2.4, ang(th)), e=.06, grooves=12, depth=.03)
for s in (1, -1): lock(f'Otis_Tache{s}', m, h, [H(0, .66, .56), H(s * .2, .7, .58), H(s * .4, .7, .53), H(s * .58, .7, .62)], .08, .08, (.85, 1, .05), 9)
for i in range(9): th = math.pi + (i - 4) * .5; ball(f'Otis_C{i}', m, H(th, .64, .72 + .08 * (i % 2)), .15, h, sub=2)

# neighbours: Tam (short twists), Ruth (silver bob), Gus (rain hat)
h = person('Tam', 20); m = flat('TwistDark', '1c1618', .95); hair_cap('Tam_Cap', m, h, lambda th: 1.0 - .36 * step(.85, 1.0, ang(th)) - .22 * step(1.6, 2.4, ang(th)), e=.05, grooves=0, depth=0)
for r, y, q in ((.6, 1.05, 12), (.46, 1.26, 9), (.22, 1.34, 5)):
    for i in range(q): th = i * 2 * math.pi / q + r; lathe(f'Tam_K{q}{i}', m, H(th, r, y), [(0, -.12), (.12, -.05), (.11, .1), (.05, .22), (0, .25)], 9, h)
h = person('Ruth', 25); m = hairmat('hair_silver', .6); hair_cap('Ruth_Cap', m, h, lambda th: 1.0 - .72 * step(.85, 1.05, ang(th)), e=.13, grooves=6, depth=.02)
for i, (a, w) in enumerate([(-.72, .24), (-.3, .24), (.12, .24), (.54, .24)]): lock(f'Ruth_F{i}', m, h, [(-.1, 1.36, 0), H(a * .8, .62, 1.36), H(a, .78, 1.14), H(a + .05, .73, .9)], w, .11, (.7, 1, .7), 8)
for i in range(13): th = 1.0 + i * (2 * math.pi - 2) / 12; lock(f'Ruth_B{i}', m, h, [H(th, .62, 1.24), H(th, .84, .8), H(th, .86, .35), H(th - .05 * (1 if th > math.pi else -1), .74, .06)], .23, .12, (.85, 1, .6), 9)
h = person('Gus', 30); m = hairmat('hair_umber'); y = flat('RainYellow', 'f0c042', .5)
hair_cap('Gus_Hair', m, h, lambda th: .95 - .35 * step(.8, 1.0, ang(th)), e=.05, grooves=9, depth=.03); lathe('Gus_Hat', y, (0, 0, 0), [(1.12, .7), (1.14, .73), (.76, .98), (.72, 1.2), (.55, 1.42), (0, 1.5), ], 44, h); lathe('Gus_HatIn', y, (0, 0, 0), [(.66, .95), (1.12, .69)], 44, h)

# Hollow: the one who waves. Taller and thinner than anyone, with no face at all
k = mat('HollowBlack', '050507', rough=1); root = empty('Hollow', P(35, 0, 0)); LEG, TOR, ARM = 3.7, 2.7, 3.9
def taper(name, parent, a, b, w0, w1, d0, d1, n=26):
    """Smooth tapering limb from a to b along y, round in section."""
    vs = []; N = 18
    for j in range(n + 1):
        q = .5 - .5 * math.cos(math.pi * j / n); L = abs(b - a); cap = min(.45, (w0 + w1) / 4 / L); t = q; e = min(t, 1 - t); c = math.sqrt(max(0, 1 - max(0, 1 - e / cap) ** 2)); y = a + (b - a) * t
        for i in range(N): u = 2 * math.pi * i / N; vs.append(P((w0 + (w1 - w0) * t) / 2 * c * math.sin(u), y, (d0 + (d1 - d0) * t) / 2 * c * math.cos(u)))
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i) for j in range(n) for i in range(N)]); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); return link(name, me, k, parent, None, 0)
tor = empty('Hollow_Torso', P(0, LEG, 0), root); taper('Hollow_TorsoGeo', tor, -.3, TOR + .08, .86, 1.42, .5, .56)
for s, side in ((1, 'Left'), (-1, 'Right')):
    a = empty(f'Hollow_{side}Arm', P(s * .62, TOR - .34, 0), tor); taper(f'Hollow_{side}ArmGeo', a, .2, -ARM, .44, .24, .4, .22)
    for f in range(4): o = taper(f'Hollow_Fg{side}{f}', a, 0, -.95 + .12 * abs(f - 1.5), .1, .05, .1, .05, 6); o.location = P((f - 1.5) * .085, -ARM + .12, 0); o.rotation_euler.y = -(f - 1.5) * .16
    l = empty(f'Hollow_{side}Leg', P(s * .3, LEG, 0), root); taper(f'Hollow_{side}LegGeo', l, .25, -LEG, .52, .3, .48, .32)
h = empty('Hollow_Head', P(0, TOR - .1, 0), tor); taper('Hollow_Neck', h, -.35, .6, .4, .28, .36, .28); o = ball('Hollow_HeadGeo', k, (0, .95, 0), .56, h, (.86, 1.35, .9))
me = bpy.data.meshes.new('Hollow_Face'); me.from_pydata([P(0, 0, 0), P(.001, 0, 0), P(0, .001, 0)], [], [(0, 1, 2)]); me.uv_layers.new(); link('Hollow_Face', me, mat('Hollow_FaceMat', 'ffffff'), h, None, 0)
