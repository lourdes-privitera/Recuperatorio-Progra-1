# Inicializar matriz
def inicializar_matriz(filas:int, columnas:int, valor:int) -> list:
    matriz = []
    for f in range(filas):
        fila = []
        for c in range(columnas):
            fila += [valor]
        matriz += [fila]
    return matriz

# Validar nombre + apellido (un solo espacio y mínimo 3 letras cada uno)
def validar_nombre_apellido(texto:str) -> bool:
    espacio = 0
    letras_nombre = 0
    letras_apellido = 0
    parte_nombre = True  # True = estamos leyendo el nombre, False = estamos leyendo el apellido

    for caracter in texto:
        if caracter == " ":
            espacio += 1
            parte_nombre = False  # ahora comienza el apellido
        elif (caracter >= "A" and caracter <= "Z") or (caracter >= "a" and caracter <= "z"):
            if parte_nombre:
                letras_nombre += 1
            else:
                letras_apellido += 1
        else:
            return False  # caracter inválido

    if espacio == 1 and letras_nombre >= 3 and letras_apellido >= 3:
        return True

    return False

# Cargar nombres (columna 0)
def cargar_nombres(matriz:list):
    for i in range(6):
        while True:
            nombre = input("Ingrese nombre y apellido del participante: ")

            if validar_nombre_apellido(nombre):
                matriz[i][0] = nombre
                break
            else:
                print("ERROR: Nombre y apellido deben tener solo letras y un espacio \n")

# Pedir nota del 0 al 10
def pedir_nota() -> int:
    while True:
        texto = input("Ingrese nota (0-10): ")

        es_entero = True
        for c in texto:
            if not (c >= "0" and c <= "9"):
                es_entero = False

        if es_entero:
            numero = int(texto)
            if 0 <= numero <= 10:
                return numero

        print("ERROR: nota inválida.\n")

# Cargar notas en columnas 
def cargar_notas(matriz:list):
    for i in range(6):
        print("\nCargando notas de:", matriz[i][0])

        for j in range(1, 4):
            matriz[i][j] = pedir_nota()

# Busqueda por nombre y apellido 
def pedir_texto_busqueda() -> str:
    while True:
        texto = input("Ingrese parte del apellido para buscar: ")
        if len(texto) >= 1:
            # validar que haya al menos una letra 
            tiene_letra = False
            for c in texto:
                if (c >= "A" and c <= "Z") or (c >= "a" and c <= "z"):
                    tiene_letra = True
                    break
            if tiene_letra:
                return texto
        print("ERROR: ingrese al menos un carácter alfabético para buscar.\n")