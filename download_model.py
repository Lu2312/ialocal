"""
Script para descargar modelos de HuggingFace
Uso: python download_model.py [nombre_modelo]
"""
import json
import os
import sys
from pathlib import Path
from huggingface_hub import hf_hub_download
from tqdm import tqdm

def load_config():
    """Carga la configuración desde config.json"""
    with open('config.json', 'r', encoding='utf-8') as f:
        return json.load(f)

def download_model(model_name):
    """Descarga un modelo específico"""
    config = load_config()
    
    if model_name not in config['models']:
        print(f"❌ Modelo '{model_name}' no encontrado en config.json")
        print(f"Modelos disponibles: {', '.join(config['models'].keys())}")
        return False
    
    model_info = config['models'][model_name]
    model_dir = Path(config['model_path'])
    model_dir.mkdir(exist_ok=True)
    
    print(f"\n📥 Descargando: {model_info['description']}")
    print(f"📦 Repositorio: {model_info['repo_id']}")
    print(f"📄 Archivo: {model_info['filename']}")
    
    try:
        model_path = hf_hub_download(
            repo_id=model_info['repo_id'],
            filename=model_info['filename'],
            local_dir=model_dir,
            local_dir_use_symlinks=False
        )
        print(f"\n✅ Modelo descargado exitosamente!")
        print(f"📁 Ubicación: {model_path}")
        return model_path
    except Exception as e:
        print(f"\n❌ Error descargando modelo: {e}")
        return False

def list_models():
    """Lista todos los modelos disponibles"""
    config = load_config()
    print("\n📚 Modelos disponibles:\n")
    for name, info in config['models'].items():
        print(f"  🤖 {name}")
        print(f"     {info['description']}")
        print()

if __name__ == "__main__":
    print("🚀 Descargador de Modelos IA Local")
    print("=" * 50)
    
    if len(sys.argv) < 2:
        list_models()
        print("💡 Uso: python download_model.py [nombre_modelo]")
        print("   Ejemplo: python download_model.py llama-3.1-8b")
    else:
        model_name = sys.argv[1]
        download_model(model_name)
