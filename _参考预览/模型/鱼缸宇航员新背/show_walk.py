import math
import os

import bpy
from mathutils import Vector

SRC = r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背\绑骨\walking_glb.glb"
OUT = r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背\绑骨"

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
print("BONES")
for bone in arm.data.bones:
    parent = bone.parent.name if bone.parent else "-"
    print(f"  {bone.name} <- {parent}")
action = arm.animation_data.action if arm.animation_data else None
print("ACTION", action.name if action else None, "FRAMES", bpy.context.scene.frame_end)
scene = bpy.context.scene
scene.frame_set(max(1, scene.frame_end // 2))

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
bg.inputs[1].default_value = 0.9
sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN"))
sun.data.energy = 3
bpy.context.scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(50), 0, math.radians(25))
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
cam.data.type = "ORTHO"
cam.data.ortho_scale = (maxs - mins).length * 0.55
bpy.context.scene.collection.objects.link(cam)
scene.camera = cam
center = (mins + maxs) / 2

def shoot(name, location):
    cam.location = location
    direction = center - Vector(location)
    cam.rotation_euler = direction.to_track_quat("-Z", "Z").to_euler()
    scene.render.filepath = os.path.join(OUT, name)
    bpy.ops.render.render(write_still=True)
    print("WROTE", name)

shoot("走路_正面.png", (center.x, center.y - (maxs.y - mins.y) * 3, center.z))
shoot("走路_侧面.png", (center.x + (maxs.x - mins.x) * 3, center.y, center.z))
