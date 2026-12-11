"""Sistema sencillo de recomendación de películas por género."""


# Catálogo de películas: cada elemento incluye nombre, género y puntuación.
PELICULAS = [
	{"nombre": "Origen", "genero": "Ciencia ficción", "puntuacion": 8.8},
	{"nombre": "Interstellar", "genero": "Ciencia ficción", "puntuacion": 8.7},
	{"nombre": "Matrix", "genero": "Ciencia ficción", "puntuacion": 8.7},
	{"nombre": "El padrino", "genero": "Drama", "puntuacion": 9.2},
	{"nombre": "Cadena perpetua", "genero": "Drama", "puntuacion": 9.3},
	{"nombre": "Forrest Gump", "genero": "Drama", "puntuacion": 8.8},
	{"nombre": "Toy Story", "genero": "Animación", "puntuacion": 8.3},
	{"nombre": "Coco", "genero": "Animación", "puntuacion": 8.4},
	{"nombre": "El viaje de Chihiro", "genero": "Animación", "puntuacion": 8.6},
	{"nombre": "Parásitos", "genero": "Suspense", "puntuacion": 8.5},
	{"nombre": "Seven", "genero": "Suspense", "puntuacion": 8.6},
	{"nombre": "La vida es bella", "genero": "Comedia", "puntuacion": 8.6},
]


def pedir_texto_no_vacio(mensaje):
	"""Solicita texto hasta que el usuario ingrese algo distinto de espacios."""
	while True:
		texto = input(mensaje).strip()
		if texto:
			return texto
		print("La entrada no puede estar vacía. Inténtalo de nuevo.")


def recomendar_por_genero(genero_favorito):
	"""Muestra las películas del género indicado, ordenadas por puntuación."""
	coincidencias = [
		pelicula
		for pelicula in PELICULAS
		if pelicula["genero"].casefold() == genero_favorito.casefold()
	]

	if not coincidencias:
		print(f"No hay películas disponibles del género '{genero_favorito}'.")
		return

	# Ordena de mayor a menor puntuación para mostrar primero las mejor valoradas.
	coincidencias.sort(key=lambda pelicula: pelicula["puntuacion"], reverse=True)
	print(f"\nRecomendaciones de {genero_favorito}:")
	for pelicula in coincidencias:
		print(f"- {pelicula['nombre']} ({pelicula['puntuacion']}/10)")


def main():
	"""Ejecuta el menú y permite realizar varias búsquedas."""
	while True:
		print("\n=== Recomendador de películas ===")
		print("1. Buscar películas por género")
		print("2. Salir")
		opcion = pedir_texto_no_vacio("Elige una opción: ")

		if opcion == "1":
			genero = pedir_texto_no_vacio("¿Cuál es tu género favorito? ")
			recomendar_por_genero(genero)
		elif opcion == "2":
			print("¡Hasta pronto!")
			break
		else:
			print("Opción no válida. Elige 1 o 2.")


if __name__ == "__main__":
	main()
