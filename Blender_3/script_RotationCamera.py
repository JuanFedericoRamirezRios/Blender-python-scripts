# SELECT THE CAMERA OUT OF CAMERA VIEW BEFORE RUN THIS SCRIPT

import bpy
import math

Xs = 10
Ys = 10
Zs = 20
fps = 30
loop_seconds = 20 # secons for loop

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

# SELECT THE CAMERA OUT OF CAMERA VIEW BEFORE RUN THIS SCRIPT
camera = bpy.context.active_object

bpy.ops.object.empty_add(location=(Xs/2-0.5, Ys/2-0.5, 0))
focus_empty = bpy.context.active_object

bpy.ops.object.constraint_add(type="TRACK_TO")
bpy.context.object.constraints["Track To"].target = focus_empty
camera.parent = focus_empty

X=0
Y=1
Z=2

scene.frame_current = 1

focus_empty.keyframe_insert("rotation_euler", index=Z, frame=1)

focus_empty.rotation_euler[Z] = math.radians(360) + focus_empty.rotation_euler[Z]
focus_empty.keyframe_insert("rotation_euler", index=Z, frame=total_frames)

# Linear animation:
for fcurve in focus_empty.animation_data.action.fcurves:
    fcurve.extrapolation = "LINEAR"


