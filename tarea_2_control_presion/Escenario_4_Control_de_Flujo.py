# ESCENARIO 4: Control de Flujo en Destiladora de Bioetanol (Flujómetro Electromagnético)

caudal = 10.0  # Valor inicial de prueba en L/min

for ciclo in range(1, 51):
    print(f"\n--- Iteración {ciclo} | Caudal actual: {caudal:.2f} L/min ---")
    
    if caudal > 25:
        print("VALIDACIÓN: Lote descartado por turbulencia")
        break
    elif caudal < 12:
        print("Ajuste: Abriendo electroválvula de entrada")
        caudal += 1.5
    elif 12 <= caudal <= 18:
        print("Ajuste: Caudal de destilación en zona óptima")
        caudal += 0.1
    else:
        print("Ajuste: Cerrando compuerta por exceso de flujo")
        caudal -= 2.0

# Mensaje de cierre para trazabilidad del proceso
print("\n" + "=" * 50)
print(f"SIMULACIÓN FINALIZADA | Caudal final registrado: {caudal:.2f} L/min")
print("=" * 50)
