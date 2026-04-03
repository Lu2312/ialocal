"""
Ejemplos de generación de código con IA
Ejecuta este script después de iniciar el servidor
"""
from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:8000/v1",
    api_key="no-key-needed"
)

def example_1_simple_function():
    """Ejemplo 1: Generar una función simple"""
    print("\n" + "="*60)
    print("EJEMPLO 1: Generar función para calcular factorial")
    print("="*60)
    
    prompt = """Crea una función Python llamada 'factorial' que:
- Reciba un número entero n
- Calcule el factorial de n
- Incluya validación de entrada
- Tenga docstring explicativo"""
    
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "system", "content": "Eres un experto programador Python."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=500
    )
    
    print("\n🤖 Código generado:\n")
    print(response.choices[0].message.content)

def example_2_web_scraper():
    """Ejemplo 2: Generar un web scraper"""
    print("\n" + "="*60)
    print("EJEMPLO 2: Generar web scraper")
    print("="*60)
    
    prompt = """Crea un script Python que:
- Use requests y BeautifulSoup
- Extraiga títulos de artículos de una página web
- Incluya manejo de errores
- Guarde los resultados en un archivo JSON"""
    
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=800
    )
    
    print("\n🤖 Código generado:\n")
    print(response.choices[0].message.content)

def example_3_class_design():
    """Ejemplo 3: Diseñar una clase"""
    print("\n" + "="*60)
    print("EJEMPLO 3: Diseñar clase de Usuario")
    print("="*60)
    
    prompt = """Diseña una clase Usuario en Python que:
- Tenga atributos: nombre, email, edad
- Incluya validación en el constructor
- Tenga métodos para actualizar datos
- Implemente __str__ y __repr__
- Use @property para getters/setters"""
    
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=1000
    )
    
    print("\n🤖 Código generado:\n")
    print(response.choices[0].message.content)

def example_4_refactor_code():
    """Ejemplo 4: Refactorizar código"""
    print("\n" + "="*60)
    print("EJEMPLO 4: Refactorizar código mal escrito")
    print("="*60)
    
    bad_code = """
def func(x):
    r=[]
    for i in x:
        if i%2==0:
            r.append(i*2)
    return r
"""
    
    prompt = f"""Refactoriza este código para hacerlo más legible y pythónico:

```python
{bad_code}
```

Mejora:
- Nombres de variables
- Usa comprensión de listas
- Agrega docstring
- Agrega type hints"""
    
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=500
    )
    
    print("📝 Código original:")
    print(bad_code)
    print("\n🤖 Código refactorizado:\n")
    print(response.choices[0].message.content)

def example_5_fix_bug():
    """Ejemplo 5: Encontrar y arreglar bugs"""
    print("\n" + "="*60)
    print("EJEMPLO 5: Encontrar y arreglar bug")
    print("="*60)
    
    buggy_code = """
def dividir_lista(lista, n):
    resultado = []
    for i in range(len(lista)):
        resultado.append(lista[i] / n)
    return resultado

numeros = [10, 20, 30, 0, 40]
print(dividir_lista(numeros, 0))
"""
    
    prompt = f"""Este código tiene un bug. Identifícalo y arréglalo:

```python
{buggy_code}
```

Proporciona:
1. Explicación del bug
2. Código corregido con manejo de errores"""
    
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=800
    )
    
    print("🐛 Código con bug:")
    print(buggy_code)
    print("\n🤖 Análisis y corrección:\n")
    print(response.choices[0].message.content)

def example_6_javascript_code():
    """Ejemplo 6: Generar código JavaScript"""
    print("\n" + "="*60)
    print("EJEMPLO 6: Generar código JavaScript")
    print("="*60)
    
    prompt = """Crea una función JavaScript async/await que:
- Haga fetch a una API
- Maneje errores con try/catch
- Retorne los datos parseados a JSON
- Incluya timeout"""
    
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "system", "content": "Eres un experto en JavaScript moderno (ES6+)."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=600
    )
    
    print("\n🤖 Código JavaScript generado:\n")
    print(response.choices[0].message.content)

def example_7_sql_queries():
    """Ejemplo 7: Generar queries SQL"""
    print("\n" + "="*60)
    print("EJEMPLO 7: Generar queries SQL")
    print("="*60)
    
    prompt = """Crea queries SQL para:
1. Crear tabla 'productos' con campos: id, nombre, precio, stock, fecha_creacion
2. Insertar 3 productos de ejemplo
3. Query para obtener productos con stock bajo (< 10)
4. Query para calcular precio promedio
5. Query para actualizar precios con 10% de descuento"""
    
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=800
    )
    
    print("\n🤖 Queries SQL generadas:\n")
    print(response.choices[0].message.content)

def run_all_examples():
    """Ejecuta todos los ejemplos"""
    print("\n" + "🎯 EJEMPLOS DE GENERACIÓN DE CÓDIGO CON IA LOCAL")
    print("=" * 60)
    print("Ejecutando ejemplos...")
    
    examples = [
        example_1_simple_function,
        example_2_web_scraper,
        example_3_class_design,
        example_4_refactor_code,
        example_5_fix_bug,
        example_6_javascript_code,
        example_7_sql_queries
    ]
    
    for i, example in enumerate(examples, 1):
        try:
            example()
            if i < len(examples):
                input("\n⏸️  Presiona Enter para continuar al siguiente ejemplo...")
        except Exception as e:
            print(f"\n❌ Error en ejemplo {i}: {e}")
            continue
    
    print("\n" + "="*60)
    print("✅ Todos los ejemplos completados")
    print("="*60)

if __name__ == "__main__":
    print("🚀 Ejemplos de Generación de Código")
    print("="*60)
    print("⚠️  Asegúrate de que el servidor esté corriendo:")
    print("   python server.py")
    print("="*60)
    
    try:
        run_all_examples()
    except KeyboardInterrupt:
        print("\n\n👋 Ejemplos interrumpidos")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 ¿El servidor está corriendo?")
