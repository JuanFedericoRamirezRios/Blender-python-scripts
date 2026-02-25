import bpy
import os

def CreateClearCollection(fatherScene= bpy.context.scene, name="New Collection"): 
    nameCollection = name
    if nameCollection in bpy.data.collections:
        collection = bpy.data.collections[nameCollection]
        for obj in collection.objects:
            bpy.data.objects.remove(obj)
        bpy.data.collections.remove(collection)
    newCollection = bpy.data.collections.new(name = nameCollection)
    fatherScene.collection.children.link(newCollection)
def ActiveCollection(name):
    bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection.children[name]
def CreateCube(size=2, location=(0,0,0), name = 'Cube'):
    bpy.ops.mesh.primitive_cube_add(size=size, location=location)
    bpy.context.object.name = name
    return bpy.context.object
def CreateSphere(radius = 1, location = (0,0,0), name = 'Sphere'):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=location)
    bpy.context.object.name = name
    return bpy.context.object
def ObtainNameFiles(folder=None, extension='.txt'):
    filePath = bpy.data.filepath
    if folder is None:
        directory = os.path.dirname(filePath)
    else:
        directory = os.path.dirname(filePath) + "\\" + folder 
    with os.scandir(directory) as files:
        fileNames = [(directory + "\\" + n.name) for n in files if n.is_file() and n.name.endswith(extension)]
    return fileNames
def SetMaterial(object, nameMaterial):
    material = bpy.data.materials.get(nameMaterial)
    object.data.materials.clear()
    object.data.materials.append(material)
def HideAnimation(object, frame):
    object.hide_viewport = True
    object.keyframe_insert(data_path="hide_viewport", frame=frame)
    object.hide_render = True
    object.keyframe_insert(data_path="hide_render", frame=frame)
def ShowAnimation(object, frame):
    object.hide_viewport = False
    object.keyframe_insert(data_path="hide_viewport", frame=frame)
    object.hide_render = False
    object.keyframe_insert(data_path="hide_render", frame=frame)
def BooleanModifier(type='DIFFERENCE', permanent = False, *, object1, object2):
    """type = DIFFERENCE | INTERSECT | UNION."""
    boolMod = object1.modifiers.new(name='Boolean_Modifier', type='BOOLEAN')
    boolMod.operation = type
    boolMod.object = object2
    # Apply the modifier (Make the change permanent): Recommended if change the position of object1 respect to object2
    if permanent:
        bpy.context.view_layer.objects.active = object1 
        bpy.ops.object.modifier_apply(modifier="Boolean_Modifier")


