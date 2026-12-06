# Vamos a rellenar una ficha de un jugador de baloncesto
# Para ello vamos a pedir al usuario que introduzca los siguientes
# datos: nombre, edad, altura y posicion. Una vez tenemos todos los datos.
# los imprimimos en pantalla

# Pedimos al usuario que introduzca los datos del jugador
nombre = input("Introduce el nombre del jugador: ")
try:
    edad = int(input("Introduce la edad del jugador (en años): "))
except ValueError:
    print("Por favor, introduce un numero valido para la edad")
    edad = int(input("Introduce la edad del jugador (en años): "))
try:
    altura = float(input("Introduce la altura del jugador (en metros): "))
except ValueError:
    print("Por favor, introduce un numero valido para la altura")
    altura = float(input("Introduce la altura del jugador (en metros): "))
posicion = input("Introduce la posicion del jugador: ")

# Imprimimos los datos del jugador en pantalla
print("\nFicha del jugador: ")
print(f"Nombre: {nombre}")
print(f"Edad: {edad}")
print(f"Altura: {altura}")
print(f"Posicion: {posicion}")