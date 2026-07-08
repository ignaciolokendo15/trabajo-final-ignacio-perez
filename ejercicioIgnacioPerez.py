cupos_genero= ("{genero}")
busqueda_precio=("{p_min}{p_max}")
abecedario= ("abcdefghijklmnopqrstuvwxyz")                             



while True:
    cartelera = {
        'P101': [5990, 40],
        'P102': [7990, 0],
        'P103': [4990, 25],
        'P104': [6990, 12],
        'P105': [8990, 8],
        'P106': [7490, 3],    
    }                                                                                                                                                                                                                                             

    peliculas = {
                'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
                'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
                'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español',
                False],
                'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
                'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
                'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles',
                False],
                }

    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")
    opcion = int(input("Ingrese opcion: "))
    if opcion == 1:
        genero= input("Ingrese el genero de la pelicula que busca: ")
        print, peliculas[0,1]
    
    if opcion == 2:
        busqueda_precio =int(input("ingrese el rango de precio que tiene: "))
        if busqueda_precio<=0 or " ":
            print ("debe usar valores enteros.")
            busqueda_precio =int(input("ingrese el rango de precio nuevamente: "))

    if opcion == 3:
        actualizarPrecio = input("ingrese la pelicula que quiere actualizar precio: ")
        if actualizarPrecio == peliculas:
            precio= input("ingrese el nuevo precio: ")

    if opcion == 4:
        print("agregar pelicula")
        agregarnombre = input=("ingrese el nombre de la pelicula que quiere agregar: ")
        agregargenero = input=("ingrese el genero de la pelicula que quiere agregar: ")
        agregarduracion = input=("ingrese la duracion de la pelicula que quiere agregar: ")
        agregaridioma = input=("ingrese el idioma de la pelicula que quiere agregar: ")
        tresdsiono = input=("ingrese si la pelicula que quiere agregar es 3d: ")

    if opcion == 5:
        eliminarpelicula= input("ingrese el nombre de la pelicula a eliminar: ")
        if eliminarpelicula == "":
            peliculas == -1(eliminarpelicula)



    if opcion == 6:
        print("Programa finalizado.")
        break


