import bpy
import os
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)

def cyl(name, radius, depth, location):
    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=radius, depth=depth, location=location)
    obj = bpy.context.active_object
    obj.name = name
    return obj

def cube(name, location, scale):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj

bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
body = bpy.context.active_object
body.name = "LegoWhite"

# Solid walls. One cavity in the bottom, not windows in the sides.
cutter = cube("Cavity", (0, 0, -0.47), (0.84, 0.84, 0.34))
bpy.context.view_layer.objects.active = body
mod = body.modifiers.new("Cavity", "BOOLEAN")
mod.operation = "DIFFERENCE"
mod.solver = "EXACT"
mod.object = cutter
bpy.ops.object.modifier_apply(modifier="Cavity")
bpy.data.objects.remove(cutter, do_unlink=True)

pitch = 0.2
stud_r = 0.048
stud_h = 0.11
studs = []
for ix in range(4):
    for iy in range(4):
        x = -0.3 + ix * pitch
        y = -0.3 + iy * pitch
        studs.append(cyl("Stud", stud_r, stud_h, (x, y, 0.5 + stud_h * 0.5)))

tube_r = 0.062
tube_inner = 0.038
tube_h = 0.14
tubes = []
for ix in range(3):
    for iy in range(3):
        x = -0.2 + ix * pitch
        y = -0.2 + iy * pitch
        outer = cyl("Tube", tube_r, tube_h, (x, y, -0.46 + tube_h * 0.5))
        inner = cyl("TubeHole", tube_inner, tube_h + 0.04, (x, y, -0.46 + tube_h * 0.5))
        bpy.context.view_layer.objects.active = outer
        mod = outer.modifiers.new("Hole", "BOOLEAN")
        mod.operation = "DIFFERENCE"
        mod.solver = "EXACT"
        mod.object = inner
        bpy.ops.object.modifier_apply(modifier="Hole")
        bpy.data.objects.remove(inner, do_unlink=True)
        tubes.append(outer)

def join_into(target, parts):
    bpy.ops.object.select_all(action="DESELECT")
    target.select_set(True)
    for obj in parts:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = target
    bpy.ops.object.join()

join_into(body, studs + tubes)

mat = bpy.data.materials.new("White")
mat.use_nodes = True
bsdf = next(node for node in mat.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
bsdf.inputs["Base Color"].default_value = (0.92, 0.92, 0.9, 1)
bsdf.inputs["Roughness"].default_value = 0.42
body.data.materials.append(mat)

out_dir = r"E:\ZhangYunhao_Project04\_参考预览\模型\乐高白模"
os.makedirs(out_dir, exist_ok=True)
zs = [v.co.z for v in body.data.vertices]
print("before export z", min(zs), max(zs), "verts", len(zs))
bpy.ops.export_scene.fbx(
    filepath=os.path.join(out_dir, "LegoWhite.fbx"),
    use_selection=False,
    object_types={"MESH"},
    apply_scale_options="FBX_SCALE_ALL",
)

def render(path, location, target_at):
    scene = bpy.context.scene
    scene.render.filepath = path
    cam = scene.camera
    cam.location = Vector(location)
    aim = cam.constraints[0]
    aim.target.location = Vector(target_at)
    bpy.ops.render.render(write_still=True)

scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 8
scene.render.resolution_x = 1100
scene.render.resolution_y = 800
scene.render.film_transparent = False
world = bpy.data.worlds.new("World")
world.use_nodes = True
bg = next(node for node in world.node_tree.nodes if node.type == "BACKGROUND")
bg.inputs["Color"].default_value = (0.55, 0.58, 0.62, 1)
scene.world = world
bpy.ops.object.light_add(type="SUN", location=(3, -4, 6))
bpy.context.active_object.data.energy = 4.5
bpy.ops.object.empty_add(location=(0, 0, 0))
target = bpy.context.active_object
cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (2.2, -2.4, 1.4)
aim = cam.constraints.new("TRACK_TO")
aim.target = target
aim.track_axis = "TRACK_NEGATIVE_Z"
aim.up_axis = "UP_Y"
scene.camera = cam

render(os.path.join(out_dir, "白模_顶.png"), (1.15, -1.35, 1.35), (0, 0, 0.35))
render(os.path.join(out_dir, "白模_底.png"), (1.2, -1.3, -1.35), (0, 0, -0.25))
render(os.path.join(out_dir, "白模_侧面.png"), (2.2, -0.35, 0.45), (0, 0, 0.1))

upper = body.copy()
upper.data = body.data.copy()
bpy.context.collection.objects.link(upper)
upper.location = (0, 0, 1)
render(os.path.join(out_dir, "白模_叠放.png"), (2.4, -2.2, 1.45), (0, 0, 0.55))
print("verts", len(body.data.vertices))
print("white model saved")
