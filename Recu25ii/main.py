from inputs import *
from funciones import *

### MENÚ PRINCIPAL ###
def ejecutar_menu():
    print('''
SISTEMA DE CALIFICACIÓN DE BAILARINES
=====================================
*** CARGAR PARTICIPANTES Y CALIFICACIONES
PARA ACCEDER AL MENU ****
              
1 - CARGAR NOMBRES BAILARINES
2 - CALIFICAR BAILARINES
3 - MOSTRAR PARTICIPANTES, NOTAS Y PROMEDIO
4 - PARTICIPANTES CON PROMEDIO > 4
5 - PARTICIPANTES CON PROMEDIO > 8
6 - JURADO MAS ESTRICTO
7 - MOSTRAR GANADOR
8 - BUSCAR PARTICIPANTES POR APELLIDO
9 - ORDENAMIENTO BURBUJA

0 - SALIR
''')
    opcion = input("Seleccione una opción para iniciar: ")
    return opcion

participantes = inicializar_matriz(6, 4, 0)
nombres_cargados = False
notas_cargadas = False

while True:
    opcion = ejecutar_menu()

    if opcion == "1":
        cargar_nombres(participantes)
        nombres_cargados = True

    elif opcion == "2":
        if nombres_cargados == False:
            print("Primero debe cargar los nombres.\n")
        else:
            cargar_notas(participantes)
            notas_cargadas = True

    elif opcion == "3":
        if nombres_cargados == False or notas_cargadas == False:
            print("Debe cargar nombres y calificaciones antes de mostrar.\n")
        else:
            mostrar_participantes(participantes)
    elif opcion == "4":
        if nombres_cargados == False or notas_cargadas == False:
            print("Primero cargar nombres y notas.\n")
        else:
            mostrar_participantes_por_parametro(participantes, 4)

    elif opcion == "5":
        if nombres_cargados == False or notas_cargadas == False:
            print("Primero cargar nombres y notas.\n")
        else:
            mostrar_participantes_por_parametro(participantes, 8)

    elif opcion == "6":
        if nombres_cargados == False or notas_cargadas == False:
            print("Primero cargar nombres y notas.\n")
        else:
            jurados, minimo = buscar_jurados_mas_estrictos(participantes)
            print(f"\nPromedio mínimo encontrado: {minimo}")
            print("Jurado(s) con peor promedio:", jurados)

    elif opcion == "7":
        if nombres_cargados == False or notas_cargadas == False:
            print("Primero cargar nombres y notas.\n")
        else:
            mostrar_ganador(participantes)

    elif opcion == "8":
        if nombres_cargados == False or notas_cargadas == False:
            print("Primero cargar nombres y notas.\n")
        else:
            patron = pedir_texto_busqueda()
            indices = buscar_participante_por_apellido(participantes, patron)
            if len(indices) == 0:
                print("No se encontraron coincidencias.")
            else:
                for idx in indices:
                    mostrar_participante_por_indice(participantes, idx)

    elif opcion == "9":
        if nombres_cargados == False or notas_cargadas == False:
            print("Primero cargar nombres y notas.\n")
        # demo de burbuja: array hardcodeado (puedes reemplazarlo o pedirlo)
        else:
            array_numeros = [5, 2, 9, 1, 7]
            print("Array original:", array_numeros)
            ordenado = ordenar_numeros_burbuja_descendente(array_numeros)
            print("Array ordenado (mayor a menor):", ordenado)


    elif opcion == "0":
        print("Saliendo...")
        break

    else:
        print("Opción inválida.\n")



        
        
