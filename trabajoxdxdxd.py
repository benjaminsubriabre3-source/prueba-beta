password = input("Ingresa tu contraseña: ")

if len(password) < 2:
    print("Riesgo: La contraseña es demasiado corta.")
    print("Mitigación: Usa al menos 5 caracteres.")
else:
    print("Contraseña aceptada.")


#. Mitigación del riesgo y vulnerabilidades