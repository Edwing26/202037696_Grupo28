
# Tarea 3: Mapeo de Datasheets a Diccionarios - Escenario 4 (Eastron SDM630)
# Estudiante: Víctor Manuel Arenas Hernández - UNAD

# 1. Diccionario anidado corregido (Mapa de registros del sensor)
power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250.0
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100.0
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52.0
    }
}

print("=== SISTEMA DE CONSULTA DE MEMORIA - EASTRON SDM630 ===")

# 2. Control numérico del ciclo de búsqueda para evitar bucles infinitos
MAX_CONSULTAS = 3
consulta_actual = 0

while consulta_actual < MAX_CONSULTAS:
    consulta_actual += 1
    print(f"\n--- Consulta [{consulta_actual}/{MAX_CONSULTAS}] ---")
    
    # Solicitud interactiva al usuario
    dir_registro = input("Ingrese la dirección de memoria HEX (ej. 0x00, 0x06, 0x46): ").strip()
    
    # 3. Acceso seguro utilizando el método .get()
    registro = power_sdm.get(dir_registro)
    
    if registro is not None:
        print(f"✅ REGISTRO ENCONTRADO ({dir_registro}):")
        print(f"   • Identificador de Fase  : {registro.get('phase')}")
        print(f"   • Formato de Datos IEEE  : {registro.get('data_format')}")
        print(f"   • Umbral de Alarma Límite: {registro.get('alarm_threshold')}")
    else:
        print(f"❌ ERROR DE BÚSQUEDA: La dirección '{dir_registro}' no existe en el mapa del analizador.")

print("\n====================================================")
print("Sesión de consulta finalizada. Memoria liberada.")
print("====================================================")
