import bpy
import os

class MAIN_CLASS:
    Zs = 14
    def __init__(s):
        s.scene = bpy.context.scene
        
        folderConfigs = "configurationsCycle0"

        fps = 30
        s.step = int(fps) # fps of each CVo
        s.scene.render.fps = fps

        filePath = bpy.data.filepath
        directory = os.path.dirname(filePath) + "\\" + folderConfigs 
        with os.scandir(directory) as files:
            fileNames = [(directory + "\\" + n.name) for n in files if n.is_file() and n.name.endswith(".txt")]

        s.materialVo = bpy.data.materials.get('Vo Material')
        s.materialNC = bpy.data.materials.get('NC Material')

        s.FirstState(fileNames[0])

        s.scene.frame_end = len(fileNames) * s.step

        for n in range(1, len(fileNames)):
            s.AnimateFrame(fileNames[n], n * s.step)

    def ObtainListVoxels(s, fileName):
        listVoxels = []
        print('Reading:', end = ' ')

        file = open(fileName)
        print(file.name)
        dimensions = file.readline()
        Xs = int(list(dimensions.split(" "))[0])
        Ys = int(list(dimensions.split(" "))[1])
        Zs = int(list(dimensions.split(" "))[2])
        for z in range(Zs):
            for y in range(Ys):
                for x in range(Xs):
                    VoState = file.readline()
                    if not VoState: # It is the final of file
                        print('Data incomplete')
                        file.close()
                        return
                    listVoxels.append([x, y, z, int(VoState)])
        file.close()

        #Remove edges
        nVoxel = int(0)
        while nVoxel < len(listVoxels):
            if (listVoxels[nVoxel][0]) == 0 or (listVoxels[nVoxel][0] == Xs-1) or (listVoxels[nVoxel][1] == 0) or (listVoxels[nVoxel][1] == Ys-1) or (listVoxels[nVoxel][2] == 0) or (listVoxels[nVoxel][2] == Zs-1):
                del listVoxels[nVoxel] # This decrement len(voxels)
            else: 
                nVoxel = nVoxel + 1 
        for nVoxel in range(len(listVoxels)): # Move coordenates to 0, 0, 0
            listVoxels[nVoxel][0] = listVoxels[nVoxel][0] - 1
            listVoxels[nVoxel][1] = listVoxels[nVoxel][1] - 1
            listVoxels[nVoxel][2] = listVoxels[nVoxel][2] - 1
        
        return listVoxels

    def FirstState(s, fileName):
        s.scene.frame_current = 1

        listVoxels = s.ObtainListVoxels(fileName)

        voxel = bpy.data.objects.get('0_0_0')
        sphere = bpy.data.objects.get('Oion_0_0_0')
        
        for n in listVoxels:
            voxel = bpy.data.objects.get(str(n[0]) + '_' + str(n[1]) + '_' + str(n[2]))
            voxel.data.materials.clear()
            if n[3] == 0:
                voxel.data.materials.append(s.materialVo)
                voxel.hide_viewport = True
                voxel.keyframe_insert(data_path="hide_viewport", frame=1)
                voxel.hide_render = True
                voxel.keyframe_insert(data_path="hide_render", frame=1)
            elif n[3] == 1:
                voxel.data.materials.append(s.materialVo)
                voxel.hide_viewport = False
                voxel.keyframe_insert(data_path="hide_viewport", frame=1)
                voxel.hide_render = False
                voxel.keyframe_insert(data_path="hide_render", frame=1)
            elif n[3] == 2:
                voxel.data.materials.append(s.materialNC)
                voxel.hide_viewport = False
                voxel.hide_render = False
            sphere = bpy.data.objects.get('Oion_' + str(n[0]) + '_' + str(n[1]) + '_' + str(n[2]))
            sphere.hide_viewport = True
            sphere.keyframe_insert(data_path="hide_viewport", frame=1)
            sphere.hide_render = True
            sphere.keyframe_insert(data_path="hide_render", frame=1)
        
        s.pastListVoxels = listVoxels

    def AnimateFrame(s, fileName, keyFrame):
        listVoxels = s.ObtainListVoxels(fileName)

        VoGen = False
        VoRec = False

        voxel = bpy.data.objects.get('0_0_0')
        for n, voxData in enumerate(listVoxels):
            voxel = bpy.data.objects.get(str(voxData[0]) + '_' + str(voxData[1]) + '_' + str(voxData[2]))
            if voxData[3] == 0:
                voxel.hide_viewport = True
                voxel.keyframe_insert(data_path="hide_viewport", frame=keyFrame)
                voxel.hide_render = True
                voxel.keyframe_insert(data_path="hide_render", frame=keyFrame)
            elif voxData[3] == 1:
                voxel.hide_viewport = False
                voxel.keyframe_insert(data_path="hide_viewport", frame=keyFrame)
                voxel.hide_render = False
                voxel.keyframe_insert(data_path="hide_render", frame=keyFrame)
            
            if(s.pastListVoxels[n][3] != voxData[3]): # Change the Vo state of voxel
                # nameOion = 'Oion_' + str(voxData[0]) + '_' + str(voxData[1]) + '_' + str(voxData[2])
                if(s.pastListVoxels[n][3] == 0): 
                    s.GenerateVo(voxData[0], voxData[1], voxData[2], keyFrame)
                elif(s.pastListVoxels[n][3] == 1):
                    s.RecombinVo(voxData[0], voxData[1], voxData[2], keyFrame)

        s.pastListVoxels = listVoxels
    
    def GenerateVo(s, x, y, z, keyFrame):
        sphere = bpy.data.objects.get('Oion_' + str(x) + '_' + str(y) + '_' +  str(z))

        # hide
        # sphere.hide_viewport = True
        # sphere.keyframe_insert(data_path="hide_viewport", frame=keyFrame)
        # sphere.hide_render = True
        # sphere.keyframe_insert(data_path="hide_render", frame=keyFrame)

        # move to original position
        sphere.location.z = s.Zs-1-z
        sphere.keyframe_insert(data_path="location", frame=keyFrame)

        # show in the origional position
        sphere.hide_viewport = False
        sphere.keyframe_insert(data_path="hide_viewport", frame=keyFrame)
        sphere.hide_render = False
        sphere.keyframe_insert(data_path="hide_render", frame=keyFrame)

        # move to the electrode
        electrodeLocation = s.Zs-0.5
        sphere.location.z = electrodeLocation
        sphere.keyframe_insert(data_path="location", frame = keyFrame + s.step)


    def RecombinVo(s, x, y, z, keyFrame):
        sphere = bpy.data.objects.get('Oion_' + str(x) + '_' + str(y) + '_' +  str(z))

        # hide
        # sphere.hide_viewport = True
        # sphere.keyframe_insert(data_path="hide_viewport", frame=keyFrame)
        # sphere.hide_render = True
        # sphere.keyframe_insert(data_path="hide_render", frame=keyFrame)

        # move to the electrode
        electrodeLocation = s.Zs-0.5
        sphere.location.z = electrodeLocation
        sphere.keyframe_insert(data_path="location", frame = keyFrame-s.step)

        # show in the electrode
        sphere.hide_viewport = False
        sphere.keyframe_insert(data_path="hide_viewport", frame=keyFrame-s.step)
        sphere.hide_render = False
        sphere.keyframe_insert(data_path="hide_render", frame=keyFrame-s.step)

        # move to original position
        sphere.location.z = s.Zs-1-z
        sphere.keyframe_insert(data_path="location", frame=keyFrame)

        # hide
        sphere.hide_viewport = True
        sphere.keyframe_insert(data_path="hide_viewport", frame=keyFrame)
        sphere.hide_render = True
        sphere.keyframe_insert(data_path="hide_render", frame=keyFrame)


obj = MAIN_CLASS()