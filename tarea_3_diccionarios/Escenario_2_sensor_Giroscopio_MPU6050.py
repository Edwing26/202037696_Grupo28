# Paso 4: Script de Consulta Segura para el Sensor MPU6050
# Estudiante: Oscar Monsalve
# Curso: Lenguajes Interpretados - UNAD

# Diccionario anidado corregido en el Paso 3
registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x00,
        "sampling_rate": 1000
    }
}

def consultar_registro():
    print("=== SISTEMA DE CONSULTA MPU6050 ===")
    
    # Solicitamos la dirección y la limpiamos
    entrada = input("Ingrese la dirección hexadecimal del registro (ej. 0x3B): ").strip()
    
    # Normalizamos la entrada para que acepte '0X3B' o '0x3b'
    if entrada.lower().startswith("0x"):
        direccion = "0x" + entrada[2:].upper()
    else:
        direccion = entrada.upper()
    
    # Control numérico: limitamos los intentos a 3 para no desbordar memoria
    intentos = 1
    max_intentos = 3
    
    while intentos <= max_intentos:
        # Usamos .get() de forma segura
        # Si la dirección existe, devuelve el sub-diccionario. Si no, devuelve None.
        datos_registro = registro_mpu.get(direccion)
        
        if datos_registro is not None:
            print(f"\n✅ Registro encontrado: {direccion}")
            # Iteramos sobre el sub-diccionario para mostrar los datos ordenados
            for clave, valor in datos_registro.items():
                if isinstance(valor, int) and clave == 'bit_mask':
                    print(f" - {clave}: {hex(valor)}") # Mostramos la máscara en formato hex
                else:
                    print(f" - {clave}: {valor}")
            break # Rompemos el ciclo si la consulta es exitosa
            
        else:
            print(f"\n❌ ERROR: La dirección '{direccion}' no existe en el mapa de memoria.")
            
            if intentos < max_intentos:
                print(f"Intente de nuevo (Intento {intentos + 1}/{max_intentos}):")
                entrada = input("> ").strip()
                # Volvemos a normalizar la nueva entrada
                if entrada.lower().startswith("0x"):
                    direccion = "0x" + entrada[2:].upper()
                else:
                    direccion = entrada.upper()
                intentos += 1
            else:
                print("\n⛔ Límite de intentos alcanzado. Cerrando sistema para proteger la memoria.")
                break
                
# Ejecutamos la función
if __name__ == "__main__":
    consultar_registro()
