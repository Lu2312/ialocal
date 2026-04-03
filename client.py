"""
Cliente de ejemplo para consumir la API local
Compatible con OpenAI API
"""
from openai import OpenAI
import json

# Configurar cliente para API local
client = OpenAI(
    base_url="http://127.0.0.1:8000/v1",
    api_key="no-key-needed"  # El servidor local no requiere key
)

def example_chat():
    """Ejemplo de chat completion"""
    print("\n💬 Ejemplo 1: Chat Simple")
    print("=" * 50)
    
    response = client.chat.completions.create(
        model="local-model",  # Nombre genérico, usa el modelo cargado
        messages=[
            {"role": "system", "content": "Eres un asistente útil que responde en español."},
            {"role": "user", "content": "¿Cuál es la capital de Francia?"}
        ],
        temperature=0.7,
        max_tokens=200
    )
    
    print(f"🤖 Respuesta: {response.choices[0].message.content}")
    print(f"📊 Tokens usados: {response.usage.total_tokens}")

def example_streaming():
    """Ejemplo de chat con streaming"""
    print("\n📡 Ejemplo 2: Chat con Streaming")
    print("=" * 50)
    print("🤖 Respuesta: ", end="", flush=True)
    
    stream = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "user", "content": "Escribe un poema corto sobre la tecnología"}
        ],
        stream=True,
        max_tokens=150
    )
    
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    
    print("\n")

def example_multiple_turns():
    """Ejemplo de conversación multi-turno"""
    print("\n🔄 Ejemplo 3: Conversación Multi-turno")
    print("=" * 50)
    
    messages = [
        {"role": "system", "content": "Eres un profesor de programación."},
        {"role": "user", "content": "¿Qué es Python?"}
    ]
    
    # Primera respuesta
    response = client.chat.completions.create(
        model="local-model",
        messages=messages,
        max_tokens=100
    )
    
    assistant_message = response.choices[0].message.content
    print(f"👤 Usuario: {messages[1]['content']}")
    print(f"🤖 IA: {assistant_message}\n")
    
    # Agregar respuesta del asistente al historial
    messages.append({"role": "assistant", "content": assistant_message})
    messages.append({"role": "user", "content": "Dame un ejemplo de código"})
    
    # Segunda respuesta
    response = client.chat.completions.create(
        model="local-model",
        messages=messages,
        max_tokens=200
    )
    
    print(f"👤 Usuario: {messages[-1]['content']}")
    print(f"🤖 IA: {response.choices[0].message.content}")

def interactive_chat():
    """Chat interactivo"""
    print("\n💭 Modo Chat Interactivo")
    print("=" * 50)
    print("Escribe 'salir' para terminar\n")
    
    messages = [
        {"role": "system", "content": "Eres un asistente útil, amigable y que habla español."}
    ]
    
    while True:
        user_input = input("👤 Tú: ").strip()
        
        if user_input.lower() in ['salir', 'exit', 'quit']:
            print("👋 ¡Hasta luego!")
            break
        
        if not user_input:
            continue
        
        messages.append({"role": "user", "content": user_input})
        
        print("🤖 IA: ", end="", flush=True)
        
        stream = client.chat.completions.create(
            model="local-model",
            messages=messages,
            stream=True,
            max_tokens=500,
            temperature=0.7
        )
        
        full_response = ""
        for chunk in stream:
            if chunk.choices[0].delta.content:
                content = chunk.choices[0].delta.content
                print(content, end="", flush=True)
                full_response += content
        
        print("\n")
        messages.append({"role": "assistant", "content": full_response})

if __name__ == "__main__":
    print("\n🎯 Cliente de IA Local - Ejemplos de Uso")
    print("=" * 60)
    print("Asegúrate de que el servidor esté corriendo:")
    print("  python server.py")
    print("=" * 60)
    
    try:
        # Ejecutar ejemplos
        example_chat()
        example_streaming()
        example_multiple_turns()
        
        # Chat interactivo
        print("\n" + "=" * 60)
        interactive_chat()
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 ¿El servidor está corriendo?")
        print("   Inicia el servidor con: python server.py")
