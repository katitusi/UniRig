#!/bin/bash
# Prepare data for Stage 2 (Skinning)

# Source NPZ from Stage 1 output
# Note: The name might be 'skeleton.npz' or 'predict_skeleton.npz' depending on my code change
# I set export_npz: predict_skeleton in config, so it should be predict_skeleton.npz
SRC_NPZ="/app/results/public/models/sample/predict_skeleton.npz"
DST_NPZ="/app/dataset_inference_clean/sample/skeleton/raw_data.npz"

echo "Checking for Stage 1 output at $SRC_NPZ..."

if [ -f "$SRC_NPZ" ]; then
    echo "✅ Found Stage 1 output!"
    echo "Copying to Stage 2 input directory..."
    mkdir -p $(dirname $DST_NPZ)
    cp "$SRC_NPZ" "$DST_NPZ"
    echo "✅ Data prepared for Stage 2."
    ls -l "$DST_NPZ"
else
    echo "❌ Stage 1 output not found yet."
    echo "Please wait for Stage 1 to complete."
    exit 1
fi
