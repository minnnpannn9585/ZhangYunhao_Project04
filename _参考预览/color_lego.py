import bpy
import os
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=r"E:\ZhangYunhao_Project04\_参考预览\模型\乐高白模\LegoWhite.fbx")
brick = next(obj for obj in bpy.context.scene.objects if obj.type == "MESH")
brick.name = "LegoBrick"
zs = [v.co.z for v in brick.data.vertices]
print("z", min(zs), max(zs), "verts", len(zs))

out = r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Level2\LegoBrick.fbx"
os.makedirs(os.path.dirname(out), exist_ok=True)
bpy.ops.object.select_all(action="DESELECT")
brick.select_set(True)
bpy.context.view_layer.objects.active = brick
bpy.ops.export_scene.fbx(
    filepath=out,
    use_selection=True,
    object_types={"MESH"},
    apply_scale_options="FBX_SCALE_ALL",
)

colors = [
    (0.86, 0.78, 0.66, 1),
    (0.28, 0.70, 0.78, 1),
    (0.86, 0.42, 0.40, 1),
    (0.58, 0.46, 0.78, 1),
    (0.40, 0.68, 0.46, 1),
    (0.32, 0.46, 0.78, 1),
    (0.78, 0.46, 0.28, 1),
    (0.78, 0.40, 0.58, 1),
]
spots = [
    (0.5, 0.5, 0.5), (-0.5, 0.5, 0.5), (0.5, 0.5, -0.5), (-0.5, 0.5, -0.5),
    (0.5, -0.5, 0.5), (-0.5, -0.5, 0.5), (0.5, -0.5, -0.5), (-0.5, -0.5, -0.5),
]
for color, spot in zip(colors, spots):
    copy = brick.copy()
    copy.data = brick.data.copy()
    bpy.context.collection.objects.link(copy)
    copy.location = Vector(spot)
    mat = bpy.data.materials.new("Ink")
    mat.use_nodes = True
    bsdf = next(node for node in mat.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = 0.38
    copy.data.materials.clear()
    copy.data.materials.append(mat)

brick.hide_render = True
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 24
scene.render.resolution_x = 1200
scene.render.resolution_y = 800
world = bpy.data.worlds.new("World")
world.use_nodes = True
bg = next(node for node in world.node_tree.nodes if node.type == "BACKGROUND")
bg.inputs["Color"].default_value = (0.45, 0.48, 0.52, 1)
scene.world = world
bpy.ops.object.light_add(type="SUN", location=(3, -4, 6))
bpy.context.active_object.data.energy = 4.5
bpy.ops.object.empty_add(location=(0, 0, 0.2))
target = bpy.context.active_object
cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (2.8, -3.2, 1.6)
aim = cam.constraints.new("TRACK_TO")
aim.target = target
aim.track_axis = "TRACK_NEGATIVE_Z"
aim.up_axis = "UP_Y"
scene.camera = cam
scene.render.filepath = r"E:\ZhangYunhao_Project04\_参考预览\乐高上色.png"
bpy.ops.render.render(write_still=True)
print("colored")
