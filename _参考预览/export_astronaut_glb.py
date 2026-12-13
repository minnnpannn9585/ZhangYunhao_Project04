import bpy
from pathlib import Path

src = r"E:\ZhangYunhao_Project04\Assets\Game\Models\Player\FishbowlAstronaut.fbx"
out = r"E:\ZhangYunhao_Project04\_参考预览\模型\鱼缸宇航员重贴\astronaut.glb"
Path(out).parent.mkdir(parents=True, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=src)
meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
print("meshes", [(obj.name, len(obj.data.polygons)) for obj in meshes])
bpy.ops.object.select_all(action="DESELECT")
for obj in meshes:
    obj.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
if len(meshes) > 1:
    bpy.ops.object.join()
bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", use_selection=True)
print("exported", out)
