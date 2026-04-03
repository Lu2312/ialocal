"""
Sistema Evolutivo Completo
Combina auto-modificación autónoma con aprendizaje continuo
"""
from autonomous_ai import AutonomousAI
from continuous_learning import ContinuousLearningSystem
import time
from datetime import datetime

class EvolutionaryAI:
    """IA que evoluciona autónomamente combinando modificación y aprendizaje"""
    
    def __init__(self, target_file="evolutionary_agent.py"):
        self.autonomous_system = AutonomousAI(target_file=target_file)
        self.learning_system = ContinuousLearningSystem()
        self.generation = 0
    
    def evolve_cycle(self):
        """Ciclo completo de evolución"""
        self.generation += 1
        
        print("\n" + "🧬" + "="*58 + "🧬")
        print(f"   GENERACIÓN #{self.generation} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("🧬" + "="*58 + "🧬\n")
        
        # 1. Obtener sugerencia basada en aprendizaje
        print("🧠 ETAPA 1: Análisis de Conocimiento Acumulado")
        print("-" * 60)
        suggestion = self.learning_system.suggest_next_improvement()
        
        if suggestion:
            print(f"💡 Meta de evolución: {suggestion.get('improvement', 'N/A')}")
        
        # 2. Ejecutar ciclo de auto-modificación
        print("\n⚙️  ETAPA 2: Auto-Modificación")
        print("-" * 60)
        modification_success = self.autonomous_system.autonomous_cycle()
        
        # 3. Aprender de la experiencia
        print("\n📚 ETAPA 3: Consolidación de Aprendizaje")
        print("-" * 60)
        
        task = suggestion.get('improvement', 'Auto-mejora general') if suggestion else 'Auto-mejora'
        code = self.autonomous_system.read_own_code() or ""
        
        self.learning_system.learn_from_experience(
            task=task,
            code_generated=code,
            success=modification_success
        )
        
        # 4. Auto-optimización
        print("\n🔧 ETAPA 4: Auto-Optimización")
        print("-" * 60)
        self.learning_system.auto_optimize()
        
        # 5. Estadísticas de generación
        print("\n📊 ESTADÍSTICAS DE LA GENERACIÓN")
        print("-" * 60)
        
        auto_stats = self.autonomous_system.metrics
        learning_stats = self.learning_system.get_statistics()
        
        print(f"🤖 Sistema Autónomo:")
        print(f"   Iteraciones: {auto_stats['iterations']}")
        print(f"   Modificaciones exitosas: {auto_stats['successful_modifications']}")
        print(f"   Capacidades: {len(auto_stats['capabilities'])}")
        
        print(f"\n🧠 Sistema de Aprendizaje:")
        for key, value in learning_stats.items():
            print(f"   {key}: {value}")
        
        return modification_success
    
    def run_evolution(self, generations=5, interval_seconds=10):
        """Ejecuta evolución continua"""
        print("\n" + "🌟"*30)
        print("   SISTEMA EVOLUTIVO AUTÓNOMO")
        print("🌟"*30)
        print(f"\nConfiguracion:")
        print(f"  • Generaciones: {generations}")
        print(f"  • Intervalo: {interval_seconds}s")
        print(f"  • Archivo objetivo: {self.autonomous_system.target_file}")
        print("\n⚠️  El sistema evolucionará automáticamente")
        print("💡 Combina auto-modificación + aprendizaje continuo")
        print("🛑 Presiona Ctrl+C para detener\n")
        
        input("Presiona Enter para comenzar la evolución...")
        
        successful_evolutions = 0
        
        try:
            for gen in range(generations):
                success = self.evolve_cycle()
                
                if success:
                    successful_evolutions += 1
                
                if gen < generations - 1:
                    print(f"\n⏳ Próxima generación en {interval_seconds}s...")
                    time.sleep(interval_seconds)
        
        except KeyboardInterrupt:
            print("\n\n⏸️  Evolución detenida por el usuario")
        
        # Resumen final
        print("\n" + "🏆" + "="*58 + "🏆")
        print("   RESUMEN DE EVOLUCIÓN")
        print("🏆" + "="*58 + "🏆\n")
        
        print(f"📊 Estadísticas Finales:")
        print(f"   • Generaciones completadas: {self.generation}")
        print(f"   • Evoluciones exitosas: {successful_evolutions}")
        print(f"   • Tasa de éxito: {(successful_evolutions/self.generation*100):.1f}%")
        
        auto_stats = self.autonomous_system.metrics
        learning_stats = self.learning_system.get_statistics()
        
        print(f"\n🎯 Capacidades Adquiridas: {len(auto_stats['capabilities'])}")
        if auto_stats['capabilities']:
            for i, cap in enumerate(auto_stats['capabilities'][-5:], 1):
                print(f"   {i}. {cap}")
        
        print(f"\n🧠 Aprendizaje:")
        print(f"   • Patrones aprendidos: {learning_stats['patterns_learned']}")
        print(f"   • Tasa de éxito: {learning_stats['success_rate']}")
        print(f"   • Reglas de optimización: {learning_stats['optimization_rules']}")
        
        print("\n✨ La IA ha evolucionado exitosamente!")

if __name__ == "__main__":
    import sys
    
    print("🧬 Sistema Evolutivo de IA Autónoma")
    print("="*60)
    print("Este sistema combina:")
    print("  1. Auto-modificación autónoma")
    print("  2. Aprendizaje continuo")
    print("  3. Auto-optimización")
    print("="*60)
    
    target = input("\nArchivo objetivo (Enter = evolutionary_agent.py): ").strip()
    target = target if target else "evolutionary_agent.py"
    
    evo_ai = EvolutionaryAI(target_file=target)
    
    print("\nModos:")
    print("1. Un ciclo de evolución")
    print("2. Evolución continua automática")
    
    mode = input("\nElige modo (1/2): ").strip()
    
    if mode == "1":
        evo_ai.evolve_cycle()
    elif mode == "2":
        gens = input("¿Cuántas generaciones? (default=5): ").strip()
        gens = int(gens) if gens else 5
        
        interval = input("¿Intervalo en segundos? (default=10): ").strip()
        interval = int(interval) if interval else 10
        
        evo_ai.run_evolution(generations=gens, interval_seconds=interval)
    else:
        print("Opción inválida")
