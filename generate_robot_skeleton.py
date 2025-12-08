#!/usr/bin/env python3
"""
Генератор скелета для 3D моделей используя UniRig
Для файла: sample.glb (робот)
"""
import sys
import os
sys.path.insert(0, '/app')

from pathlib import Path
from src.inference.skeleton import SkeletonGenerator

def main():
    input_path = "./public/models/sample.glb"
    output_path = "/app/results/sample_skeleton.fbx"
    
    print("=" * 60)
    print("🤖 UniRig Skeleton Generator для sample.glb")
    print("=" * 60)
    
    # Проверить входной файл
    if not os.path.exists(input_path):
        print(f"❌ Входной файл не найден: {input_path}")
        sys.exit(1)
    
    print(f"\n📥 Входной файл: {input_path}")
    print(f"   Размер: {os.path.getsize(input_path) / (1024*1024):.2f} MB")
    
    print(f"\n📤 Выходной файл: {output_path}")
    
    # Создать папку для результатов
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    print("\n🔄 Загружаем модель...")
    try:
        from trimesh import load as load_mesh
        mesh = load_mesh(input_path)
        print(f"✅ Модель загружена")
        print(f"   Вершин: {len(mesh.vertices)}")
        print(f"   Граней: {len(mesh.faces)}")
    except Exception as e:
        print(f"❌ Ошибка загрузки: {e}")
        sys.exit(1)
    
    print("\n🦴 Генерируем скелет...")
    try:
        from src.inference.backbone import BackboneGenerator
        
        # Инициализировать генератор
        generator = BackboneGenerator()
        
        # Генерировать скелет
        skeleton = generator.generate(mesh)
        
        print(f"✅ Скелет создан")
        print(f"   Костей: {len(skeleton.joints)}")
        
        # Сохранить как FBX
        skeleton.export_fbx(output_path)
        
        print(f"\n✅ Скелет сохранён: {output_path}")
        print(f"   Размер: {os.path.getsize(output_path) / (1024*1024):.2f} MB")
        
    except Exception as e:
        print(f"❌ Ошибка генерации: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("✅ Этап 1 завершён успешно!")
    print("=" * 60)
    print("\n📋 Следующие шаги:")
    print("1. Отредактируйте скелет в Blender (опционально)")
    print("2. Запустите Этап 2: Генерация весов skinning")
    print("3. Запустите Этап 3: Объединение (Merge)")

if __name__ == "__main__":
    main()
