import bpy

bpy.ops.wm.read_factory_settings(use_empty=True)

bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
box = bpy.context.active_object
glass = bpy.data.materials.new("Glass")
glass.use_nodes = True
bsdf = next(node for node in glass.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
bsdf.inputs["Base Color"].default_value = (0.86, 0.93, 0.96, 1)
bsdf.inputs["Roughness"].default_value = 0.08
if "Transmission Weight" in bsdf.inputs:
    bsdf.inputs["Transmission Weight"].default_value = 0.92
box.data.materials.append(glass)

bpy.ops.mesh.primitive_plane_add(size=0.72, location=(0, 0, 0.52))
plate = bpy.context.active_object
plate.rotation_euler = (0, 0, 0)
ink = bpy.data.materials.new("Letter")
ink.use_nodes = True
ink.blend_method = "BLEND"
tree = ink.node_tree
letter = tree.nodes.new("ShaderNodeTexImage")
letter.image = bpy.data.images.load(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Engraved\Q.png")
bsdf = next(node for node in tree.nodes if node.type == "BSDF_PRINCIPLED")
tree.links.new(letter.outputs["Color"], bsdf.inputs["Base Color"])
tree.links.new(letter.outputs["Alpha"], bsdf.inputs["Alpha"])
plate.data.materials.append(ink)

scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 24
scene.render.resolution_x = 900
scene.render.resolution_y = 700
scene.render.film_transparent = False
world = bpy.data.worlds.new("World")
world.use_nodes = True
bg = next(node for node in world.node_tree.nodes if node.type == "BACKGROUND")
bg.inputs["Color"].default_value = (0.72, 0.38, 0.08, 1)
scene.world = world
bpy.ops.object.light_add(type="AREA", location=(2.2, -1.6, 2.4))
bpy.context.active_object.data.energy = 80
bpy.context.active_object.data.size = 2
cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (2.1, -2.4, 1.5)
aim = cam.constraints.new("TRACK_TO")
aim.target = box
aim.track_axis = "TRACK_NEGATIVE_Z"
aim.up_axis = "UP_Y"
scene.camera = cam
scene.render.filepath = r"E:\ZhangYunhao_Project04\_参考预览\透明匣子.png"
bpy.ops.render.render(write_still=True)
print("saved vial")
