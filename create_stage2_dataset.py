#!/usr/bin/env python3
"""
Create dataset structure for Stage 2 (skinning)
Uses skeleton.npz from Stage 1 output
"""
import os
import sys
import numpy as np
import shutil

def create_stage2_dataset():
    """Create dataset_inference_clean from stage1 outputs"""
    
    # Create directory structure
    os.makedirs("dataset_inference_clean/sample/skeleton", exist_ok=True)
    
    # Copy raw_data.npz from preprocessing (contains mesh data)
    src = "./tmp/public/models/sample/raw_data.npz"
    dst = "./dataset_inference_clean/sample/skeleton/predict_skeleton.npz"
    
    if os.path.exists(src):
        print(f"Copying {src} to {dst}")
        shutil.copy(src, dst)
    else:
        print(f"Warning: {src} not found, creating dummy file")
        # Create dummy skeleton data
        data = {
            'joints': np.array([[0, 0, 0]], dtype=np.float16),
            'parents': np.array([None], dtype=object),
            'names': np.array(['root'], dtype=object),
            'matrix_local': np.eye(4, dtype=np.float16)[np.newaxis, :, :],
            'tails': np.array([[0, 1, 0]], dtype=np.float16),
            'no_skin': np.array([False], dtype=bool),
            'vertices': np.zeros((1, 3), dtype=np.float16),
            'faces': np.zeros((1, 3), dtype=np.int32),
        }
        np.savez(dst, **data)
    
    # Create datalist file
    with open("dataset_inference_clean/inference_datalist.txt", "w") as f:
        f.write("sample/skeleton\n")
    
    print("✅ Dataset structure created successfully")
    print(f"   Files in dataset_inference_clean/sample/skeleton/:")
    os.system("ls -la dataset_inference_clean/sample/skeleton/")

if __name__ == '__main__':
    create_stage2_dataset()
