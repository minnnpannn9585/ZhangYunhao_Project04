import bpy
import addon_utils
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut.fbx")

print("OBJECTS")
for obj in bpy.data.objects:
    if obj.type == "ARMATURE":
        for bone in obj.data.bones:
            if "Head" in bone.name or "head" in bone.name:
                print("BONE", bone.name, tuple(obj.matrix_world @ bone.head_local))
    if obj.type != "MESH":
        continue
    mats = [s.material.name if s.material else "" for s in obj.material_slots]
    print("MESH", obj.name, "mats", mats)
    if not any("Formalin" in m or "formalin" in m for m in mats):
        continue
    idx = next(i for i, m in enumerate(mats) if "Formalin" in m or "formalin" in m)
    seen = set()
    for p in obj.data.polygons:
        if p.material_index != idx:
            continue
        seen.update(p.vertices)
    xs, ys, zs = [], [], []
    for vi in seen:
        w = obj.matrix_world @ obj.data.vertices[vi].co
        xs.append(w.x); ys.append(w.y); zs.append(w.z)
    if not xs:
        print("no formalin verts")
        continue
    lo = (min(xs), min(ys), min(zs))
    hi = (max(xs), max(ys), max(zs))
    center = tuple((lo[i] + hi[i]) * 0.5 for i in range(3))
    size = tuple(hi[i] - lo[i] for i in range(3))
    print("FORMALIN center", center, "size", size, "verts", len(xs))
