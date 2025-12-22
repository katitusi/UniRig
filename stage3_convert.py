import bpy
import sys
import os

def convert_fbx_to_glb(input_fbx, output_glb):
    print(f"🔄 Converting {input_fbx} to {output_glb}...")
    
    # Clear existing data
    bpy.ops.wm.read_factory_settings(use_empty=True)
    
    # Import FBX
    try:
        bpy.ops.import_scene.fbx(filepath=input_fbx)
        print("✅ FBX imported successfully")
    except Exception as e:
        print(f"❌ Failed to import FBX: {e}")
        return False

    # Export GLB
    try:
        bpy.ops.export_scene.gltf(
            filepath=output_glb,
            export_format='GLB',
            export_yup=True,
            export_apply=True
        )
        print(f"✅ GLB exported successfully to {output_glb}")
        return True
    except Exception as e:
        print(f"❌ Failed to export GLB: {e}")
        return False

if __name__ == "__main__":
    input_path = "/app/results/sample_rigged.fbx"
    output_path = "/app/results/sample_rigged.glb"
    
    if not os.path.exists(input_path):
        print(f"❌ Input file not found: {input_path}")
        sys.exit(1)
        
    success = convert_fbx_to_glb(input_path, output_path)
    sys.exit(0 if success else 1)
