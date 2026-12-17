# -*- coding: utf-8 -*-
"""
Blender headless (bpy) — عنوان 3D ذهبي لغولد لاين
يعمل بلا واجهة رسومية وبلا كرت شاشة (Cycles CPU).
التشغيل:  python3 blender_3d_title.py
المخرجات: goldline_3d_title.png (1280x720)
"""
import bpy, math

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# النص ثلاثي الأبعاد
bpy.ops.object.text_add()
txt = bpy.context.object
txt.data.body = "GOLD LINE"
txt.data.extrude = 0.05
txt.data.bevel_depth = 0.010
txt.data.bevel_resolution = 3
txt.data.align_x = 'CENTER'
txt.data.align_y = 'CENTER'
txt.data.size = 0.8
txt.location = (0, 0, 0.35)
txt.rotation_euler = (math.radians(84), 0, 0)

# مادة الذهب
mat = bpy.data.materials.new("Gold")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (1.0, 0.72, 0.22, 1)
bsdf.inputs["Metallic"].default_value = 1.0
bsdf.inputs["Roughness"].default_value = 0.18
txt.data.materials.append(mat)

# أرضية عاكسة واسعة
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, 0))
plane = bpy.context.object
pm = bpy.data.materials.new("Floor")
pm.use_nodes = True
pbsdf = pm.node_tree.nodes["Principled BSDF"]
pbsdf.inputs["Base Color"].default_value = (0.015, 0.025, 0.045, 1)
pbsdf.inputs["Roughness"].default_value = 0.25
pbsdf.inputs["Metallic"].default_value = 0.5
plane.data.materials.append(pm)

# خلفية داكنة كحلية
world = bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.015, 0.025, 0.045, 1)
bg.inputs["Strength"].default_value = 1.0

# الإضاءة: رئيسية + زرقاء خلفية
key = bpy.data.lights.new("Key", type='AREA')
key.energy = 2500; key.size = 5
ko = bpy.data.objects.new("KeyObj", key); scene.collection.objects.link(ko)
ko.location = (2.0, -4.0, 3.5)
ko.rotation_euler = (math.radians(40), 0, math.radians(-15))

rim = bpy.data.lights.new("Rim", type='AREA')
rim.energy = 900; rim.color = (0.55, 0.65, 1.0)
ro = bpy.data.objects.new("RimObj", rim); scene.collection.objects.link(ro)
ro.location = (-4.5, 2.0, 2.5)
ro.rotation_euler = (math.radians(65), 0, math.radians(55))

# الكاميرا
cam_data = bpy.data.cameras.new("Cam")
cam_data.lens = 50
cam = bpy.data.objects.new("CamObj", cam_data)
scene.collection.objects.link(cam)
cam.location = (0, -7.0, 1.4)
cam.rotation_euler = (math.radians(80), 0, 0)
scene.camera = cam

# إعدادات الرندر
scene.render.engine = 'CYCLES'
scene.cycles.samples = 48
scene.cycles.use_denoising = True
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.filepath = "/workspace/goldline_3d_title.png"
bpy.ops.render.render(write_still=True)
print("done")
