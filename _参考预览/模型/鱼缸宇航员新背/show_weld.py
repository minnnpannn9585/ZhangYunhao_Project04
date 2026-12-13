import math
import os

import bpy
from mathutils import Vector

SRC = r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背\焊接\model.glb"
OUT = r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背\焊接"

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
print("OBJECTS", [(o.name, o.type, len(o.data.vertices) if o.type == "MESH" else 0) for o in bpy.context.scene.objects])
mins = Vector((1e9, 1e9, 1e9))
maxs = Vector((-1e9, -1e9, -1e9))
for obj in bpy.context.scene.objects:
    if obj.type != "MESH":
        continue
    for corner in obj.bound_box:
        world = obj.matrix_world @ Vector(corner)
        for i in range(3):
            mins[i] = min(mins[i], world[i])
            maxs[i] = max(maxs[i], world[i])
print("BOUNDS", [round(v, 3) for v in mins], [round(v, 3) for v in maxs])
print("MATERIALS", [m.name for m in bpy.data.materials])

scene = bpy.context.scene
engines = bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys()
scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in engines else "BLENDER_EEVEE"
scene.render.resolution_x = 700
scene.render.resolution_y = 1000
if hasattr(scene, "eevee") and hasattr(scene.eevee, "taa_render_samples"):
    scene.eevee.taa_render_samples = 8
world = bpy.data.worlds.new("Preview")
scene.world = world
world.use_nodes = True
bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
bg.inputs[0].default_value = (0.16, 0.17, 0.19, 1)
bg.inputs[1].default_value = 0.8
sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN"))
sun.data.energy = 3
bpy.context.scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(50), 0, math.radians(20))
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
cam.data.type = "ORTHO"
cam.data.ortho_scale = 3.5
bpy.context.scene.collection.objects.link(cam)
scene.camera = cam
# glTF import is Z-up in Blender. Front was +Z in the file, which becomes -Y after import.
center = (mins + maxs) / 2
height = maxs.z

def shoot(name, location):
    cam.location = location
    cam.rotation_euler = (Vector(center) - Vector(location)).to_track_quat("-Z", "Z").to_euler()
    scene.render.filepath = os.path.join(OUT, name)
    bpy.ops.render.render(write_still=True)
    print("WROTE", name)

look_h = height * 0.45
shoot("焊接_正面.png", (center.x, center.y - 5.2, look_h))
shoot("焊接_背面.png", (center.x, center.y + 5.2, look_h))
