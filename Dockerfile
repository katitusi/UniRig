# Dockerfile для UniRig inference - CPU only
FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    TZ=Etc/UTC

# Базовые зависимости + X11 для bpy + graphics
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git ca-certificates wget curl \
    libgl1 libxrender1 libxrandr2 libxinerama1 libxcursor1 \
    libx11-6 libxext6 libxfixes3 libxkbcommon0 libxkbcommon-x11-0 \
    libfreetype6 libfontconfig1 \
    libopengl0 libglu1-mesa libegl1 libgles2 \
    xvfb x11-utils \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Обновляем pip
RUN pip install --upgrade pip setuptools wheel

# Устанавливаем PyTorch для CUDA 12.1
RUN pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# Устанавливаем PyG зависимости (torch-cluster, torch-scatter, torch-sparse, spconv)
RUN pip install torch-cluster torch-scatter torch-sparse torch-geometric spconv-cu121 -f https://data.pyg.org/whl/torch-2.5.0+cu121.html 2>&1 | tail -5 || true

# Копируем requirements.txt и устанавливаем зависимости
COPY requirements.txt ./requirements.txt
RUN pip install \
    transformers==4.51.3 \
    python-box \
    einops \
    omegaconf \
    pytorch_lightning \
    lightning \
    addict \
    timm \
    fast-simplification \
    trimesh \
    open3d \
    pyrender \
    huggingface_hub \
    wandb \
    numpy \
    scikit-image \
    pillow \
    bpy \
 || true

# Кладем остальной код UniRig
COPY . /app

# Bash по умолчанию
CMD ["bash"]
