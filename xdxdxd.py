try:
    edad = int(input("Ingresa tu edad: "))
    if edad < 18:
        print("La edad no puede ser negativa.")
    else:
        print("Edad registrada.")
except ValueError:
    print("Error: Debes ingresar un número válido.")

