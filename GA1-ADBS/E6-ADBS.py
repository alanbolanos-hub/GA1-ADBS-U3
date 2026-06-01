# ADBS
# Creamos una lista con fechas
dias = [31,28,31,30,31,30,31,31,30,31,30,31]
# Creamos una lista con meses del año
nombre_mes = ["Enero","Febrero","Marzo", "Abril","Mayo","Junio",
                "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
# Creamos un bucle para ingresar y mostrar datos
while True:
    mes = int(input("Introduce un mes (1-12):"))
    if mes < 1 or mes > 12:
        print("Error: mes incorrecto.")
    if mes>=1 and mes <= 12: break
    # Mostramos los datos finales
print("El mes de",nombre_mes[mes-1],"tiene",dias[mes-1],"días.")