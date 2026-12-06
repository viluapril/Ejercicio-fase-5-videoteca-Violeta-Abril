# Posiciones de cada dato dentro de la matriz
POS_TITULO = 0
POS_ANIO = 1
POS_CALIFICACION = 2
POS_GENERO = 3

# Función para contar los títulos que cumplen los criterios

def contar_titulos(matriz, calificacion_minima, anio_limite):
    contador = 0

    print("Títulos que cumplen los criterios:")

    for pelicula in matriz:
        if (pelicula[POS_CALIFICACION] >= calificacion_minima and
                pelicula[POS_ANIO] >= anio_limite):

            print("-", pelicula[POS_TITULO])
            contador += 1

    return contador


# Matriz de la videoteca

catalogo = [
    ["Avatar", 2009, 8, "Ciencia ficción"],
    ["Top Gun: Maverick", 2022, 9, "Acción"],
    ["Barbie", 2023, 8, "Comedia"],
    ["Titanic", 1997, 9, "Drama"],
    ["Duna", 2021, 8, "Ciencia ficción"],
    ["Oppenheimer", 2023, 9, "Biografía"],
    ["Encanto", 2021, 8, "Animación"]
]

# Criterios de búsqueda

calificacion_minima = 7
anio_limite = 2000

# Mostrar criterios utilizados

print("Calificación mínima:", calificacion_minima)
print("Año mínimo:", anio_limite)
print()

total = contar_titulos(catalogo, calificacion_minima, anio_limite)

print()
print("Número total de títulos que cumplen los criterios:", total)