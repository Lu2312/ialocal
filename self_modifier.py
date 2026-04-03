"""
Auto-modificación de Código con IA
La IA puede leer su propio código y modificarse
"""
from openai import OpenAI
import os
import sys
from pathlib import Path
import shutil
from datetime import datetime

client = OpenAI(
    base_url="http://127.0.0.1:8000/v1",
    api_key="no-key-needed"
)

def read_own_code(filepath):
    """Lee el código de un archivo"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def ai_self_modify(filepath, modification_request):
    """La IA lee su propio código y lo modifica"""
    
    print(f"\n🔍 Leyendo archivo: {filepath}")
    current_code = read_own_code(filepath)
    
    print(f"📏 Tamaño actual: {len(current_code)} caracteres")
    
    # Crear backup
    backup_dir = Path("backups")
    backup_dir.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = backup_dir / f"{Path(filepath).stem}_{timestamp}.py.bak"
    shutil.copy2(filepath, backup_path)
    print(f"💾 Backup creado: {backup_path}")
    
    # Pedir a la IA que modifique el código
    system_prompt = """Eres un experto programador Python. Tu tarea es modificar 
el código según las instrucciones del usuario. Mantén la funcionalidad existente 
y agrega/modifica solo lo necesario. Responde SOLO con el código completo modificado."""
    
    user_prompt = f"""Este es el código actual del archivo:

```python
{current_code}
```

Instrucciones de modificación:
{modification_request}

Por favor, proporciona el código completo modificado:"""
    
    print(f"\n🤖 IA analizando y modificando código...")
    print(f"📝 Instrucción: {modification_request}")
    print("=" * 60)
    
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.2,
        max_tokens=3000
    )
    
    modified_code = response.choices[0].message.content
    
    # Extraer código de bloques markdown
    if "```" in modified_code:
        lines = modified_code.split("\n")
        code_lines = []
        in_code_block = False
        
        for line in lines:
            if line.strip().startswith("```"):
                in_code_block = not in_code_block
                continue
            if in_code_block:
                code_lines.append(line)
        
        modified_code = "\n".join(code_lines)
    
    # Mostrar diferencias
    print(f"\n📊 Cambios:")
    print(f"   Antes: {len(current_code)} caracteres")
    print(f"   Después: {len(modified_code)} caracteres")
    print(f"   Diferencia: {len(modified_code) - len(current_code):+d} caracteres")
    
    # Mostrar preview
    print(f"\n👀 Preview del código modificado (primeras 20 líneas):")
    print("-" * 60)
    preview_lines = modified_code.split("\n")[:20]
    print("\n".join(preview_lines))
    if len(modified_code.split("\n")) > 20:
        print(f"... (+{len(modified_code.split('\n')) - 20} líneas más)")
    print("-" * 60)
    
    # Confirmar cambios
    confirm = input("\n❓ ¿Aplicar estos cambios? (s/n): ").strip().lower()
    
    if confirm == 's':
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(modified_code)
        print(f"\n✅ Archivo modificado exitosamente: {filepath}")
        print(f"📂 Backup guardado en: {backup_path}")
        return True
    else:
        print("\n❌ Cambios descartados")
        return False

def ai_analyze_code(filepath):
    """La IA analiza el código y sugiere mejoras"""
    
    print(f"\n🔍 Analizando: {filepath}")
    current_code = read_own_code(filepath)
    
    prompt = f"""Analiza este código Python y proporciona:
1. Resumen de qué hace
2. Posibles mejoras
3. Problemas o bugs potenciales
4. Sugerencias de optimización

Código:
```python
{current_code}
```"""
    
    print("🤖 IA analizando código...")
    print("=" * 60)
    
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.5,
        max_tokens=1500
    )
    
    analysis = response.choices[0].message.content
    print("\n📊 Análisis:\n")
    print(analysis)
    print("\n" + "=" * 60)
    
    return analysis

def interactive_self_modification():
    """Modo interactivo para auto-modificación"""
    print("\n" + "=" * 60)
    print("🔄 AUTO-MODIFICACIÓN DE CÓDIGO CON IA")
    print("=" * 60)
    print("\nLa IA puede leer cualquier archivo Python y modificarlo")
    print("según tus instrucciones.")
    print("\nComandos:")
    print("  'modificar' - Modificar un archivo")
    print("  'analizar' - Analizar código y sugerir mejoras")
    print("  'listar' - Ver archivos .py disponibles")
    print("  'salir' - Salir")
    print("=" * 60)
    
    while True:
        print("\n")
        command = input("🎮 Comando: ").strip().lower()
        
        if command == 'salir':
            print("👋 ¡Hasta luego!")
            break
        
        elif command == 'listar':
            print("\n📁 Archivos Python en el directorio actual:\n")
            py_files = list(Path('.').glob('*.py'))
            for i, file in enumerate(py_files, 1):
                size = file.stat().st_size
                print(f"   {i}. {file.name} ({size:,} bytes)")
            print()
        
        elif command == 'modificar':
            filepath = input("\n📄 Archivo a modificar (ej: client.py): ").strip()
            
            if not filepath:
                continue
            
            if not os.path.exists(filepath):
                print(f"❌ Archivo no encontrado: {filepath}")
                continue
            
            print("\n💭 ¿Qué modificación quieres hacer?")
            print("Ejemplos:")
            print("  - Agrega logging a todas las funciones")
            print("  - Convierte esto en una clase")
            print("  - Agrega validación de inputs")
            print("  - Mejora el manejo de errores")
            print("  - Agrega type hints")
            print("  - Optimiza el rendimiento")
            
            modification = input("\n📝 Instrucción: ").strip()
            
            if not modification:
                continue
            
            ai_self_modify(filepath, modification)
        
        elif command == 'analizar':
            filepath = input("\n📄 Archivo a analizar (ej: server.py): ").strip()
            
            if not filepath:
                continue
            
            if not os.path.exists(filepath):
                print(f"❌ Archivo no encontrado: {filepath}")
                continue
            
            analysis = ai_analyze_code(filepath)
            
            # Opción de aplicar sugerencias
            apply = input("\n❓ ¿Quieres que la IA aplique las mejoras sugeridas? (s/n): ").strip().lower()
            if apply == 's':
                modification = "Aplica las mejoras y optimizaciones que sugeriste en el análisis anterior"
                ai_self_modify(filepath, modification)
        
        else:
            print("❌ Comando no reconocido. Usa: modificar, analizar, listar, salir")

if __name__ == "__main__":
    print("🤖 Auto-Modificación de Código con IA Local")
    print("=" * 60)
    print("⚠️  Asegúrate de que el servidor esté corriendo:")
    print("   python server.py")
    print("=" * 60)
    
    try:
        interactive_self_modification()
    except KeyboardInterrupt:
        print("\n\n👋 ¡Hasta luego!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 ¿El servidor está corriendo?")
