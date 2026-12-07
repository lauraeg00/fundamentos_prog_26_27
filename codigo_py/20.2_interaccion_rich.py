# Vamos a realizar una ficha de un jugador de basket
# Pedir datos: nombre, edad, altura y posicion
# Usaremos rich

from rich.console import Console
from rich.prompt import Prompt, IntPrompt, FloatPrompt
from rich.table import Table

# Generamos una instancia
console = Console()

# Pedir al usuario que introduzca los datos del jugador de basket
nombre = Prompt.ask("Introduce el nombre del jugador")
edad = IntPrompt.ask("Introduce la edad del jugador (en años)", default= 18)
altura = FloatPrompt.ask("Introduce la altura del jugador (en metros)", default= 1.80)
posicion = Prompt.ask("Introduce la posicion del jugador", choices= ["Base", "Escolta", "Alero",
                                                                     "Ala-pivot","Pivot" ])

# Sacar los datos en una tabla
tabla = Table(title="Ficha del jugador")
tabla.add_column("Campo", style="cyan")
tabla.add_column("Valor", justify="right")

tabla.add_row ("Nombre", nombre)
tabla.add_row ("Edad",str(edad))
tabla.add_row ("Altura", str(altura))
tabla.add_row ("Posicion", str(posicion))

Console().print(tabla)
