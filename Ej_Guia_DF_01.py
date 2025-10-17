monto=int(input("Ingrese Monto de venta:"))
pagado=int(input("Ingrese Valor de Dinero:"))
vuelto=pagado-monto
if vuelto>=0:
    print(f"el Vuelto es: {vuelto}")
else:
    print(f"Faltan: {vuelto*-1} Pesos...")