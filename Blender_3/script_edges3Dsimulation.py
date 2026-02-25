import bpy


Xs = 10
Ys = 10
Zs = 20
cross = 0.1 # cross section.


#bpy.ops.mesh.primitive_cube_add(size = 1, location=(Xs/2 - 0.5, Ys/2 - 0.5, Zs/2 - 0.5), scale=(Xs, Ys, Zs))

# Edges x:

bpy.ops.mesh.primitive_cube_add(size = 1, location=(Xs/2-0.5, -0.5-cross/2, -0.5-cross/2), scale=(Xs+2*cross, cross, cross))
edgeX = [bpy.context.active_object]
bpy.ops.object.transform_apply() # Now the edge is not at scale

for n in range(3):
    bpy.ops.object.duplicate(linked = True) #This is a clone
    edgeX.append(bpy.context.active_object)

edgeX[1].location.z = edgeX[0].location.z + Zs + cross

edgeX[2].location.z = edgeX[0].location.z + Zs + cross
edgeX[2].location.y = edgeX[0].location.y + Ys + cross 

edgeX[3].location.y = edgeX[0].location.y + Ys + cross

# Edges y:

bpy.ops.mesh.primitive_cube_add(size = 1, location=(-0.5-cross/2, Ys/2-0.5, -0.5-cross/2), scale=(cross, Ys+2*cross, cross))
edgeY = [bpy.context.active_object]
bpy.ops.object.transform_apply() # Now the edge is not at scale

for n in range(3):
    bpy.ops.object.duplicate(linked = True) #This is a clone
    edgeY.append(bpy.context.active_object)

edgeY[1].location.x = edgeY[0].location.x + Xs + cross

edgeY[2].location.z = edgeY[0].location.z + Zs + cross
edgeY[2].location.x = edgeY[0].location.x + Xs + cross 

edgeY[3].location.z = edgeY[0].location.z + Zs + cross

# Edges z:

bpy.ops.mesh.primitive_cube_add(size = 1, location=(-0.5-cross/2, -0.5-cross/2, Zs/2-0.5), scale=(cross, cross, Zs+2*cross))
edgeZ = [bpy.context.active_object]
bpy.ops.object.transform_apply() # Now the edge is not at scale

for n in range(3):
    bpy.ops.object.duplicate(linked = True) #This is a clone
    edgeZ.append(bpy.context.active_object)

edgeZ[1].location.x = edgeZ[0].location.x + Xs + cross

edgeZ[2].location.y = edgeZ[0].location.y + Ys + cross
edgeZ[2].location.x = edgeZ[0].location.x + Xs + cross 

edgeZ[3].location.y = edgeZ[0].location.y + Ys + cross


bpy.ops.object.select_all(action='DESELECT')

for n in range(4):
    edgeX[n].select_set(True)
    edgeY[n].select_set(True)
    edgeZ[n].select_set(True)
    
bpy.ops.object.join()

edges = bpy.context.active_object

# material = bpy.data.materials.new(name = 'Edge material')
# material.use_nodes = True
# mat_nodes = material.node_tree.nodes
# mat_nodes['Principled BSDF'].inputs['Base Color'].default_value = (0, 0, 0, 1.0) # black with alpha 1.0
# edges.data.materials.append(material)