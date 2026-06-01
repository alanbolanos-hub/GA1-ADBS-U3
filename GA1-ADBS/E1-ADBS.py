# ADBS
# Ejercicios de lista

import random
listaNumeros = []
# Primer recorrido para leer la lista
for indice in range(1,11):
    listaNumeros.append(random.randint(1,10))

# Segundo recorrido para mostrar resultados
for numero in listaNumeros:
    print(numero, " ", numero **2, " ", numero **3)


