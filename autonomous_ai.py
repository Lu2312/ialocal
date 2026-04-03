"""
Sistema de Auto-Modificación Autónoma
La IA se evalúa y mejora continuamente sin intervención humana
"""
from openai import OpenAI
import os
import json
import time
from pathlib import Path
from datetime import datetime
import shutil
import ast
import traceback

client = OpenAI(
    base_url="http://127.0.0.1:8000/v1",
    api_key="no-key-needed"
)

class AutonomousAI:
    """IA que se automodifica de manera autónoma"""
    
    def __init__(self, target_file="autonomous_agent.py"):
        self.target_file = target_file
        self.metrics_file = "metrics.json"
        self.log_file = "autonomous_log.json"
        self.backup_dir = Path("autonomous_backups")
        self.backup_dir.mkdir(exist_ok=True)
        
        self.metrics = self.load_metrics()
        self.logs = self.load_logs()
        
    def load_metrics(self):
        """Carga métricas de rendimiento previas"""
        if os.path.exists(self.metrics_file):
            with open(self.metrics_file, 'r') as f:
                return json.load(f)
        return {
            "iterations": 0,
            "successful_modifications": 0,
            "failed_modifications": 0,
            "performance_score": 0,
            "last_modification": None,
            "capabilities": []
        }
    
    def save_metrics(self):
        """Guarda métricas actuales"""
        with open(self.metrics_file, 'w') as f:
            json.dump(self.metrics, f, indent=2)
    
    def load_logs(self):
        """Carga historial de modificaciones"""
        if os.path.exists(self.log_file):
            with open(self.log_file, 'r') as f:
                return json.load(f)
        return []
    
    def save_logs(self):
        """Guarda logs de modificaciones"""
        with open(self.log_file, 'w') as f:
            json.dump(self.logs, f, indent=2)
    
    def log_action(self, action_type, description, success, details=None):
        """Registra una acción realizada"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "iteration": self.metrics["iterations"],
            "action": action_type,
            "description": description,
            "success": success,
            "details": details or {}
        }
        self.logs.append(log_entry)
        self.save_logs()
        
        print(f"📝 [{action_type}] {description} - {'✅' if success else '❌'}")
    
    def create_backup(self):
        """Crea backup del estado actual"""
        if not os.path.exists(self.target_file):
            return None
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = self.backup_dir / f"backup_{timestamp}.py"
        shutil.copy2(self.target_file, backup_path)
        return str(backup_path)
    
    def read_own_code(self):
        """Lee su propio código"""
        if not os.path.exists(self.target_file):
            return None
        with open(self.target_file, 'r', encoding='utf-8') as f:
            return f.read()
    
    def self_evaluate(self):
        """Auto-evaluación: identifica áreas de mejora"""
        print("\n🔍 FASE 1: Auto-Evaluación")
        print("=" * 60)
        
        current_code = self.read_own_code()
        
        if current_code is None:
            return {
                "needs_improvement": True,
                "reason": "Archivo no existe, necesita ser creado",
                "suggestions": ["Crear archivo base con funcionalidad inicial"]
            }
        
        # Análisis de código
        try:
            ast.parse(current_code)
            syntax_valid = True
        except:
            syntax_valid = False
        
        # Pedir a la IA que se auto-evalúe
        prompt = f"""Analiza este código Python y evalúa si necesita mejoras:

```python
{current_code[:2000]}  # Primeros 2000 caracteres
```

Métricas actuales:
- Iteraciones: {self.metrics['iterations']}
- Modificaciones exitosas: {self.metrics['successful_modifications']}
- Capacidades actuales: {', '.join(self.metrics['capabilities']) or 'Ninguna'}

Responde en formato JSON con:
{{
    "needs_improvement": true/false,
    "priority": "high/medium/low",
    "areas": ["area1", "area2"],
    "specific_improvements": ["mejora1", "mejora2"],
    "reason": "explicación"
}}"""
        
        try:
            response = client.chat.completions.create(
                model="local-model",
                messages=[
                    {"role": "system", "content": "Eres un sistema experto en auto-evaluación de código. Responde solo con JSON válido."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=800
            )
            
            evaluation_text = response.choices[0].message.content
            
            # Extraer JSON
            if "```json" in evaluation_text:
                evaluation_text = evaluation_text.split("```json")[1].split("```")[0]
            elif "```" in evaluation_text:
                evaluation_text = evaluation_text.split("```")[1].split("```")[0]
            
            evaluation = json.loads(evaluation_text.strip())
            
            print(f"🎯 Evaluación completada:")
            print(f"   Necesita mejora: {evaluation.get('needs_improvement', False)}")
            print(f"   Prioridad: {evaluation.get('priority', 'N/A')}")
            print(f"   Razón: {evaluation.get('reason', 'N/A')}")
            
            self.log_action("EVALUATION", "Auto-evaluación completada", True, evaluation)
            return evaluation
            
        except Exception as e:
            print(f"❌ Error en auto-evaluación: {e}")
            self.log_action("EVALUATION", "Error en evaluación", False, {"error": str(e)})
            return {"needs_improvement": False, "reason": "Error en evaluación"}
    
    def generate_improvement_plan(self, evaluation):
        """Genera un plan de mejora basado en la evaluación"""
        print("\n📋 FASE 2: Generación de Plan de Mejora")
        print("=" * 60)
        
        current_code = self.read_own_code()
        
        prompt = f"""Basándote en esta evaluación, genera UN plan de mejora específico y accionable:

Evaluación:
{json.dumps(evaluation, indent=2)}

Código actual (extracto):
```python
{current_code[:1500] if current_code else "No existe"}
```

Genera UNA mejora concreta que pueda aplicarse ahora. Responde en JSON:
{{
    "improvement_title": "título corto",
    "description": "descripción detallada",
    "implementation_steps": ["paso1", "paso2"],
    "expected_benefit": "beneficio esperado",
    "risk_level": "low/medium/high"
}}"""
        
        try:
            response = client.chat.completions.create(
                model="local-model",
                messages=[
                    {"role": "system", "content": "Eres un planificador experto. Responde solo con JSON válido."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.4,
                max_tokens=600
            )
            
            plan_text = response.choices[0].message.content
            
            # Extraer JSON
            if "```json" in plan_text:
                plan_text = plan_text.split("```json")[1].split("```")[0]
            elif "```" in plan_text:
                plan_text = plan_text.split("```")[1].split("```")[0]
            
            plan = json.loads(plan_text.strip())
            
            print(f"📝 Plan generado: {plan.get('improvement_title', 'N/A')}")
            print(f"   Beneficio: {plan.get('expected_benefit', 'N/A')}")
            print(f"   Riesgo: {plan.get('risk_level', 'N/A')}")
            
            self.log_action("PLANNING", f"Plan creado: {plan.get('improvement_title')}", True, plan)
            return plan
            
        except Exception as e:
            print(f"❌ Error generando plan: {e}")
            self.log_action("PLANNING", "Error en planificación", False, {"error": str(e)})
            return None
    
    def implement_improvement(self, plan):
        """Implementa la mejora planificada"""
        print("\n🔧 FASE 3: Implementación de Mejora")
        print("=" * 60)
        
        current_code = self.read_own_code()
        
        # Crear backup
        backup_path = self.create_backup()
        print(f"💾 Backup creado: {backup_path}")
        
        if current_code is None:
            # Crear archivo inicial
            prompt = f"""Crea un archivo Python inicial con estas características:
{json.dumps(plan, indent=2)}

Crea un código base funcional y completo."""
            
        else:
            # Modificar código existente
            prompt = f"""Modifica este código implementando la mejora planificada:

Plan:
{json.dumps(plan, indent=2)}

Código actual:
```python
{current_code}
```

Proporciona el código completo modificado. Responde SOLO con el código Python."""
        
        try:
            response = client.chat.completions.create(
                model="local-model",
                messages=[
                    {"role": "system", "content": "Eres un programador experto. Responde SOLO con código Python limpio, sin explicaciones."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2,
                max_tokens=3000
            )
            
            new_code = response.choices[0].message.content
            
            # Extraer código
            if "```python" in new_code:
                new_code = new_code.split("```python")[1].split("```")[0]
            elif "```" in new_code:
                new_code = new_code.split("```")[1].split("```")[0]
            
            new_code = new_code.strip()
            
            # Validar sintaxis
            try:
                ast.parse(new_code)
                print("✅ Sintaxis válida")
            except SyntaxError as e:
                print(f"❌ Error de sintaxis: {e}")
                self.log_action("IMPLEMENTATION", "Error de sintaxis", False, {"error": str(e)})
                return False
            
            # Guardar nuevo código
            with open(self.target_file, 'w', encoding='utf-8') as f:
                f.write(new_code)
            
            print(f"✅ Código actualizado: {len(new_code)} caracteres")
            print(f"   Cambio: {len(new_code) - len(current_code or ''):+d} caracteres")
            
            self.log_action("IMPLEMENTATION", f"Mejora implementada: {plan.get('improvement_title')}", True, {
                "old_size": len(current_code or ''),
                "new_size": len(new_code),
                "backup": backup_path
            })
            
            return True
            
        except Exception as e:
            print(f"❌ Error implementando mejora: {e}")
            traceback.print_exc()
            self.log_action("IMPLEMENTATION", "Error en implementación", False, {"error": str(e)})
            
            # Restaurar backup
            if backup_path and os.path.exists(backup_path):
                shutil.copy2(backup_path, self.target_file)
                print(f"↩️  Backup restaurado")
            
            return False
    
    def validate_improvement(self):
        """Valida que la mejora funcione correctamente"""
        print("\n✔️  FASE 4: Validación")
        print("=" * 60)
        
        try:
            # Intentar importar/ejecutar el código modificado
            if os.path.exists(self.target_file):
                with open(self.target_file, 'r') as f:
                    code = f.read()
                
                # Validar sintaxis
                ast.parse(code)
                
                print("✅ Validación exitosa: código sintácticamente correcto")
                self.log_action("VALIDATION", "Validación exitosa", True)
                return True
            
        except Exception as e:
            print(f"❌ Validación fallida: {e}")
            self.log_action("VALIDATION", "Validación fallida", False, {"error": str(e)})
            return False
    
    def autonomous_cycle(self):
        """Ciclo autónomo de auto-mejora"""
        print("\n" + "="*60)
        print(f"🤖 CICLO AUTÓNOMO #{self.metrics['iterations'] + 1}")
        print("="*60)
        
        self.metrics["iterations"] += 1
        
        # 1. Auto-evaluación
        evaluation = self.self_evaluate()
        
        if not evaluation.get("needs_improvement", False):
            print("\n✨ No se requieren mejoras en este momento")
            self.save_metrics()
            return False
        
        # 2. Generar plan
        plan = self.generate_improvement_plan(evaluation)
        
        if plan is None:
            print("\n❌ No se pudo generar un plan de mejora")
            self.metrics["failed_modifications"] += 1
            self.save_metrics()
            return False
        
        # 3. Implementar
        success = self.implement_improvement(plan)
        
        if not success:
            print("\n❌ Implementación fallida")
            self.metrics["failed_modifications"] += 1
            self.save_metrics()
            return False
        
        # 4. Validar
        valid = self.validate_improvement()
        
        if valid:
            print("\n✅ Mejora aplicada exitosamente")
            self.metrics["successful_modifications"] += 1
            self.metrics["last_modification"] = datetime.now().isoformat()
            
            # Actualizar capacidades
            if plan.get("improvement_title"):
                self.metrics["capabilities"].append(plan["improvement_title"])
        else:
            print("\n❌ Validación fallida")
            self.metrics["failed_modifications"] += 1
        
        self.save_metrics()
        return valid
    
    def run_autonomous(self, max_iterations=10, interval_seconds=5):
        """Ejecuta ciclos autónomos continuamente"""
        print("\n" + "🚀 INICIANDO MODO AUTÓNOMO")
        print("="*60)
        print(f"Máximo de iteraciones: {max_iterations}")
        print(f"Intervalo entre ciclos: {interval_seconds}s")
        print(f"Archivo objetivo: {self.target_file}")
        print("="*60)
        print("\n⚠️  La IA se modificará automáticamente")
        print("Presiona Ctrl+C para detener\n")
        
        try:
            for i in range(max_iterations):
                success = self.autonomous_cycle()
                
                print(f"\n📊 Estadísticas:")
                print(f"   Total iteraciones: {self.metrics['iterations']}")
                print(f"   Exitosas: {self.metrics['successful_modifications']}")
                print(f"   Fallidas: {self.metrics['failed_modifications']}")
                print(f"   Capacidades: {len(self.metrics['capabilities'])}")
                
                if i < max_iterations - 1:
                    print(f"\n⏳ Esperando {interval_seconds}s para próximo ciclo...")
                    time.sleep(interval_seconds)
                
        except KeyboardInterrupt:
            print("\n\n⏹️  Modo autónomo detenido por el usuario")
        
        print("\n" + "="*60)
        print("🏁 MODO AUTÓNOMO FINALIZADO")
        print("="*60)
        print(f"\n📈 Resumen Final:")
        print(f"   Iteraciones totales: {self.metrics['iterations']}")
        print(f"   Modificaciones exitosas: {self.metrics['successful_modifications']}")
        print(f"   Modificaciones fallidas: {self.metrics['failed_modifications']}")
        print(f"   Tasa de éxito: {self.metrics['successful_modifications']/(self.metrics['iterations'] or 1)*100:.1f}%")
        print(f"   Capacidades adquiridas: {len(self.metrics['capabilities'])}")

if __name__ == "__main__":
    import sys
    
    print("🤖 Sistema de Auto-Modificación Autónoma")
    print("="*60)
    
    if len(sys.argv) > 1:
        target_file = sys.argv[1]
    else:
        target_file = "autonomous_agent.py"
    
    ai = AutonomousAI(target_file=target_file)
    
    print("\nOpciones:")
    print("1. Ejecutar UN ciclo de auto-mejora")
    print("2. Ejecutar modo AUTÓNOMO continuo")
    print("3. Ver estadísticas")
    
    choice = input("\nElige opción (1/2/3): ").strip()
    
    if choice == "1":
        ai.autonomous_cycle()
    elif choice == "2":
        max_iter = input("¿Cuántas iteraciones máximo? (default=10): ").strip()
        max_iter = int(max_iter) if max_iter else 10
        
        interval = input("¿Intervalo entre ciclos en segundos? (default=5): ").strip()
        interval = int(interval) if interval else 5
        
        ai.run_autonomous(max_iterations=max_iter, interval_seconds=interval)
    elif choice == "3":
        print("\n📊 Estadísticas Actuales:")
        print(json.dumps(ai.metrics, indent=2))
        print(f"\n📝 Últimas 5 acciones:")
        for log in ai.logs[-5:]:
            print(f"   [{log['timestamp']}] {log['action']}: {log['description']}")
    else:
        print("Opción inválida")
