# A partir de una tupla de alergenos
# decidir si un plato contiene alguno

from rich import print
from rich.prompt import Prompt

# Creamos una tupla con algunos alergenos
alergenos = ("gluten", "crustaceos", "huevo", "frutos secos", "lacteos", "sulfitos",
             "pescados", "cacahuetes", "soja")

# Imprimimos lista
print("[bold magenta]Lista de alergenos[/bold magenta]")
for alergeno in alergenos:
    print(f"[bold cyan]{alergeno}[/bold cyan]")

# Preguntamos al usuario por un plato
plato_favorito = Prompt.ask("[bold blue] Introduce tu plato favorito [/bold blue]")
ingredientes = []

# Preguntamos al usuario por cada uno de los ingredientes
while True:
    ingrediente = Prompt.ask(f"[bold cyan]Introduce un ingrediente de {plato_favorito}"
                             f". Introduce fin para finalizar[/]")
    if ingrediente.lower() == "fin":
        break
    ingredientes.append(ingrediente)

# Comprobar si tenemos algun alergeno
alergeno_encontrado = False
for ingrediente in ingredientes:
    if ingrediente.lower() in alergenos:
        print(f"[bold red]¡CUIDADO! {plato_favorito} contiene el alergeno {ingrediente}[/]")
        alergeno_encontrado = True
    if ingrediente.lower() not in alergenos: #es lo mismo que poner un else
        print(f"[bold green] El {ingrediente} no es un alergeno[/]")