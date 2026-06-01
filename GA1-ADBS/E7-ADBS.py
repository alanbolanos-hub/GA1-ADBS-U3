# ADBS
# Creamos 3 listas vacias
lista1 = []
lista2 = []
lista3 = []
# Llenamos los datos de las primeras 2 listas
for indice in range(1,6):
    lista1.append(int(input("Introduce el elemento %d del vector1:" % indice) ) )
for indice in range(1,6):
    lista2.append(int(input("Introduce el elemento %d del vector2:" % indice) ) )
# La tercera suma ambos elementos de las listas
for indice in range(0,5):
    lista3.append(lista1[indice] + lista2[indice])
# Mostramos el resultado de la lista 3
print("La suma de los vectores es:")
for numero in lista3:
    print(numero," ",end="")




