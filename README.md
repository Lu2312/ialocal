# 🤖 IA Local - Servidor con API OpenAI

Servidor local de IA con API compatible con OpenAI usando modelos de código abierto.

## 🚀 Inicio Rápido

### 1. Instalar Dependencias

```powershell
pip install -r requirements.txt
```

**Nota GPU:** Si tienes NVIDIA GPU y quieres acelerar el procesamiento:
```powershell
pip install llama-cpp-python[server] --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cu121
```

### 2. Descargar un Modelo

```powershell
# Ver modelos disponibles
python download_model.py

# Descargar modelo recomendado (Llama 3.1 8B, ~4.5GB)
python download_model.py llama-3.1-8b

# O uno más ligero (Phi-3, ~2GB)
python download_model.py phi-3-mini
```

### 3. Iniciar el Servidor

```powershell
python server.py
```

El servidor estará disponible en: `http://127.0.0.1:8000`

### 4. Probar la API

En otra terminal:

```powershell
python client.py
```

## 📚 Modelos Disponibles

| Modelo | Tamaño | RAM Necesaria | Descripción |
|--------|--------|---------------|-------------|
| **llama-3.1-8b** | 4.5GB | 6GB | Excelente rendimiento general ⭐ |
| **mistral-7b** | 4GB | 5GB | Rápido y eficiente |
| **qwen-7b** | 4GB | 5GB | Multilingüe, excelente español |
| **phi-3-mini** | 2GB | 3GB | Muy eficiente, ideal para PCs modestos |

## 💻 Uso de la API

### Python (con OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:8000/v1",
    api_key="no-key-needed"
)

response = client.chat.completions.create(
    model="local-model",
    messages=[
        {"role": "user", "content": "Hola, ¿cómo estás?"}
    ]
)

print(response.choices[0].message.content)
```

### cURL

```bash
curl http://127.0.0.1:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "local-model",
    "messages": [{"role": "user", "content": "Hola"}]
  }'
```

### JavaScript/Node.js

```javascript
const OpenAI = require('openai');

const client = new OpenAI({
  baseURL: 'http://127.0.0.1:8000/v1',
  apiKey: 'no-key-needed'
});

async function chat() {
  const response = await client.chat.completions.create({
    model: 'local-model',
    messages: [{ role: 'user', content: 'Hola' }]
  });
  
  console.log(response.choices[0].message.content);
}

chat();
```

## ⚙️ Configuración

Edita `config.json` para personalizar:

```json
{
  "host": "127.0.0.1",      // IP del servidor
  "port": 8000,              // Puerto
  "n_ctx": 4096,             // Tamaño de contexto (tokens)
  "n_gpu_layers": 0,         // Capas en GPU (0 = solo CPU)
  "verbose": true            // Logs detallados
}
```

### Habilitar GPU (NVIDIA)

1. Instala CUDA Toolkit
2. Reinstala llama-cpp-python con soporte CUDA
3. En `config.json`, cambia `"n_gpu_layers": 35` (o más según tu GPU)

## 🎯 Ejemplos de Uso

### Chat Simple
```python
python client.py
```

### API REST Directa
```python
import requests

response = requests.post('http://127.0.0.1:8000/v1/chat/completions', json={
    'model': 'local-model',
    'messages': [{'role': 'user', 'content': 'Explica qué es Python'}],
    'temperature': 0.7,
    'max_tokens': 200
})

print(response.json()['choices'][0]['message']['content'])
```

### Integrar en tu Aplicación

Puedes usar este servidor como reemplazo drop-in para OpenAI API:

```python
# Solo cambia la URL base
client = OpenAI(
    base_url="http://127.0.0.1:8000/v1",  # Tu servidor local
    api_key="no-key-needed"
)

# El resto del código permanece igual
```

## 🔧 Troubleshooting

### Error: "No se encontró ningún modelo"
- Descarga un modelo primero: `python download_model.py llama-3.1-8b`

### El servidor está lento
- Usa un modelo más pequeño: `phi-3-mini`
- Habilita GPU si tienes NVIDIA
- Reduce `n_ctx` en config.json

### Error de memoria
- Cierra otras aplicaciones
- Usa un modelo más pequeño
- Reduce `n_ctx` a 2048

## 📖 Documentación

Una vez iniciado el servidor, visita:
- API Docs: http://127.0.0.1:8000/docs
- OpenAPI Schema: http://127.0.0.1:8000/openapi.json

## 🌟 Características

✅ API 100% compatible con OpenAI  
✅ Sin necesidad de internet una vez descargado  
✅ Privacidad total - todo local  
✅ Soporte para streaming  
✅ Multi-turno / conversaciones  
✅ Funciona en CPU y GPU  
✅ Gratis y código abierto  
✅ **Generación de código** en múltiples lenguajes  
✅ **Auto-modificación** de código  
✅ **Refactorización** y análisis de código  

## 🔧 Generación y Modificación de Código

### Generador de Código Interactivo

```powershell
python code_generator.py
```

Permite:
- Generar código desde descripciones en lenguaje natural
- Modificar código existente con instrucciones simples
- Explicar código
- Ejecutar código generado

**Ejemplos de prompts:**
- "Crea un servidor web con Flask y 3 endpoints"
- "Función para validar emails con regex"
- "Script para renombrar archivos en masa"

### Auto-Modificación de Archivos

```powershell
python self_modifier.py
```

La IA puede:
- Leer cualquier archivo Python
- Modificarlo según instrucciones
- Crear backups automáticos
- Analizar código y sugerir mejoras

**Ejemplos de modificaciones:**
- "Agrega logging a todas las funciones"
- "Convierte las funciones en una clase"
- "Agrega type hints"
- "Mejora el manejo de errores"

### Ejemplos Pre-configurados

```powershell
python examples_code_generation.py
```

Demuestra:
- Generación de funciones
- Web scrapers
- Diseño de clases
- Refactorización
- Detección de bugs
- Código JavaScript, SQL, etc.

## 🧬 Sistema Evolutivo Autónomo

### IA Completamente Autosuficiente

La IA puede evolucionar sin intervención humana, combinando:
1. **Auto-evaluación** - Identifica áreas de mejora
2. **Planificación** - Genera planes de mejora
3. **Implementación** - Se modifica a sí misma
4. **Validación** - Verifica que funcione
5. **Aprendizaje** - Aprende de cada experiencia

#### Modo Autónomo Básico

```powershell
python autonomous_ai.py
```

Características:
- Se auto-evalúa continuamente
- Genera y aplica mejoras automáticamente
- Crea backups antes de modificarse
- Aprende de éxitos y errores
- Registra todo en logs detallados

#### Sistema de Aprendizaje Continuo

```powershell
python continuous_learning.py
```

Características:
- Construye base de conocimiento
- Identifica patrones exitosos
- Optimiza prompts automáticamente
- Sugiere siguientes mejoras
- Acumula reglas de optimización

#### Sistema Evolutivo Completo 🌟

```powershell
python evolutionary_system.py
```

**El sistema más avanzado** - Combina todos los componentes:
- Ciclos de evolución automáticos (generaciones)
- Auto-modificación guiada por aprendizaje
- Mejora continua sin supervisión
- Estadísticas de cada generación
- Capacidades crecientes

**Ejemplo de uso:**
```powershell
# Ejecutar 10 generaciones evolutivas
python evolutionary_system.py

# El sistema:
# - Se auto-evalúa
# - Aprende de experiencias previas
# - Se modifica para mejorar
# - Valida las mejoras
# - Repite el ciclo automáticamente
```

### Flujo Evolutivo

```
[Auto-Evaluación] → [Aprendizaje Previo] → [Plan de Mejora]
                                              ↓
[Validación] ← [Implementación] ← [Análisis de Riesgo]
      ↓
[Consolidar Aprendizaje] → [Preparar siguiente ciclo]
```

## 📝 Licencia

Este proyecto usa modelos con licencias abiertas. Verifica cada modelo individual para términos específicos.

## 🤝 Contribuir

¡Sugerencias y mejoras son bienvenidas!
