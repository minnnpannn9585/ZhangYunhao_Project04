import bpy

bpy.ops.wm.read_factory_settings(use_empty=True)

pads = [
    ("StartPad", (0, 0.5, -8), (5, 10)),
    ("LandPad", (0, 0.5, 0.4), (4, 4)),
    ("ShiftStep_0", (0, 1.0, 4.2), (1.8, 1.8)),
    ("ShiftStep_1", (0, 1.6, 6.4), (1.8, 1.8)),
    ("ShiftStep_2", (0, 2.2, 8.6), (1.8, 1.8)),
    ("ShiftStep_3", (0, 2.8, 10.8), (1.8, 1.8)),
    ("BlinkLedge", (0, 2.8, 13.5), (4, 3)),
    ("BlinkTop", (0, 5.2, 16.2), (4, 3)),
    ("FlyPad", (0, 11.2, 22), (6, 6)),
]
mat = bpy.data.materials.new("Paper")
mat.use_nodes = True
bsdf = next(node for node in mat.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
bsdf.inputs["Base Color"].default_value = (0.96, 0.93, 0.86, 1)
bsdf.inputs["Roughness"].default_value = 0.85

for name, center, size in pads:
    bpy.ops.mesh.primitive_plane_add(size=1, location=(center[0], center[2], center[1]))
    sheet = bpy.context.active_object
    sheet.name = name
    sheet.scale = (size[0], size[1], 1)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    sheet.data.materials.append(mat)

scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 24
scene.render.resolution_x = 1400
scene.render.resolution_y = 800
world = bpy.data.worlds.new("World")
world.use_nodes = True
bg = next(node for node in world.node_tree.nodes if node.type == "BACKGROUND")
bg.inputs["Color"].default_value = (0.45, 0.52, 0.58, 1)
scene.world = world
bpy.ops.object.light_add(type="SUN", location=(8, -12, 18))
bpy.context.active_object.data.energy = 4
bpy.ops.object.empty_add(location=(0, 8, 3))
target = bpy.context.active_object
cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (14, -4, 6)
aim = cam.constraints.new("TRACK_TO")
aim.target = target
aim.track_axis = "TRACK_NEGATIVE_Z"
aim.up_axis = "UP_Y"
scene.camera = cam
scene.render.filepath = r"E:\ZhangYunhao_Project04\_参考预览\纸片路面.png"
bpy.ops.render.render(write_still=True)
print("saved paper")
