# 0. Importación de bibliotecas

import matplotlib.pyplot as plt

# 1. Funciones del programa

def formato_numerico(valor):
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def leer_numero(mensaje):
    valor = input(mensaje)
    valor = valor.replace("$", "").replace(".", "").replace(",", ".")
    return float(valor)

def analizar_empresa(precio_de_venta, Cantidad_Vendida, Costos_fijos, Costo_variable_total):

      # Cálculos económicos

    Ingreso_Total = precio_de_venta * Cantidad_Vendida
    Costo_variable_unitario = Costo_variable_total / Cantidad_Vendida
    Costo_Total = Costos_fijos + Costo_variable_total
    Beneficio_economico = Ingreso_Total - Costo_Total
    costo_medio_total = Costo_Total / Cantidad_Vendida
    beneficio_unitario = Beneficio_economico / Cantidad_Vendida
    margen_de_beneficio = Beneficio_economico / Ingreso_Total * 100

    # Presentación de resultados

    print("Costo total: $" + formato_numerico (Costo_Total))

    print("Ingreso total: $" + formato_numerico (Ingreso_Total))

    print("Costo variable unitario: $" + formato_numerico(Costo_variable_unitario))

    print("Beneficio economico: $" + formato_numerico (Beneficio_economico))

    print("Costo medio total: $" + formato_numerico (costo_medio_total))

    print("Beneficio por unidad vendida: $" + formato_numerico (beneficio_unitario))

    print("Margen de beneficio: " + formato_numerico (margen_de_beneficio) + "%")

    if precio_de_venta > Costo_variable_unitario:
        punto_de_equilibrio = Costos_fijos / (precio_de_venta - Costo_variable_unitario)
        print("Punto de equilibrio: " + formato_numerico(punto_de_equilibrio) + " unidades")

    else:
        print("No existe punto de equilibrio con estos datos.")

      # Diagnóstico económico

    if Beneficio_economico > 0:
        print("La empresa obtiene beneficios económicos.")

    elif Beneficio_economico < 0:
        print("La empresa presenta pérdidas económicas.")

    else:
        print("La empresa está en su punto de equilibrio.")

    if margen_de_beneficio < 0:
        print("Empresa no rentable")

    elif margen_de_beneficio == 0:
        print("Sin beneficios ni pérdidas")

    elif margen_de_beneficio > 0 and margen_de_beneficio < 10:
        print("Rentabilidad baja")

    elif margen_de_beneficio >= 10 and margen_de_beneficio < 20:
        print("Rentabilidad moderada")

    else:
        print("Rentabilidad alta")

    if precio_de_venta < Costo_variable_unitario:
        print("Se recomienda suspender la producción")

    elif precio_de_venta == Costo_variable_unitario:
        print("Indiferente entre producir y cerrar.")

    elif  precio_de_venta > costo_medio_total:
        print ("Produce con beneficios.")

    elif precio_de_venta == costo_medio_total:
        print("Produce sin beneficios ni pérdidas.")

    else:
        print("Produce aunque tenga pérdidas.")

# 2. Solicitud y validación de datos

precio_de_venta = leer_numero("Introduce el precio de venta: ")

while precio_de_venta <= 0:
    print("Error: introduce un precio válido")
    precio_de_venta = leer_numero("Introduce el precio de venta: ")


Cantidad_Vendida = leer_numero("Introduce la cantidad vendida: ")

while Cantidad_Vendida <= 0 or Cantidad_Vendida % 1 != 0:
    print("Error: introduce una cantidad entera positiva")
    Cantidad_Vendida = leer_numero("Introduce la cantidad vendida: ")


Costos_fijos = leer_numero("Introduce los costos fijos: ")

while Costos_fijos < 0:
    print("Error: introduce un valor válido")
    Costos_fijos = leer_numero("Introduce los costos fijos: ")


Costo_variable_total = leer_numero("Introduce los costos variables totales: ")

while Costo_variable_total < 0:
    print("Error: introduce un costo válido")
    Costo_variable_total = leer_numero("Introduce los costos variables totales: ")

#3 Menu interactivo 

while True: 

    analizar_empresa(precio_de_venta, Cantidad_Vendida, Costos_fijos, Costo_variable_total)

    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Modificar precio de venta")
    print("2. Modificar cantidad vendida")
    print("3. Modificar costos fijos")
    print("4. Modificar costo variable unitario")
    print("5. Salir del programa")

    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        precio_de_venta = leer_numero("Introduce el nuevo precio de venta: ")
        
        while precio_de_venta <= 0:
            print("Error: introduce un precio válido")
            precio_de_venta = leer_numero("Introduce el nuevo precio de venta: ")

    elif opcion == "2":
        Cantidad_Vendida = leer_numero("Introduce la nueva cantidad vendida: ")

        while Cantidad_Vendida <= 0:
            print("Error: introduce una cantidad válida")
            Cantidad_Vendida = leer_numero("Introduce la nueva cantidad vendida: ")

    elif opcion == "3":
        Costos_fijos = leer_numero("Introduce Los costos fijos: ")

        while Costos_fijos < 0:
            print("Error: introduce un valor válido")
            Costos_fijos = leer_numero("Introduce los nuevos costos fijos: ")

    elif opcion == "4":
        Costo_variable_total = leer_numero("Introduce el nuevo costo unitario: ")

        while Costo_variable_total < 0:
            print("Error: introduce un costo válido")
            Costo_variable_total = leer_numero("Introduce el nuevo costo unitario: ")

    elif opcion == "5":
        print("Programa finalizado.")
        break

    else:
        print("Selecciona una opción válida.")

   


        

    


    
        
    


