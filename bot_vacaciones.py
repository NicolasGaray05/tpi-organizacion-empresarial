import time

# Base de datos simulada (Plantilla de empleados y saldos)
base_datos_empleados = {
    1024: {"nombre": "Juan Perez", "saldo_vacaciones": 14},
    1025: {"nombre": "Maria Lopez", "saldo_vacaciones": 7},
    1026: {"nombre": "Carlos Gomez", "saldo_vacaciones": 0}
}

def simular_chatbot():
    print("=== CHATBOT CORPORATIVO: GESTIÓN DE VACACIONES ===")
    print("Simulación de inicio de proceso. Escriba '/start' para comenzar.")
    
    comando = input("Usuario: ")
    if comando.strip() != "/start":
        print("Bot: Comando no reconocido. Inicie con /start.")
        return

    # MÁQUINA DE ESTADOS - ESTADO: ESPERANDO_LEGAJO
    print("\nBot: Bienvenido al sistema de RRHH. Por favor, ingrese su número de Legajo:")
    try:
        legajo = int(input("Usuario (Legajo): "))
    except ValueError:
        # CAMINO INFELIZ: Error de tipo de dato
        print("Bot: [ERROR] El legajo debe ser un número entero. Proceso reiniciado.")
        return

    # Validación de existencia en la Base de Datos
    if legajo not in base_datos_empleados:
        print("Bot: [ERROR] Legajo no encontrado en el sistema. Fin de la simulación.")
        return

    usuario_actual = base_datos_empleados[legajo]
    print(f"Bot: Hola {usuario_actual['nombre']}. Tu saldo actual es de {usuario_actual['saldo_vacaciones']} días.")

    # MÁQUINA DE ESTADOS - ESTADO: ESPERANDO_DIAS
    print("\nBot: ¿Cuántos días de vacaciones desea solicitar?")
    try:
        dias_solicitados = int(input("Usuario (Días): "))
    except ValueError:
        # CAMINO INFELIZ: Error de tipo de dato en los días
        print("Bot: [ERROR] Debe ingresar una cantidad numérica válida. Proceso reiniciado.")
        return

    # COMPUERTA LÓGICA (GATEWAY BPMN): ¿Tiene días disponibles?
    print("\nBot: [Procesando consulta en Base de Datos...]")
    time.sleep(1)

    if dias_solicitados <= usuario_actual["saldo_vacaciones"]:
        # CAMINO FELIZ: Vacaciones aprobadas
        usuario_actual["saldo_vacaciones"] -= dias_solicitados # Persistencia dinámica
        print(f"Bot: ¡Solicitud APROBADA con éxito!")
        print(f"Bot: Se han descontado {dias_solicitados} días. Tu nuevo saldo es: {usuario_actual['saldo_vacaciones']} días.")
        print("=== FIN DEL PROCESO: VACACIONES OTORGADAS ===")
    else:
        # CAMINO INFELIZ: Saldo insuficiente
        print(f"Bot: Solicitud RECHAZADA. No cuenta con saldo suficiente (Solicitó: {dias_solicitados}, Disponible: {usuario_actual['saldo_vacaciones']}).")
        print("=== FIN DEL PROCESO: SOLICITUD RECHAZADA ===")

if __name__ == "__main__":
    simular_chatbot()