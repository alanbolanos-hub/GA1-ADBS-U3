# ADBS
temperaturas = []
for indice in range(1, 6):
    temperatura = []
    temperatura.append(int(input("Dia %d. Temperatura maxima:" % indice)))
    temperatura.append(int(input("Dia %d. Temperatura minima:" % indice)))
    temperaturas.append(temperatura)

print("Temperaturas medias")

indice = 1
for temperatura in temperaturas:
    print("Dia %d. Temperatura media: %f:" % (indice,sum(temperatura)/len(temperatura)))
    indice += 1

tempMin = temperaturas [0][1];
for temperatura in temperaturas:
    if temperatura[1] < tempMin:
        tempMin = temperatura[1]

print("Dias con menos temperatura")
indice = 1
for temperatura in temperaturas:
    if temperatura[1] == tempMin:
        print("Dia %d" % indice)
    indice += 1

existeT = False
print("Dias con temperatura maxima")

tempMax = int(input("Introduce una temperatura"))
indice = 1
for temperatura in temperaturas:
    if temperatura[0] == tempMax:
        print("Dia %d" % indice)
        existeT = True
    indice += 1
if not existeT:
    print("No hay ningun dia con dicha temperatura.")
