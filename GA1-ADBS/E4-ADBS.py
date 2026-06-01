# ADBS
# Creamos una lista vacia
lista = []
# Pedimos el numero de la lista
numero = int(input("Introduce un número en la lista:") )
# Creamos un bucle con el tamaño de la lista infinita almenos que pongan en negativo
while numero>=0:
    lista. append(numero)
    # Introducimos los datos en la lista
    numero = int(input("Introduce un numero en la lista:"))
# Mostramos los datos de la lista
for numero in lista:
    print(numero," ",end="")