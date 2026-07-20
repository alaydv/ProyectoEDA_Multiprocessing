"""
Módulo 2: Análisis de métricas desde archivo JSON.
Calcula estadísticas sin gráficos.
"""
import json
import statistics

class AnalizadorMetricas:
    def __init__(self, nombre_archivo="metrics.json"):
        try:
            with open(nombre_archivo, "r") as f:
                self.datos = json.load(f)
            print(f"Archivo cargado: {nombre_archivo}\n")
        except FileNotFoundError:
            print(f"Error: No se encontró {nombre_archivo}")
            self.datos = None
    
    def calcular_estadisticas(self):
        """Calcula todas las estadísticas y las muestra."""
        if not self.datos:
            return
        
        # ESTADÍSTICAS CPU
        cpu_promedio = statistics.mean(self.datos["cpu"])
        cpu_max = max(self.datos["cpu"])
        cpu_min = min(self.datos["cpu"])
        
        # ESTADÍSTICAS THREADS
        threads_promedio = statistics.mean(self.datos["threads"])
        threads_max = max(self.datos["threads"])
        threads_min = min(self.datos["threads"])
        
        # ESTADÍSTICAS SPAWN (concurrencia)
        spawn_promedio = statistics.mean(self.datos["spawn_time"])
        spawn_max = max(self.datos["spawn_time"])
        spawn_min = min(self.datos["spawn_time"])
        
        # TIEMPO TOTAL
        tiempo_total = self.datos["total_time"]
        
        # MOSTRAR RESULTADOS
        print("=" * 70)
        print("ESTADÍSTICAS DE CPU")
        print("=" * 70)
        print(f"  CPU Promedio:  {cpu_promedio:.2f}%")
        
        print("\n" + "=" * 70)
        print("ESTADÍSTICAS DE HILOS")
        print("=" * 70)
        print(f"  Threads Promedio:  {threads_promedio:.1f}")
        print(f"  Threads Máximo:    {threads_max}")
        print(f"  Threads Mínimo:    {threads_min}")
        print(f"  Variación:         {threads_max - threads_min}")
        
        print("\n" + "=" * 70)
        print("ESTADÍSTICAS DE CONCURRENCIA (Spawn)")
        print("=" * 70)
        print(f"  Tiempo Promedio:   {spawn_promedio:.3f} ms")
        print(f"  Tiempo Máximo:     {spawn_max:.3f} ms")
        print(f"  Tiempo Mínimo:     {spawn_min:.3f} ms")
        print(f"  Rango:             {spawn_max - spawn_min:.3f} ms")
        
        print("\n" + "=" * 70)
        print("TIEMPO TOTAL DE EJECUCIÓN")
        print("=" * 70)
        print(f"  Tiempo Total:      {tiempo_total:.2f} segundos")
        print(f"                     {tiempo_total / 60:.2f} minutos")

        return {
            "cpu": {"promedio": cpu_promedio, "max": cpu_max, "min": cpu_min},
            "threads": {"promedio": threads_promedio, "max": threads_max, "min": threads_min},
            "spawn": {"promedio": spawn_promedio, "max": spawn_max, "min": spawn_min},
            "tiempo_total": tiempo_total
        }

# Uso:
if __name__ == "__main__":
    # Analizar un archivo
    analizador = AnalizadorMetricas(".logs/metrics.json")
    analizador.calcular_estadisticas()
    
    # Para comparar dos archivos:
    # comparar_archivos("metrics_con_multiprocessing.json", "metrics_sin_multiprocessing.json")
