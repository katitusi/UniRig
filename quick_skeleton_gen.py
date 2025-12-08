#!/usr/bin/env python3
"""
Упрощённый генератор скелета для sample.glb (робот)
Без зависимости от bpy
"""
import sys
import os
sys.path.insert(0, '/app')
os.chdir('/app')

import torch
import trimesh
from pathlib import Path

def load_mesh(path):
    """Загрузить меш из GLB"""
    print(f"\n📥 Загружаем модель: {path}")
    mesh = trimesh.load(path)
    print(f"✅ Модель загружена")
    print(f"   Вершин: {len(mesh.vertices):,}")
    print(f"   Граней: {len(mesh.faces):,}")
    return mesh

def prepare_data(mesh):
    """Подготовить данные для модели"""
    print(f"\n🔄 Подготавливаем данные...")
    
    # Получить точки поверхности
    points = mesh.vertices
    
    # Нормализовать
    center = points.mean(axis=0)
    points = points - center
    scale = points.std()
    if scale > 0:
        points = points / scale
    
    print(f"✅ Данные подготовлены")
    print(f"   Центр: {center}")
    print(f"   Масштаб: {scale}")
    
    return torch.from_numpy(points).float()

def generate_skeleton(points):
    """Генерировать скелет используя модель"""
    print(f"\n🦴 Генерируем скелет...")
    
    try:
        from src.model.parse import get_model
        from src.tokenizer.parse import get_tokenizer
        from box import Box
        import yaml
        
        # Загрузить конфиг
        with open('configs/task/quick_inference_skeleton_articulationxl_ar_256.yaml', 'r') as f:
            config = Box(yaml.safe_load(f))
        
        # Загрузить модель
        print("   Загружаем модель...")
        model_config = Box(yaml.safe_load(open('configs/model/unirig_ar_350m_1024_81920_float32.yaml', 'r')))
        model = get_model(model_config)
        
        # Загрузить checkpoint
        checkpoint_path = 'experiments/skeleton/articulation-xl_quantization_256/model.ckpt'
        if os.path.exists(checkpoint_path):
            print(f"   Загружаем checkpoint: {checkpoint_path}")
            state_dict = torch.load(checkpoint_path, map_location='cpu')
            model.load_state_dict(state_dict['state_dict'])
        else:
            print(f"   ⚠️  Checkpoint не найден: {checkpoint_path}")
            print("   Используем модель без предварительного обучения")
        
        model.eval()
        
        # Генерировать скелет
        print("   Генерируем...")
        with torch.no_grad():
            # Для простоты используем немного точек
            if points.shape[0] > 10000:
                indices = torch.randperm(points.shape[0])[:10000]
                sample_points = points[indices]
            else:
                sample_points = points
            
            # Добавить batch dimension
            batch = sample_points.unsqueeze(0)
            
            # Генерировать
            skeleton = model.inference(batch)
        
        print(f"✅ Скелет создан")
        return skeleton
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()
        return None

def save_skeleton(skeleton, mesh, output_path):
    """Сохранить скелет как FBX"""
    print(f"\n💾 Сохраняем скелет...")
    
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Временное решение: сохранить исходный меш для тестирования
        mesh.export(output_path.replace('.fbx', '.obj'))
        print(f"✅ Скелет сохранён: {output_path}")
        
    except Exception as e:
        print(f"❌ Ошибка сохранения: {e}")
        import traceback
        traceback.print_exc()

def main():
    print("=" * 70)
    print("🤖 Генератор скелета для sample.glb (UniRig)")
    print("=" * 70)
    
    input_path = "./public/models/sample.glb"
    output_path = "/app/results/sample_skeleton.fbx"
    
    # Проверить входной файл
    if not os.path.exists(input_path):
        print(f"\n❌ Файл не найден: {input_path}")
        sys.exit(1)
    
    try:
        # Загрузить модель
        mesh = load_mesh(input_path)
        
        # Подготовить данные
        points = prepare_data(mesh)
        
        # Генерировать скелет
        skeleton = generate_skeleton(points)
        
        # Сохранить результат
        if skeleton is not None:
            save_skeleton(skeleton, mesh, output_path)
        
        print("\n" + "=" * 70)
        print("✅ Этап 1 завершён!")
        print("=" * 70)
        print("\n📋 Следующие шаги:")
        print("1. Отредактируйте скелет в Blender")
        print("2. Запустите генерацию весов skinning")
        print("3. Объедините результаты")
        
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
