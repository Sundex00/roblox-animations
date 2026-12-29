"""Builds the short: living-room set plus three R6-style characters. Run: npm run short:model
All positions below are Three.js coordinates (x right, y up, z towards camera), 1 unit = 1 stud."""
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TEX = f'{ROOT}/blender/textures'
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene; rnd = random.Random(5)
P = lambda x, y, z: Vector((x, -z, y))
lin = lambda h: [((c + .055) / 1.055) ** 2.4 if c > .04045 else c / 12.92 for c in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))]

MATS = {}
def mat(name, color=None, tex=None, rough=.8, bump=0, metal=0, glow=0):
    if name in MATS: return MATS[name]
    m = MATS[name] = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if color: b.inputs['Base Color'].default_value = (*lin(color), 1); m.diffuse_color = (*lin(color), 1)
    if tex:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f'{TEX}/{tex}.jpg', check_existing=True)
        nt.links.new(t.outputs[0], b.inputs['Base Color'])
        if glow: nt.links.new(t.outputs[0], b.inputs['Emission Color'])
        if bump:
            n = nt.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(f'{TEX}/{tex}_n.jpg', check_existing=True)
            n.image.colorspace_settings.name = 'Non-Color'; nm = nt.nodes.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = bump
            nt.links.new(n.outputs[0], nm.inputs['Color']); nt.links.new(nm.outputs[0], b.inputs['Normal'])
    if glow: b.inputs['Emission Strength'].default_value = glow
    return m
WOOD = lambda: mat('Wood', tex='wood', rough=.55, bump=.7)
SOFA = lambda: mat('Sofa', tex='sofa', rough=.95, bump=.8)

def link(name, me, material, parent=None, loc=None, smooth=35):
    ob = bpy.data.objects.new(name, me); scene.collection.objects.link(ob); me.materials.append(material)
    if loc is not None: ob.location = loc
    if parent: ob.parent = parent
    me.shade_smooth()
    if smooth: me.set_sharp_from_angle(angle=math.radians(smooth))
    return ob
def empty(name, loc, parent=None, ry=0):
    ob = bpy.data.objects.new(name, None); scene.collection.objects.link(ob); ob.location = loc; ob.rotation_euler.z = math.radians(ry)
    if parent: ob.parent = parent
    return ob

def box_mesh(size, bevel, seg=3, puff=0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=P(size[0], size[1], -size[2]), verts=bm.verts)
    if puff:
        bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=6, use_grid_fill=True)
        h = [abs(v) / 2 for v in P(*size)]
        for v in bm.verts:
            f = [1 - min(1, abs(v.co[i]) / h[i]) ** 2 for i in range(3)]
            for i in range(3):
                j, k = (i + 1) % 3, (i + 2) % 3
                if abs(abs(v.co[i]) - h[i]) < 1e-4: v.co[i] += math.copysign(puff * math.sqrt(max(0, f[j] * f[k])), v.co[i])
    elif bevel: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(bevel, min(size) * .45), segments=seg, affect='EDGES', profile=.5)
    bm.normal_update(); return bm
def world_uv(bm, size, tile, spin=False):
    """Planar mapping per face with the texture's grain along the longest side."""
    uv = bm.loops.layers.uv.verify(); o = Vector((rnd.random(), rnd.random())); s = [abs(v) for v in P(*size)]
    for f in bm.faces:
        a = max(range(3), key=lambda i: abs(f.normal[i])); b, c = [i for i in range(3) if i != a]
        if (s[c] > s[b]) != spin: b, c = c, b
        for l in f.loops: l[uv].uv = (l.vert.co[b] / tile + o.x + a * .37, l.vert.co[c] / tile + o.y + a * .21)
def box(name, material, center, size, bevel=.04, tile=3, parent=None, puff=0, rot=None, spin=False, seg=3):
    bm = box_mesh(size, bevel, seg, puff); world_uv(bm, size, tile, spin)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = link(name, me, material, parent, P(*center), 60 if puff else 45)
    if rot: ob.rotation_euler = [math.radians(v) for v in (rot[0], -rot[2], rot[1])]
    return ob
def plane(name, material, center, w, h, facing='z', tile=None, parent=None):
    """facing z: a wall facing the camera; x: a wall facing right; y: floor."""
    c = Vector(center); U, V = {'z': ((1, 0, 0), (0, 1, 0)), 'x': ((0, 0, -1), (0, 1, 0)), '-x': ((0, 0, 1), (0, 1, 0)), 'y': ((1, 0, 0), (0, 0, -1))}[facing]
    U, V = Vector(U), Vector(V); q = [(-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5)]
    me = bpy.data.meshes.new(name); me.from_pydata([P(*(c + U * w * a + V * h * b)) for a, b in q], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(); t = (w / tile, h / tile) if tile else (1, 1)
    for i, (a, b) in enumerate(q): uv.data[i].uv = ((a + .5) * t[0], (b + .5) * t[1])
    return link(name, me, material, parent, None, 0)
def lathe(name, material, center, prof, n=32, parent=None, uvs=(1, 1)):
    """prof: list of (radius, y)."""
    vs = [P(r * math.sin(2 * math.pi * i / n), y, r * math.cos(2 * math.pi * i / n)) for r, y in prof for i in range(n + 1)]; m = n + 1
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(len(prof) - 1) for i in range(n)])
    uv = me.uv_layers.new(); L = me.loops
    for l in L: j, i = divmod(l.vertex_index, m); uv.data[l.index].uv = (i / n * uvs[0], j / (len(prof) - 1) * uvs[1])
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.to_mesh(me); bm.free()
    return link(name, me, material, parent, P(*center), 40)

# ================= characters =================
S, AW, AH = 512, 4096, 2560
CELLS = {}
for part, x0, y0, w in (('torso', 0, 0, 2), ('arm', 0, 1024, 1), ('leg', 2048, 1024, 1)):
    x = x0
    for face, fw in (('front', w), ('back', w), ('left', 1), ('right', 1)): CELLS[part, face] = (x, y0, fw, 2); x += fw * S
CELLS['torso', 'top'], CELLS['torso', 'bottom'] = (3072, 0, 2, 1), (3072, 512, 2, 1)
for i, k in enumerate([('arm', 'top'), ('arm', 'bottom'), ('leg', 'top'), ('leg', 'bottom')]): CELLS[k] = (i * S, 2048, 1, 1)

def limb(name, part, material, size, offset, parent):
    """A body block. Its origin is the joint; offset is the block's centre from there."""
    bm = box_mesh([v - .012 for v in size], .055, 3); uv = bm.loops.layers.uv.verify(); w, h, d = size
    for f in bm.faces:
        n = f.normal; nx, ny, nz = n.x, n.z, -n.y
        a = max((abs(nx), 'left' if nx > 0 else 'right'), (abs(ny), 'top' if ny > 0 else 'bottom'), (abs(nz) + .001, 'front' if nz > 0 else 'back'))[1]
        cx, cy, cw, ch = CELLS[part, a]
        for l in f.loops:
            x, y, z = l.vert.co.x, l.vert.co.z, -l.vert.co.y
            u, v = {'front': (x / w + .5, .5 - y / h), 'back': (.5 - x / w, .5 - y / h), 'left': (.5 - z / d, .5 - y / h), 'right': (.5 + z / d, .5 - y / h),
                    'top': (x / w + .5, .5 + z / d), 'bottom': (x / w + .5, .5 - z / d)}[a]
            u, v = min(.996, max(.004, u)), min(.997, max(.003, v))
            l[uv].uv = ((cx + u * cw * S) / AW, 1 - (cy + v * ch * S) / AH)
    bmesh.ops.translate(bm, verts=bm.verts, vec=P(*offset))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return link(name, me, material, parent, None, 50)

R, HH, RC = .625, 1.2, .2          # head radius, height, corner radius
def head_profile(e=0, n=7):
    """(radius, y) from the top centre down to the bottom, pushed outward by e."""
    top = [(0, HH + e), (.2, HH + e)] + [(R - RC + (RC + e) * math.sin(a), HH - RC + (RC + e) * math.cos(a)) for a in (i / n * math.pi / 2 for i in range(n + 1))]
    return top + [(R + e, .8), (R + e, .6), (R + e, .4)] + [(R - RC + (RC + e) * math.cos(a), RC - (RC + e) * math.sin(a)) for a in (i / n * math.pi / 2 for i in range(n + 1))] + [(0, -e)]
def lerp_path(path, t):
    L = [0]
    for a, b in zip(path, path[1:]): L.append(L[-1] + math.dist(a, b))
    s = t * L[-1]
    for i in range(1, len(L)):
        if s <= L[i] + 1e-9:
            k = (s - L[i - 1]) / max(1e-9, L[i] - L[i - 1]); return [p + (q - p) * k for p, q in zip(path[i - 1], path[i])]
    return list(path[-1])

def hair_cap(name, material, parent, low, e=.09, grooves=22, depth=.05, crown=(0, -.1), lift=lambda th, s: 0, n=132, rows=16, ureps=5):
    """Grooved shell over the skull. low(theta) is the hairline height; theta 0 is the front."""
    verts, uvs = [], []
    for i in range(n + 1):
        th = 2 * math.pi * i / n; y0 = low(th); full = head_profile(e)
        path = [p for p in full if p[1] > y0 or p[0] < R - RC]; path = [p for p in full[:full.index(path[-1]) + 1] if p[1] >= y0]; path.append((path[-1][0], y0))
        g = abs(math.sin(th * grooves / 2)) ** .6
        for j in range(rows + 1):
            s = j / rows; r, y = lerp_path(path, s); k = min(1, s * 2.2)
            b = (g - .6) * depth * k + lift(th, s) - (.05 * max(0, (s - .8) / .2) ** 2)
            nx = min(1, r / (R + e)); ny = 1 if y > HH - .02 else max(0, (y - (HH - RC)) / RC); q = math.hypot(nx, ny) or 1
            r2, y2 = r + b * nx / q, y + b * ny / q
            verts.append(P(r2 * math.sin(th) + crown[0] * (1 - s) ** 2, y2, r2 * math.cos(th) + crown[1] * (1 - s) ** 2)); uvs.append((i / n * ureps, 1 - (.1 + .9 * s)))
        verts.append(P(R * .97 * math.sin(th), y0 + .02, R * .97 * math.cos(th))); uvs.append((i / n * ureps, 0))
    m = rows + 2; me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n) for j in range(m - 1)])
    uv = me.uv_layers.new()
    for l in me.loops: uv.data[l.index].uv = uvs[l.vertex_index]
    return link(name, me, material, parent, None, 38)

def spline(pts, t):
    t *= len(pts) - 1; i = min(int(t), len(pts) - 2); f = t - i; g = lambda k: Vector(pts[max(0, min(len(pts) - 1, k))])
    a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
    return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - 3 * c + d - a) * f ** 3)
def lock(name, material, parent, pts, width, thick, taper=(.55, 1, .04), n=9, centre=(0, .7, 0), flat=.35):
    """A chunky tapered lock of hair swept along a curve, facing away from `centre`."""
    prof = [(-1, 0), (-.62, .72), (0, 1), (.62, .72), (1, 0), (.5, -flat), (-.5, -flat)]; m = len(prof)
    verts, uvs = [], []; u0 = rnd.random()
    for i in range(n + 1):
        t = i / n; p = spline(pts, t); tan = (spline(pts, min(1, t + .02)) - spline(pts, max(0, t - .02))).normalized()
        out = p - Vector(centre); out = (out - tan * out.dot(tan)).normalized(); side = tan.cross(out)
        w = taper[0] + (taper[1] - taper[0]) * math.sin(min(1, t / .4) * math.pi / 2) if t < .4 else taper[1] + (taper[2] - taper[1]) * ((t - .4) / .6) ** 1.7
        for a, b in prof: verts.append(P(*(p + side * a * w * width + out * b * thick * (.35 + .65 * w)))); uvs.append((u0 + (a + 1) * .5 * min(.6, width * 1.5), 1 - t))
    faces = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n) for j in range(m)] + [tuple(range(m))[::-1], tuple(n * m + j for j in range(m))]
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); uv = me.uv_layers.new()
    for l in me.loops: uv.data[l.index].uv = uvs[l.vertex_index]
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    return link(name, me, material, parent, None, 42)

def character(name, pos, ry, sit):
    m = mat(f'{name}_Outfit', tex=name.lower(), rough=.82); skin = mat('Skin', 'f7cea2', rough=.7)
    root = empty(name, P(*pos), None, ry)
    torso = empty(f'{name}_Torso', P(0, 2, 0), root); limb(f'{name}_TorsoGeo', 'torso', m, (2, 2, 1), (0, 1, 0), torso)
    for s, side in ((1, 'Left'), (-1, 'Right')):
        a = empty(f'{name}_{side}Arm', P(s * 1.5, 1.5, 0), torso); limb(f'{name}_{side}ArmGeo', 'arm', m, (1, 2, 1), (0, -.5, 0), a)
        l = empty(f'{name}_{side}Leg', P(s * .5, 2, 0), root); limb(f'{name}_{side}LegGeo', 'leg', m, (1, 2, 1), (0, -1, 0), l)
    head = empty(f'{name}_Head', P(0, 1.94, 0), torso)
    lathe(f'{name}_HeadGeo', skin, (0, 0, 0), head_profile()[::-1], 56, head)
    lathe(f'{name}_Neck', skin, (0, 2, 0), [(.47, -.1), (.47, .16), (.42, .24), (0, .24)], 32, torso)
    # face decal: a curved patch hugging the front; Three.js draws the expression onto it
    A, N, K = math.radians(62), 28, 14; prof = [p for p in head_profile(.006)]; ys = [.06 + 1.0 * k / K for k in range(K + 1)]
    def rad(y):
        c = [p for p in prof if p[0] > R - RC]
        for a, b in zip(c, c[1:]):
            if b[1] <= y <= a[1]: return a[0] + (b[0] - a[0]) * (a[1] - y) / max(1e-9, a[1] - b[1])
        return R
    me = bpy.data.meshes.new(f'{name}_Face')
    me.from_pydata([P(rad(y) * math.sin(-A + 2 * A * i / N), y, rad(y) * math.cos(-A + 2 * A * i / N)) for y in ys for i in range(N + 1)], [], [(k * (N + 1) + i, k * (N + 1) + i + 1, (k + 1) * (N + 1) + i + 1, (k + 1) * (N + 1) + i) for k in range(K) for i in range(N)])
    uv = me.uv_layers.new()
    for l in me.loops: k, i = divmod(l.vertex_index, N + 1); uv.data[l.index].uv = (i / N, k / K)
    link(f'{name}_Face', me, mat(f'{name}_FaceMat', 'ffffff', rough=.6), head, None, 0)
    return head
ang = lambda th: abs((th + math.pi) % (2 * math.pi) - math.pi)      # 0 front .. pi back
step = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(max(0, min(1, (x - a) / (b - a))))
H = lambda th, r, y: (r * math.sin(th), y, r * math.cos(th))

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
