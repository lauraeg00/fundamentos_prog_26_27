# Librerias
from rich import print
from rich.prompt import Prompt, IntPrompt
from rich.table import Table
from rich.console import Console

# Diccionario con 12 jugadores de basket
plantilla_basket = {
    "1": {"Nombre": "Luca", "Posición": "Base", "Edad": 32, "Altura": 1.75, "Puntos": 0},
    "2": {"Nombre": "Pol", "Posición": "Escolta", "Edad": 28, "Altura": 1.90, "Puntos": 0},
    "3": {"Nombre": "Luis", "Posición": "Alero", "Edad": 27, "Altura": 1.95, "Puntos": 0},
    "4": {"Nombre": "Carlos", "Posición": "Ala-Pivot", "Edad": 30, "Altura": 2.00, "Puntos": 0},
    "5": {"Nombre": "Miguel", "Posición": "Pivot", "Edad": 29, "Altura": 2.05, "Puntos": 0},
    "6": {"Nombre": "Javier", "Posición": "Base suplente", "Edad": 24, "Altura": 1.80, "Puntos": 0},
    "7": {"Nombre": "Sergio", "Posición": "Escolta suplente", "Edad": 26, "Altura": 1.88, "Puntos": 0},
    "8":{"Nombre": "Andrés", "Posición": "Alero suplente", "Edad": 27, "Altura": 1.92, "Puntos": 0},
    "9": {"Nombre": "Fernando", "Posición": "Ala-Pivot suplente", "Edad": 21, "Altura": 2.02, "Puntos": 0},
    "10": {"Nombre": "Roberto", "Posición": "Pivot suplente", "Edad": 28, "Altura": 2.08, "Puntos": 0},
    "11": {"Nombre": "Alberto", "Posición": "Base de reserva", "Edad": 23, "Altura": 1.83, "Puntos": 0},
    "12": {"Nombre": "Diego", "Posición": "Escolta de reserva", "Edad": 25, "Altura": 1.89, "Puntos": 0},
}

# Creamos una función que añade puntos a un jugador
# el parámetro jugador es el nombre dentro de la plantilla
# el parámetro puntos son los puntos del jugador
def añadir_puntos(jugador,puntos):
    if jugador in plantilla_basket:
        plantilla_basket[jugador]["Puntos"] += puntos
        print(f"[green]Se han añadido {puntos} al {jugador}[/]")
    else:
        print(f"[red]El jugador {jugador} no esta en la plantilla[/]")

# Función que muestre el interfaz sobre los puntos de los jugadores
def menu_añadir_puntos():
    jugadores_elegibles = (plantilla_basket.keys())
    jugador_elegido = Prompt.ask("Elige un jugador para añadirle puntos", choices=jugadores_elegibles)
    puntos_anotados = IntPrompt.ask(f"¿Cuantos puntos ha anotado {jugador_elegido}?")
    añadir_puntos(jugador_elegido, int(puntos_anotados))

def mostrar_plantilla():
    tabla_jugadores = Table(title="Plantilla de jugadores")
    tabla_jugadores.add_column("Numero")
    tabla_jugadores.add_column("Posición")
    tabla_jugadores.add_column("Puntos")
    for jugador in plantilla_basket:
        tabla_jugadores.add_row(plantilla_basket[jugador]["Nombre"],
                                plantilla_basket[jugador]["Posición"],
                                str(plantilla_basket[jugador]["Puntos"]))

    Console().print(tabla_jugadores)

# Programa principal
# Creamos un bucle infinito
while True:
    menu_añadir_puntos()
    salir = Prompt.ask("¿Quieres salir del programa?", choices=["si","no"])
    if salir == "si":
        break

mostrar_plantilla()