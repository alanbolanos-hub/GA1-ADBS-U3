# ADBS
import random
# Creamos una lista vacia
lista = []
# Le randomizamos los datos a la lista
for indice in range(1,11):
    lista. append(random.randint(1,10))
# Ordeno la lista
lista.sort()

# Recorro el vector ordenado
for numero in lista:
    # Muestro los datos
    print(numero," ",end="")