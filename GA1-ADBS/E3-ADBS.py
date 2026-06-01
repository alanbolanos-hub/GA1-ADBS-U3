# ADBS
# Creamos una lista
notas = []
# Recorremos y introducimos datos en la lista
for indice in range(1,6):
    while True:
        nota = int(input("Introduce la nota %d:" % indice) )
        if nota>=0 and nota <= 100: break
    notas.append(nota)

# Muestro resultados
# Con un for por la lista
print("Notas: ",end="")
for nota in notas:
    print(nota," ",end="")
    print()
    print("Nota media: ",sum(notas)/len(notas))
    print("Nota max: ",max(notas))
    print("Nota min: ",min(notas))