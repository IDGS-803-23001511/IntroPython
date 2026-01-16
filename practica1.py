'''operacion de multiplicacion de a x b utilizando sumas 
a=3
b=4
salida :3+3+3+3=12
'''
print("multiplicacion de a x b")

a = input("Ingresa el primer numero: ")
a = int(a)

b = input("Ingresa el segundo numero: ")
b = int(b)

resultado = 0
contador = 0
operacion = ""

while contador < b:
    resultado += a
    operacion += str(a)
    contador += 1
    if contador < b:
        operacion += "+"

operacion += "=" + str(resultado)

print("resultado:", operacion)
