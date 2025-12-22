import json
import struct
import os
import sys

file_path = '/app/results/sample_rigged.glb'

print(f"🔍 Checking: {file_path}")

if not os.path.exists(file_path):
    print("❌ Error: File not found!")
    sys.exit(1)

size = os.path.getsize(file_path)
print(f"📦 File Size: {size / 1024 / 1024:.2f} MB")

if size < 1000:
    print("❌ Error: File is too small (empty?)")
    sys.exit(1)

try:
    with open(file_path, 'rb') as f:
        magic = f.read(4)
        if magic != b'glTF':
            print("❌ Error: Not a valid GLB header!")
            sys.exit(1)
        
        version = struct.unpack('<I', f.read(4))[0]
        length = struct.unpack('<I', f.read(4))[0]
        
        # Read first chunk (JSON)
        chunk_length = struct.unpack('<I', f.read(4))[0]
        chunk_type = f.read(4)
        
        if chunk_type != b'JSON':
            print("❌ Error: First chunk is not JSON!")
            sys.exit(1)
            
        json_data = f.read(chunk_length)
        data = json.loads(json_data)
        
        # --- VALIDATION CHECKS ---
        print("-" * 30)
        
        # 1. Check Meshes
        if 'meshes' in data:
            print(f"✅ Geometry: Found {len(data['meshes'])} mesh(es).")
        else:
            print("❌ Error: No meshes found!")

        # 2. Check Skins (The most important part for rigging)
        if 'skins' in data:
            print(f"✅ RIGGING SUCCESS: Found {len(data['skins'])} skin definition(s).")
            for i, skin in enumerate(data['skins']):
                joints_count = len(skin.get('joints', []))
                print(f"   - Skin #{i}: Linked to {joints_count} bones (joints).")
        else:
            print("⚠️ FAILURE: No 'skins' found. The model contains geometry but NO RIG.")

        # 3. Check Nodes
        if 'nodes' in data:
            print(f"✅ Nodes: Found {len(data['nodes'])} nodes in the hierarchy.")

        print("-" * 30)
        if 'skins' in data and len(data['skins']) > 0:
            print("🎉 VERDICT: The GLB file is valid and contains rigging data!")
        else:
            print("🛑 VERDICT: The GLB file is valid but NOT rigged.")

except Exception as e:
    print(f"❌ Exception during check: {e}")
    sys.exit(1)
