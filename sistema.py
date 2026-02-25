#CALCULADORA


def sumar (a,b):
    return a+b

def restar(a,b):
    return a-b

def multiplicar (a,b):
    return a*b

def dividir (a,b):
    try: 
       return a/b
    except ZeroDivisionError:
        print("Error, no se puede dividir por cero")
        
def potencia (a,b):
    return a**b

def raiz (a):
    return a**0.5        
        
def porcentaje (a,b):
    return (a*b)/100

def promedio(a, b):
    return (a + b) / 2       

def Modulo(a,b):
    return a % b



print("CALCULADORA")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")
print("5. Potencia")
print("6. Raiz")
print("7. Porcentaje")
print("8. Modulo")
print("9. Promedio")
print("10. Salir")

opcion = int(input("Eliga una operacion: "))

if opcion ==1:
    a = float(input("Ingrese el primer numero:  "))
    b = float(input("Ingrese el segundo numero: "))
    print("El resultado es", sumar(a,b))
    
elif opcion ==2:
    a = float(input("Ingrese el primer numero:  "))
    b = float(input("Ingrese el segundo numero: "))
    print("El resultado es", restar(a,b))

elif opcion ==3:
    a = float(input("Ingrese el primer numero:  "))
    b = float(input("Ingrese el segundo numero: "))
    print("El resultado es", multiplicar(a,b))    

elif opcion ==4:
    a = float(input("Ingrese el primer numero:  "))
    b = float(input("Ingrese el segundo numero: "))
    print("El resultado es", dividir(a,b))

elif opcion ==5:
    a = float(input("Ingrese el primer numero:  "))
    b = float(input("Ingrese el segundo numero: "))
    print("El resultado es", potencia(a,b))
    
elif opcion ==6:
    a = float(input("Ingrese un numero:  "))
    print("El resultado es", raiz(a))  

elif opcion ==7:
    a = float(input("Ingrese el primer numero:  "))
    b = float(input("Ingrese el segundo numero: "))
    print("El resultado es", porcentaje(a,b))    
    
elif opcion ==8:
    a = float(input("Ingrese el primer numero:  "))
    b = float(input("Ingrese el segundo numero: "))
    print("El resultado es", Modulo(a,b))    
    
elif opcion ==9:
    a = float(input("Ingrese el primer numero:  "))
    b = float(input("Ingrese el segundo numero: "))
    print("El resultado es", promedio(a,b))      
    

elif opcion == 10:
    print ("Adios!")      
    
else:
    print("IMPOSIBLE!")       
    
    
    