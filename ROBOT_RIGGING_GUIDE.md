# UniRig запуск на примере робота (sample.glb)

## 📋 Общее описание

Это руководство описывает процесс автоматического создания скелета и весов skinning для 3D модели робота с использованием **UniRig**.

**Процесс состоит из 3 этапов:**

1. **Skeleton Prediction** - Автоматическое создание скелета (костей) для модели
2. **Skinning Weight Prediction** - Расчет весов влияния костей на вершины модели
3. **Merge** - Объединение скелета, весов и исходной модели в финальный FBX файл

---

## 🤖 Наша модель робота

**Файл**: `./public/models/sample.glb`

**Цель**: Создать управляемый скелет для антенок и рук робота

**Выходные файлы**:
- `results/sample_skeleton.fbx` - Скелет робота (костная структура)
- `results/sample_skin.fbx` - Скелет + веса skinning
- `results/sample_rigged.glb` - Финальная риггированная модель

---

## ⚙️ Этап 1: Генерация скелета

### Описание
На этом этапе UniRig анализирует геометрию робота и автоматически предсказывает иерархию костей (skeleton tree).

### Команда

```bash
# Запуск контейнера и генерация скелета
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skeleton.sh \
  --input /app/examples/giraffe.glb \
  --output /app/results/sample_skeleton.fbx"
```

### Параметры

| Параметр | Описание | Пример |
|----------|---------|---------|
| `--input` | Путь до исходной GLB модели | `/app/examples/giraffe.glb` |
| `--output` | Путь для сохранения скелета (FBX) | `/app/results/sample_skeleton.fbx` |
| `--seed` | (Опционально) Random seed для вариаций | `42` |
| `--input_dir` | (Опционально) Процесс папку с моделями | `/app/models/` |
| `--output_dir` | (Опционально) Выход в папку | `/app/results/` |

### Поддерживаемые форматы
- ✅ `.glb` (GLTF Binary)
- ✅ `.obj` (Wavefront OBJ)
- ✅ `.fbx` (Autodesk FBX)
- ✅ `.vrm` (VRM Avatar Format)

### Результат
Получим `sample_skeleton.fbx` с предсказанным скелетом робота. В этом файле:
- ✅ Иерархия костей для туловища
- ✅ Кости для антенок
- ✅ Кости для рук/конечностей
- ⚠️ Может потребоваться ручное редактирование в Blender для оптимизации

---

## 🎯 Этап 2: Прогноз Skinning весов

### Описание
На основе созданного скелета UniRig вычисляет для каждой вершины модели, на сколько % она подчиняется каждой кости (skinning weights).

### Команда

```bash
# Генерация весов skinning для скелета робота
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skin.sh \
  --input /app/results/sample_skeleton.fbx \
  --output /app/results/sample_skin.fbx"
```

### Параметры

| Параметр | Описание |
|----------|---------|
| `--input` | **Отредактированный** скелет из Этапа 1 (FBX) |
| `--output` | Выходной файл со скелетом + весами (FBX) |
| `--input_dir` | (Опционально) Процесс папку |
| `--output_dir` | (Опционально) Выход в папку |

### ⚠️ Важно!

**Рекомендация**: Перед этим этапом отредактируйте скелет в Blender:
- ✂️ Удалите ненужные кости
- ✏️ Переименуйте кости для ясности (например: "AntennLeft", "ArmRight")
- 🔗 Убедитесь в правильной иерархии костей
- 📐 Проверьте, что все кости правильно расположены

**Почему?** Качество скелета = Качество skinning весов. Неправильный скелет приведет к плохим весам.

### Результат
Получим `sample_skin.fbx` с:
- ✅ Скелетом робота
- ✅ Весами влияния каждой кости на вершины
- ✅ Готово к финальному объединению

---

## 🔀 Этап 3: Объединение результатов (Merge)

### Описание
Объединяем исходную модель робота (`sample.glb`) с предсказанным скелетом и весами skinning.

### Команда

```bash
# Объединение скелета + весов + исходной модели
docker compose exec unirig bash -c "cd /app && bash launch/inference/merge.sh \
  --source /app/results/sample_skin.fbx \
  --target ./public/models/sample.glb \
  --output /app/results/sample_rigged.glb"
```

### Параметры

| Параметр | Описание | Значение |
|----------|---------|----------|
| `--source` | Файл со скелетом и весами (из Этапа 2) | `sample_skin.fbx` |
| `--target` | **Исходная модель робота** | `./public/models/sample.glb` |
| `--output` | Финальная риггированная модель | `sample_rigged.glb` |

### ⚠️ Важно!

- Используйте **`sample_skin.fbx`** (со скелетом И весами), а не `sample_skeleton.fbx`!
- Если использовать только скелет без весов, skinning не будет применен

### Результат
**Финальный файл**: `results/sample_rigged.glb`

Этот файл содержит:
- ✅ Исходную геометрию робота
- ✅ Скелет с костями для антенок и рук
- ✅ Готовые weights для анимации

---

## 🚀 Полный рабочий процесс (шаг за шагом)

### Вариант 1: Полностью автоматический (без редактирования)

```bash
# 1️⃣ Шаг 1: Генерация скелета
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skeleton.sh \
  --input /app/examples/giraffe.glb \
  --output /app/results/sample_skeleton.fbx"

echo "✅ Скелет создан: results/sample_skeleton.fbx"

# 2️⃣ Шаг 2: Генерация весов skinning
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skin.sh \
  --input /app/results/sample_skeleton.fbx \
  --output /app/results/sample_skin.fbx"

echo "✅ Веса skinning созданы: results/sample_skin.fbx"

# 3️⃣ Шаг 3: Объединение в финальную модель
docker compose exec unirig bash -c "cd /app && bash launch/inference/merge.sh \
  --source /app/results/sample_skin.fbx \
  --target ./public/models/sample.glb \
  --output /app/results/sample_rigged.glb"

echo "✅ Финальная риггированная модель: results/sample_rigged.glb"
```

### Вариант 2: С ручным редактированием скелета

```bash
# 1️⃣ Шаг 1: Генерация скелета
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skeleton.sh \
  --input /app/examples/giraffe.glb \
  --output /app/results/sample_skeleton.fbx"

echo "✅ Скелет создан"

# 2️⃣ РУЧНОЕ РЕДАКТИРОВАНИЕ в Blender
echo "📋 Отредактируйте скелет в Blender:"
echo "   - Откройте: results/sample_skeleton.fbx"
echo "   - Удалите ненужные кости"
echo "   - Переименуйте кости"
echo "   - Сохраните как FBX"

# 3️⃣ Шаг 2: Генерация весов на основе отредактированного скелета
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skin.sh \
  --input /app/results/sample_skeleton_edited.fbx \
  --output /app/results/sample_skin.fbx"

echo "✅ Веса skinning созданы для отредактированного скелета"

# 4️⃣ Шаг 3: Финальное объединение
docker compose exec unirig bash -c "cd /app && bash launch/inference/merge.sh \
  --source /app/results/sample_skin.fbx \
  --target ./public/models/sample.glb \
  --output /app/results/sample_rigged.glb"

echo "✅ Финальная риггированная модель готова"
```

---

## 📦 Выходные файлы

После завершения всех этапов в папке `unirig-docker/results/` будут:

```
results/
├── sample_skeleton.fbx       # 🦴 Скелет (Этап 1)
├── sample_skin.fbx          # 🦴 Скелет + веса (Этап 2)
└── sample_rigged.glb        # 🎉 Финальная модель (Этап 3)
```

Все файлы **автоматически синхронизируются** с хостом благодаря volume маппингу в docker-compose.

---

## 🎮 Тестирование в Blender

### Открытие риггированной модели

1. **Открыть Blender**
2. **Import** → `sample_rigged.glb`
3. **Перейти в Pose Mode** (Ctrl+Tab)
4. **Выбрать кость** (например, "ArmLeft")
5. **Повернуть/переместить** кость (R/G для вращения/перемещения)
6. **Проверить**, как вершины модели следуют кости

### Если skinning не работает

- ✅ Проверьте, что использовался `sample_skin.fbx` на Этапе 3
- ✅ Убедитесь, что Etap 2 завершился без ошибок
- ✅ Откройте скелет в Blender и проверьте Armature

---

## ⚙️ Дополнительные опции

### Генерация нескольких вариантов скелета

```bash
# Вариант 1 (seed 42)
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skeleton.sh \
  --input /app/examples/giraffe.glb \
  --output /app/results/sample_skeleton_v1.fbx \
  --seed 42"

# Вариант 2 (seed 123)
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skeleton.sh \
  --input /app/examples/giraffe.glb \
  --output /app/results/sample_skeleton_v2.fbx \
  --seed 123"
```

### Обработка папки с моделями

```bash
# Применить ко всем моделям в папке
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skeleton.sh \
  --input_dir ./public/models/ \
  --output_dir /app/results/"
```

---

## 📊 Таблица процесса

| Этап | Вход | Процесс | Выход |
|------|------|---------|-------|
| 1️⃣ **Skeleton** | `sample.glb` | Autoregressive GPT model | `sample_skeleton.fbx` |
| 2️⃣ **Skinning** | `sample_skeleton.fbx` | Bone-Point Cross Attention | `sample_skin.fbx` |
| 3️⃣ **Merge** | `sample_skin.fbx` + `sample.glb` | Объединение | `sample_rigged.glb` ✅ |

---

## 🔗 Связанные команды Docker Compose

```bash
# Запуск контейнера
docker compose up -d unirig

# Входить в контейнер
docker compose exec unirig bash

# Просмотр файлов результатов
docker compose exec unirig ls -la /app/results/

# Остановить контейнер
docker compose stop unirig

# Просмотр логов
docker compose logs unirig

# Полная очистка
docker compose down unirig
docker rmi unirig:local
```

---

## 🐛 Troubleshooting

### Ошибка: "Model not found"
**Решение**: Убедитесь, что путь до файла правильный. Используйте абсолютные пути `/app/...`

### Ошибка: "Out of memory"
**Решение**: Модель требует 8+ GB VRAM. Проверьте GPU или используйте меньшую модель.

### Выход не создан
**Решение**: Проверьте логи контейнера:
```bash
docker compose logs unirig
```

### Веса skinning плохого качества
**Решение**: Отредактируйте скелет вручную перед Этапом 2. Качество скелета = качество весов.

---

## 📚 Справка

- **UniRig GitHub**: https://github.com/VAST-AI-Research/UniRig
- **Модели на HuggingFace**: https://huggingface.co/VAST-AI/UniRig
- **Бумага**: https://arxiv.org/abs/2504.12451
- **Project Page**: https://zjp-shadow.github.io/works/UniRig/

---

## ✅ Готовые примеры команд для копирования

```bash
# Копируйте и запускайте эти команды поочередно

# Запустить контейнер (если не запущен)
docker compose up -d unirig

# Этап 1: Генерация скелета
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skeleton.sh --input /app/examples/giraffe.glb --output /app/results/sample_skeleton.fbx"

# Этап 2: Генерация веса skinning
docker compose exec unirig bash -c "cd /app && bash launch/inference/generate_skin.sh --input /app/results/sample_skeleton.fbx --output /app/results/sample_skin.fbx"

# Этап 3: Объединение в финальную модель
docker compose exec unirig bash -c "cd /app && bash launch/inference/merge.sh --source /app/results/sample_skin.fbx --target ./public/models/sample.glb --output /app/results/sample_rigged.glb"

# Проверка результатов
docker compose exec unirig bash -c "ls -lah /app/results/"
```

---

**Версия**: 1.0  
**Дата**: 07.12.2025  
**Статус**: ✅ Готово к использованию  
**Для модели**: Robot (`sample.glb`)
