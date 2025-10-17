num=int(input("Ingrese un Numero: "))
carac=input("Ingrese un caracter: ")
frase=""
for n in range(1,num+1):
    frase=frase+carac
print(f"Se ingresó un {carac} y un {num}: la salida es: {frase}")