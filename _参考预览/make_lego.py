import bpy
import os
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)

def add_cyl(name, radius, depth, location):
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=radius, depth=depth, location=location)
    obj = bpy.context.active_object
    obj.name = name
    return obj

bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
body = bpy.context.active_object
body.name = "LegoBrick"

pitch = 0.2
stud_r = 0.058
socket_r = 0.066
depth = 0.16
cutters = []
studs = []
for ix in range(4):
    for iy in range(4):
        x = -0.3 + ix * pitch
        y = -0.3 + iy * pitch
        cutters.append(add_cyl("Socket", socket_r, depth + 0.06, (x, y, -0.5 + depth * 0.5 - 0.03)))
        studs.append(add_cyl("Stud", stud_r, depth, (x, y, 0.5 + depth * 0.5)))

bpy.ops.object.select_all(action="DESELECT")
for obj in cutters:
    obj.select_set(True)
bpy.context.view_layer.objects.active = cutters[0]
bpy.ops.object.join()
cutter = bpy.context.active_object

bpy.context.view_layer.objects.active = body
body.select_set(True)
mod = body.modifiers.new("Sockets", "BOOLEAN")
mod.operation = "DIFFERENCE"
mod.solver = "EXACT"
mod.object = cutter
bpy.ops.object.modifier_apply(modifier="Sockets")
bpy.data.objects.remove(cutter, do_unlink=True)

bpy.ops.object.select_all(action="DESELECT")
body.select_set(True)
for obj in studs:
    obj.select_set(True)
bpy.context.view_layer.objects.active = body
bpy.ops.object.join()
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
print("verts", len(body.data.vertices))

out = r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Level2\LegoBrick.fbx"
os.makedirs(os.path.dirname(out), exist_ok=True)
bpy.ops.object.select_all(action="DESELECT")
body.select_set(True)
bpy.context.view_layer.objects.active = body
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
copies = []
for i, (color, spot) in enumerate(zip(colors, spots)):
    copy = body.copy()
    copy.data = body.data.copy()
    bpy.context.collection.objects.link(copy)
    copy.location = Vector(spot)
    mat = bpy.data.materials.new(f"Lego{i}")
    mat.use_nodes = True
    bsdf = next(node for node in mat.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = 0.35
    copy.data.materials.clear()
    copy.data.materials.append(mat)
    copies.append(copy)

body.hide_render = True

upper = copies[0]
bpy.context.view_layer.objects.active = upper
bpy.ops.object.select_all(action="DESELECT")
upper.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.bisect(plane_co=(0.1, 0, 0), plane_no=(1, 0, 0), clear_inner=False, clear_outer=True)
bpy.ops.object.mode_set(mode="OBJECT")

scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 32
scene.render.resolution_x = 1400
scene.render.resolution_y = 900
world = bpy.data.worlds.new("World")
world.use_nodes = True
bg = next(node for node in world.node_tree.nodes if node.type == "BACKGROUND")
bg.inputs["Color"].default_value = (0.55, 0.58, 0.62, 1)
scene.world = world
bpy.ops.object.light_add(type="SUN", location=(4, -6, 8))
bpy.context.active_object.data.energy = 5
bpy.ops.object.empty_add(location=(0.2, 0, 0.15))
target = bpy.context.active_object
cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (2.4, -3.2, 0.9)
aim = cam.constraints.new("TRACK_TO")
aim.target = target
aim.track_axis = "TRACK_NEGATIVE_Z"
aim.up_axis = "UP_Y"
scene.camera = cam
scene.render.filepath = r"E:\ZhangYunhao_Project04\_参考预览\乐高嵌合.png"
bpy.ops.render.render(write_still=True)
print("exported", out)
