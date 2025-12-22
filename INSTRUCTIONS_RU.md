# Инструкция по AI Риггингу (UniRig) на CPU

Эта инструкция описывает полный процесс автоматического создания рига (скелета и скиннинга) для 3D-модели с использованием нейросети UniRig.

> **Важно**: Этот процесс настроен для работы на **CPU** (без видеокарты NVIDIA), поэтому используются специальные флаги и патчи.

## 📋 Подготовка

Убедитесь, что контейнер запущен:

```bash
docker-compose up -d unirig
```

## 🚀 Пошаговый процесс

### Шаг 0: Входные данные

Поместите вашу 3D-модель (в формате `.glb`) в папку `public/models/`.
В примерах ниже мы используем файл: `sample.glb`.

### Шаг 1: Генерация скелета (Skeleton Prediction)

На этом этапе нейросеть анализирует форму модели и строит иерархию костей.

Выполните команду:
```bash
docker-compose exec unirig bash -c "python run.py --task configs/task/quick_inference_skeleton_articulationxl_ar_256 --input ./public/models/sample.glb --output_dir ./results"
```

**Что создается:**
- Файл `predict_skeleton.npz` в папке результатов. Это математическое описание скелета.

### Шаг 2: Подготовка данных (Data Preparation)

Нам нужно переместить результат первого этапа в правильную папку для второго этапа. Мы сделали для этого скрипт.

Выполните команду:
```bash
docker-compose exec unirig ./prepare_stage2.sh
```

### Шаг 3: Генерация скиннинга (Skinning Prediction)

Самый сложный этап. Нейросеть определяет, какие вершины модели к каким костям привязаны (веса).
Так как мы работаем на CPU, мы используем специальные настройки (`SPCONV_ALGO=native`), чтобы библиотека `spconv` не выдавала ошибку.

Выполните команду:
```bash
docker-compose exec unirig bash -c "export CUDA_VISIBLE_DEVICES='' && export SPCONV_ALGO=native && python run.py --task configs/task/my_skin_inference.yaml"
```

**Что создается:**
- Файл `result_fbx.fbx`. Это модель с костями, но в формате FBX, который не всегда удобен для веба.

### Шаг 4: Конвертация и Сборка (Final Conversion)

Мы используем встроенный в контейнер Blender (через Python API `bpy`), чтобы конвертировать FBX обратно в GLB и проверить корректность.

1. Проверяем наличие файлов:
```bash
docker-compose exec unirig ./check_stage2.sh
```

2. Запускаем конвертер:
```bash
docker-compose exec unirig python stage3_convert.py
```

**Что создается:**
- Финальный файл: `results/sample_rigged.glb`

## 🏁 Результат

Готовый файл находится внутри контейнера по пути `/app/results/sample_rigged.glb`.

Чтобы скопировать его к себе на компьютер (в папку `public`):

```powershell
docker cp nextjs_unirig:/app/results/sample_rigged.glb ./public/sample_rigged.glb
```

Теперь файл `sample_rigged.glb` можно открывать в любом 3D-просмотрщике или использовать в игре/сайте.
