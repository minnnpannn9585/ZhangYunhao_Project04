# The crotch was skinned to the arms, so a jump pulled that material with the hands.
import math
import os
from pathlib import Path

import bpy
from mathutils import Vector

SRC = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut.fbx"
OUT = Path(r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背")
ARMS = {
    "LeftUpperArm", "LeftLowerArm", "LeftHand",
    "RightUpperArm", "RightLowerArm", "RightHand",
}
LEGS = {
    "LeftUpperLeg", "LeftLowerLeg", "LeftFoot",
    "RightUpperLeg", "RightLowerLeg", "RightFoot",
}

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=SRC)
suit = max((o for o in bpy.context.scene.objects if o.type == "MESH"), key=lambda o: len(o.data.vertices))
arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
for mod in suit.modifiers:
    if mod.type == "ARMATURE":
        mod.use_vertex_groups = True
        mod.use_bone_envelopes = False

bones = {
    bone.name: (arm.matrix_world @ bone.head_local, arm.matrix_world @ bone.tail_local)
    for bone in arm.data.bones
}
groups = {group.name: group for group in suit.vertex_groups}


def segment_distance(point, head, tail):
    span = tail - head
    denom = span.length_squared
    if denom < 1e-8:
        return (point - head).length
    t = max(0.0, min(1.0, (point - head).dot(span) / denom))
    return (head + span * t - point).length


def nearest(point, names):
    best_name, best = names[0], 1e9
    for name in names:
        dist = segment_distance(point, bones[name][0], bones[name][1])
        if dist < best:
            best, best_name = dist, name
    return best, best_name


def read_weights(vert):
    return {suit.vertex_groups[item.group].name: item.weight for item in vert.groups}


def write_weights(vert, weights):
    current = read_weights(vert)
    for name in current:
        if name in groups:
            groups[name].remove([vert.index])
    total = sum(weights.values()) or 1.0
    for name, weight in weights.items():
        if weight <= 0.001:
            continue
        if name not in groups:
            groups[name] = suit.vertex_groups.new(name=name)
        groups[name].add([vert.index], weight / total, "REPLACE")


hips = bones["Hips"][0]
print("HIPS", tuple(round(v, 3) for v in hips))
arm_on_pelvis = 0
fixed = 0
for vert in suit.data.vertices:
    co = suit.matrix_world @ vert.co
    weights = read_weights(vert)
    arm_w = sum(weights.get(name, 0.0) for name in ARMS)
    lateral = abs(co.x - hips.x)
    height = co.z - hips.z
    in_pelvis = -0.38 < height < 0.28 and lateral < 0.48
    if in_pelvis and arm_w > 0.02:
        arm_on_pelvis += 1
    d_arm, _ = nearest(co, list(ARMS))
    d_left, _ = nearest(co, ["LeftUpperLeg"])
    d_right, _ = nearest(co, ["RightUpperLeg"])
    d_hip = segment_distance(co, bones["Hips"][0], bones["Hips"][1])
    # Hands sit outboard. Anything nearer the pelvis than the arm is not a hand.
    if in_pelvis and d_arm > min(d_hip, d_left, d_right) - 0.04:
        # The suit over the pelvis stays on the hips. Only the thigh itself follows a leg.
        on_thigh = min(d_left, d_right) < 0.07 and lateral > 0.18 and height < -0.02
        if on_thigh:
            bone = "LeftUpperLeg" if d_left <= d_right else "RightUpperLeg"
            new_weights = {"Hips": 0.15, bone: 0.85}
        else:
            new_weights = {"Hips": 1.0}
        write_weights(vert, new_weights)
        fixed += 1
        continue
    if lateral > 0.50 and d_arm < 0.18 and d_arm < d_hip:
        kept = {name: weight for name, weight in weights.items() if name not in LEGS and name != "Hips"}
        if not kept:
            _, arm_name = nearest(co, list(ARMS))
            kept = {arm_name: 1.0}
        write_weights(vert, kept)

print("PELVIS HAD ARM", arm_on_pelvis, "REAssigned", fixed)


def world_coords():
    deps = bpy.context.evaluated_depsgraph_get()
    evaluated = suit.evaluated_get(deps)
    return [evaluated.matrix_world @ vert.co for vert in evaluated.data.vertices]


crotch = []
hands = []
for vert in suit.data.vertices:
    co = suit.matrix_world @ vert.co
    if abs(co.x - hips.x) < 0.14 and abs(co.z - hips.z) < 0.18:
        crotch.append(vert.index)
    weights = read_weights(vert)
    if weights.get("LeftHand", 0) > 0.5 or weights.get("RightHand", 0) > 0.5:
        hands.append(vert.index)
print("CROTCH", len(crotch), "HANDS", len(hands))

rest = world_coords()
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="POSE")
for bone in arm.pose.bones:
    bone.rotation_mode = "XYZ"
for name, angle in (("LeftUpperArm", -70), ("RightUpperArm", -70), ("LeftLowerArm", -25), ("RightLowerArm", -25)):
    arm.pose.bones[name].rotation_euler.x = math.radians(angle)
bpy.context.view_layer.update()
raised = world_coords()
crotch_shift = max((raised[i] - rest[i]).length for i in crotch)
print("CROTCH SHIFT WHEN ARMS RISE", round(crotch_shift, 4))

for bone in arm.pose.bones:
    bone.rotation_euler = (0, 0, 0)
bpy.context.view_layer.update()
for name, angle in (("LeftUpperLeg", 60), ("RightUpperLeg", 60), ("LeftLowerLeg", 45), ("RightLowerLeg", 45)):
    arm.pose.bones[name].rotation_euler.x = math.radians(angle)
bpy.context.view_layer.update()
tucked = world_coords()
hand_shift = max((tucked[i] - rest[i]).length for i in hands) if hands else 0
crotch_with_legs = max((tucked[i] - rest[i]).length for i in crotch)
print("HAND SHIFT WHEN KNEES RISE", round(hand_shift, 4))
print("CROTCH SHIFT WHEN KNEES RISE", round(crotch_with_legs, 4))
if crotch_shift > 0.02 or hand_shift > 0.02 or crotch_with_legs > 0.03:
    raise SystemExit("still stuck")

for mat in bpy.data.materials:
    if not mat.use_nodes:
        continue
    node = next((item for item in mat.node_tree.nodes if item.type == "BSDF_PRINCIPLED"), None)
    if node is None:
        continue
    for link in list(mat.node_tree.links):
        if link.to_node == node:
            mat.node_tree.links.remove(link)
    for sock in node.inputs:
        ident = sock.identifier or sock.name
        if ident == "Base Color":
            sock.default_value = (0.76, 0.78, 0.80, 1)
        elif ident == "Metallic":
            sock.default_value = 0.7
        elif ident == "Roughness":
            sock.default_value = 0.35
        elif ident == "Alpha":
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
bg.inputs[1].default_value = 0.8
sun_data = bpy.data.lights.new("Sun", "SUN")
sun_data.energy = 3.2
sun = bpy.data.objects.new("Sun", sun_data)
bpy.context.scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(50), 0, math.radians(25))
cam_data = bpy.data.cameras.new("Cam")
cam_data.type = "ORTHO"
cam_data.ortho_scale = 3.4
cam = bpy.data.objects.new("Cam", cam_data)
bpy.context.scene.collection.objects.link(cam)
scene.camera = cam

# Arms are still up and knees are tucked: a jump.
def shoot(name, location, rotation):
    cam.location = location
    cam.rotation_euler = rotation
    scene.render.filepath = str(OUT / name)
    bpy.ops.render.render(write_still=True)
    print("WROTE", name)

# Reset arms down so the picture is the jump with arms in a normal swing, knees up.
for name in ("LeftUpperArm", "RightUpperArm", "LeftLowerArm", "RightLowerArm"):
    arm.pose.bones[name].rotation_euler.x = math.radians(-20)
bpy.context.view_layer.update()
shoot("跳跃_正面.png", Vector((0, -5.2, 1.5)), (math.radians(90), 0, 0))
shoot("跳跃_侧面.png", Vector((5.0, 0, 1.5)), (math.radians(90), 0, math.radians(90)))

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
