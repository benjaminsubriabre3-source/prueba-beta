def Sumar(a,b):
    r=a+b
    return r

def Restar(a,b):
    r=a-b
    return r 

def Multiplicar(a,b):
    r=a*b
    return r

def Dividir(a,b):
    if b==0:
        r=0
    else:
        r=a/b
    return r

def Menu():
    import os
    os.system("cls")
    print("Menu de Opciones")
    print("-----------------")
    print("1 - Sumar ")
    print("2 - Restar")
    print("3 - Multiplicar")
    print("4 - Dividir ")
    print("0 - Salir ")
    print("-----------------")

#Programa Principal
Menu()
op=int(input("Ingrese una Opcion: "))
while op>=0 and op<=4:
    match op:
        case 1: 
            x=int(input("Ingrese un valor:"))
            y=int(input("Ingrese Otro Numero: "))
            z=Sumar(x,y)
            print(f"La Suma es: {z}")
        case 2:
            x=int(input("Ingrese un valor:"))
            y=int(input("Ingrese Otro Numero: "))
            z=Restar(x,y)
            print(f"La Resta es: {z}") 
        case 3:
            x=int(input("Ingrese un valor:"))
            y=int(input("Ingrese Otro Numero: "))
            z=Multiplicar(x,y)
            print(f"La Multiplicacion es: {z}")
        case 4:
            x=int(input("Ingrese un valor:"))
            y=int(input("Ingrese Otro Numero: "))
            z=Dividir(x,y)
            print(f"La Division es: {z}")   
        case 0: 
            break
    input("Pulse cualquier tecla para continuar")
    Menu()
    op=int(input("Ingrese una Opcion: "))
print("Fin Programa....")