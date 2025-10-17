def mostrar_mensaje(area, nivel):
    if nivel == 1:
        print(f"{area}: Nivel 1 - Prácticas básicas implementadas.")
    elif nivel == 2:
        print(f"{area}: Nivel 2 - Procesos organizados y repetibles.")
    elif nivel == 3:
        print(f"{area}: Nivel 3 - Procesos optimizados y bien definidos.")
    else:
        print(f"{area}: Nivel inválido. Debe ser 1, 2 o 3.")


areas = [
    "1. Gobernanza",
    "2. Construcción",
    "3. Verificación",
    "4. Implementación",
    "5. Operaciones"
]

print("=== Evaluación de Seguridad SAMM ===")
for area in areas:
    while True:
        try:
            nivel = int(input(f"Ingrese el nivel de madurez (1-3) para {area}: "))
            if nivel in [1, 2, 3]:
                break
            else:
                print("Por favor, ingrese un número entre 1 y 3.")
        except ValueError:
            print("Por favor, ingrese un número válido.")
    
    mostrar_mensaje(area, nivel)
    
    #SAMM - Software Assurance Maturity Model

    