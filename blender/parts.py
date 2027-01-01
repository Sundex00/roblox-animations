"""Building blocks shared by the locations: houses, windows, trees, props and the final export. Used by build_town.py and build_kidtown.py."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
def hairmat(n, r=.55): return mat(n, tex=n, rough=r, bump=.35)
def flat(n, c=None, r=.85, metal=0): return mat(n, c, rough=r, metal=metal)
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
def prop(n): return empty('Prop_' + n, P(0, -50, 0))
# ---------- glow colours, then fewer draw calls ----------
def export(name):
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
    bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/blender/{name}.blend', compress=True)
    bpy.ops.export_scene.gltf(filepath=f'{ROOT}/web/models/{name}.glb', export_format='GLB', export_apply=True, export_animations=False, export_yup=True, export_image_format='AUTO')
    print(name.upper(), 'OK', len(scene.objects), 'objects', sum(len(o.data.polygons) for o in scene.objects if o.type == 'MESH'), 'faces')
