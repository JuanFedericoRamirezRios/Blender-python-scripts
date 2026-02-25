import bpy
# import os
import numpy as np

Xs = 10
Ys = 10
Zs = 20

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
def CreateSphere(radius = 1, location = (0,0,0), name = 'Sphere'):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=location)
    bpy.context.object.name = name
    return bpy.context.object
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

numSpheres = int(60)
radius = 1

fps = 30
step = 7 
scene = bpy.context.scene
scene.render.fps = fps
scene.frame_end = step*numSpheres+2*fps

scene.frame_current = 1

CreateClearCollection(name="NCs")
ActiveCollection("NCs")

for n in range(numSpheres):
    x = np.random.randint(Xs+1)
    y = np.random.randint(Ys+1)
    z = np.random.randint(Zs+1)
    sphere = CreateSphere(radius = radius, location = (x-0.5, y-0.5, z-0.5), name = 'NC_' + str(n))
    SetMaterial(sphere, 'NC Material')
    oxide = bpy.data.objects.get('Oxide')
    BooleanModifier(type='INTERSECT', object1=sphere, object2=oxide)
    HideAnimation(object=sphere, frame=1)
    ShowAnimation(object=sphere, frame=step*n+fps)







