"""
Sistema de Aprendizaje Continuo
La IA aprende de sus experiencias y se optimiza automáticamente
"""
from openai import OpenAI
import json
import os
from datetime import datetime
from collections import defaultdict

client = OpenAI(
    base_url="http://127.0.0.1:8000/v1",
    api_key="no-key-needed"
)

class ContinuousLearningSystem:
    """Sistema que aprende de cada interacción y se auto-optimiza"""
    
    def __init__(self):
        self.knowledge_base = "knowledge_base.json"
        self.patterns_file = "learned_patterns.json"
        
        self.knowledge = self.load_knowledge()
        self.patterns = self.load_patterns()
    
    def load_knowledge(self):
        """Carga base de conocimiento"""
        if os.path.exists(self.knowledge_base):
            with open(self.knowledge_base, 'r') as f:
                return json.load(f)
        return {
            "successful_prompts": [],
            "failed_prompts": [],
            "optimization_rules": [],
            "learned_facts": []
        }
    
    def save_knowledge(self):
        """Guarda conocimiento acumulado"""
        with open(self.knowledge_base, 'w') as f:
            json.dump(self.knowledge, f, indent=2)
    
    def load_patterns(self):
        """Carga patrones aprendidos"""
        if os.path.exists(self.patterns_file):
            with open(self.patterns_file, 'r') as f:
                return json.load(f)
        return {
            "code_patterns": [],
            "error_solutions": {},
            "optimization_techniques": []
        }
    
    def save_patterns(self):
        """Guarda patrones aprendidos"""
        with open(self.patterns_file, 'w') as f:
            json.dump(self.patterns, f, indent=2)
    
    def learn_from_experience(self, task, code_generated, success, error=None):
        """Aprende de cada experiencia"""
        experience = {
            "timestamp": datetime.now().isoformat(),
            "task": task,
            "success": success,
            "code_length": len(code_generated),
            "error": error
        }
        
        if success:
            self.knowledge["successful_prompts"].append(experience)
            
            # Extraer patrón exitoso
            print("🧠 Aprendiendo de éxito...")
            pattern = self.extract_pattern(task, code_generated)
            if pattern:
                self.patterns["code_patterns"].append(pattern)
        else:
            self.knowledge["failed_prompts"].append(experience)
            
            # Aprender de error
            if error:
                print("🧠 Aprendiendo de error...")
                self.patterns["error_solutions"][task] = error
        
        self.save_knowledge()
        self.save_patterns()
    
    def extract_pattern(self, task, code):
        """Extrae patrones de código exitoso"""
        prompt = f"""Analiza esta tarea y código exitoso, extrae el patrón reutilizable:

Tarea: {task}

Código:
```python
{code[:500]}
```

Responde en JSON:
{{
    "pattern_name": "nombre del patrón",
    "use_case": "cuándo usar este patrón",
    "template": "plantilla general"
}}"""
        
        try:
            response = client.chat.completions.create(
                model="local-model",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=400
            )
            
            text = response.choices[0].message.content
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            
            return json.loads(text.strip())
        except:
            return None
    
    def optimize_prompt(self, original_prompt):
        """Optimiza un prompt basado en conocimiento previo"""
        # Buscar prompts similares exitosos
        similar = self.find_similar_successful_prompts(original_prompt)
        
        if not similar:
            return original_prompt
        
        print("🔍 Optimizando prompt basado en experiencias previas...")
        
        optimization_prompt = f"""Basándote en estos prompts exitosos previos:
{json.dumps(similar[:3], indent=2)}

Optimiza este nuevo prompt:
"{original_prompt}"

Responde solo con el prompt optimizado."""
        
        try:
            response = client.chat.completions.create(
                model="local-model",
                messages=[{"role": "user", "content": optimization_prompt}],
                temperature=0.3,
                max_tokens=200
            )
            
            optimized = response.choices[0].message.content.strip()
            print(f"✨ Prompt optimizado!")
            return optimized
        except:
            return original_prompt
    
    def find_similar_successful_prompts(self, prompt):
        """Encuentra prompts similares exitosos"""
        # Simplificado: retorna últimos 5 exitosos
        return self.knowledge["successful_prompts"][-5:] if self.knowledge["successful_prompts"] else []
    
    def suggest_next_improvement(self):
        """Sugiere siguiente mejora basada en lo aprendido"""
        print("\n🎯 Analizando conocimiento acumulado...")
        
        analysis_prompt = f"""Basándote en estas estadísticas:

Prompts exitosos: {len(self.knowledge['successful_prompts'])}
Prompts fallidos: {len(self.knowledge['failed_prompts'])}
Patrones aprendidos: {len(self.patterns['code_patterns'])}

Últimos fallos:
{json.dumps(self.knowledge['failed_prompts'][-3:], indent=2) if self.knowledge['failed_prompts'] else 'Ninguno'}

Sugiere la siguiente mejora más valiosa para el sistema. Responde en JSON:
{{
    "improvement": "descripción de la mejora",
    "reason": "por qué es importante",
    "implementation": "cómo implementarla"
}}"""
        
        try:
            response = client.chat.completions.create(
                model="local-model",
                messages=[{"role": "user", "content": analysis_prompt}],
                temperature=0.4,
                max_tokens=500
            )
            
            text = response.choices[0].message.content
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            
            suggestion = json.loads(text.strip())
            
            print(f"\n💡 Sugerencia de mejora:")
            print(f"   {suggestion.get('improvement', 'N/A')}")
            print(f"   Razón: {suggestion.get('reason', 'N/A')}")
            
            return suggestion
        except Exception as e:
            print(f"❌ Error generando sugerencia: {e}")
            return None
    
    def auto_optimize(self):
        """Se auto-optimiza basándose en lo aprendido"""
        print("\n🔄 Iniciando auto-optimización...")
        
        suggestion = self.suggest_next_improvement()
        
        if suggestion is None:
            print("No hay sugerencias en este momento")
            return False
        
        # Aquí se aplicaría la mejora sugerida
        # Por ahora, solo la registramos como regla de optimización
        self.knowledge["optimization_rules"].append({
            "timestamp": datetime.now().isoformat(),
            "rule": suggestion
        })
        
        self.save_knowledge()
        print("✅ Regla de optimización agregada")
        return True
    
    def get_statistics(self):
        """Retorna estadísticas de aprendizaje"""
        total_prompts = len(self.knowledge["successful_prompts"]) + len(self.knowledge["failed_prompts"])
        success_rate = (len(self.knowledge["successful_prompts"]) / total_prompts * 100) if total_prompts > 0 else 0
        
        return {
            "total_experiences": total_prompts,
            "successful": len(self.knowledge["successful_prompts"]),
            "failed": len(self.knowledge["failed_prompts"]),
            "success_rate": f"{success_rate:.1f}%",
            "patterns_learned": len(self.patterns["code_patterns"]),
            "optimization_rules": len(self.knowledge["optimization_rules"])
        }

def demo_continuous_learning():
    """Demostración del sistema de aprendizaje continuo"""
    system = ContinuousLearningSystem()
    
    print("🧠 Sistema de Aprendizaje Continuo")
    print("="*60)
    
    # Simular algunas experiencias
    tasks = [
        ("Crear función para validar email", "def validate_email(email): ...", True),
        ("Crear servidor web", "from flask import Flask...", True),
        ("Código inválido", "def broken(: pass", False, "SyntaxError"),
        ("Ordenar lista", "def sort_list(lst): return sorted(lst)", True),
    ]
    
    for task, code, success, *error in tasks:
        print(f"\n📝 Task: {task}")
        system.learn_from_experience(task, code, success, error[0] if error else None)
    
    # Auto-optimización
    print("\n" + "="*60)
    system.auto_optimize()
    
    # Estadísticas
    print("\n" + "="*60)
    print("📊 Estadísticas de Aprendizaje:")
    stats = system.get_statistics()
    for key, value in stats.items():
        print(f"   {key}: {value}")

if __name__ == "__main__":
    demo_continuous_learning()
