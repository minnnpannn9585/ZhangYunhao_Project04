# Keep hands off the leg bones, then check a stride pose.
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
LEFT_ARM = ["LeftUpperArm", "LeftLowerArm", "LeftHand"]
RIGHT_ARM = ["RightUpperArm", "RightLowerArm", "RightHand"]
LEFT_LEG = ["LeftUpperLeg", "LeftLowerLeg", "LeftFoot"]
RIGHT_LEG = ["RightUpperLeg", "RightLowerLeg", "RightFoot"]

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=SRC)

suit = max((o for o in bpy.context.scene.objects if o.type == "MESH"), key=lambda o: len(o.data.vertices))
arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
print("SUIT", suit.name, "VERTS", len(suit.data.vertices))
for mod in suit.modifiers:
    if mod.type == "ARMATURE":
        print("ARMATURE MOD", mod.use_vertex_groups, mod.use_bone_envelopes)
        mod.use_bone_envelopes = False
        mod.use_vertex_groups = True

bones = {}
for bone in arm.data.bones:
    bones[bone.name] = (arm.matrix_world @ bone.head_local, arm.matrix_world @ bone.tail_local)


def segment_distance(point, head, tail):
    span = tail - head
    denom = span.length_squared
    if denom < 1e-8:
        return (point - head).length
    t = max(0.0, min(1.0, (point - head).dot(span) / denom))
    return (head + span * t - point).length


def nearest(point, names):
    best_name = names[0]
    best = 1e9
    for name in names:
        dist = segment_distance(point, bones[name][0], bones[name][1])
        if dist < best:
            best = dist
            best_name = name
    return best, best_name


groups = {group.name: group for group in suit.vertex_groups}
hand_on_leg = 0
leg_on_hand = 0
for vert in suit.data.vertices:
    weights = {}
    for item in vert.groups:
        name = suit.vertex_groups[item.group].name
        weights[name] = item.weight
    arm_w = sum(weights.get(name, 0.0) for name in ARMS)
    leg_w = sum(weights.get(name, 0.0) for name in LEGS)
    if arm_w > 0.2 and leg_w > 0.2:
        if arm_w >= leg_w:
            hand_on_leg += 1
        else:
            leg_on_hand += 1
print("SHARED", hand_on_leg, leg_on_hand)

# Inside a limb, that limb wins. A hand resting against a thigh must not inherit the thigh.
stripped = 0
for vert in suit.data.vertices:
    co = suit.matrix_world @ vert.co
    d_arm, arm_name = nearest(co, list(ARMS))
    d_leg, leg_name = nearest(co, list(LEGS))
    weights = {suit.vertex_groups[item.group].name: item.weight for item in vert.groups}
    if d_leg < 0.09 and d_leg + 0.025 < d_arm:
        ban = ARMS
    elif d_arm < 0.12 and d_arm <= d_leg + 0.01:
        ban = LEGS
    else:
        arm_w = sum(weights.get(name, 0.0) for name in ARMS)
        leg_w = sum(weights.get(name, 0.0) for name in LEGS)
        ban = LEGS if arm_w >= leg_w else ARMS
    if not any(name in ban and weights.get(name, 0.0) > 0.001 for name in weights):
        continue
    kept = {name: weight for name, weight in weights.items() if name not in ban and weight > 0.001}
    if not kept:
        kept = {(arm_name if ban is LEGS else leg_name): 1.0}
    total = sum(kept.values())
    for name in list(weights):
        if name in groups:
            groups[name].remove([vert.index])
    for name, weight in kept.items():
        if name not in groups:
            groups[name] = suit.vertex_groups.new(name=name)
        groups[name].add([vert.index], weight / total, "REPLACE")
    stripped += 1
print("STRIPPED", stripped)


def world_coords():
    deps = bpy.context.evaluated_depsgraph_get()
    eval_obj = suit.evaluated_get(deps)
    return [eval_obj.matrix_world @ v.co for v in eval_obj.data.vertices]


hand_ids = []
for vert in suit.data.vertices:
    weights = {suit.vertex_groups[item.group].name: item.weight for item in vert.groups}
    if weights.get("LeftHand", 0) > 0.5 or weights.get("RightHand", 0) > 0.5:
        hand_ids.append(vert.index)
print("HAND VERTS", len(hand_ids))

rest = world_coords()
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="POSE")
for bone in arm.pose.bones:
    bone.rotation_mode = "XYZ"
# Swing the legs and leave the arms down. Hands must stay put.
arm.pose.bones["LeftUpperLeg"].rotation_euler.x = math.radians(50)
arm.pose.bones["RightUpperLeg"].rotation_euler.x = math.radians(-35)
arm.pose.bones["LeftLowerLeg"].rotation_euler.x = math.radians(40)
bpy.context.view_layer.update()
posed = world_coords()
shift = max((posed[i] - rest[i]).length for i in hand_ids) if hand_ids else 0
print("HAND SHIFT WHEN LEGS MOVE", round(shift, 4))
if shift > 0.02:
    raise SystemExit("hands still follow the legs")

# A stride, so the picture shows the hands clear of the legs.
arm.pose.bones["LeftUpperArm"].rotation_euler.x = math.radians(-35)
arm.pose.bones["RightUpperArm"].rotation_euler.x = math.radians(30)
bpy.context.view_layer.update()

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


shoot("迈步_正面.png", Vector((0, -5.4, 1.45)), (math.radians(90), 0, 0))
shoot("迈步_侧面.png", Vector((5.2, 0, 1.45)), (math.radians(90), 0, math.radians(90)))

for bone in arm.pose.bones:
    bone.rotation_euler = (0, 0, 0)
    bone.location = (0, 0, 0)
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
