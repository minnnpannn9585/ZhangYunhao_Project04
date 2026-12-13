# Move each hand outward so a raised leg no longer passes through it.
import math
import os
from pathlib import Path

import bpy
from mathutils import Vector

SRC = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut.fbx"
OUT = Path(r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背")

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=SRC)

suit = max((o for o in bpy.context.scene.objects if o.type == "MESH"), key=lambda o: len(o.data.vertices))
arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")

def weight_map(vert):
    return {suit.vertex_groups[item.group].name: item.weight for item in vert.groups}

def ids_for(names, minimum=0.45):
    found = []
    for vert in suit.data.vertices:
        weights = weight_map(vert)
        if sum(weights.get(name, 0.0) for name in names) >= minimum:
            found.append(vert.index)
    return found

left_hand = ids_for(["LeftHand"])
right_hand = ids_for(["RightHand"])
left_forearm = ids_for(["LeftLowerArm"])
right_forearm = ids_for(["RightLowerArm"])
left_leg = ids_for(["LeftUpperLeg", "LeftLowerLeg", "LeftFoot"])
right_leg = ids_for(["RightUpperLeg", "RightLowerLeg", "RightFoot"])
print("COUNTS", len(left_hand), len(right_hand), len(left_leg), len(right_leg))

def coords():
    return [suit.matrix_world @ vert.co for vert in suit.data.vertices]

def closest(source_ids, target_ids, points):
    best = 1e9
    for index in source_ids:
        origin = points[index]
        for other in target_ids:
            dist = (origin - points[other]).length
            if dist < best:
                best = dist
    return best

rest = coords()
print("GAP L", round(closest(left_hand, left_leg, rest), 4), "R", round(closest(right_hand, right_leg, rest), 4))

hips = arm.matrix_world @ arm.data.bones["Hips"].head_local
print("HIPS", tuple(round(v, 3) for v in hips))
for name in ("LeftHand", "RightHand", "LeftLowerArm", "RightLowerArm"):
    head = arm.matrix_world @ arm.data.bones[name].head_local
    print(name, tuple(round(v, 3) for v in head))

# Lateral axis is whichever world axis separates the two hands.
left_head = arm.matrix_world @ arm.data.bones["LeftHand"].head_local
right_head = arm.matrix_world @ arm.data.bones["RightHand"].head_local
delta = left_head - right_head
axis = max(range(3), key=lambda i: abs(delta[i]))
print("LATERAL AXIS", axis, "DELTA", tuple(round(v, 3) for v in delta))

def push_along(hand_ids, forearm_ids, sign, elbow_name, wrist_name):
    elbow = arm.matrix_world @ arm.data.bones[elbow_name].head_local
    wrist = arm.matrix_world @ arm.data.bones[wrist_name].head_local
    span = wrist - elbow
    offset = Vector((0, 0, 0))
    offset[axis] = sign * 0.14
    local = suit.matrix_world.inverted().to_3x3() @ offset
    seen = set(hand_ids)
    for index in hand_ids:
        suit.data.vertices[index].co += local
    for index in forearm_ids:
        if index in seen:
            continue
        point = suit.matrix_world @ suit.data.vertices[index].co
        along = 0.0
        if span.length_squared > 1e-8:
            along = max(0.0, min(1.0, (point - elbow).dot(span) / span.length_squared))
        suit.data.vertices[index].co += local * along

left_sign = 1 if (left_head - right_head)[axis] > 0 else -1
push_along(left_hand, left_forearm, left_sign, "LeftLowerArm", "LeftHand")
push_along(right_hand, right_forearm, -left_sign, "RightLowerArm", "RightHand")
suit.data.update()

bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="EDIT")
for bone_name, sign in (("LeftHand", left_sign), ("LeftLowerArm", left_sign), ("RightHand", -left_sign), ("RightLowerArm", -left_sign)):
    bone = arm.data.edit_bones[bone_name]
    offset = Vector((0, 0, 0))
    offset[axis] = sign * 0.14
    local = arm.matrix_world.inverted().to_3x3() @ offset
    # Slide the wrist outward. The elbow stays, so the forearm angles away from the thigh.
    if bone_name.endswith("Hand"):
        bone.head += local
        bone.tail += local
    else:
        bone.tail += local
bpy.ops.object.mode_set(mode="OBJECT")

moved = coords()
print("GAP AFTER L", round(closest(left_hand, left_leg, moved), 4), "R", round(closest(right_hand, right_leg, moved), 4))

def world_coords():
    deps = bpy.context.evaluated_depsgraph_get()
    eval_obj = suit.evaluated_get(deps)
    return [eval_obj.matrix_world @ v.co for v in eval_obj.data.vertices]

before = world_coords()
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="POSE")
for bone in arm.pose.bones:
    bone.rotation_mode = "XYZ"
# Jump: both knees up. Walk: legs split. Hands must not be dragged along.
arm.pose.bones["LeftUpperLeg"].rotation_euler.x = math.radians(65)
arm.pose.bones["RightUpperLeg"].rotation_euler.x = math.radians(65)
arm.pose.bones["LeftLowerLeg"].rotation_euler.x = math.radians(50)
arm.pose.bones["RightLowerLeg"].rotation_euler.x = math.radians(50)
bpy.context.view_layer.update()
after = world_coords()
shift = max((after[i] - before[i]).length for i in left_hand + right_hand)
print("HAND SHIFT", round(shift, 4))
if shift > 0.025:
    raise SystemExit("hands still follow the legs")

for mat in bpy.data.materials:
    if not mat.use_nodes:
        mat.use_nodes = True
    node = next((item for item in mat.node_tree.nodes if item.type == "BSDF_PRINCIPLED"), None)
    if node is None:
        continue
    for sock in node.inputs:
        if sock.identifier == "Base Color" or sock.name == "Base Color":
            sock.default_value = (0.78, 0.80, 0.82, 1)
        elif sock.identifier == "Metallic" or sock.name == "Metallic":
            sock.default_value = 0.75
        elif sock.identifier == "Roughness" or sock.name == "Roughness":
            sock.default_value = 0.32
        elif sock.identifier == "Alpha" or sock.name == "Alpha":
            sock.default_value = 1.0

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
sun_data.energy = 3.2
sun = bpy.data.objects.new("Sun", sun_data)
bpy.context.scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(55), 0, math.radians(30))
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
    print("WROTE", name)

shoot("收腿_正面.png", Vector((0, -5.4, 1.45)), (math.radians(90), 0, 0))
shoot("收腿_侧面.png", Vector((5.2, 0, 1.45)), (math.radians(90), 0, math.radians(90)))

for bone in arm.pose.bones:
    bone.rotation_euler = (0, 0, 0)
bpy.ops.object.mode_set(mode="OBJECT")
bpy.ops.object.select_all(action="DESELECT")
for obj in bpy.context.scene.objects:
    if obj.type in {"ARMATURE", "MESH"}:
        obj.select_set(True)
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
