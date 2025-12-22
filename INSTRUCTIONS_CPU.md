# UniRig CPU Inference Guide

This guide describes how to run the full UniRig pipeline (Skeleton + Skinning) on a CPU-only environment using Docker.

## Prerequisites

- Docker and Docker Compose installed.
- The `unirig` service defined in `docker-compose.yml`.

## Quick Start

We have prepared scripts to automate the process.

### 1. Start the Container

```bash
docker-compose up -d unirig
```

### 2. Run the Full Pipeline

You can run the stages manually as follows:

#### Stage 1: Skeleton Prediction

Generates the skeleton from the input mesh.

```bash
docker-compose exec unirig bash -c "python run.py --task configs/task/quick_inference_skeleton_articulationxl_ar_256 --input ./public/models/sample.glb --output_dir ./results"
```

**Output:** `results/public/models/sample/predict_skeleton.npz`

#### Stage 2: Prepare Data

Moves the Stage 1 output to the correct input folder for Stage 2.

```bash
docker-compose exec unirig ./prepare_stage2.sh
```

#### Stage 3: Skinning (CPU Mode)

Generates skinning weights. Note the special environment variables for CPU support.

```bash
docker-compose exec unirig bash -c "export CUDA_VISIBLE_DEVICES='' && export SPCONV_ALGO=native && python run.py --task configs/task/my_skin_inference.yaml"
```

**Output:** `results/dataset_inference_clean/sample/skeleton/result_fbx.fbx`

#### Stage 4: Final Conversion

Verifies the output and converts the rigged FBX to GLB for web use.

```bash
docker-compose exec unirig ./check_stage2.sh
docker-compose exec unirig python stage3_convert.py
```

**Final Output:** `results/sample_rigged.glb`

## Technical Details (CPU Fixes)

To make UniRig work on CPU, the following changes were applied:

1.  **`spconv` Library:** Installed the CPU-compatible version of `spconv`.
2.  **Model Patch:** Patched `src/model/pointcept/models/PTv3Object.py` to handle `spconv` limitations on CPU (manually applying bias/activation).
3.  **Config:** Created `configs/task/my_skin_inference.yaml` to use the correct checkpoint and settings.
4.  **Environment:** Set `SPCONV_ALGO=native` to force native CPU implementation of sparse convolutions.
