#Escribe un programa que intente dividir dos números. Si el segundo número es cero,
#captura la excepción ZeroDivisionError y muestra un mensaje de error al usuario
def dividamos(num1,num2):   
    try:
        resultado = num1 / num2
        print(resultado)
    
    except TypeError:
        print(f"Ambos operadores deben ser numericos")
        dividamos(10,5)
    
    except ZeroDivisionError:
        print(f"El divisor no puede ser 0")
        dividamos(10,"asd")

dividamos(10,0)

#Escribe un programa que intente sumar un número y una cadena. Si se produce un error
#de tipo, captura la excepción TypeError y muestra un mensaje de error al usuario.

def sumar(a, b):
    try:
        resultado = a + b
        return resultado
    except TypeError:
        return "Error: No se puede sumar un número y una cadena."


#Escribe un programa que intente acceder a una clave que no existe en un
#diccionario. Si se produce una excepción KeyError, captura la excepción y muestra

diccionario = {"nombre": "Pedro", "edad": 40}
def valorDicionario(diccionario, clave):
    try:
        valor = diccionario[clave]
        return valor
    except KeyError:
        print(diccionario["edad"])

#Escribe un programa que intente abrir un archivo que no existe. Si se produce una excepción
#FileNotFoundError, captura la excepción y muestra un mensaje de error al usuario. Sin
#embargo, también intenta crear el archivo si no existe.




#Escribe un programa que intente dividir dos números. Si el segundo número es cero,
#captura la excepción ZeroDivisionError. Si el primer número es un número no válido,
#captura la excepción ValueError. En cualquier caso, muestra un mensaje de error al usuario.

def division(n1,n2):   
    try:
        n1 = float(input("Introducir el primer número: "))
        n2 = float(input("Introducir el segundo número: "))
        resultado = n1 / n2
        print(resultado)
    except ValueError:
        print(f"Error al introducir numeros")
        division(20,2)
    except ZeroDivisionError:
        print(f"No se puede dividir por 0")
        division(80,"asd")

division(80,0)