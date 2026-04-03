"""
Servidor de IA Local con API compatible con OpenAI
Uso: python server.py [path_al_modelo.gguf]
"""
import json
import os
import sys
from pathlib import Path
from llama_cpp import Llama
from llama_cpp.server.app import create_app
import uvicorn

def load_config():
    """Carga la configuración"""
    with open('config.json', 'r', encoding='utf-8') as f:
        return json.load(f)

def find_model():
    """Busca el primer modelo disponible"""
    config = load_config()
    model_dir = Path(config['model_path'])
    
    if not model_dir.exists():
        return None
    
    # Buscar archivos .gguf
    gguf_files = list(model_dir.glob('**/*.gguf'))
    return str(gguf_files[0]) if gguf_files else None

def start_server(model_path=None):
    """Inicia el servidor"""
    config = load_config()
    
    # Determinar path del modelo
    if model_path is None:
        model_path = find_model()
    
    if model_path is None or not os.path.exists(model_path):
        print("❌ No se encontró ningún modelo.")
        print("💡 Descarga uno primero con: python download_model.py llama-3.1-8b")
        return
    
    print("\n🚀 Iniciando Servidor de IA Local")
    print("=" * 60)
    print(f"📁 Modelo: {model_path}")
    print(f"🌐 Host: {config['host']}:{config['port']}")
    print(f"📝 Contexto: {config['n_ctx']} tokens")
    print(f"🎮 GPU Layers: {config['n_gpu_layers']}")
    print("=" * 60)
    print(f"\n✅ Servidor iniciado!")
    print(f"📡 API disponible en: http://{config['host']}:{config['port']}")
    print(f"📖 Documentación: http://{config['host']}:{config['port']}/docs")
    print(f"\n⏹️  Presiona Ctrl+C para detener el servidor\n")
    
    # Configurar variables de entorno para llama-cpp-python
    os.environ['MODEL'] = model_path
    os.environ['HOST'] = config['host']
    os.environ['PORT'] = str(config['port'])
    os.environ['N_CTX'] = str(config['n_ctx'])
    os.environ['N_GPU_LAYERS'] = str(config['n_gpu_layers'])
    
    # Iniciar servidor con uvicorn
    from llama_cpp.server.app import create_app
    from llama_cpp.server.settings import Settings
    
    settings = Settings(
        model=model_path,
        host=config['host'],
        port=config['port'],
        n_ctx=config['n_ctx'],
        n_gpu_layers=config['n_gpu_layers'],
        verbose=config['verbose']
    )
    
    app = create_app(settings=settings)
    
    uvicorn.run(
        app,
        host=config['host'],
        port=config['port'],
        log_level="info"
    )

if __name__ == "__main__":
    model_path = sys.argv[1] if len(sys.argv) > 1 else None
    start_server(model_path)
