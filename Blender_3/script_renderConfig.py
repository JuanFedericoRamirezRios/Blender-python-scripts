import bpy
import os

fps = 30
fileFormat = "AVI_JPEG"

scene = bpy.context.scene

# Config the out file:
filePath = bpy.data.filepath
localDirectory = os.path.dirname(bpy.data.filepath)+'\\'
nameFile = os.path.basename(filePath)
nameFileWOextension, _ = os.path.splitext(nameFile)
scene.render.filepath = localDirectory + nameFileWOextension

# Config the FPSs
scene.render.fps = fps

# Config the file output format
scene.render.image_settings.file_format = fileFormat
scene.render.image_settings.quality = 90

# See alpha channels (transparencies) of every materials in view port
# for material in bpy.data.materials:
#     material.use_nodes = True
#     material.blend_method = 'HASHED'
#     print(f"Now you can see the transparency of material: {material.name}")


