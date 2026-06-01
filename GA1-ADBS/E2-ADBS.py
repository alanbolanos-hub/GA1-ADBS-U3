# ADBS
# Creamos 2 listas vacias
lista1 = []
lista2 = []
# Recorro la lista 1 y leo cada elemento
for indice in range (1, 6):
    lista1.append(input("Dame la cadena %d: " % indice))

# Copio la lista 1 en la lista 2 en orden inverso
lista2 = lista1[::-1]

# Recorremos el vector 2 para mostrarlo
for cadena in lista2:
    print(cadena)
