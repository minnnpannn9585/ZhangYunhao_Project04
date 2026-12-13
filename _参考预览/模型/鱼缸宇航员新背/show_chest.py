import math
from pathlib import Path

import bpy
from mathutils import Vector

SRC = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut.fbx"
TEX = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut_BaseColor.png"
OUT = Path(r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背")

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=SRC)

image = bpy.data.images.load(TEX)
for mat in bpy.data.materials:
    if not mat.use_nodes:
        mat.use_nodes = True
    node = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if node is None or mat.name not in {"Material_0", "SuitBack"}:
        continue
    tex = mat.node_tree.nodes.new("ShaderNodeTexImage")
    tex.image = image
    mat.node_tree.links.new(tex.outputs["Color"], node.inputs["Base Color"])
    for sock in node.inputs:
        if sock.identifier in {"Metallic", "Roughness"} or sock.name in {"Metallic", "Roughness"}:
            if sock.identifier == "Metallic" or sock.name == "Metallic":
                sock.default_value = 0.85
            else:
                sock.default_value = 0.28

scene = bpy.context.scene
engines = bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys()
scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in engines else "BLENDER_EEVEE"
scene.render.resolution_x = 800
scene.render.resolution_y = 1100
if hasattr(scene, "eevee") and hasattr(scene.eevee, "taa_render_samples"):
    scene.eevee.taa_render_samples = 16
world = bpy.data.worlds.new("Preview")
scene.world = world
world.use_nodes = True
bg = next(node for node in world.node_tree.nodes if node.type == "BACKGROUND")
bg.inputs[0].default_value = (0.16, 0.17, 0.19, 1)
bg.inputs[1].default_value = 0.9
sun_data = bpy.data.lights.new("Sun", "SUN")
sun_data.energy = 3.5
sun = bpy.data.objects.new("Sun", sun_data)
bpy.context.scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(55), 0, math.radians(35))

cam_data = bpy.data.cameras.new("Cam")
cam_data.type = "ORTHO"
cam_data.ortho_scale = 3.6
cam = bpy.data.objects.new("Cam", cam_data)
bpy.context.scene.collection.objects.link(cam)
scene.camera = cam


def shoot(name, location, rotation):
    cam.location = location
    cam.rotation_euler = rotation
    scene.render.filepath = str(OUT / name)
    bpy.ops.render.render(write_still=True)
    print("WROTE", name)


shoot("正面.png", Vector((0, -5.4, 1.45)), (math.radians(90), 0, 0))
shoot("背面.png", Vector((0, 5.4, 1.45)), (math.radians(90), 0, math.radians(180)))
shoot("侧面.png", Vector((5.2, 0, 1.45)), (math.radians(90), 0, math.radians(90)))
