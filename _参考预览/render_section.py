import bpy
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Level2\LegoBrick.fbx")
src = next(obj for obj in bpy.context.scene.objects if obj.type == "MESH")

def place(spot, color):
    obj = src.copy()
    obj.data = src.data.copy()
    bpy.context.collection.objects.link(obj)
    obj.location = Vector(spot)
    mat = bpy.data.materials.new("Ink")
    mat.use_nodes = True
    bsdf = next(node for node in mat.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = 0.35
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    return obj

low = place((0, 0, 0), (0.78, 0.46, 0.28, 1))
high = place((0, 0, 1), (0.40, 0.68, 0.46, 1))
src.hide_render = True
src.hide_set(True)

bpy.ops.mesh.primitive_cube_add(size=2, location=(0, -1.1, 0.5))
cutter = bpy.context.active_object
cutter.scale = (1.2, 1, 1.5)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
for brick in (low, high):
    bpy.context.view_layer.objects.active = brick
    mod = brick.modifiers.new("Cut", "BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.solver = "EXACT"
    mod.object = cutter
    bpy.ops.object.modifier_apply(modifier="Cut")
cutter.hide_render = True

scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 16
scene.render.resolution_x = 1000
scene.render.resolution_y = 700
world = bpy.data.worlds.new("World")
world.use_nodes = True
bg = next(node for node in world.node_tree.nodes if node.type == "BACKGROUND")
bg.inputs["Color"].default_value = (0.55, 0.58, 0.62, 1)
scene.world = world
bpy.ops.object.light_add(type="SUN", location=(2, -3, 4))
bpy.context.active_object.data.energy = 5
bpy.ops.object.empty_add(location=(0, 0, 0.5))
target = bpy.context.active_object
cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (0.2, -2.2, 0.55)
aim = cam.constraints.new("TRACK_TO")
aim.target = target
aim.track_axis = "TRACK_NEGATIVE_Z"
aim.up_axis = "UP_Y"
scene.camera = cam
scene.render.filepath = r"E:\ZhangYunhao_Project04\_参考预览\乐高剖面.png"
print("low", len(low.data.vertices), "high", len(high.data.vertices))
bpy.ops.render.render(write_still=True)
print("section saved")
