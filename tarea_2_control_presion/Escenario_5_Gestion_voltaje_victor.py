# ESCENARIO 5: Gestión de Voltaje en Banco de Baterías de Nodo UNAD (INA219)
# 1. Captura del voltaje inicial
print("--- SISTEMA DE MONITOREO DE BATERÍAS INA219 ---")
voltios = float(input("Ingrese el voltaje inicial de la batería (V): "))

# 2. Control de variables y límite de muestras
chequeo_baterias = True
lectura_actual = 0
MAX_LECTURAS = 10

# 3. Bucle principal de control
while chequeo_baterias and lectura_actual < MAX_LECTURAS:
    lectura_actual += 1
    print(f"\n[Muestra {lectura_actual}/{MAX_LECTURAS}]")
    
    if voltios > 30:
        print(f"PELIGRO: Sobretensión extrema ({voltios:.1f}V). Fusible abierto.")
        chequeo_baterias = False
    elif voltios < 21:
        print(f"Protección: Desconexión de carga por descarga ({voltios:.1f}V)")
        voltios += 1.0
    elif voltios >= 21 and voltios <= 27.5:
        print(f"Protección: Sistema operativo en flotación ({voltios:.1f}V)")
        voltios += 0.2
    else:
        print(f"Protección: Disipador térmico activado ({voltios:.1f}V)")
        voltios -= 1.5

# 4. Mensaje de cierre fuera del while
print("\n--------------------------------------------------")
if not chequeo_baterias:
    print("ESTADO FINAL: Monitoreo ABORTADO por emergencia (Sobretensión > 30V).")
else:
    print(f"ESTADO FINAL: Monitoreo COMPLETADO de rutina ({MAX_LECTURAS} lecturas alcanzadas).")
print("--------------------------------------------------")
