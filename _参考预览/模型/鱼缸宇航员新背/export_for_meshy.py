# Textured GLB of the restored character, before the two bone edits, for Meshy.
import os

import bpy

SRC = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut.fbx"
TEX = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut_BaseColor.png"
DST = r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员新背\焊接前.glb"

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=SRC)

image = bpy.data.images.load(TEX)
image.pack()

for mat in list(bpy.data.materials):
    if mat is None or not mat.use_nodes:
        continue
    node = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if node is None:
        continue
    if mat.name == "Material_0":
        tex = mat.node_tree.nodes.new("ShaderNodeTexImage")
        tex.image = image
        base = next(s for s in node.inputs if (s.identifier or s.name) == "Base Color")
        mat.node_tree.links.new(tex.outputs["Color"], base)
        for sock in node.inputs:
            ident = sock.identifier or sock.name
            if ident == "Metallic":
                sock.default_value = 0.85
            elif ident == "Roughness":
                sock.default_value = 0.25
            elif ident == "Alpha":
                sock.default_value = 1.0
    elif mat.name == "Formalin":
        for sock in node.inputs:
            ident = sock.identifier or sock.name
            if ident == "Base Color":
                sock.default_value = (0.93, 0.55, 0.06, 1)
            elif ident == "Roughness":
                sock.default_value = 0.35
            elif ident == "Alpha":
                sock.default_value = 1.0
    elif mat.name == "Glass":
        for sock in node.inputs:
            ident = sock.identifier or sock.name
            if ident == "Base Color":
                sock.default_value = (0.9, 0.95, 1, 0.2)
            elif ident == "Alpha":
                sock.default_value = 0.2

# Drop the armature. Meshy welds and rigs the mesh.
for obj in list(bpy.context.scene.objects):
    if obj.type == "ARMATURE":
        bpy.data.objects.remove(obj, do_unlink=True)

bpy.ops.object.select_all(action="SELECT")
for obj in bpy.context.selected_objects:
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

bpy.ops.export_scene.gltf(
    filepath=DST,
    export_format="GLB",
    use_selection=False,
    export_apply=True,
    export_yup=True,
    export_image_format="AUTO",
)
print("WROTE", DST, os.path.getsize(DST))
mins = [1e9, 1e9, 1e9]
maxs = [-1e9, -1e9, -1e9]
for obj in bpy.context.scene.objects:
    if obj.type != "MESH":
        continue
    for corner in obj.bound_box:
        world = obj.matrix_world @ __import__("mathutils").Vector(corner)
        for i in range(3):
            mins[i] = min(mins[i], world[i])
            maxs[i] = max(maxs[i], world[i])
print("BLENDER BOUNDS", [round(v, 3) for v in mins], [round(v, 3) for v in maxs])
