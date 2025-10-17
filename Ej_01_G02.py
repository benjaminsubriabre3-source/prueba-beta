#1)	Mostrar y contar la cantidad de múltiplos de 2 entre 1 y 20. (2,4,6,8,10,12,14,16,18,20)
x=1
cont=0
while x<=20:
    if x%2==0: #% es el mod
        print(x)
        cont=cont+1
    x=x+1
print(f"La Cantidad de Multiplos es: {cont}")

cont=0
for n in range(1,21):
    if n%2==0:
        print(n)
        cont=cont+1
print(f"La Cantidad de Multiplos es: {cont}")    