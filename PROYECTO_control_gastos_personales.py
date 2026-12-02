# Sistema de control de gastos personales
# Curso: Logica y Algoritmos
# Proyecto final
#
# El programa registra los gastos de varios dias y categorias,
# calcula indicadores y permite realizar consultas desde un menu.

# -------------------- FUNCIONES DE VALIDACION --------------------

def solicitar_numero_positivo(mensaje):
    """Solicita un numero mayor que cero y controla entradas incorrectas."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            print("Error: el valor debe ser mayor que cero.")
        except ValueError:
            print("Error: debe ingresar un valor numerico.")


def solicitar_entero_positivo(mensaje):
    """Solicita un numero entero mayor que cero."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            print("Error: debe ingresar un numero entero mayor que cero.")
        except ValueError:
            print("Error: debe ingresar un numero entero valido.")


def solicitar_gasto(mensaje):
    """Solicita un gasto igual o mayor que cero."""
    while True:
        try:
            monto = float(input(mensaje))
            if monto >= 0:
                return monto
            print("Error: el gasto no puede ser negativo.")
        except ValueError:
            print("Error: debe ingresar un monto numerico.")


# -------------------- CONFIGURACION INICIAL --------------------

print("=" * 55)
print("       SISTEMA DE CONTROL DE GASTOS PERSONALES")
print("=" * 55)

presupuesto = solicitar_numero_positivo("Ingrese el presupuesto disponible: ")
cantidad_dias = solicitar_entero_positivo("Ingrese la cantidad de dias a registrar: ")
cantidad_categorias = solicitar_entero_positivo("Ingrese la cantidad de categorias: ")

categorias = []

for i in range(cantidad_categorias):
    while True:
        nombre = input("Nombre de la categoria " + str(i + 1) + ": ").strip()
        if nombre == "":
            print("Error: el nombre no puede estar vacio.")
        elif nombre.lower() in [categoria.lower() for categoria in categorias]:
            print("Error: esa categoria ya fue registrada.")
        else:
            categorias.append(nombre)
            break

# La matriz guarda un dia por fila y una categoria por columna.
gastos = []

print("\n---------------- REGISTRO DE GASTOS ----------------")

for dia in range(cantidad_dias):
    print("\nDIA", dia + 1)
    fila = []
    for categoria in range(cantidad_categorias):
        mensaje = "Gasto en " + categorias[categoria] + ": "
        monto = solicitar_gasto(mensaje)
        fila.append(monto)
    gastos.append(fila)

# -------------------- CALCULOS GENERALES --------------------

totales_dias = []
totales_categorias = [0] * cantidad_categorias
gasto_total = 0

for dia in range(cantidad_dias):
    total_dia = 0
    for categoria in range(cantidad_categorias):
        monto = gastos[dia][categoria]
        total_dia += monto
        totales_categorias[categoria] += monto
    totales_dias.append(total_dia)
    gasto_total += total_dia

presupuesto_restante = presupuesto - gasto_total
porcentaje_utilizado = (gasto_total / presupuesto) * 100
promedio_diario = gasto_total / cantidad_dias

# Se conservan los indices para identificar dias y categorias.
indice_mayor_dia = 0
indice_menor_dia = 0

for i in range(1, cantidad_dias):
    if totales_dias[i] > totales_dias[indice_mayor_dia]:
        indice_mayor_dia = i
    if totales_dias[i] < totales_dias[indice_menor_dia]:
        indice_menor_dia = i

indice_mayor_categoria = 0
indice_menor_categoria = 0

for i in range(1, cantidad_categorias):
    if totales_categorias[i] > totales_categorias[indice_mayor_categoria]:
        indice_mayor_categoria = i
    if totales_categorias[i] < totales_categorias[indice_menor_categoria]:
        indice_menor_categoria = i

dias_superiores_promedio = 0
dias_sin_gastos = 0

for total in totales_dias:
    if total > promedio_diario:
        dias_superiores_promedio += 1
    if total == 0:
        dias_sin_gastos += 1

categorias_mas_40 = []
if gasto_total > 0:
    for i in range(cantidad_categorias):
        porcentaje_categoria = (totales_categorias[i] / gasto_total) * 100
        if porcentaje_categoria > 40:
            categorias_mas_40.append(categorias[i])

# -------------------- MOSTRAR RESUMEN --------------------

def mostrar_resumen():
    print("\n================ RESUMEN GENERAL ================")
    print("Presupuesto disponible:     ₡{:,.2f}".format(presupuesto))
    print("Gasto total del periodo:    ₡{:,.2f}".format(gasto_total))
    print("Presupuesto restante:       ₡{:,.2f}".format(presupuesto_restante))
    if presupuesto_restante > 0:
        print("Presupuesto que sobra:      ₡{:,.2f}".format(presupuesto_restante))
    elif presupuesto_restante < 0:
        print("Presupuesto excedido:       ₡{:,.2f}".format(abs(presupuesto_restante)))
    else:
        print("No sobra presupuesto; se utilizo el monto exacto.")
    print("Presupuesto utilizado:      {:.2f}%".format(porcentaje_utilizado))
    print("Promedio de gasto diario:   ₡{:,.2f}".format(promedio_diario))

    print("\nGasto total por dia:")
    for i in range(cantidad_dias):
        print("Dia {}: ₡{:,.2f}".format(i + 1, totales_dias[i]))

    print("\nGasto total por categoria:")
    for i in range(cantidad_categorias):
        print("{}: ₡{:,.2f}".format(categorias[i], totales_categorias[i]))

    print("\n---------------- ANALISIS ----------------")
    if gasto_total > presupuesto:
        print("Alerta: se supero el presupuesto por ₡{:,.2f}.".format(gasto_total - presupuesto))
    elif gasto_total == presupuesto:
        print("Se utilizo exactamente todo el presupuesto.")
    else:
        print("El presupuesto no fue superado.")

    print("Dia con mayor gasto: Dia {} (₡{:,.2f})".format(
        indice_mayor_dia + 1, totales_dias[indice_mayor_dia]))
    print("Dia con menor gasto: Dia {} (₡{:,.2f})".format(
        indice_menor_dia + 1, totales_dias[indice_menor_dia]))
    print("Categoria con mayor gasto: {} (₡{:,.2f})".format(
        categorias[indice_mayor_categoria], totales_categorias[indice_mayor_categoria]))
    print("Categoria con menor gasto: {} (₡{:,.2f})".format(
        categorias[indice_menor_categoria], totales_categorias[indice_menor_categoria]))
    print("Dias con gastos superiores al promedio: {}".format(dias_superiores_promedio))
    print("Dias sin registrar gastos: {}".format(dias_sin_gastos))

    if categorias_mas_40:
        print("Categorias que representan mas del 40% del gasto total:")
        for nombre in categorias_mas_40:
            print("- " + nombre)
    else:
        print("Ninguna categoria supera el 40% del gasto total.")


# -------------------- MENU DE CONSULTAS --------------------

while True:
    print("\n================ MENU PRINCIPAL ================")
    print("1. Consultar los gastos de un dia especifico")
    print("2. Consultar los gastos de una categoria especifica")
    print("3. Mostrar el resumen completo")
    print("4. Salir")

    opcion = input("Seleccione una opcion: ").strip()

    if opcion == "1":
        dia_consulta = solicitar_entero_positivo(
            "Ingrese el numero del dia (1 a {}): ".format(cantidad_dias))
        if dia_consulta < 1 or dia_consulta > cantidad_dias:
            print("Error: el dia esta fuera del rango registrado.")
        else:
            indice = dia_consulta - 1
            print("\nGastos del dia", dia_consulta)
            for i in range(cantidad_categorias):
                print("{}: ₡{:,.2f}".format(categorias[i], gastos[indice][i]))
            print("Total del dia: ₡{:,.2f}".format(totales_dias[indice]))

    elif opcion == "2":
        print("\nCategorias registradas:")
        for i in range(cantidad_categorias):
            print("{}. {}".format(i + 1, categorias[i]))

        categoria_consulta = solicitar_entero_positivo(
            "Seleccione el numero de la categoria: ")
        if categoria_consulta < 1 or categoria_consulta > cantidad_categorias:
            print("Error: la categoria esta fuera del rango registrado.")
        else:
            indice = categoria_consulta - 1
            print("\nGastos de la categoria:", categorias[indice])
            for dia in range(cantidad_dias):
                print("Dia {}: ₡{:,.2f}".format(dia + 1, gastos[dia][indice]))
            print("Total de la categoria: ₡{:,.2f}".format(
                totales_categorias[indice]))

    elif opcion == "3":
        mostrar_resumen()

    elif opcion == "4":
        print("Gracias por utilizar el sistema. Hasta pronto.")
        break

    else:
        print("Opcion no valida. Seleccione una opcion del 1 al 4.")
