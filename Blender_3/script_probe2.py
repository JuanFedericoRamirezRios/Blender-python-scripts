import bpy

scene = bpy.context.scene
def BooleanModifier(type='DIFFERENCE', permanent = False, *, object1, object2):
    """type = DIFFERENCE | INTERSECT | UNION."""
    boolMod = object1.modifiers.new(name='Boolean_Modifier', type='BOOLEAN')
    boolMod.operation = type
    boolMod.object = object2
    # Apply the modifier (Make the change permanent): Recommended if change the position of object1 respect to object2
    if permanent:
        bpy.context.view_layer.objects.active = object1 
        bpy.ops.object.modifier_apply(modifier="Boolean_Modifier")

obj1 = bpy.data.objects.get('Suzanne')
obj2 = bpy.data.objects.get('Cylinder')

BooleanModifier(object1=obj1, object2=obj2)


