import time
import tracemalloc

# Iniciar el seguimiento de memoria
tracemalloc.start()

# Medir el tiempo de inicio
inicio = time.perf_counter()


# ==================================================
# INICIO DEL CÓDIGO A EVALUAR
# ==================================================

# Simulamos una tarea

for i in range(100):
    print("Hola ",i)

# ==================================================
# FIN DEL A EVALUAR
# ==================================================


# Medir el tiempo de finalización
fin = time.perf_counter()

# Obtener el uso de memoria
memoria_actual, memoria_maxima = tracemalloc.get_traced_memory()

# Detener el seguimiento de memoria
tracemalloc.stop()

# Mostrar los resultados
print("RESULTADOS DE LA MEDICIÓN")
print("-" * 35)
print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
print(f"Memoria actual: {memoria_actual / 1024:.2f} KB")
print(f"Pico de memoria: {memoria_maxima / 1024:.2f} KB")