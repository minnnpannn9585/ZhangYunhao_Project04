# Put the head sphere back on the yellow formalin material.
import os

import bpy
from mathutils import Vector

DST = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut.fbx"

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=DST)
arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
mesh = next(o for o in bpy.context.scene.objects if o.type == "MESH")
head = arm.matrix_world @ arm.data.bones["Head"].head_local
print("HEAD", tuple(round(v, 3) for v in head))

formalin = bpy.data.materials.new("Formalin")
mesh.data.materials.append(formalin)
index = len(mesh.data.materials) - 1
count = 0
for poly in mesh.data.polygons:
    center = mesh.matrix_world @ poly.center
    if (center - head).length < 0.22 and center.z > head.z - 0.05:
        poly.material_index = index
        count += 1
print("HEAD FACES", count)
if count < 50:
    raise SystemExit("head not found")

bpy.ops.object.select_all(action="DESELECT")
arm.select_set(True)
mesh.select_set(True)
bpy.context.view_layer.objects.active = arm
bpy.ops.export_scene.fbx(
    filepath=DST,
    use_selection=True,
    object_types={"ARMATURE", "MESH"},
    add_leaf_bones=False,
    bake_anim=False,
    apply_scale_options="FBX_SCALE_ALL",
    axis_forward="-Z",
    axis_up="Y",
    path_mode="COPY",
    embed_textures=True,
)
print("EXPORTED", os.path.getsize(DST))
