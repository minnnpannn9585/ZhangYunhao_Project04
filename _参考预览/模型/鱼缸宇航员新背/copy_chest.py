# Copy the chest front onto the back so both sides show the front.
import math
import os
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector

SRC = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut.fbx"
OUT = Path(r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背")

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=SRC)

meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
suit = max(meshes, key=lambda o: len(o.data.vertices))
print("SUIT", suit.name, len(suit.data.vertices), [m.name if m else None for m in suit.data.materials])

bm = bmesh.new()
bm.from_mesh(suit.data)
bm.faces.ensure_lookup_table()
bm.normal_update()

removed = []
for face in bm.faces:
    index = face.material_index
    mat = suit.data.materials[index] if index < len(suit.data.materials) else None
    if mat and mat.name == "SuitBack":
        removed.append(face)
print("REMOVE BACK", len(removed))
if removed:
    bmesh.ops.delete(bm, geom=removed, context="FACES")
    bm.faces.ensure_lookup_table()
    bm.normal_update()


def chest_front(face):
    center = face.calc_center_median()
    normal = face.normal
    if not (1.70 <= center.z <= 2.38):
        return False
    if abs(center.x) > 0.34:
        return False
    # The chest and its front pack sit on the -Y side. Skip the inner wall.
    return center.y < -0.10 and normal.y < 0.35


front = [face for face in bm.faces if chest_front(face)]
print("FRONT", len(front))
if len(front) < 40:
    raise SystemExit("chest front not found")
centers = [face.calc_center_median() for face in front]
print(
    "SPAN",
    "X", round(min(c.x for c in centers), 3), round(max(c.x for c in centers), 3),
    "Y", round(min(c.y for c in centers), 3), round(max(c.y for c in centers), 3),
    "Z", round(min(c.z for c in centers), 3), round(max(c.z for c in centers), 3),
)

copied = bmesh.ops.duplicate(bm, geom=front)
new_verts = [item for item in copied["geom"] if isinstance(item, bmesh.types.BMVert)]
new_faces = [item for item in copied["geom"] if isinstance(item, bmesh.types.BMFace)]
for vert in new_verts:
    vert.co.y = -vert.co.y
bm.normal_update()
average = sum(face.normal.y for face in new_faces) / len(new_faces)
print("COPIED", len(new_faces), "NORMAL Y", round(average, 3))
if average < 0:
    bmesh.ops.reverse_faces(bm, faces=new_faces)
    bm.normal_update()
    average = sum(face.normal.y for face in new_faces) / len(new_faces)
    print("FLIPPED", round(average, 3))

back_y = [face.calc_center_median().y for face in new_faces]
print("BACK Y", round(min(back_y), 3), round(max(back_y), 3))

bm.to_mesh(suit.data)
bm.free()
suit.data.update()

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
fill_data = bpy.data.lights.new("Fill", "AREA")
fill_data.energy = 500
fill_data.size = 4
fill = bpy.data.objects.new("Fill", fill_data)
bpy.context.scene.collection.objects.link(fill)
fill.location = (-1.2, 2.4, 2.2)
fill.rotation_euler = (math.radians(80), 0, math.radians(160))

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
    print("WROTE", scene.render.filepath)


front_rot = (math.radians(90), 0, 0)
back_rot = (math.radians(90), 0, math.radians(180))
side_rot = (math.radians(90), 0, math.radians(90))
shoot("正面.png", Vector((0, -5.4, 1.45)), front_rot)
shoot("背面.png", Vector((0, 5.4, 1.45)), back_rot)
shoot("侧面.png", Vector((5.2, 0, 1.45)), side_rot)

bpy.ops.object.select_all(action="DESELECT")
for obj in bpy.context.scene.objects:
    if obj.type in {"ARMATURE", "MESH"}:
        obj.select_set(True)
arm = next(obj for obj in bpy.context.scene.objects if obj.type == "ARMATURE")
bpy.context.view_layer.objects.active = arm
bpy.ops.export_scene.fbx(
    filepath=SRC,
    use_selection=True,
    object_types={"ARMATURE", "MESH"},
    add_leaf_bones=False,
    bake_anim=False,
    apply_scale_options="FBX_SCALE_ALL",
    axis_forward="-Z",
    axis_up="Y",
    path_mode="STRIP",
)
print("EXPORTED", os.path.getsize(SRC))
