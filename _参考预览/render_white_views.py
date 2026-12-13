import bpy
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=r"E:\ZhangYunhao_Project04\_参考预览\模型\乐高白模\LegoWhite.fbx")
brick = next(obj for obj in bpy.context.scene.objects if obj.type == "MESH")
print("imported", brick.name, "verts", len(brick.data.vertices))
zs = [v.co.z for v in brick.data.vertices]
print("z", min(zs), max(zs))

mat = bpy.data.materials.new("White")
mat.use_nodes = True
bsdf = next(node for node in mat.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
bsdf.inputs["Base Color"].default_value = (0.93, 0.93, 0.91, 1)
bsdf.inputs["Roughness"].default_value = 0.35
brick.data.materials.clear()
brick.data.materials.append(mat)

upper = brick.copy()
upper.data = brick.data
bpy.context.collection.objects.link(upper)
upper.location = (0, 0, 1)
upper.hide_render = True

scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 24
scene.render.resolution_x = 1100
scene.render.resolution_y = 800
world = bpy.data.worlds.new("World")
world.use_nodes = True
bg = next(node for node in world.node_tree.nodes if node.type == "BACKGROUND")
bg.inputs["Color"].default_value = (0.42, 0.46, 0.5, 1)
scene.world = world
bpy.ops.object.light_add(type="SUN", location=(2, -3, 5))
sun = bpy.context.active_object
sun.data.energy = 5
sun.rotation_euler = (0.9, 0.2, 0.4)
bpy.ops.object.empty_add(location=(0, 0, 0.2))
target = bpy.context.active_object
cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
bpy.context.collection.objects.link(cam)
aim = cam.constraints.new("TRACK_TO")
aim.target = target
aim.track_axis = "TRACK_NEGATIVE_Z"
aim.up_axis = "UP_Y"
scene.camera = cam

def shot(path, eye, look):
    cam.location = Vector(eye)
    target.location = Vector(look)
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)

base = r"E:\ZhangYunhao_Project04\_参考预览\模型\乐高白模"
shot(base + r"\白模_顶.png", (1.15, -1.35, 1.35), (0, 0, 0.35))
shot(base + r"\白模_侧面.png", (2.4, -0.4, 0.35), (0, 0, 0.05))
upper.hide_render = False
shot(base + r"\白模_叠放.png", (2.6, -2.2, 1.35), (0, 0, 0.55))
print("rerendered")
