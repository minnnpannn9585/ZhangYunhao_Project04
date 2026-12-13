# Rename Meshy bones to the names Unity maps by itself, and save the baked color.
import os

import bpy
from mathutils import Vector

SRC = r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背\绑骨\rigged_character.fbx"
DST = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut.fbx"
TEX = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut_BaseColor.png"

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=SRC)
arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
mesh = next(o for o in bpy.context.scene.objects if o.type == "MESH")
foot = arm.matrix_world @ arm.data.bones["LeftFoot"].head_local
toe = arm.matrix_world @ arm.data.bones["LeftToeBase"].head_local
print("TOE DELTA", tuple(round(v, 3) for v in (toe - foot)))

renames = (
    ("Spine", "Spine2"),
    ("Spine01", "Spine1"),
    ("Spine02", "Spine"),
    ("neck", "Neck"),
)
for old, new in renames:
    if old in mesh.vertex_groups:
        mesh.vertex_groups[old].name = new
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="EDIT")
for old, new in renames:
    arm.data.edit_bones[old].name = new
bpy.ops.object.mode_set(mode="OBJECT")
print("BONES", [b.name for b in arm.data.bones])

for image in bpy.data.images:
    if image.size[0] < 8:
        continue
    image.filepath_raw = TEX
    image.file_format = "PNG"
    image.save()
    print("TEXTURE", image.name, image.size[0], image.size[1], os.path.getsize(TEX))
    break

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
