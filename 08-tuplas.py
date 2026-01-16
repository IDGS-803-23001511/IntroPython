'''

# Definición de una tupla
una tupla es una colección ordenada e inmutable de elementos, que puede contener elementos de diferentes tipos de datos.

'''
# se usan parentesis en vez de corchetes
tupla = ('uno', 'dos', 'tres')
print(tupla)

# la tupla es inmutable y puede contener diferentes tipos de datos
tuplaVariosDatos = ('Hola', 42, 3.14, False)
print(tuplaVariosDatos)

# un elementos de una tupla puede contener otra tupla
tuplasConTuplas = (1, 2, (3, 4), 5)
print(tuplasConTuplas)


# igal se pueden imprimir elementos individuales de la tupla

print(tupla[0])  # Imprime 'uno'
print(tuplaVariosDatos[2])  # Imprime 3.14
print(tuplasConTuplas[2])  # Imprime (3, 4)


# Esto generará un error porque las tuplas son inmutables
# tupla.append('cuatro'))

