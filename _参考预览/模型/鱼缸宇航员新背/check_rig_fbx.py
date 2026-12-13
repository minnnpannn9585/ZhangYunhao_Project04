import bpy
from mathutils import Vector

SRC = r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背\绑骨\rigged_character.fbx"
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=SRC)
mins = Vector((1e9, 1e9, 1e9))
maxs = Vector((-1e9, -1e9, -1e9))
for obj in bpy.context.scene.objects:
    kind = obj.type
    extra = ""
    if kind == "MESH":
        extra = f" verts={len(obj.data.vertices)} mats={[m.name if m else None for m in obj.data.materials]}"
        for corner in obj.bound_box:
            world = obj.matrix_world @ Vector(corner)
            for i in range(3):
                mins[i] = min(mins[i], world[i])
                maxs[i] = max(maxs[i], world[i])
    print(obj.name, kind, extra)
print("BOUNDS", [round(v, 3) for v in mins], [round(v, 3) for v in maxs], "SIZE", [round(v, 3) for v in (maxs - mins)])
print("MATS", [(m.name, m.use_nodes) for m in bpy.data.materials])
