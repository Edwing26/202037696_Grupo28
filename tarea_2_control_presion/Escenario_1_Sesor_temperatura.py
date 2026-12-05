# ESCENARIO 1: Control de Temperatura en Autoclave de Alimentos
# Sensor: MAX31855
# Restricciones del datasheet:
#   - < 115°C: Calentar (encender resistencia)
#   - 115°C a 121°C: Estado estable (esperar)
#   - > 121°C: Enfriar (apagar resistencia, abrir válvula)
#   - > 130°C: Parada de emergencia (detener ciclo)

# Inicialización de variables
temperatura = 100.0         # Temperatura inicial (para forzar el ciclo)
sistema_activo = True       # Bandera de control del bucle
ciclos = 0                  # Contador de ciclos (opcional, para limitar)

# Bucle principal de control (limitado a 15 ciclos para evitar bucle infinito)
while sistema_activo and ciclos < 15:
    print(f"\n--- Ciclo {ciclos + 1} ---")
    print(f"Temperatura actual: {temperatura:.1f}°C")
    
    # Evaluación jerárquica de condiciones
    if temperatura > 130:
        # Condición crítica: parada de emergencia
        print("ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False
        
    elif temperatura < 115:
        # Condición: temperatura baja, calentar
        print("Estado: Calentando autoclave")
        temperatura += 2
        
    elif temperatura >= 115 and temperatura <= 121:
        # Condición: banda estable de esterilización
        print("Estado: Fase estable de esterilización")
        temperatura += 1
        
    else:
        # Condición: temperatura alta, enfriar
        print("Estado: Enfriamiento activo")
        temperatura -= 3
    
    ciclos += 1

print(f"\n--- Sistema detenido ---")
print(f"Temperatura final: {temperatura:.1f}°C")
print(f"Total de ciclos ejecutados: {ciclos}")
