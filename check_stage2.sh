#!/bin/bash
# Check for Stage 2 completion and copy result

RESULT_PATH="/app/results/dataset_inference_clean/sample/skeleton/result_fbx.fbx"
FINAL_DEST="/app/results/sample_rigged.fbx"

echo "Checking for Stage 2 output..."

if [ -f "$RESULT_PATH" ]; then
    echo "✅ Stage 2 completed successfully!"
    echo "Found result at: $RESULT_PATH"
    
    cp "$RESULT_PATH" "$FINAL_DEST"
    echo "✅ Copied to: $FINAL_DEST"
    
    ls -l "$FINAL_DEST"
else
    echo "⏳ Stage 2 is still running or failed."
    echo "Please check /app/stage2.log for details."
    tail -n 5 /app/stage2.log
fi
