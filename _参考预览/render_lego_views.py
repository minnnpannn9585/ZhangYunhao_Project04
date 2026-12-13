import bpy
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Level2\LegoBrick.fbx")
src = next(obj for obj in bpy.context.scene.objects if obj.type == "MESH")
src.name = "LegoBrick"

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

def paint(obj, color):
    mat = bpy.data.materials.new("Ink")
    mat.use_nodes = True
    bsdf = next(node for node in mat.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = 0.35
    obj.data.materials.clear()
    obj.data.materials.append(mat)

copies = []
for color, spot in zip(colors, spots):
    copy = src.copy()
    copy.data = src.data.copy()
    bpy.context.collection.objects.link(copy)
    copy.location = Vector(spot)
    paint(copy, color)
    copies.append(copy)
src.hide_render = True

scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 24
scene.render.resolution_x = 1200
scene.render.resolution_y = 800
world = bpy.data.worlds.new("World")
world.use_nodes = True
bg = next(node for node in world.node_tree.nodes if node.type == "BACKGROUND")
bg.inputs["Color"].default_value = (0.55, 0.58, 0.62, 1)
scene.world = world
bpy.ops.object.light_add(type="SUN", location=(4, -6, 8))
bpy.context.active_object.data.energy = 5
bpy.ops.object.empty_add(location=(0, 0, 0.2))
target = bpy.context.active_object
cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (3.4, -3.6, 1.6)
aim = cam.constraints.new("TRACK_TO")
aim.target = target
aim.track_axis = "TRACK_NEGATIVE_Z"
aim.up_axis = "UP_Y"
scene.camera = cam
scene.render.filepath = r"E:\ZhangYunhao_Project04\_参考预览\乐高嵌合.png"
bpy.ops.render.render(write_still=True)

for obj in copies:
    obj.hide_render = True
low = copies[6]
high = copies[4]
low.hide_render = False
high.hide_render = False
bpy.context.view_layer.objects.active = high
bpy.ops.object.select_all(action="DESELECT")
high.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.bisect(plane_co=(0, 0.1, 0), plane_no=(0, -1, 0), clear_inner=False, clear_outer=True)
bpy.ops.object.mode_set(mode="OBJECT")
bpy.context.view_layer.objects.active = low
bpy.ops.object.select_all(action="DESELECT")
low.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.bisect(plane_co=(0, 0.1, 0), plane_no=(0, -1, 0), clear_inner=False, clear_outer=True)
bpy.ops.object.mode_set(mode="OBJECT")
target.location = (0.5, -0.5, 0.2)
cam.location = (0.5, -2.4, 0.35)
scene.render.filepath = r"E:\ZhangYunhao_Project04\_参考预览\乐高剖面.png"
bpy.ops.render.render(write_still=True)
print("views saved")
