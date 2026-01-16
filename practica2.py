'''
realiza un pograma que nos permita realizar las operaciones basicas 
+,-,*,/utilizando una funcion para cada operacion y pedir los dos parametros ,
lo primero que se visualizara sera el menu
1.suma,
2.resta
3.multiplicacion,
4.multiplicar,
5.dividir,
OPCION:
Luego de realizar la operacion debe mostrar el resultado y regresar al menu
'''
import os
def suma(num1, num2):
    return num1 + num2


def resta(num1, num2):
    return num1 - num2

def multiplicacion(num1, num2):
    return num1 * num2

def division(num1, num2):
    return num1 / num2

def main ():
    while True:
        os.system("cls")
        print("MENU")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicacion")
        print("4. Division")
        print("5. Salir")

        opcion = input("OPCION: ")

        if opcion == "5":
            print("Fin del programa")
            break

        num1 = int(input("Ingresa el primer numero: "))
        num2 = int(input("Ingresa el segundo numero: "))

        if opcion == "1":
            print("Resultado:", suma(num1, num2))

        if opcion == "2":
            print("Resultado:", resta(num1, num2))

        if opcion == "3":
            print("Resultado:", multiplicacion(num1, num2))

        if opcion == "4":
            print("Resultado:", division(num1, num2))
            os.system("pause")

if __name__ == "__main__":
    main()