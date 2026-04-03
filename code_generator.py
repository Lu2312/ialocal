"""
Generador de Código usando IA Local
La IA puede generar, modificar y ejecutar código
"""
from openai import OpenAI
import os
import sys
import subprocess
from pathlib import Path

client = OpenAI(
    base_url="http://127.0.0.1:8000/v1",
    api_key="no-key-needed"
)

def generate_code(prompt, language="python"):
    """Genera código basado en un prompt"""
    system_prompt = f"""Eres un experto programador. Genera código {language} limpio, 
bien documentado y funcional. Responde SOLO con el código, sin explicaciones adicionales 
a menos que se soliciten."""
    
    print(f"\n🤖 Generando código {language}...")
    print("=" * 60)
    
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,  # Baja temperatura para código más predecible
        max_tokens=2000
    )
    
    code = response.choices[0].message.content
    
    # Extraer código de bloques markdown si está presente
    if "```" in code:
        lines = code.split("\n")
        code_lines = []
        in_code_block = False
        
        for line in lines:
            if line.strip().startswith("```"):
                in_code_block = not in_code_block
                continue
            if in_code_block:
                code_lines.append(line)
        
        code = "\n".join(code_lines)
    
    return code.strip()

def modify_code(original_code, modification_prompt):
    """Modifica código existente según instrucciones"""
    system_prompt = """Eres un experto en refactorización de código. 
Modifica el código según las instrucciones. Responde SOLO con el código modificado."""
    
    prompt = f"""Código original:
```
{original_code}
```

Instrucciones de modificación:
{modification_prompt}

Proporciona el código modificado completo:"""
    
    print("\n🔧 Modificando código...")
    print("=" * 60)
    
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=2000
    )
    
    code = response.choices[0].message.content
    
    # Extraer código
    if "```" in code:
        lines = code.split("\n")
        code_lines = []
        in_code_block = False
        
        for line in lines:
            if line.strip().startswith("```"):
                in_code_block = not in_code_block
                continue
            if in_code_block:
                code_lines.append(line)
        
        code = "\n".join(code_lines)
    
    return code.strip()

def save_and_execute(code, filename="generated_code.py"):
    """Guarda y ejecuta el código generado"""
    output_dir = Path("generated")
    output_dir.mkdir(exist_ok=True)
    
    filepath = output_dir / filename
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(code)
    
    print(f"\n💾 Código guardado en: {filepath}")
    
    # Preguntar si ejecutar
    execute = input("\n❓ ¿Ejecutar el código? (s/n): ").strip().lower()
    
    if execute == 's':
        print("\n▶️  Ejecutando...\n")
        print("=" * 60)
        try:
            result = subprocess.run(
                [sys.executable, str(filepath)],
                capture_output=True,
                text=True,
                timeout=10
            )
            print(result.stdout)
            if result.stderr:
                print("❌ Errores:", result.stderr)
            print("=" * 60)
        except subprocess.TimeoutExpired:
            print("⏱️  Timeout: El código tomó demasiado tiempo")
        except Exception as e:
            print(f"❌ Error ejecutando: {e}")
    
    return filepath

def explain_code(code):
    """Explica qué hace un código"""
    prompt = f"""Explica qué hace este código de forma clara y concisa:

```
{code}
```"""
    
    print("\n📖 Explicando código...")
    print("=" * 60)
    
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.5,
        max_tokens=500
    )
    
    return response.choices[0].message.content

def interactive_code_generation():
    """Modo interactivo para generar código"""
    print("\n" + "=" * 60)
    print("🎯 GENERADOR DE CÓDIGO CON IA LOCAL")
    print("=" * 60)
    print("\nComandos:")
    print("  'generar' - Generar nuevo código")
    print("  'modificar' - Modificar código existente")
    print("  'explicar' - Explicar código")
    print("  'salir' - Salir")
    print("=" * 60)
    
    current_code = None
    
    while True:
        print("\n")
        command = input("🎮 Comando: ").strip().lower()
        
        if command == 'salir':
            print("👋 ¡Hasta luego!")
            break
        
        elif command == 'generar':
            print("\n📝 Describe el código que quieres generar:")
            print("Ejemplo: 'Crea un servidor web simple con Flask'")
            print("Ejemplo: 'Función para ordenar una lista de diccionarios por edad'")
            prompt = input("\n💭 Prompt: ").strip()
            
            if not prompt:
                continue
            
            language = input("🔤 Lenguaje (python/javascript/etc, Enter=python): ").strip() or "python"
            
            code = generate_code(prompt, language)
            print("\n✅ Código generado:\n")
            print("-" * 60)
            print(code)
            print("-" * 60)
            
            current_code = code
            
            # Opción de guardar
            save = input("\n💾 ¿Guardar y ejecutar? (s/n): ").strip().lower()
            if save == 's':
                filename = input("📄 Nombre del archivo (Enter=generated_code.py): ").strip()
                if not filename:
                    filename = "generated_code.py"
                save_and_execute(code, filename)
        
        elif command == 'modificar':
            if current_code is None:
                print("❌ No hay código para modificar. Genera código primero.")
                continue
            
            print("\n📝 ¿Qué modificación quieres hacer?")
            print("Ejemplo: 'Agrega manejo de errores'")
            print("Ejemplo: 'Convierte las funciones en una clase'")
            modification = input("\n💭 Modificación: ").strip()
            
            if not modification:
                continue
            
            modified_code = modify_code(current_code, modification)
            print("\n✅ Código modificado:\n")
            print("-" * 60)
            print(modified_code)
            print("-" * 60)
            
            current_code = modified_code
            
            save = input("\n💾 ¿Guardar? (s/n): ").strip().lower()
            if save == 's':
                filename = input("📄 Nombre del archivo: ").strip()
                if filename:
                    save_and_execute(modified_code, filename)
        
        elif command == 'explicar':
            if current_code is None:
                print("❌ No hay código para explicar. Genera código primero.")
                continue
            
            explanation = explain_code(current_code)
            print("\n" + explanation)
        
        else:
            print("❌ Comando no reconocido. Usa: generar, modificar, explicar, salir")

if __name__ == "__main__":
    print("🚀 Generador de Código con IA Local")
    print("=" * 60)
    print("⚠️  Asegúrate de que el servidor esté corriendo:")
    print("   python server.py")
    print("=" * 60)
    
    try:
        interactive_code_generation()
    except KeyboardInterrupt:
        print("\n\n👋 ¡Hasta luego!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 ¿El servidor está corriendo?")
