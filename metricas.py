"""
Módulo 1: Recopilación de métricas durante la ejecución del juego.
Mide CPU, threads, FPS y tiempo de spawn (concurrencia).
"""
import psutil
import os
import time
import json

class RecopiladorMetricas:
    def __init__(self):
        self.proceso = psutil.Process(os.getpid())
        self.logs = { 
            "cpu": [], 
            "threads": [], 
            "spawn_time": []
        }
        self.tiempo_inicio = time.perf_counter()
    
    def agregar_medicion(self, fps, spawn_time_ms):
        """
        Agrega una medición al registro.
        
        Args:
            spawn_time_ms: Tiempo en milisegundos que tardó obtener spawns
        """
        # Limitar CPU a 100% (en multi-core puede exceder este valor)
        cpu_percent = min(self.proceso.cpu_percent(), 100)
        self.logs["cpu"].append(cpu_percent)
        self.logs["threads"].append(self.proceso.num_threads())
        self.logs["spawn_time"].append(spawn_time_ms)
    
    def obtener_tiempo_total(self):
        """Retorna el tiempo total en segundos desde la inicialización."""
        return time.perf_counter() - self.tiempo_inicio
    
    def guardar(self, nombre_archivo="metrics.json"):
        """Guarda las métricas en un archivo JSON en la carpeta .logs"""
        # Crear carpeta .logs si no existe
        if not os.path.exists(".logs"):
            os.makedirs(".logs")
        
        archivo_path = os.path.join(".logs", nombre_archivo)
        datos = self.logs.copy()
        datos["total_time"] = self.obtener_tiempo_total()
        
        with open(archivo_path, "w") as f:
            json.dump(datos, f, indent=2)
        
        print(f"✅ Métricas guardadas en: {archivo_path}")


# Función auxiliar para usar en el bucle principal
def medir_spawn_time(funcion_spawn):
    """
    Decorador para medir el tiempo que tarda obtener spawns.
    
    Uso:
        tiempo_ms = medir_spawn_time(lambda: generador.obtener_spawns_pendientes())
    """
    inicio = time.perf_counter()
    funcion_spawn()
    fin = time.perf_counter()
    return (fin - inicio) * 1000  # Convertir a milisegundos
