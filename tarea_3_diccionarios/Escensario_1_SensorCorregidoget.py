mapa_bme680 = {
    "0x60": {
        "status": True, 
        "calib_val": 12, 
        "limit": 100
    },
    "0x61": {
        "status": True, 
        "calib_val": 55, 
        "limit": 200
    },
    "0x62": {
        "status": False, 
        "calib_val": 88, 
        "limit": 90
    }
}

def consultar_registros():
    # Definimos claramente el límite para intentos fallidos consecutivos
    max_intentos_fallidos = 3
    intentos_fallidos = 0

    print("==================================================")
    print("  INTERFAZ DE CONSULTA DE REGISTROS - BME680 I2C  ")
    print("==================================================")
    print("Registros válidos disponibles en memoria: 0x60, 0x61, 0x62\n")

    while intentos_fallidos < max_intentos_fallidos:
        # Solicitud de entrada al usuario
        entrada = input("Ingresa la dirección hexadecimal del registro a consultar: ").strip()

        # Uso seguro del método .get() para buscar la clave principal
        info_registro = mapa_bme680.get(entrada)

        if info_registro is not None:
            # Si la consulta es exitosa, reiniciamos el contador de fallos consecutivos
            intentos_fallidos = 0
            
            print(f"\n[ÉXITO] Especificaciones encontradas para el registro {entrada}:")
            print(f"  • Estado de activación (status) : {info_registro.get('status', 'N/D')}")
            print(f"  • Valor de calibración (calib_val): {info_registro.get('calib_val', 'N/D')}")
            print(f"  • Límite operativo (limit)      : {info_registro.get('limit', 'N/D')}\n")
            
            # Preguntamos si desea continuar usando la variable correcta ('continuar')
            continuar = input("¿Deseas consultar otro registro? (s/n): ").strip().lower()
            if continuar != 's':
                print("\nFinalizando la sesión de consulta. ¡Hasta luego!")
                break
            print("-" * 50)
        else:
            # Si falla, incrementamos únicamente el contador de errores
            intentos_fallidos += 1
            intentos_restantes = max_intentos_fallidos - intentos_fallidos
            print(f"[ADVERTENCIA] La dirección '{entrada}' no existe en el mapa de memoria.")
            
            if intentos_restantes > 0:
                print(f"Te quedan {intentos_restantes} intento(s) fallido(s) antes del bloqueo.\n")

    # Condición de bloqueo evaluada correctamente tras superar los fallos consecutivos
    if intentos_fallidos >= max_intentos_fallidos:
        print("\n[BLOQUEO DE SEGURIDAD] Se ha alcanzado el límite máximo de intentos fallidos consecutivos.")
        print("El sistema se ha protegido y la sesión ha finalizado.")

if __name__ == "__main__":
    consultar_registros()
