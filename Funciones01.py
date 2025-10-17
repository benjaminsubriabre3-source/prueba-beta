# def se usa para declarar o definir una funcion
# esta podría o no tener parametros y podría 
# tener o un retorno de valor.
#def nombre_funcion(parametros): 

def Saludar(saludo):
    print(f"El Usuario Dijo: {saludo}")
    #funcion que no retorna valor
    
#Main principal
Saludar("Hola Chicos!!!")
Saludar("Chao....")
Saludar("Se sacaron un 1.0 en la prueba...")
dato=input("Ingrese una palabra: ")
Saludar(dato)