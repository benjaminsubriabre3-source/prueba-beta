x=int(input("Ingrese Valor de Inicio: "))
inicio=x #Copio la variable para no perder el valor
fin=int(input("Ingrese Valor de Fin: "))
cont=0
while x<=fin:
    if x%2==0:
        print(x)
        cont=cont+1
    x=x+1
print(f"La Cantidad de multiplos son: {cont}")

cont=0
for n in range(inicio,fin+1):
    if n%2==0:
        print(n)
        cont=cont+1
print(f"La Cantidad de multiplos son: {cont}")    