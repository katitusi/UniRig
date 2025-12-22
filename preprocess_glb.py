#!/usr/bin/env python3
"""
Preprocess GLB file to raw_data.npz format for UniRig inference
"""
import os
import sys
import numpy as np
import trimesh

def preprocess_glb(glb_path, output_path):
    """
    Load GLB file and save as raw_data.npz
    """
    print(f"Loading GLB file: {glb_path}")
    mesh = trimesh.load(glb_path)
    
    if isinstance(mesh, trimesh.Scene):
        # If it's a scene, merge all meshes
        mesh = trimesh.util.concatenate(mesh.geometry.values())
    
    print(f"Mesh vertices: {mesh.vertices.shape}")
    print(f"Mesh faces: {mesh.faces.shape}")
    
    # Ensure normals are computed
    mesh.process()
    vertex_normals = mesh.vertex_normals
    face_normals = mesh.face_normals
    
    print(f"Vertex normals: {vertex_normals.shape}")
    print(f"Face normals: {face_normals.shape}")
    
    # Create raw_data npz file
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Initialize with dummy skeleton (single root joint) - will be predicted
    n_vertices = len(mesh.vertices)
    
    # Create dummy skeleton data
    joints = np.array([[0.0, 0.0, 0.0]], dtype=np.float16)  # Single root joint at origin
    parents = np.array([None], dtype=object)  # Root has no parent
    names = np.array(['root'], dtype=object)  # Root joint name
    matrix_local = np.eye(4, dtype=np.float16)[np.newaxis, :, :]  # Identity transform (1, 4, 4)
    tails = np.array([[0.0, 1.0, 0.0]], dtype=np.float16)  # Tail offset
    no_skin = np.array([False], dtype=bool)  # Root joint can have skin
    skin = np.ones((n_vertices, 1), dtype=np.float16)  # All vertices weighted to root joint
    
    data = {
        'vertices': mesh.vertices.astype(np.float16),
        'faces': mesh.faces.astype(np.int32),
        'vertex_normals': vertex_normals.astype(np.float16),
        'face_normals': face_normals.astype(np.float16),
        'joints': joints,
        'skin': skin,
        'parents': parents,
        'names': names,
        'matrix_local': matrix_local,
        'tails': tails,
        'no_skin': no_skin,
    }
    
    np.savez(output_path, **data)
    print(f"Saved raw_data.npz: {output_path}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python preprocess_glb.py <input_glb> [output_npz]")
        sys.exit(1)
    
    glb_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    if not os.path.exists(glb_path):
        print(f"Error: File not found: {glb_path}")
        sys.exit(1)
    
    if output_path is None:
        # Determine output path from input
        base_dir = os.path.dirname(glb_path)
        model_name = os.path.splitext(os.path.basename(glb_path))[0]
        output_dir = os.path.join(base_dir, model_name)
        output_path = os.path.join(output_dir, 'raw_data.npz')
    
    preprocess_glb(glb_path, output_path)
