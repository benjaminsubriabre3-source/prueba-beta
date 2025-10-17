"""3)	Contar y sumar los múltiplos de un número 
ingresado por teclado entre un rango ingresado por teclado,
Ejemplo los múltiplos de 3 entre 5 y 15.
"""
x=int(input("Ingrese Valor de Inicio: "))
fin=int(input("Ingrese Valor de Fin: "))
mult=int(input("Ingrese el Multiplo: "))
cont=0
suma=0
for n in range(x,fin+1):
    if n%mult==0:
        cont=cont+1
        suma=suma+n
print(f"La Cantidad de multiplos entre: {x} y {fin} son: {cont}")
print(f"La suma es: {suma}")