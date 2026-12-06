def contar_titulos(catalogo, umbral_calificacion, anio_limite):
    contador = 0

    for titulo in catalogo:
        if titulo[2] >= umbral_calificacion and titulo[1] >= anio_limite:
            contador += 1

    return contador


catalogo = [
    ["Avatar", 2009, 8.0, "Ciencia Ficcion"],
    ["Dune", 2021, 9.0, "Ciencia Ficcion"],
    ["Encanto", 2021, 8.5, "Animacion"],
    ["Titanic", 1997, 9.0, "Drama"],
    ["Oppenheimer", 2023, 9.5, "Drama"],
    ["Frozen", 2013, 7.5, "Animacion"],
    ["Top Gun Maverick", 2022, 8.5, "Accion"]
]

umbral_calificacion = 8
anio_limite = 2020

cantidad = contar_titulos(catalogo, umbral_calificacion, anio_limite)

print("Numero total de titulos que cumplen los criterios:", cantidad)
