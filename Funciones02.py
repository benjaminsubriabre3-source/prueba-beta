#funcion que retorna valor, tiene return dentro
def Sumar(a,b):
    r=a+b
    return r

def Multiplicar(a,b):
    r=a*b
    return r

z=Sumar(4,5)
print(f"La Suma es: {z}")
print(f"La Suma es: {Sumar(5,4)}")

num1=int(input("Ingrese un N°: "))
num2=int(input("Ingrese otro N°: "))
z=Sumar(num1,num2)
print(f"La Suma Es: {z}")
z=Multiplicar(num1,num2)
print(f"La Multiplicacion es: {z}")