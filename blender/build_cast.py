"""Puts the cast on a plain studio backdrop. Run: npm run cast:model"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cast import *

# studio backdrop: floor curving up into a wall
prof = [(18, 0), (-3, 0)] + [(-3 - 4 * math.sin(a), 4 - 4 * math.cos(a)) for a in (k / 12 * math.pi / 2 for k in range(1, 13))] + [(-7, 22)]
me = bpy.data.meshes.new('Studio'); n = len(prof); me.from_pydata([P(x, y, z) for x in (-45, 45) for z, y in prof], [], [(i, n + i, n + i + 1, i + 1) for i in range(n - 1)]); link('Studio', me, mat('Studio', '8fb9cc', rough=1), None, None, 80)

for ob in scene.objects:
    if ob.type == 'MESH' and not ob.data.uv_layers: ob.data.uv_layers.new()
for im in bpy.data.images: im.pack()
bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/blender/cast.blend', compress=True)
bpy.ops.export_scene.gltf(filepath=f'{ROOT}/web/models/cast.glb', export_format='GLB', export_apply=True, export_animations=False, export_yup=True, export_image_format='AUTO')
print('CAST OK', len(scene.objects), 'objects')
