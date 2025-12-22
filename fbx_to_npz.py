#!/usr/bin/env python3
"""
Convert skeleton FBX to predict_skeleton.npz for Stage 2 (skinning)
"""
import sys
import os
import numpy as np

def fbx_to_npz(fbx_path, output_path):
    """
    Convert FBX skeleton to NPZ format
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    try:
        import bpy
        
        # Clear scene
        bpy.ops.object.select_all(action='SELECT')
        bpy.ops.object.delete(use_global=False)
        
        # Import FBX
        print(f"Loading FBX: {fbx_path}")
        bpy.ops.import_scene.fbx(filepath=fbx_path)
        
        # Get armature object
        armature = None
        for obj in bpy.data.objects:
            if obj.type == 'ARMATURE':
                armature = obj
                break
        
        if armature is None:
            raise ValueError("No armature found in FBX file")
        
        print(f"Found armature: {armature.name}")
        
        # Extract skeleton data
        joints = []
        parents = []
        names = []
        matrix_local = []
        tails = []
        
        for bone in armature.data.bones:
            names.append(bone.name)
            # Get joint position
            joints.append(bone.head_local)
            # Get parent index
            if bone.parent:
                parent_idx = list(armature.data.bones).index(bone.parent)
                parents.append(parent_idx)
            else:
                parents.append(None)
            # Get local matrix
            matrix_local.append(bone.matrix_local)
            # Get tail
            tails.append(bone.tail_local)
        
        joints = np.array(joints, dtype=np.float16)
        tails = np.array(tails, dtype=np.float16)
        matrix_local = np.array(matrix_local, dtype=np.float16)
        names = np.array(names, dtype=object)
        parents = np.array(parents, dtype=object)
        no_skin = np.zeros(len(joints), dtype=bool)
        
        print(f"Extracted {len(joints)} joints")
        print(f"Joints shape: {joints.shape}")
        
        # Create predict_skeleton.npz with mesh data
        # For now, we'll use dummy mesh data (vertex and face data will be filled from input)
        # This is intermediate format for Stage 2
        data = {
            'joints': joints,
            'parents': parents,
            'names': names,
            'matrix_local': matrix_local,
            'tails': tails,
            'no_skin': no_skin,
            'vertices': np.zeros((1, 3), dtype=np.float16),  # Dummy
            'faces': np.zeros((1, 3), dtype=np.int32),      # Dummy
        }
        
        np.savez(output_path, **data)
        print(f"Saved predict_skeleton.npz: {output_path}")
        
        return True
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python fbx_to_npz.py <input_fbx> <output_npz>")
        sys.exit(1)
    
    fbx_path = sys.argv[1]
    output_path = sys.argv[2]
    
    if not os.path.exists(fbx_path):
        print(f"FBX file not found: {fbx_path}")
        sys.exit(1)
    
    success = fbx_to_npz(fbx_path, output_path)
    sys.exit(0 if success else 1)
