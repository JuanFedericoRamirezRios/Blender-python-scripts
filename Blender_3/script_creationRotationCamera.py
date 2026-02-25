import bpy
import numpy as np

fps = 30
loop_seconds = 20 # seconds for loop

total_frames = fps * loop_seconds
scene = bpy.context.scene
scene.render.fps = fps
scene.frame_start = 1
# scene.frame_end = total_frames

# scene.render.resolution_x = 1920
# scene.render.resolution_y = 1080

# scene.render.engine = "CYCLES"
# scene.cycles.device = "GPU"
# scene.cycles.device = "CPU"
# scene.cycles.samples = 300
# scene.view_settings.look = "Very High Contrast"

scene.frame_current = 1

nameCollection = "cameraRotation"
if nameCollection in bpy.data.collections:
    collection = bpy.data.collections[nameCollection]
    for obj in collection.objects:
        bpy.data.objects.remove(obj)
    bpy.data.collections.remove(collection)
newCollection = bpy.data.collections.new(name = nameCollection)
scene.collection.children.link(newCollection)

bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection.children[nameCollection]

bpy.ops.object.empty_add()
focus_empty = bpy.context.active_object

bpy.ops.object.camera_add()
camera = bpy.context.active_object
bpy.context.scene.camera = camera

bpy.ops.object.constraint_add(type="TRACK_TO")
bpy.context.object.constraints["Track To"].target = focus_empty
camera.parent = focus_empty

X=0
Y=1
Z=2

scene.frame_current = 1

focus_empty.keyframe_insert("rotation_euler", index=Z, frame=1)

focus_empty.rotation_euler[Z] = np.radians(360) + focus_empty.rotation_euler[Z]
focus_empty.keyframe_insert("rotation_euler", index=Z, frame=total_frames)

# Linear animation:
for fcurve in focus_empty.animation_data.action.fcurves:
    fcurve.extrapolation = "LINEAR"
