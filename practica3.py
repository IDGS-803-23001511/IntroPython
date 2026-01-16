'''
pedir un numero al usuario 
mostrar la tabla de multiplicar del numero
7 x 1=7
7 x 2=14
7 x 3=21
.
.
.
fin
'''
numero = int(input("Introduce un número para ver la tabla: "))
for i in range (1,11):
    resultado = numero *i
    print(f"{numero} x {i} = {resultado}")
    print("fin")
