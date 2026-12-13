# New back on the existing fishbowl astronaut, then a humanoid rig.
# Blender glTF import is Z-up. The chest and the toes point along -Y.
import math
import os
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector

SRC = r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员黄液\model.glb"
DST = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut.fbx"
OUT = Path(r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背")
OUT.mkdir(parents=True, exist_ok=True)
FORWARD = Vector((0, -1, 0))

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)

meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
body = max(meshes, key=lambda o: len(o.data.vertices))
print("MESHES", [(o.name, len(o.data.vertices)) for o in meshes])
for obj in meshes:
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

formalin = next(o for o in meshes if o.name == "Formalin")
glass = next(o for o in meshes if o.name == "Glass")
body.name = "Suit"
xs = [v.co.x for v in body.data.vertices]
ys = [v.co.y for v in body.data.vertices]
zs = [v.co.z for v in body.data.vertices]
print("BOUNDS", round(min(xs), 3), round(max(xs), 3), round(min(ys), 3), round(max(ys), 3), round(min(zs), 3), round(max(zs), 3))

if body.data.materials:
    body.data.materials[0].name = "Material_0"
formalin.data.materials[0].name = "Formalin"
glass.data.materials[0].name = "Glass"

bm = bmesh.new()
bm.from_mesh(body.data)
fin = [f for f in bm.faces if any(v.co.y > 0.22 and v.co.z > 2.32 for v in f.verts)]
print("FIN FACES", len(fin))
if fin:
    bmesh.ops.delete(bm, geom=fin, context="FACES")
bm.to_mesh(body.data)
bm.free()
body.data.update()


def principled(mat):
    for node in mat.node_tree.nodes:
        if node.type == "BSDF_PRINCIPLED":
            return node
    raise RuntimeError("no principled shader on " + mat.name)


def set_socket(node, ident, value):
    for sock in node.inputs:
        if sock.identifier == ident or sock.name == ident:
            sock.default_value = value
            return
    raise RuntimeError("missing " + ident)


def local_back_y(x, height, rad=0.07):
    best = None
    for vert in body.data.vertices:
        co = vert.co
        if abs(co.x - x) <= rad and abs(co.z - height) <= rad and (best is None or co.y > best):
            best = co.y
    return best


def smoothstep(edge0, edge1, value):
    if value <= edge0:
        return 0.0
    if value >= edge1:
        return 1.0
    t = (value - edge0) / (edge1 - edge0)
    return t * t * (3 - 2 * t)


def half_width(height):
    if height < 1.55:
        return 0.28
    if height < 1.78:
        return 0.30
    if height < 2.22:
        return 0.40
    return 0.40 + (0.16 - 0.40) * (height - 2.22) / (2.48 - 2.22)


def muscle_y(height):
    # Positive Y is behind the chest. Lumbar comes forward, thoracic and scapulae go back.
    keys = (
        (1.42, 0.145),
        (1.58, 0.080),
        (1.72, 0.010),
        (1.95, 0.115),
        (2.15, 0.150),
        (2.32, 0.070),
        (2.48, 0.015),
    )
    if height <= keys[0][0]:
        return keys[0][1]
    if height >= keys[-1][0]:
        return keys[-1][1]
    for (h0, y0), (h1, y1) in zip(keys, keys[1:]):
        if h0 <= height <= h1:
            t = (height - h0) / (h1 - h0)
            return y0 + (y1 - y0) * t
    return keys[-1][1]


def target_y(x, height, half):
    t = min(1.0, abs(x) / max(half, 1e-6))
    muscle = muscle_y(height)
    groove = muscle - 0.05
    bulge = muscle + 0.03
    edge = muscle - 0.015
    if t < 0.55:
        k = t / 0.55
        k = k * k * (3 - 2 * k)
        depth = groove + (bulge - groove) * k
    else:
        k = (t - 0.55) / 0.45
        k = k * k * (3 - 2 * k)
        depth = bulge + (edge - bulge) * k
    if 1.95 < height < 2.30:
        scap_h = max(0.0, 1 - abs(height - 2.12) / 0.18)
        scap_x = max(0.0, 1 - abs(t - 0.42) / 0.28)
        depth += 0.035 * scap_h * scap_x
    return max(-0.02, min(0.19, depth))


segs_x, segs_y = 28, 32
h0, h1 = 1.42, 2.48
grid = []
for j in range(segs_y + 1):
    height = h0 + (h1 - h0) * j / segs_y
    half = half_width(height)
    row = []
    for i in range(segs_x + 1):
        x = -half + 2 * half * i / segs_x
        existing = local_back_y(x, height)
        target = target_y(x, height, half)
        if existing is None:
            depth = target
        else:
            hole = smoothstep(-0.02, 0.12, -existing)
            # Tuck the rim under the shell that is already there, so it does not read as a plate.
            seam = existing - 0.02
            depth = seam * (1 - hole) + target * hole
        row.append((x, depth, height))
    grid.append(row)

back_mesh = bpy.data.meshes.new("Back")
back = bpy.data.objects.new("Back", back_mesh)
bpy.context.scene.collection.objects.link(back)
bm = bmesh.new()
verts = [[bm.verts.new(co) for co in row] for row in grid]
bm.verts.ensure_lookup_table()
for j in range(segs_y):
    for i in range(segs_x):
        bm.faces.new((verts[j][i], verts[j][i + 1], verts[j + 1][i + 1], verts[j + 1][i]))
bm.normal_update()
avg_ny = sum(f.normal.y for f in bm.faces) / len(bm.faces)
print("BACK NORMAL Y", avg_ny)
if avg_ny < 0:
    bmesh.ops.reverse_faces(bm, faces=list(bm.faces))
bm.to_mesh(back_mesh)
bm.free()
back_mesh.update()

suit_back = bpy.data.materials.new("SuitBack")
suit_back.use_nodes = True
node = principled(suit_back)
set_socket(node, "Base Color", (0.82, 0.84, 0.86, 1))
set_socket(node, "Metallic", 0.9)
set_socket(node, "Roughness", 0.22)
back.data.materials.append(suit_back)

bpy.context.view_layer.objects.active = back
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.object.mode_set(mode="OBJECT")
for poly in back.data.polygons:
    poly.use_smooth = True

for obj, color, metallic, roughness, alpha in (
    (formalin, (0.93, 0.52, 0.05, 1), 0.0, 0.35, 1.0),
    (glass, (0.92, 0.96, 1.0, 0.18), 0.0, 0.05, 0.18),
):
    mat = obj.data.materials[0]
    mat.use_nodes = True
    shader = principled(mat)
    set_socket(shader, "Base Color", color)
    set_socket(shader, "Metallic", metallic)
    set_socket(shader, "Roughness", roughness)
    set_socket(shader, "Alpha", alpha)
    if alpha < 1 and hasattr(mat, "blend_method"):
        mat.blend_method = "BLEND"
    if alpha < 1 and hasattr(mat, "surface_render_method"):
        mat.surface_render_method = "BLENDED"

# Hide the old backpack rim behind the new back so the seam is not a jagged frame.
hidden = 0
for vert in body.data.vertices:
    if 1.46 < vert.co.z < 2.46 and abs(vert.co.x) < half_width(vert.co.z) and vert.co.y > -0.01:
        vert.co.y = -0.03
        hidden += 1
body.data.update()
print("HID RIM", hidden)

bpy.ops.object.select_all(action="DESELECT")
back.select_set(True)
body.select_set(True)
bpy.context.view_layer.objects.active = body
bpy.ops.object.join()
body = bpy.context.view_layer.objects.active

for height in (1.50, 1.70, 1.95, 2.15, 2.35):
    near = [v.co.y for v in body.data.vertices if abs(v.co.x) < 0.04 and abs(v.co.z - height) < 0.04]
    print("CENTER BACK", height, None if not near else round(max(near), 3), "n", len(near))


def centroid(pred):
    chosen = [v.co.copy() for v in body.data.vertices if pred(v.co)]
    if not chosen:
        raise RuntimeError("empty centroid")
    total = Vector((0, 0, 0))
    for co in chosen:
        total += co
    return total / len(chosen)


hip_l = centroid(lambda c: 0.12 < c.x < 0.32 and 1.28 < c.z < 1.48 and -0.18 < c.y < 0.02)
hip_r = centroid(lambda c: -0.32 < c.x < -0.12 and 1.28 < c.z < 1.48 and -0.18 < c.y < 0.02)
knee_l = centroid(lambda c: 0.15 < c.x < 0.40 and 0.62 < c.z < 0.82)
knee_r = centroid(lambda c: -0.40 < c.x < -0.15 and 0.62 < c.z < 0.82)
ankle_l = centroid(lambda c: c.x > 0.15 and 0.22 < c.z < 0.40 and abs(c.y) < 0.12)
ankle_r = centroid(lambda c: c.x < -0.15 and 0.22 < c.z < 0.40 and abs(c.y) < 0.12)
toe_l = centroid(lambda c: c.x > 0.15 and c.z < 0.16 and c.y < -0.22)
toe_r = centroid(lambda c: c.x < -0.15 and c.z < 0.16 and c.y < -0.22)
shoulder_l = centroid(lambda c: 0.28 < c.x < 0.48 and 2.05 < c.z < 2.34)
shoulder_r = centroid(lambda c: -0.48 < c.x < -0.28 and 2.05 < c.z < 2.34)
elbow_l = centroid(lambda c: c.x > 0.42 and 1.65 < c.z < 1.95)
elbow_r = centroid(lambda c: c.x < -0.42 and 1.65 < c.z < 1.95)
hand_l = centroid(lambda c: c.x > 0.45 and 1.25 < c.z < 1.55)
hand_r = centroid(lambda c: c.x < -0.45 and 1.25 < c.z < 1.55)
finger_l = centroid(lambda c: c.x > 0.48 and 1.15 < c.z < 1.38)
finger_r = centroid(lambda c: c.x < -0.48 and 1.15 < c.z < 1.38)

for hip, knee, ankle in ((hip_l, knee_l, ankle_l), (hip_r, knee_r, ankle_r)):
    straight = hip.lerp(ankle, (hip.z - knee.z) / (hip.z - ankle.z))
    knee.x = straight.x
    knee.z = straight.z
    knee.y = straight.y - 0.055

bowl = sum((formalin.matrix_world @ v.co for v in formalin.data.vertices), Vector()) / len(formalin.data.vertices)
hips = Vector((0, (hip_l.y + hip_r.y) * 0.5, (hip_l.z + hip_r.z) * 0.5))
spine = Vector((0, -0.02, 1.72))
chest = Vector((0, -0.03, 2.08))
neck = Vector((0, 0.00, 2.50))
head = Vector((bowl.x, bowl.y, bowl.z - 0.08))
head_end = Vector((bowl.x, bowl.y, bowl.z + 0.18))
print("BOWL", tuple(round(v, 3) for v in bowl))
print("KNEE L", tuple(round(v, 3) for v in knee_l), "HIP", tuple(round(v, 3) for v in hip_l))

arm_data = bpy.data.armatures.new("Armature")
arm = bpy.data.objects.new("Armature", arm_data)
bpy.context.scene.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="EDIT")


def add_bone(name, head, tail, parent=None):
    bone = arm_data.edit_bones.new(name)
    bone.head = head
    bone.tail = tail
    direction = (tail - head).normalized()
    roll_toward = FORWARD.copy()
    if abs(direction.dot(roll_toward)) > 0.92:
        roll_toward = Vector((1, 0, 0))
    bone.align_roll(roll_toward)
    if parent:
        bone.parent = arm_data.edit_bones[parent]
    return bone


add_bone("Hips", hips, spine)
add_bone("Spine", spine, chest, "Hips")
add_bone("Chest", chest, neck, "Spine")
add_bone("Neck", neck, head, "Chest")
add_bone("Head", head, head_end, "Neck")
add_bone("LeftUpperArm", shoulder_l, elbow_l, "Chest")
add_bone("LeftLowerArm", elbow_l, hand_l, "LeftUpperArm")
add_bone("LeftHand", hand_l, finger_l, "LeftLowerArm")
add_bone("RightUpperArm", shoulder_r, elbow_r, "Chest")
add_bone("RightLowerArm", elbow_r, hand_r, "RightUpperArm")
add_bone("RightHand", hand_r, finger_r, "RightLowerArm")
add_bone("LeftUpperLeg", hip_l, knee_l, "Hips")
add_bone("LeftLowerLeg", knee_l, ankle_l, "LeftUpperLeg")
add_bone("LeftFoot", ankle_l, toe_l, "LeftLowerLeg")
add_bone("RightUpperLeg", hip_r, knee_r, "Hips")
add_bone("RightLowerLeg", knee_r, ankle_r, "RightUpperLeg")
add_bone("RightFoot", ankle_r, toe_r, "RightLowerLeg")
bpy.ops.object.mode_set(mode="OBJECT")

bones = {bone.name: (arm.matrix_world @ bone.head_local, arm.matrix_world @ bone.tail_local) for bone in arm.data.bones}
CHAINS = {
    "leg_l": ["LeftUpperLeg", "LeftLowerLeg", "LeftFoot"],
    "leg_r": ["RightUpperLeg", "RightLowerLeg", "RightFoot"],
    "arm_l": ["LeftUpperArm", "LeftLowerArm", "LeftHand"],
    "arm_r": ["RightUpperArm", "RightLowerArm", "RightHand"],
    "spine": ["Hips", "Spine", "Chest", "Neck", "Head"],
}


def chain_of(co):
    ax = abs(co.x)
    # Boots reach x=0.48 but stay below the hands. Hands start around z=1.15.
    if co.z > 1.15 and ax > 0.34:
        return "arm_l" if co.x > 0 else "arm_r"
    if co.z < 1.50 and ax > 0.10:
        return "leg_l" if co.x > 0 else "leg_r"
    return "spine"


def segment_distance(point, head, tail):
    span = tail - head
    denom = span.length_squared
    if denom < 1e-8:
        return (point - head).length
    t = max(0.0, min(1.0, (point - head).dot(span) / denom))
    return (head + span * t - point).length


def shared_joint(a, b):
    ends = bones[a] + bones[b]
    best = None
    best_d = 1e9
    for p in bones[a]:
        for q in bones[b]:
            d = (p - q).length
            if d < best_d:
                best_d = d
                best = (p + q) * 0.5
    return best


groups = {name: body.vertex_groups.new(name=name) for name in bones}
for vert in body.data.vertices:
    names = CHAINS[chain_of(vert.co)]
    ranked = sorted((segment_distance(vert.co, bones[name][0], bones[name][1]), name) for name in names)
    owner = ranked[0][1]
    weight = {owner: 1.0}
    if names[0].endswith("UpperLeg") and vert.co.z < 0.42:
        foot_bone = names[-1]
        shin_bone = names[-2]
        if vert.co.z < 0.30:
            weight = {foot_bone: 1.0}
        else:
            blend = (vert.co.z - 0.30) / 0.12
            weight = {foot_bone: 1 - blend, shin_bone: blend}
    else:
        idx = names.index(owner)
        neighbors = []
        if idx > 0:
            neighbors.append(names[idx - 1])
        if idx + 1 < len(names):
            neighbors.append(names[idx + 1])
        for other in neighbors:
            gap = (vert.co - shared_joint(owner, other)).length
            if gap < 0.12:
                take = 0.5 * (1 - gap / 0.12)
                weight = {owner: 1 - take, other: take}
                break
    for name, value in weight.items():
        groups[name].add([vert.index], value, "REPLACE")

for obj in (formalin, glass):
    group = obj.vertex_groups.new(name="Head")
    group.add(list(range(len(obj.data.vertices))), 1.0, "REPLACE")
    obj.parent = arm
    modifier = obj.modifiers.new("Armature", "ARMATURE")
    modifier.object = arm

body.parent = arm
modifier = body.modifiers.new("Armature", "ARMATURE")
modifier.object = arm


def world_coords():
    deps = bpy.context.evaluated_depsgraph_get()
    eval_obj = body.evaluated_get(deps)
    return [eval_obj.matrix_world @ v.co for v in eval_obj.data.vertices]


def cross_section(coords, indices):
    pts = [coords[i] for i in indices]
    center = sum(pts, Vector()) / len(pts)
    axis = Vector((0, 0, 1))
    for _ in range(10):
        acc = Vector()
        for p in pts:
            d = p - center
            acc += d * d.dot(axis)
        if acc.length < 1e-8:
            break
        axis = acc.normalized()
    tmp = Vector((1, 0, 0)) if abs(axis.x) < 0.9 else Vector((0, 1, 0))
    u = axis.cross(tmp).normalized()
    v = axis.cross(u).normalized()
    us = [(p - center).dot(u) for p in pts]
    vs = [(p - center).dot(v) for p in pts]
    return max(us) - min(us), max(vs) - min(vs)


calf = [v.index for v in body.data.vertices if v.co.x > 0.12 and 0.40 < v.co.z < 0.62 and abs(v.co.x - 0.28) < 0.16]
foot = [v.index for v in body.data.vertices if v.co.x > 0.15 and v.co.z < 0.22]
other = [v.index for v in body.data.vertices if v.co.x < -0.15 and 0.40 < v.co.z < 0.62]
print("SAMPLES", len(calf), len(foot), len(other))
rest = world_coords()
rest_calf = cross_section(rest, calf)
rest_foot = cross_section(rest, foot)
print("REST", rest_calf, rest_foot)

bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="POSE")
lower = arm.pose.bones["LeftLowerLeg"]
lower.rotation_mode = "XYZ"
best_sign = 1
best_forward = -1e9
for sign in (1, -1):
    lower.rotation_euler = (sign * math.radians(55), 0, 0)
    bpy.context.view_layer.update()
    posed = world_coords()
    rest_y = sum(rest[i].y for i in foot) / len(foot)
    pose_y = sum(posed[i].y for i in foot) / len(foot)
    forward = rest_y - pose_y
    print("BEND SIGN", sign, "ANKLE FORWARD", round(forward, 4))
    if forward > best_forward:
        best_forward = forward
        best_sign = sign

lower.rotation_euler = (best_sign * math.radians(55), 0, 0)
bpy.context.view_layer.update()
posed = world_coords()
bend_calf = cross_section(posed, calf)
bend_foot = cross_section(posed, foot)
shift = max((posed[i] - rest[i]).length for i in other)
print("BEND", bend_calf, bend_foot, "OTHER", round(shift, 4), "FORWARD", round(best_forward, 4))


def kept(bent, base):
    return bent / base if base > 1e-4 else 1


calf_ratios = (kept(bend_calf[0], rest_calf[0]), kept(bend_calf[1], rest_calf[1]))
foot_ratios = (kept(bend_foot[0], rest_foot[0]), kept(bend_foot[1], rest_foot[1]))
print("RATIOS", calf_ratios, foot_ratios)
calf_ok = min(calf_ratios) > 0.75 and max(calf_ratios) < 1.45
foot_ok = min(foot_ratios) > 0.80 and max(foot_ratios) < 1.25
if not calf_ok or not foot_ok or shift > 0.02 or best_forward < 0.05:
    raise SystemExit("RIG CHECK FAILED")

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
right = arm.pose.bones["RightLowerLeg"]
right.rotation_mode = "XYZ"
right.rotation_euler = (best_sign * math.radians(55), 0, 0)
bpy.context.view_layer.update()
shoot("弯曲_侧面.png", Vector((5.2, 0, 1.45)), side_rot)
shoot("弯曲_正面.png", Vector((0, -5.4, 1.45)), front_rot)

for bone in arm.pose.bones:
    bone.rotation_euler = (0, 0, 0)
    bone.location = (0, 0, 0)
bpy.ops.object.mode_set(mode="OBJECT")
shoot("正面.png", Vector((0, -5.4, 1.45)), front_rot)
shoot("背面.png", Vector((0, 5.4, 1.45)), back_rot)
shoot("侧面.png", Vector((5.2, 0, 1.45)), side_rot)
quarter = Vector((3.2, 4.4, 1.7))
look = Vector((0, 0, 1.35))
cam.location = quarter
cam.rotation_euler = (look - quarter).to_track_quat("-Z", "Z").to_euler()
scene.render.filepath = str(OUT / "斜后.png")
bpy.ops.render.render(write_still=True)
print("WROTE", scene.render.filepath)

bpy.ops.object.select_all(action="DESELECT")
for obj in (arm, body, formalin, glass):
    obj.select_set(True)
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
    path_mode="STRIP",
    embed_textures=False,
)
print("EXPORTED", DST, os.path.getsize(DST))
