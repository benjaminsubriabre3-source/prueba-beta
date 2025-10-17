# Inicializamos contadores y acumuladores
ventas_mayores = 0
ventas_menores = 0
suma_mayores = 0
suma_menores = 0

# Ingresar 30 ventas
for i in range(1, 31):
    venta = float(input(f"Ingrese el valor de la venta #{i}: "))
    
    if venta >= 100000:
        ventas_mayores+=1
        suma_mayores+=venta
    else:
        ventas_menores +=1
        suma_menores += venta


suma_total = suma_mayores + suma_menores

# Mostrar resultados
print("\nRESULTADOS:")
print(f"a. Cantidad de ventas >= 100.000: {ventas_mayores}")
print(f"b. Cantidad de ventas < 100.000: {ventas_menores}")
print(f"c. Suma de ventas >= 100.000: ${suma_mayores}")
print(f"d. Suma de ventas < 100.000: ${suma_menores}")

