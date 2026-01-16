'''
pedir al usuario que ingrese 20 numeros repetidos y sin repetir 
los almacene en una lista y luego muestre la lista ordenada de menor a mayor,
tambien que nos diga cuantos son repetidos y cuantas veces se repitieron 
separarlos entre pares e impares 

[ 5.3,2,8,5,3,2,1,4,7,9,6,5,3,2,1,0,4,6,8,9]
5-2
2-3
3-3
pares :[ 2,8,4,6]
impares:[5,3,1,7,9]
'''
numeros = []
repetidos = {}

print("Ingresa 20 números:")

# Pedir los números
for i in range(20):
    num = int(input("Número: "))
    numeros.append(num)

    if num in repetidos:
        repetidos[num] = repetidos[num] + 1
    else:
        repetidos[num] = 1

# Ordenar la lista
numeros.sort()

pares = []
impares = []

# Separar pares e impares sin repetir
for n in numeros:
    if n % 2 == 0:
        if n not in pares:
            pares.append(n)
    else:
        if n not in impares:
            impares.append(n)

# Mostrar resultados
print("\nLista ordenada:")
print(numeros)

print("\nNúmeros repetidos:")
for num in repetidos:
    if repetidos[num] > 1:
        print(num, "-", repetidos[num])

print("\nPares:", pares)
print("Impares:", impares)
