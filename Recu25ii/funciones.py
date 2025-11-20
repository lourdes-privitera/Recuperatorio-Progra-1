# Separar nombre y apellido
def separar_nombre_apellido(texto:str):
    nombre = ""
    apellido = ""
    espacio = False

    for c in texto:
        if c == " ":
            espacio = True
        else:
            if espacio == False:
                nombre += c
            else:
                apellido += c

    return nombre, apellido

# Calcular promedio
def calcular_promedio(n1:int, n2:int, n3:int) -> float:
    return (n1 + n2 + n3) / 3

# Muestra todos los participantes
def mostrar_participantes(matriz:list):
    print("\n--- LISTADO DE PARTICIPANTES ---")

    for i in range(6):
        nombre, apellido = separar_nombre_apellido(matriz[i][0])

        n1 = matriz[i][1]
        n2 = matriz[i][2]
        n3 = matriz[i][3]
        promedio = calcular_promedio(n1, n2, n3)

        print("\nNombre:", nombre)
        print("Apellido:", apellido)
        print("puntuacion_jurado_uno =", n1)
        print("puntuacion_jurado_dos =", n2)
        print("puntuacion_jurado_tres =", n3)
        print("promedio puntuacion =", promedio)

# Muestra uno solo, según el índice
def mostrar_participante_por_indice(matriz:list, indice:int):
    nombre, apellido = separar_nombre_apellido(matriz[indice][0])
    n1 = matriz[indice][1]
    n2 = matriz[indice][2]
    n3 = matriz[indice][3]
    promedio = calcular_promedio(n1, n2, n3)

    print("\nNombre:", nombre)
    print("Apellido:", apellido)
    print("puntuacion_jurado_uno =", n1)
    print("puntuacion_jurado_dos =", n2)
    print("puntuacion_jurado_tres =", n3)
    print("promedio puntuacion =", promedio)

# Participantes con promedio mayor a
def buscar_participantes_con_promedio_mayor(matriz:list, parametro:float):
    # devuelve lista de indices de participantes que cumplen
    resultados = []
    for i in range(len(matriz)):
        n1 = matriz[i][1]
        n2 = matriz[i][2]
        n3 = matriz[i][3]
        promedio = calcular_promedio(n1, n2, n3)
        if promedio > parametro:
            resultados += [i]
    return resultados

def mostrar_participantes_por_parametro(matriz:list, parametro:float):
    indices = buscar_participantes_con_promedio_mayor(matriz, parametro)
    if len(indices) == 0:
        print(f"\nNo hay participantes con promedio mayor a {parametro}.")
    else:
        for idx in indices:
            mostrar_participante_por_indice(matriz, idx)

# Jurado más estricto 
def calcular_promedios_por_jurado(matriz:list):
    # retorna lista de 3 promedios para jurado1, jurado2, jurado3
    promedios_jurados = [0, 0, 0]
    # sumas por jurado
    suma_jurado_1 = 0
    suma_jurado_2 = 0
    suma_jurado_3 = 0
    cantidad = len(matriz)
    for i in range(cantidad):
        suma_jurado_1 += matriz[i][1]
        suma_jurado_2 += matriz[i][2]
        suma_jurado_3 += matriz[i][3]
    # evitar dividir por 0 
    if cantidad == 0:
        promedios_jurados[0] = 0
        promedios_jurados[1] = 0
        promedios_jurados[2] = 0
    else:
        promedios_jurados[0] = suma_jurado_1 / cantidad
        promedios_jurados[1] = suma_jurado_2 / cantidad
        promedios_jurados[2] = suma_jurado_3 / cantidad
    return promedios_jurados

def buscar_jurados_mas_estrictos(matriz:list):
    promedios = calcular_promedios_por_jurado(matriz)
    bandera = True
    minimo = 0
    for i in range(len(promedios)):
        if bandera == True:
            minimo = promedios[i]
            bandera = False
        else:
            if promedios[i] < minimo:
                minimo = promedios[i]
    # recopilar jurados con promedio minimo
    jurados = []
    for i in range(len(promedios)):
        if promedios[i] == minimo:
            jurados += [i + 1]  
    return jurados, minimo

# Mostrar ganador por promedio 
def buscar_indices_con_mayor_promedio(matriz:list):
    # devuelve lista de indices con mayor promedio
    bandera = True
    max_promedio = 0
    indices_max = []
    for i in range(len(matriz)):
        prom = calcular_promedio(matriz[i][1], matriz[i][2], matriz[i][3])
        if bandera == True:
            max_promedio = prom
            indices_max = [i]
            bandera = False
        else:
            if prom > max_promedio:
                max_promedio = prom
                indices_max = [i]
            elif prom == max_promedio:
                indices_max += [i]
    return indices_max, max_promedio

def mostrar_ganador(matriz:list):
    indices_max, max_prom = buscar_indices_con_mayor_promedio(matriz)
    
    if len(indices_max) == 1:
        print("\nGANADOR:")
        mostrar_participante_por_indice(matriz, indices_max[0])   
    else:
        print("\nHAY EMPATE EN PROMEDIO entre los siguientes participantes (aún no hay ganador — falta desempate):")
        for idx in indices_max:
            mostrar_participante_por_indice(matriz, idx)          

# Búsqueda por apellido
def convertir_a_minuscula_por_ascii(texto:str) -> str:
    # convierte A-Z a a-z sumando 32 a su código ASCII
    resultado = ""
    for c in texto:
        codigo = ord(c)
        if 65 <= codigo <= 90:  # A-Z
            codigo = codigo + 32
        resultado += chr(codigo)
    return resultado

def crear_subcadena(patron:str, texto:str) -> bool:
    # compara si 'patron' aparece en 'texto' 
    # ambas cadenas se pasan a minúsculas con función ASCII y luego se hace búsqueda manual
    p = convertir_a_minuscula_por_ascii(patron)
    t = convertir_a_minuscula_por_ascii(texto)

    len_p = 0
    for _ in p:
        len_p += 1
    len_t = 0
    for _ in t:
        len_t += 1

    if len_p == 0 or len_t == 0 or len_p > len_t:
        return False

    # búsqueda manual: probar en cada desplazamiento
    for start in range(0, len_t - len_p + 1):
        match = True
        for j in range(0, len_p):
            if t[start + j] != p[j]:
                match = False
                break
        if match:
            return True
    return False

def buscar_participante_por_apellido(matriz:list, patron:str):
    resultados = []
    for i in range(len(matriz)):
        # separar apellido
        _, apellido = separar_nombre_apellido(matriz[i][0])
        if crear_subcadena(patron, apellido):
            resultados += [i]
    return resultados

# Ordenamiento (burbuja) 

def ordenar_numeros_burbuja_descendente(array_numeros:list) -> list:
    n = 0
    for _ in array_numeros:
        n += 1
    # burbuja clásica (descendente)
    for i in range(n - 1):
        for j in range(0, n - 1 - i):
            if array_numeros[j] < array_numeros[j + 1]:
                # swap
                aux = array_numeros[j]
                array_numeros[j] = array_numeros[j + 1]
                array_numeros[j + 1] = aux
    return array_numeros

 