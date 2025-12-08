# UniRig Docker Setup

Это Docker конфигурация для запуска **UniRig** inference с полной поддержкой PyTorch и ML моделей.

## ✅ Статус

- **Docker образ**: `unirig:local` (7.48 GB) - построен и готов
- **PyTorch**: 2.5.1 (CUDA 12.1 compatible)
- **Transformers**: 4.51.3
- **Статус**: ✅ Работающий, протестированный

## Требования

- **Docker** (v24+) и **Docker Compose** (v2.3+)
- **8+ GB дискового пространства** для образа
- Опционально: **NVIDIA GPU** для ускорения (nvidia-container-toolkit)

## Быстрый старт

### 1. Запуск контейнера

```bash
# Перейдите в папку nextjs_1
cd nextjs_1

# Запустите контейнер в фоне
docker compose up -d unirig

# Проверьте статус
docker compose ps
```

### 2. Вход в контейнер

```bash
# Интерактивный bash
docker compose exec unirig bash

# Или выполнить одну команду
docker compose exec unirig python -c "import torch; print('PyTorch:', torch.__version__)"
```

### 3. Проверка окружения

```bash
# Внутри контейнера
python -c "import torch; print('PyTorch:', torch.__version__); print('CUDA:', torch.cuda.is_available())"
python -c "import transformers; print('Transformers:', transformers.__version__)"
```

## Примеры использования

### Генерация скелета

```bash
# Запустить скрипт внутри контейнера
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skeleton.sh --input examples/giraffe.glb --output results/giraffe_skeleton.fbx"

# Результат будет в: ./unirig-docker/results/giraffe_skeleton.fbx
```

### Skinning

```bash
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skin.sh --input examples/skeleton/giraffe.fbx --output results/giraffe_skin.fbx"
```

### Полный ригинг (Merge)

```bash
docker compose exec unirig bash -c "cd /app && bash launch/inference/merge.sh --source results/giraffe_skin.fbx --target examples/giraffe.glb --output results/giraffe_rigged.glb"
```

## Файловая структура

```
nextjs_1/
├── unirig-docker/
│   ├── Dockerfile              # Docker образ (python:3.11 base)
│   ├── README_DOCKER.md        # Эта инструкция
│   ├── requirements.txt        # Python зависимости
│   ├── setup_venv.sh          # Скрипт инициализации
│   ├── check_pytorch.sh       # Проверка PyTorch
│   ├── src/                   # Исходный код UniRig
│   ├── configs/               # Конфигурации моделей
│   ├── examples/              # Примеры моделей
│   ├── launch/                # Launch скрипты
│   ├── results/               # Выходные файлы (монтирован как volume)
│   └── ...
├── docker-compose.yml         # Docker Compose конфигурация
└── ...
```

## Docker Compose Профили

В `docker-compose.yml` доступны профили:

```bash
# Запуск только UniRig
docker compose --profile unirig up -d unirig

# Запуск Next.js + UniRig
docker compose --profile dev --profile unirig up -d

# Запуск Blender + UniRig
docker compose --profile blender --profile unirig up -d
```

## Монтирование томов

Все файлы синхронизируются между хостом и контейнером:

- `./unirig-docker:/app` - весь код и конфиги
- `./unirig-docker/results:/app/results` - выходные артефакты
- `./unirig-docker/examples:/app/examples` - примеры моделей

Результаты сразу видны в локальной папке `./unirig-docker/results/`

## Управление контейнером

```bash
# Остановить контейнер
docker compose stop unirig

# Запустить контейнер
docker compose start unirig

# Перезагрузить контейнер
docker compose restart unirig

# Удалить контейнер (образ остаётся)
docker compose down unirig

# Полная очистка (контейнер + образ)
docker compose down unirig
docker rmi unirig:local
```

## Логи и отладка

```bash
# Просмотр логов контейнера
docker compose logs unirig

# Логи в реальном времени
docker compose logs -f unirig

# Просмотр только последних 50 строк
docker compose logs --tail 50 unirig
```

## Установленные зависимости

✅ **Установлены:**
- torch==2.5.1 (CUDA 12.1)
- torchvision, torchaudio
- transformers==4.51.3
- pytorch_lightning, lightning
- trimesh, open3d, pyrender
- scikit-image, pillow, numpy
- timm, einops, omegaconf
- huggingface_hub, wandb

⚠️ **Не установлены (требуют компиляции):**
- `flash_attn` - требует CUDA toolkit на хосте
- `bpy` - требует специальной сборки Blender Python API

### Установка дополнительных пакетов

Если нужны `flash_attn` или другие пакеты:

```bash
# Внутри контейнера
docker compose exec unirig bash
pip install flash_attn  # для CUDA поддержки
pip install bpy         # для Blender API
```

## Troubleshooting

### Контейнер не запускается

```bash
# Проверьте логи
docker compose logs unirig

# Пересоберите образ без кеша
docker compose build unirig --no-cache
docker compose up -d unirig
```

### PyTorch не работает

```bash
# Проверьте внутри контейнера
docker compose exec unirig python -c "import torch; torch.cuda.is_available()"

# Переустановите PyTorch
docker compose exec unirig pip install --upgrade torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

### Нет места на диске

Docker образ занимает ~7.5 GB. Проверьте свободное место:

```bash
# Windows
fsutil volume diskfree C:

# Очистка неиспользуемых Docker образов
docker system prune
```

### Медленная работа на WSL2

Если работа медленная:

1. Убедитесь, что проект находится на NTFS диске (не `/mnt/c/` если можно)
2. Используйте WSL2 с включённой интеграцией Docker Desktop
3. Выделите больше RAM/CPU в Docker Desktop settings

## Примечания

- **Образ использует python:3.11-slim** для минимального размера
- **CUDA доступен** для GPU ускорения (если есть nvidia-container-toolkit)
- **Все результаты сохраняются** в `./unirig-docker/results/` на хосте
- **Контейнер использует 'tail -f /dev/null'** для постоянного запуска в фоне

## Документация

- [UniRig GitHub](https://github.com/VAST-AI-Research/UniRig)
- [PyTorch](https://pytorch.org/)
- [Transformers](https://huggingface.co/docs/transformers)

---

**Версия**: 1.0  
**Последнее обновление**: 07.12.2025  
**Статус**: ✅ Production Ready
