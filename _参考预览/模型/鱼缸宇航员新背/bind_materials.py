# Glass shell over the yellow head, then render the three materials.
import math
import os

import bmesh
import bpy
from mathutils import Vector

DST = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut.fbx"
OUT = r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背"

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=DST)
arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
mesh = next(o for o in bpy.context.scene.objects if o.type == "MESH")
head = arm.matrix_world @ arm.data.bones["Head"].head_local
print("HEAD", tuple(round(v, 3) for v in head))
print("MATERIALS", [m.name if m else None for m in mesh.data.materials])

formalin = bpy.data.materials.get("Formalin") or bpy.data.materials.new("Formalin")
glass = bpy.data.materials.get("Glass") or bpy.data.materials.new("Glass")
for mat in (formalin, glass):
    if mat.name not in [item.name for item in mesh.data.materials if item]:
        mesh.data.materials.append(mat)
formalin_index = next(i for i, m in enumerate(mesh.data.materials) if m and m.name == "Formalin")
glass_index = next(i for i, m in enumerate(mesh.data.materials) if m and m.name == "Glass")

bm = bmesh.new()
bm.from_mesh(mesh.data)
bm.faces.ensure_lookup_table()
old_glass = [face for face in bm.faces if face.material_index == glass_index]
if old_glass:
    bmesh.ops.delete(bm, geom=old_glass, context="FACES")
    bm.faces.ensure_lookup_table()
suit_index = next(i for i, m in enumerate(mesh.data.materials) if m and m.name == "BakedMaterial")
source = []
for face in bm.faces:
    if face.material_index in (formalin_index, glass_index):
        face.material_index = suit_index
    center = mesh.matrix_world @ face.calc_center_median()
    horizontal = ((center.x - head.x) ** 2 + (center.y - head.y) ** 2) ** 0.5
    if 2.46 < center.z < 2.98 and horizontal < 0.19:
        face.material_index = formalin_index
        source.append(face)
print("HEAD FACES", len(source))
if len(source) < 50:
    raise SystemExit("head missing")

copied = bmesh.ops.duplicate(bm, geom=source)
new_faces = [item for item in copied["geom"] if isinstance(item, bmesh.types.BMFace)]
new_verts = [item for item in copied["geom"] if isinstance(item, bmesh.types.BMVert)]
for vert in new_verts:
    point = mesh.matrix_world @ vert.co
    direction = point - head
    if direction.length < 1e-6:
        continue
    moved = head + direction.normalized() * (direction.length + 0.03)
    vert.co = mesh.matrix_world.inverted() @ moved
for face in new_faces:
    face.material_index = glass_index
bm.to_mesh(mesh.data)
bm.free()
mesh.data.update()
print("GLASS FACES", sum(1 for p in mesh.data.polygons if p.material_index == glass_index))


def set_socket(node, ident, value):
    for sock in node.inputs:
        if (sock.identifier or sock.name) == ident:
            sock.default_value = value
            return


def principled(mat):
    mat.use_nodes = True
    tree = mat.node_tree
    node = next((item for item in tree.nodes if item.type == "BSDF_PRINCIPLED"), None)
    if node is None:
        node = tree.nodes.new("ShaderNodeBsdfPrincipled")
    output = next((item for item in tree.nodes if item.type == "OUTPUT_MATERIAL"), None)
    if output is None:
        output = tree.nodes.new("ShaderNodeOutputMaterial")
    surface = next(sock for sock in output.inputs if (sock.identifier or sock.name) == "Surface")
    linked = False
    for link in tree.links:
        if link.to_socket == surface and link.from_node == node:
            linked = True
    if not linked:
        tree.links.new(node.outputs[0], surface)
    print(mat.name, [(sock.identifier, sock.name) for sock in node.inputs if sock.enabled])
    return node


suit_mat = next(m for m in mesh.data.materials if m and m.name == "BakedMaterial")
suit_node = principled(suit_mat)
set_socket(suit_node, "Base Color", (0.86, 0.88, 0.90, 1))
set_socket(suit_node, "Metallic", 0.9)
set_socket(suit_node, "Roughness", 0.16)
set_socket(suit_node, "Alpha", 1.0)

formalin = mesh.data.materials[formalin_index]
formalin_node = principled(formalin)
set_socket(formalin_node, "Base Color", (0.95, 0.48, 0.05, 1))
set_socket(formalin_node, "Metallic", 0.0)
set_socket(formalin_node, "Roughness", 0.4)
set_socket(formalin_node, "Alpha", 1.0)

glass_node = principled(glass)
set_socket(glass_node, "Base Color", (0.95, 0.97, 0.98, 1))
set_socket(glass_node, "Metallic", 0.0)
set_socket(glass_node, "Roughness", 0.02)
set_socket(glass_node, "IOR", 1.45)
set_socket(glass_node, "Alpha", 0.22)
set_socket(glass_node, "Transmission Weight", 1.0)
glass.use_backface_culling = False
if hasattr(glass, "surface_render_method"):
    glass.surface_render_method = "BLENDED"
if hasattr(bpy.context.scene, "eevee") and hasattr(bpy.context.scene.eevee, "use_raytracing"):
    bpy.context.scene.eevee.use_raytracing = True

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
bg.inputs[0].default_value = (0.12, 0.13, 0.15, 1)
bg.inputs[1].default_value = 1.4
sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN"))
sun.data.energy = 4
bpy.context.scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(48), 0, math.radians(-30))
fill = bpy.data.objects.new("Fill", bpy.data.lights.new("Fill", "AREA"))
fill.data.energy = 250
fill.data.size = 3
bpy.context.scene.collection.objects.link(fill)
fill.location = (1.5, -2.5, 2.2)
fill.rotation_euler = (math.radians(70), 0, math.radians(20))
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
cam.data.type = "ORTHO"
cam.data.ortho_scale = 3.6
bpy.context.scene.collection.objects.link(cam)
scene.camera = cam

def shoot(name, location, rotation):
    cam.location = location
    cam.rotation_euler = rotation
    scene.render.filepath = os.path.join(OUT, name)
    bpy.ops.render.render(write_still=True)
    print("WROTE", name)

shoot("材质_正面.png", (0, -5.4, 1.5), (math.radians(90), 0, 0))
shoot("材质_侧面.png", (5.2, 0, 1.5), (math.radians(90), 0, math.radians(90)))
shoot("材质_头.png", (0, -2.2, 2.55), (math.radians(82), 0, 0))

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
    path_mode="STRIP",
    embed_textures=False,
)
print("EXPORTED", os.path.getsize(DST))
