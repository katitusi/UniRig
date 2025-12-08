#!/bin/bash
# Автоактивация venv для UniRig
source /app/.venv/bin/activate

# Добавим в PATH
export PATH="/app/.venv/bin:$PATH"

# Optional: cd в рабочую директорию
cd /app
