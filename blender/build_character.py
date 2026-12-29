"""Builds the blocky R15-style character. Run: npm run model
1 unit = 1 stud. The character faces -Y in Blender (+Z in Three.js).
Every bone points straight up, so bone axes match world axes in Three.js and a
joint rotation of (x, y, z) means the same thing on every limb."""
import bpy, os, math
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

def material(name, hex_, rough=.55):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    c = [int(hex_[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*lin, 1)
    b.inputs['Roughness'].default_value = rough
    m.diffuse_color = (*lin, 1)
    return m

M = {n: material(n, *a) for n, a in {
    'Skin': ('f2b98a',), 'Shirt': ('e5383b',), 'Trim': ('fff4e6',), 'Pants': ('23395d',),
    'Shoes': ('fafafa', .4), 'Sole': ('e5383b',), 'Hair': ('4a2c1d', .7), 'Ink': ('1b1b1f', .3)}.items()}

# bone: (parent, joint position)
BONES = {'Root': (None, (0, 0, 0)), 'LowerTorso': ('Root', (0, 0, 2)), 'UpperTorso': ('LowerTorso', (0, 0, 2.4)),
         'Head': ('UpperTorso', (0, 0, 4.0))}
for side, s in (('Left', 1), ('Right', -1)):
    BONES |= {f'{side}UpperArm': ('UpperTorso', (s * 1.3, 0, 3.6)), f'{side}LowerArm': (f'{side}UpperArm', (s * 1.5, 0, 2.95)),
              f'{side}Hand': (f'{side}LowerArm', (s * 1.5, 0, 2.3)), f'{side}UpperLeg': ('LowerTorso', (s * .5, 0, 2.0)),
              f'{side}LowerLeg': (f'{side}UpperLeg', (s * .5, 0, 1.12)), f'{side}Foot': (f'{side}LowerLeg', (s * .5, 0, .32))}

arm = bpy.data.objects.new('Rig', bpy.data.armatures.new('Rig'))
scene.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode='EDIT')
for n, (parent, pos) in BONES.items():
    b = arm.data.edit_bones.new(n)
    b.head, b.tail, b.roll = pos, Vector(pos) + Vector((0, 0, .3)), 0
    if parent: b.parent = arm.data.edit_bones[parent]
bpy.ops.object.mode_set(mode='OBJECT')

def bind(ob, bone, mat):
    ob.data.materials.append(M[mat])
    ob.vertex_groups.new(name=bone).add(range(len(ob.data.vertices)), 1, 'REPLACE')
    ob.parent = arm
    ob.modifiers.new('Armature', 'ARMATURE').object = arm
    return ob

def finish(ob, name, bone, mat, bevel):
    ob.name = ob.data.name = name
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    for p in ob.data.polygons: p.use_smooth = True
    if bevel:
        m = ob.modifiers.new('Bevel', 'BEVEL')
        m.width, m.segments, m.harden_normals, m.limit_method = bevel, 4, True, 'ANGLE'
    return bind(ob, bone, mat)

def box(name, bone, mat, center, size, bevel=.07, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=center, rotation=rot)
    ob = bpy.context.object
    ob.scale = size
    return finish(ob, name, bone, mat, bevel)

def joint(name, bone, mat, center, r, width):
    """Cylinder across a hinge so elbows and knees stay closed when they bend."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=r, depth=width, location=center, rotation=(0, math.pi / 2, 0))
    return finish(bpy.context.object, name, bone, mat, .05)

def flat(name, bone, mat, outlines, y, shapes=()):
    """Flat shapes on the face; `shapes` maps shape key name -> alternate outlines."""
    verts, faces = [], []
    for o in outlines:
        faces.append(tuple(range(len(verts), len(verts) + len(o))))
        verts += [(x, y, z) for x, z in o]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    ob = bpy.data.objects.new(name, me)
    scene.collection.objects.link(ob)
    if shapes:
        ob.shape_key_add(name='Basis')
        for key, alt in shapes.items():
            k = ob.shape_key_add(name=key)
            for i, (x, z) in enumerate(p for o in alt for p in o): k.data[i].co = (x, y, z)
    return bind(ob, bone, mat)

# --- torso and head
box('LowerTorso_Geo', 'LowerTorso', 'Pants', (0, 0, 2.2), (1.98, .98, .5))
box('UpperTorso_Geo', 'UpperTorso', 'Shirt', (0, 0, 3.19), (2, 1, 1.62), .1)
box('Stripe_Geo', 'UpperTorso', 'Trim', (0, 0, 3.28), (2.02, 1.02, .22), .02)
box('Pocket_Geo', 'UpperTorso', 'Shirt', (0, -.5, 2.76), (1.1, .16, .48), .07)
box('Hood_Geo', 'UpperTorso', 'Shirt', (0, .48, 3.84), (1.25, .5, .5), .18)
box('Collar_Geo', 'UpperTorso', 'Shirt', (0, 0, 3.98), (1.0, .86, .2), .08)
box('Head_Geo', 'Head', 'Skin', (0, 0, 4.66), (1.3, 1.2, 1.2), .28)

# --- hair: a cap plus chunky fringe blocks
box('HairCap_Geo', 'Head', 'Hair', (0, .05, 5.17), (1.44, 1.32, .4), .15)
box('HairBack_Geo', 'Head', 'Hair', (0, .5, 4.88), (1.42, .42, .86), .14)
for i, (x, z, w, h, r) in enumerate([(-.5, 5.08, .5, .42, .2), (-.1, 5.14, .52, .4, .12), (.36, 5.12, .66, .42, -.16)]):
    box(f'Fringe{i}_Geo', 'Head', 'Hair', (x, -.58, z), (w, .3, h), .1, (0, r, 0))
for s in (1, -1): box(f'Sideburn{s}_Geo', 'Head', 'Hair', (s * .64, .1, 4.92), (.16, .6, .5), .06)
box('Tuft_Geo', 'Head', 'Hair', (.12, -.05, 5.42), (.5, .5, .3), .1, (.2, .35, .3))

# --- face
def oval(cx, cz, rx, rz, n=28): return [(cx + rx * math.cos(a), cz + rz * math.sin(a)) for a in (2 * math.pi * i / n for i in range(n))]
def smile(half, dip, thick, n=16):
    us = [-1 + 2 * i / n for i in range(n + 1)]
    top = [(half * u, 4.42 - dip * (1 - u * u)) for u in us]
    low = [(half * u, 4.42 - dip * (1 - u * u) - .012 - thick * math.sqrt(max(0, 1 - u * u))) for u in us]
    return [low + top[::-1]]
flat('Eyes', 'Head', 'Ink', [oval(s * .25, 4.68, .085, .145) for s in (1, -1)], -.606,
     {'Blink': [oval(s * .25, 4.65, .1, .014) for s in (1, -1)]})
flat('Glints', 'Head', 'Trim', [oval(s * .25 + .025, 4.745, .03, .042) for s in (1, -1)], -.612,
     {'Blink': [oval(s * .25, 4.65, .0005, .0005) for s in (1, -1)]})
flat('Mouth', 'Head', 'Ink', smile(.2, .075, .03), -.606, {'MouthOpen': smile(.2, .015, .2)})

# --- limbs
for side, s in (('Left', 1), ('Right', -1)):
    x = s * 1.5
    box(f'{side}UpperArm_Geo', f'{side}UpperArm', 'Shirt', (x, 0, 3.49), (.96, .96, 1.0), .09)
    joint(f'{side}Elbow_Geo', f'{side}LowerArm', 'Shirt', (x, 0, 2.95), .455, .9)
    box(f'{side}LowerArm_Geo', f'{side}LowerArm', 'Shirt', (x, 0, 2.66), (.94, .94, .6))
    box(f'{side}Cuff_Geo', f'{side}LowerArm', 'Trim', (x, 0, 2.39), (.97, .97, .14), .03)
    box(f'{side}Hand_Geo', f'{side}Hand', 'Skin', (x, 0, 2.15), (.86, .86, .42), .12)
    x = s * .5
    joint(f'{side}Hip_Geo', f'{side}UpperLeg', 'Pants', (x, 0, 2.0), .455, .9)
    box(f'{side}UpperLeg_Geo', f'{side}UpperLeg', 'Pants', (x, 0, 1.6), (.96, .94, .84))
    joint(f'{side}Knee_Geo', f'{side}LowerLeg', 'Pants', (x, 0, 1.12), .455, .9)
    box(f'{side}LowerLeg_Geo', f'{side}LowerLeg', 'Pants', (x, 0, .7), (.94, .92, .82))
    box(f'{side}Foot_Geo', f'{side}Foot', 'Shoes', (x, -.07, .23), (.97, 1.14, .3), .1)
    box(f'{side}Sole_Geo', f'{side}Foot', 'Sole', (x, -.07, .05), (.98, 1.16, .1), .03)

bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/blender/character.blend')
bpy.ops.export_scene.gltf(filepath=f'{ROOT}/web/models/character.glb', export_format='GLB', export_apply=True,
                          export_animations=False, export_morph=True, export_yup=True)
print('MODEL OK', len(BONES), 'bones', len(bpy.data.meshes), 'meshes')

# The shared page loads the model from a script, because public links don't serve .glb files.
import base64
with open(f'{ROOT}/web/models/character.glb', 'rb') as f: data = base64.b64encode(f.read()).decode()
with open(f'{ROOT}/web/js/character.js', 'w') as f:
    f.write(f"// Generated from models/character.glb by `npm run model`. Do not edit.\nexport default '{data}';\n")
