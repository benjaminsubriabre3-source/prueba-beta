password = input("Ingresa tu contraseña: ")

if len(password) < 8:
    print("Riesgo: La contraseña es demasiado corta.")
    print("Mitigación: Usa al menos 8 caracteres.")
else:
    print("Contraseña aceptada.")
